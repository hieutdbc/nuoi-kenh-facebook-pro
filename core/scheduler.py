"""Background scheduler for due posts — with nurture safety checks."""

from __future__ import annotations

import threading
import time
from typing import Optional

from config import settings
from core.logger import get_activity_logger
from core.publisher import get_publisher
from core.safety import SafetyGuard
from models.database import get_db


class PostScheduler:
    """
    Lightweight background poller that publishes posts whose
    scheduled_at time has arrived. Respects SafetyGuard limits.
    """

    def __init__(self) -> None:
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._lock = threading.Lock()
        self.log = get_activity_logger()
        self.db = get_db()
        self.safety = SafetyGuard()
        self.headless = False

    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()

    def start(self, headless: bool = False) -> None:
        with self._lock:
            if self.running:
                return
            self.headless = headless
            self._stop.clear()
            self._thread = threading.Thread(
                target=self._loop,
                name="fb-post-scheduler",
                daemon=True,
            )
            self._thread.start()
            self.log.info("Post scheduler started", category="scheduler")

    def stop(self) -> None:
        self._stop.set()
        t = self._thread
        if t and t.is_alive():
            t.join(timeout=5)
        self._thread = None
        self.log.info("Post scheduler stopped", category="scheduler")

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                self._tick()
            except Exception as exc:  # noqa: BLE001
                self.log.error(
                    f"Scheduler tick error: {exc}",
                    category="scheduler",
                    details=str(exc),
                )
            self._stop.wait(settings.SCHEDULER_POLL_SECONDS)

    def _tick(self) -> None:
        due = self.db.get_due_scheduled_posts()
        if not due:
            return
        publisher = get_publisher()
        for post in due:
            if self._stop.is_set():
                break

            decision = self.safety.check_can_publish(
                post["account_id"],
                page_id=post.get("page_id"),
                channel_id=post.get("channel_id"),
            )
            if not decision.allowed:
                from datetime import datetime, timedelta

                if decision.code in ("spacing", "daily_limit") and decision.wait_until:
                    new_t = decision.wait_until
                elif decision.code == "spacing":
                    new_t = (datetime.now() + timedelta(hours=2)).strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                else:
                    new_t = (datetime.now() + timedelta(hours=1)).strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                self.db.update_post(
                    post["id"],
                    scheduled_at=new_t,
                    status="scheduled",
                    error_message=decision.reason[:500],
                )
                self.log.warning(
                    f"Hoãn post #{post['id']}: {decision.reason}",
                    category="scheduler",
                    post_id=post["id"],
                    account_id=post.get("account_id"),
                )
                continue

            self.log.info(
                f"Đến giờ post #{post['id']} — publish (Graph API ưu tiên)",
                category="scheduler",
                post_id=post["id"],
                account_id=post.get("account_id"),
            )
            self.db.update_post(post["id"], status="pending", error_message="")
            try:
                ok = publisher.publish_post(
                    post["id"],
                    headless=self.headless,
                    skip_safety=True,  # already checked above
                )
                try:
                    from core.notify import notify

                    if ok:
                        notify("Đăng bài thành công", f"Post #{post['id']} đã publish")
                    else:
                        notify("Đăng bài thất bại", f"Post #{post['id']} — xem Nhật ký")
                except Exception:  # noqa: BLE001
                    pass
            except Exception as exc:  # noqa: BLE001
                self.log.error(
                    f"Scheduled publish crashed for #{post['id']}: {exc}",
                    category="scheduler",
                    post_id=post["id"],
                    details=str(exc),
                )
            # Extra polite gap between Graph calls
            time.sleep(8)


_scheduler: Optional[PostScheduler] = None
_sched_lock = threading.Lock()


def get_scheduler() -> PostScheduler:
    global _scheduler
    if _scheduler is None:
        with _sched_lock:
            if _scheduler is None:
                _scheduler = PostScheduler()
    return _scheduler
