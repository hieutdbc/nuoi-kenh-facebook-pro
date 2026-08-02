# 🌱 Nuôi Kênh Facebook Pro

[![CI](https://github.com/hieutdbc/nuoi-kenh-facebook-pro/actions/workflows/ci.yml/badge.svg)](https://github.com/hieutdbc/nuoi-kenh-facebook-pro/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Publish](https://img.shields.io/badge/publish-Graph%20API%20first-success.svg)](POLICY.md)

**Local-first · Compliance-first · Meta Graph API**

> **Repo:** https://github.com/hieutdbc/nuoi-kenh-facebook-pro  
> **Download ZIP:** dùng nút Code → Download ZIP, hoặc tab [Releases](https://github.com/hieutdbc/nuoi-kenh-facebook-pro/releases)

Studio chạy trên máy bạn để **nuôi Fanpage bền vững**: điểm sức khỏe, checklist ngày, kho nội dung, lịch đăng an toàn, và **đăng bài qua Meta Graph API** (kênh chính thức).

Browser automation (Playwright) **mặc định TẮT** để hạn chế rủi ro vi phạm chính sách.

> English: A local Streamlit app to nurture Facebook **Pages** you own — official Graph API posting, content calendar, health score, and hard safety limits. UI automation is optional and off by default. See `POLICY.md`.

---

## Why v3 is safer

| Principle | Implementation |
|-----------|----------------|
| Official channel first | `PUBLISH_MODE=graph` + Page Access Token |
| No silent bots | Browser path requires Settings toggle + POLICY ack |
| Human-like volume | SafetyGuard: max posts/day, min hours gap, fail cooldown |
| No engagement spam tools | No auto-like / auto-follow / mass join |
| Secrets stay local | Tokens & sessions gitignored under `data/` |

---

## Features

- **Graph API publish** (text, link, 1–N photos)
- **Channel health score** (0–100) + recommendations  
- **Nurture modes**: Warm-up · Grow · Maintain · Recover  
- **Daily checklist** (reply comments, prep content — manual engagement)  
- **Content bank** + smart weekly schedule  
- **Scheduler** with automatic defer when limits hit  
- **Vietnamese UI** + Playbook 30 days  
- **POLICY / SECURITY** docs for sharable open-source use  

---

## Quick start

### Clone từ GitHub

```bash
git clone https://github.com/hieutdbc/nuoi-kenh-facebook-pro.git
cd nuoi-kenh-facebook-pro
```

### Windows

```bat
install.bat
run.bat
```

### macOS / Linux

```bash
chmod +x install.sh run.sh
./install.sh
./run.sh
```

Open **http://localhost:8501**

### Requirements

- Python **3.10+**
- Internet (for Graph API)
- A Facebook **Page** you manage + Meta Developer app token

Playwright/Chromium is **optional** (only if you later enable browser mode).

---

## First-time setup (recommended path)

1. Create a free account row in **Tài khoản / Graph API** (for organizing channels).  
2. In [Meta for Developers](https://developers.facebook.com/) create an app, generate a **Page Access Token** with minimum scopes such as:
   - `pages_show_list`
   - `pages_read_engagement`
   - `pages_manage_posts`
3. Add your Fanpage: **name**, **Graph Page ID**, **Page Access Token**.  
4. Click test save — app validates token when possible.  
5. Create a **Nuôi kênh** profile (mode Warm-up if new).  
6. Seed **Kho nội dung** → **Sinh lịch** → keep **Scheduler** on while the PC runs.  
7. Every day: complete **Checklist** (reply for real).  
8. Weekly: enter Insights numbers → recompute health score.

Detailed policy: [`POLICY.md`](POLICY.md)  
Sharing / GitHub: [`SHARE.md`](SHARE.md)  
Security: [`SECURITY.md`](SECURITY.md)

---

## Project layout

```text
├── app.py                 # Streamlit entry
├── config/settings.py     # Safe defaults (graph, browser off)
├── core/
│   ├── graph_api.py       # Official Meta Graph client
│   ├── publisher.py       # Graph-first router
│   ├── safety.py          # Rate / spacing / cooldown
│   ├── nurture.py         # Checklist + smart schedule
│   ├── health.py          # Health score
│   ├── scheduler.py       # Background due posts
│   └── facebook.py        # Optional Playwright (discouraged)
├── models/database.py     # SQLite
├── ui/                    # Streamlit pages
├── POLICY.md              # Must-read compliance
├── SECURITY.md
├── LICENSE                # MIT
├── SHARE.md               # How to publish on GitHub / zip
├── install.bat / install.sh
└── run.bat / run.sh
```

---

## Configuration

| Variable | Default | Meaning |
|----------|---------|---------|
| `FB_PUBLISH_MODE` | `graph` | `graph` \| `auto` \| `browser` |
| `FB_BROWSER_ENABLED` | `0` | Enable Playwright path |
| `FB_POLICY_BROWSER_ACK` | `0` | User acknowledged POLICY |
| `FB_GRAPH_VERSION` | `v21.0` | Graph API version |

UI **Cài đặt** can persist mode flags in local SQLite.

---

## What this is NOT

- Not a spam / growth-hacking bot  
- Not a checkpoint bypass tool  
- Not affiliated with Meta  

Misuse can still violate Meta policies — **you** are responsible.

---

## Contributing & license

See [`CONTRIBUTING.md`](CONTRIBUTING.md).  
Licensed under **MIT** — [`LICENSE`](LICENSE).

---

## Changelog

See [`CHANGELOG.md`](CHANGELOG.md).
