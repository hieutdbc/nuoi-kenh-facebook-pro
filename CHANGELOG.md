# Changelog

## [3.0.0] — 2026-08-02

### Compliance-first rewrite
- **Default publish path = Meta Graph API** (`PUBLISH_MODE=graph`)
- Browser automation **OFF by default**; requires explicit policy acknowledgment
- Unified `Publisher` router (`core/publisher.py`) + `GraphAPIClient`
- Page Access Token storage on Fanpage records (local SQLite only)
- Settings UI for publish mode / browser toggle
- SafetyGuard allows Graph posts without browser session when token present
- Scheduler uses Graph-first publisher with polite delays
- Docs: `POLICY.md`, `SECURITY.md`, `CONTRIBUTING.md`, MIT `LICENSE`
- Packaging: `install.sh`, `SHARE.md`, release zip script

## [2.0.0] — 2026-08-02

- Channel health score, nurture modes, checklist, content bank, smart schedule
- Vietnamese UI shell

## [1.0.0] — 2026-08-02

- Initial Streamlit + Playwright session/posting MVP
