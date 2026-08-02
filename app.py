"""
Nuôi Kênh Facebook Pro v3 — compliance-first local studio.

    streamlit run app.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st

from config import settings
from core.nurture import get_nurture_engine
from core.scheduler import get_scheduler
from models.database import get_db
from ui.accounts import render_accounts
from ui.checklist_page import render_checklist
from ui.content_bank import render_content_bank
from ui.create_post import render_create_post
from ui.dashboard import render_dashboard
from ui.logs_page import render_logs
from ui.nurture_page import render_nurture
from ui.planner import render_planner
from ui.playbook import render_playbook
from ui.styles import CUSTOM_CSS

st.set_page_config(
    page_title=settings.APP_TITLE,
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

db = get_db()
# Sync runtime policy flags from DB settings (UI can toggle without restart for next run)
if db.get_setting("browser_enabled"):
    settings.BROWSER_AUTOMATION_ENABLED = db.get_setting("browser_enabled") == "1"
if db.get_setting("policy_browser_ack"):
    settings.POLICY_BROWSER_ACK = db.get_setting("policy_browser_ack") == "1"
if db.get_setting("publish_mode"):
    settings.PUBLISH_MODE = db.get_setting("publish_mode")

try:
    get_nurture_engine().ensure_seed_templates()
except Exception:  # noqa: BLE001
    pass

if "headless" not in st.session_state:
    st.session_state.headless = False
if "scheduler_autostart" not in st.session_state:
    st.session_state.scheduler_autostart = True

if st.session_state.scheduler_autostart:
    get_scheduler().start(headless=st.session_state.headless)
    st.session_state.scheduler_autostart = False

NAV = {
    "🏠 Tổng quan": "dashboard",
    "🎯 Nuôi kênh": "nurture",
    "✅ Checklist ngày": "checklist",
    "📚 Kho nội dung": "content",
    "✍️ Tạo bài / Đăng": "create",
    "📅 Hàng đợi & Lịch": "planner",
    "👤 Tài khoản / Graph API": "accounts",
    "📋 Nhật ký": "logs",
    "📘 Playbook & Policy": "playbook",
    "⚙️ Cài đặt": "settings",
}

with st.sidebar:
    st.markdown(f"## 🌱 {settings.APP_TITLE}")
    st.caption(f"v{settings.APP_VERSION} · {settings.APP_TAGLINE}")
    st.markdown("---")
    page_label = st.radio("Menu", list(NAV.keys()), label_visibility="collapsed")
    page = NAV[page_label]
    st.markdown("---")
    pub = settings.PUBLISH_MODE
    st.caption(f"Publish: **{pub}**")
    st.caption(
        f"Browser automation: "
        f"{'⚠️ ON' if settings.BROWSER_AUTOMATION_ENABLED else '✅ OFF (safe)'}"
    )
    st.session_state.headless = st.toggle(
        "Headless browser",
        value=st.session_state.headless,
        help="Chỉ khi browser mode được bật.",
        disabled=not settings.BROWSER_AUTOMATION_ENABLED,
    )
    sched = get_scheduler()
    st.caption(f"Scheduler: {'🟢 on' if sched.running else '⚪ off'}")
    st.markdown(
        '<p class="footer-note">Chỉ page bạn sở hữu.<br/>'
        "Ưu tiên Graph API · Đọc POLICY.md</p>",
        unsafe_allow_html=True,
    )

st.markdown(
    f"""
    <div class="main-header">
        <h1>🌱 {settings.APP_TITLE}</h1>
        <p>Nuôi Fanpage bền vững · đăng bài qua Meta Graph API · checklist · lịch an toàn · local-first.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if page == "dashboard":
    render_dashboard()
elif page == "nurture":
    render_nurture()
elif page == "checklist":
    render_checklist()
elif page == "content":
    render_content_bank()
elif page == "create":
    render_create_post()
elif page == "planner":
    render_planner()
elif page == "accounts":
    render_accounts()
elif page == "logs":
    render_logs()
elif page == "playbook":
    render_playbook()
    st.markdown("---")
    policy_path = ROOT / "POLICY.md"
    if policy_path.exists():
        with st.expander("📜 POLICY.md (rủi ro & tuân thủ)", expanded=False):
            st.markdown(policy_path.read_text(encoding="utf-8"))
elif page == "settings":
    st.subheader("⚙️ Cài đặt tuân thủ & kỹ thuật")

    st.markdown("### Chế độ đăng bài")
    mode = st.selectbox(
        "PUBLISH_MODE",
        ["graph", "auto", "browser"],
        index=["graph", "auto", "browser"].index(
            settings.PUBLISH_MODE if settings.PUBLISH_MODE in ("graph", "auto", "browser") else "graph"
        ),
        format_func=lambda m: {
            "graph": "graph — chỉ Meta Graph API (khuyên dùng)",
            "auto": "auto — Graph trước, browser sau (nếu bật)",
            "browser": "browser — không khuyên dùng",
        }[m],
    )
    browser_on = st.toggle(
        "Bật browser automation (Playwright)",
        value=settings.BROWSER_AUTOMATION_ENABLED,
        help="Mặc định TẮT để giảm rủi ro vi phạm chính sách.",
    )
    ack = st.checkbox(
        "Tôi đã đọc POLICY.md và chấp nhận rủi ro nếu bật browser automation",
        value=settings.POLICY_BROWSER_ACK,
    )
    if st.button("Lưu cài đặt publish", type="primary"):
        db.set_setting("publish_mode", mode)
        db.set_setting("browser_enabled", "1" if browser_on else "0")
        db.set_setting("policy_browser_ack", "1" if ack else "0")
        settings.PUBLISH_MODE = mode
        settings.BROWSER_AUTOMATION_ENABLED = browser_on
        settings.POLICY_BROWSER_ACK = ack
        # also mirror to env for child logic this process
        os.environ["FB_PUBLISH_MODE"] = mode
        os.environ["FB_BROWSER_ENABLED"] = "1" if browser_on else "0"
        os.environ["FB_POLICY_BROWSER_ACK"] = "1" if ack else "0"
        st.success("Đã lưu. Graph API vẫn là lựa chọn an toàn nhất.")
        st.rerun()

    st.markdown("### Đường dẫn local")
    st.json(
        {
            "data": str(settings.DATA_DIR),
            "sessions": str(settings.SESSIONS_DIR),
            "uploads": str(settings.UPLOADS_DIR),
            "db": str(settings.DB_PATH),
            "graph_version": settings.GRAPH_API_VERSION,
            "max_retries": settings.MAX_RETRIES,
            "scheduler_poll": settings.SCHEDULER_POLL_SECONDS,
        }
    )

    c1, c2 = st.columns(2)
    with c1:
        if st.button("Stop scheduler"):
            get_scheduler().stop()
            st.success("Stopped")
    with c2:
        if st.button("Start scheduler"):
            get_scheduler().start(headless=st.session_state.headless)
            st.success("Started")

    st.markdown(
        """
        ### Liên kết
        - [Meta Graph API](https://developers.facebook.com/docs/graph-api/)
        - [Meta Platform Terms](https://developers.facebook.com/terms/)
        - File trong repo: `POLICY.md`, `SECURITY.md`, `LICENSE`
        """
    )
