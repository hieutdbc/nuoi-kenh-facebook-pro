# ðŸŒ± NuÃ´i KÃªnh Facebook Pro

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Publish](https://img.shields.io/badge/publish-Graph%20API%20first-success.svg)](POLICY.md)

**Local-first Â· Compliance-first Â· Meta Graph API**

> **Repo:** https://github.com/hieutdbc/nuoi-kenh-facebook-pro  
> **Download ZIP:** dÃ¹ng nÃºt Code â†’ Download ZIP, hoáº·c tab [Releases](https://github.com/hieutdbc/nuoi-kenh-facebook-pro/releases)

Studio cháº¡y trÃªn mÃ¡y báº¡n Ä‘á»ƒ **nuÃ´i Fanpage bá»n vá»¯ng**: Ä‘iá»ƒm sá»©c khá»e, checklist ngÃ y, kho ná»™i dung, lá»‹ch Ä‘Äƒng an toÃ n, vÃ  **Ä‘Äƒng bÃ i qua Meta Graph API** (kÃªnh chÃ­nh thá»©c).

Browser automation (Playwright) **máº·c Ä‘á»‹nh Táº®T** Ä‘á»ƒ háº¡n cháº¿ rá»§i ro vi pháº¡m chÃ­nh sÃ¡ch.

> English: A local Streamlit app to nurture Facebook **Pages** you own â€” official Graph API posting, content calendar, health score, and hard safety limits. UI automation is optional and off by default. See `POLICY.md`.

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

- **Graph API publish** (text, link, 1â€“N photos)
- **Channel health score** (0â€“100) + recommendations  
- **Nurture modes**: Warm-up Â· Grow Â· Maintain Â· Recover  
- **Daily checklist** (reply comments, prep content â€” manual engagement)  
- **Content bank** + smart weekly schedule  
- **Scheduler** with automatic defer when limits hit  
- **Vietnamese UI** + Playbook 30 days  
- **POLICY / SECURITY** docs for sharable open-source use  

---

## Quick start

### Clone tá»« GitHub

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

1. Create a free account row in **TÃ i khoáº£n / Graph API** (for organizing channels).  
2. In [Meta for Developers](https://developers.facebook.com/) create an app, generate a **Page Access Token** with minimum scopes such as:
   - `pages_show_list`
   - `pages_read_engagement`
   - `pages_manage_posts`
3. Add your Fanpage: **name**, **Graph Page ID**, **Page Access Token**.  
4. Click test save â€” app validates token when possible.  
5. Create a **NuÃ´i kÃªnh** profile (mode Warm-up if new).  
6. Seed **Kho ná»™i dung** â†’ **Sinh lá»‹ch** â†’ keep **Scheduler** on while the PC runs.  
7. Every day: complete **Checklist** (reply for real).  
8. Weekly: enter Insights numbers â†’ recompute health score.

Detailed policy: [`POLICY.md`](POLICY.md)  
Sharing / GitHub: [`SHARE.md`](SHARE.md)  
Security: [`SECURITY.md`](SECURITY.md)

---

## Project layout

```text
â”œâ”€â”€ app.py                 # Streamlit entry
â”œâ”€â”€ config/settings.py     # Safe defaults (graph, browser off)
â”œâ”€â”€ core/
â”‚   â”œâ”€â”€ graph_api.py       # Official Meta Graph client
â”‚   â”œâ”€â”€ publisher.py       # Graph-first router
â”‚   â”œâ”€â”€ safety.py          # Rate / spacing / cooldown
â”‚   â”œâ”€â”€ nurture.py         # Checklist + smart schedule
â”‚   â”œâ”€â”€ health.py          # Health score
â”‚   â”œâ”€â”€ scheduler.py       # Background due posts
â”‚   â””â”€â”€ facebook.py        # Optional Playwright (discouraged)
â”œâ”€â”€ models/database.py     # SQLite
â”œâ”€â”€ ui/                    # Streamlit pages
â”œâ”€â”€ POLICY.md              # Must-read compliance
â”œâ”€â”€ SECURITY.md
â”œâ”€â”€ LICENSE                # MIT
â”œâ”€â”€ SHARE.md               # How to publish on GitHub / zip
â”œâ”€â”€ install.bat / install.sh
â””â”€â”€ run.bat / run.sh
```

---

## Configuration

| Variable | Default | Meaning |
|----------|---------|---------|
| `FB_PUBLISH_MODE` | `graph` | `graph` \| `auto` \| `browser` |
| `FB_BROWSER_ENABLED` | `0` | Enable Playwright path |
| `FB_POLICY_BROWSER_ACK` | `0` | User acknowledged POLICY |
| `FB_GRAPH_VERSION` | `v21.0` | Graph API version |

UI **CÃ i Ä‘áº·t** can persist mode flags in local SQLite.

---

## What this is NOT

- Not a spam / growth-hacking bot  
- Not a checkpoint bypass tool  
- Not affiliated with Meta  

Misuse can still violate Meta policies â€” **you** are responsible.

---

## Contributing & license

See [`CONTRIBUTING.md`](CONTRIBUTING.md).  
Licensed under **MIT** â€” [`LICENSE`](LICENSE).

---

## Changelog

See [`CHANGELOG.md`](CHANGELOG.md).

