"""Dashboard overview — Vietnamese nurture focus."""

from __future__ import annotations

import streamlit as st

from core.logger import get_activity_logger
from core.scheduler import get_scheduler
from models.database import get_db
from ui.styles import status_pill


def render_dashboard() -> None:
    db = get_db()
    log = get_activity_logger()
    scheduler = get_scheduler()

    accounts = db.list_accounts()
    pages = db.list_pages()
    channels = db.list_channels()
    counts = db.count_posts_by_status()
    recent_posts = db.list_posts(limit=8)
    recent_logs = db.list_logs(limit=8)

    c1, c2, c3, c4, c5 = st.columns(5)
    metrics = [
        (c1, "Tài khoản", len(accounts)),
        (c2, "Fanpage", len(pages)),
        (c3, "Kênh nuôi", len(channels)),
        (c4, "Chờ đăng", counts.get("scheduled", 0) + counts.get("pending", 0)),
        (c5, "Đã đăng", counts.get("published", 0)),
    ]
    for col, label, value in metrics:
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="label">{label}</div>
                    <div class="value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("")

    if channels:
        st.subheader("Kênh đang nuôi")
        cols = st.columns(min(3, len(channels)))
        for i, ch in enumerate(channels[:6]):
            with cols[i % len(cols)]:
                snap = db.latest_health(ch["id"])
                score = snap["score"] if snap else "—"
                grade = snap["grade"] if snap else "?"
                st.markdown(
                    f"""
                    <div class="metric-card">
                        <div class="label">{ch.get('mode','').upper()} · session {ch.get('account_status','')}</div>
                        <div class="value" style="font-size:1.35rem">{ch['name'][:28]}</div>
                        <div class="label">Sức khỏe: <b>{score}</b> (hạng {grade}) · target {ch.get('posts_per_week_target')}/tuần</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        st.caption("Vào **Nuôi kênh** → Tính điểm sức khỏe để cập nhật.")

    left, right = st.columns([1.25, 1])

    with left:
        st.subheader("Hàng đợi gần đây")
        if not recent_posts:
            st.info("Chưa có bài. Vào **Tạo bài / Đăng** hoặc **Nuôi kênh → Sinh lịch**.")
        else:
            for p in recent_posts:
                with st.container(border=True):
                    top = st.columns([3, 1.2, 1])
                    with top[0]:
                        caption = (p.get("caption") or "(không caption)")[:120]
                        st.markdown(f"**#{p['id']}** · {caption}")
                        st.caption(
                            f"{p.get('account_name', '')} · "
                            f"{p.get('page_name') or p.get('target_type', '')} · "
                            f"{p.get('pillar') or '—'} · "
                            f"{p.get('scheduled_at') or p.get('created_at')}"
                        )
                    with top[1]:
                        st.markdown(
                            status_pill(p.get("status", "")), unsafe_allow_html=True
                        )
                    with top[2]:
                        media_n = len(p.get("media_paths") or [])
                        st.caption(f"📎 {media_n}")

    with right:
        st.markdown(
            '<span class="badge-safe">Graph API first</span> '
            '<span class="badge-safe">Browser OFF mặc định</span>',
            unsafe_allow_html=True,
        )
        st.subheader("Scheduler")
        running = scheduler.running
        st.markdown(f"**Trạng thái:** {'🟢 Đang chạy' if running else '⚪ Đã tắt'}")
        st.caption("Scheduler + SafetyGuard: tự hoãn bài nếu vượt limit / chưa đủ khoảng cách.")
        b1, b2 = st.columns(2)
        with b1:
            if st.button("Bật scheduler", use_container_width=True, disabled=running):
                scheduler.start(headless=st.session_state.get("headless", False))
                st.success("Đã bật")
                st.rerun()
        with b2:
            if st.button("Tắt scheduler", use_container_width=True, disabled=not running):
                scheduler.stop()
                st.warning("Đã tắt")
                st.rerun()

        st.subheader("Nhật ký mới")
        if not recent_logs:
            st.caption("Chưa có log.")
        else:
            for row in recent_logs:
                level = row.get("level", "INFO")
                st.markdown(
                    f"""
                    <div class="log-row log-{level}">
                        <strong>{row.get('created_at','')}</strong>
                        · <code>{level}</code> · {row.get('message','')}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    st.markdown("---")
    st.markdown(
        """
        ### Bắt đầu nhanh (chuẩn compliance — Graph API)
        1. **Tài khoản / Graph API** → thêm Fanpage + **Page ID** + **Page Access Token**  
        2. **Nuôi kênh** → tạo kênh, chọn mode (Warm-up nếu mới)  
        3. **Kho nội dung** → seed mẫu + chỉnh theo ngách  
        4. **Nuôi kênh** → Sinh lịch thông minh  
        5. **Checklist ngày** → reply comment & tương tác **bằng tay**  
        6. Bật **Scheduler** · cuối tuần nhập Insights + tính điểm sức khỏe  
        7. Đọc **POLICY.md** — giữ browser automation **TẮT** trừ khi thật cần  
        """
    )
    _ = log.recent(5)
