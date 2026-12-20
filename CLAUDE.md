# qabasics — landing page for Erik's QA lessons

**qabasics** (live at https://qabasics.com since 2026-12-18, version 1.0) is a one-page site for Erik Cholakhyan's paid
QA lessons (manual testing, automation and AI; online; AM / RU). The page explains what students will learn, the format
and prices, and how to sign up: phone, Telegram, email or the list.am ad (list.am forbids links from ads to sites → traffic: search + one LinkedIn post (2026-12-19); Reels / Stories and Google Ads postponed; full posts on hold).
**Stack (Erik, 2026-12-18): Python + Flask + Jinja + Flask-SQLAlchemy, managed with uv; plain HTML, CSS and JavaScript — no
Angular, React, Vue or other front-end frameworks.** The Flask app is frozen to static HTML (Frozen-Flask) for Cloudflare Pages.
**Always talk to Erik in Russian.** Open this folder as the workspace for qabasics sessions.

**Public repo:** github.com/cholakhyanerik/qabasics (own git; the folder sits inside Erik's private workspace, which ignores it).
Everything here is public — never write private notes, personal data or anything about Erik beyond `docs/facts.md`.
Sources: `docs/ad.md` (the live list.am ad: topics, prices), `docs/facts.md` (what the site may say about Erik).

## Project rules (1–19)

1. **Language version = system version.** The project runs on the system Python (now 3.15.3, `.python-version`); Node
   (now 26.15.1) only runs `npx wrangler`. When the system version changes: `uv python pin <new>`, update `requires-python`,
   `uv sync` in the same session (skill `deps-check`). Why: no silent drift.
2. **Dependencies first.** At session start check every dependency (`deps-check`: `uv tree --outdated`); update with
   `uv lock --upgrade` / `uv add pkg>=new`, adapt the code, re-run tests and build. `uv.lock` pins exact versions; each
   dependency's reason is a comment in `pyproject.toml`. Why: stay current without surprises.
3. **Optimised code.** Only the chosen stack: Flask, Jinja, Flask-SQLAlchemy (+ Frozen-Flask to build, pytest to test);
   front end in plain HTML, CSS and vanilla JS (no Angular / React / Vue, no CSS framework, no jQuery). A new package needs
   a reason. Small pages: few requests, self-hosted subset fonts. **No third-party scripts — one exception: the Cloudflare
   Web Analytics beacon** (cookieless; Erik, 2026-12-18: see visitors from posts and articles), allowed in the CSP by its path
   only. Why: fast on a phone in Yerevan.
4. **New code must not break old code.** After every change: `uv run pytest`, `uv run build.py`,
   `uv run scripts/checks.py all`, and open the page in the three languages. Why: the link is in a live ad.
5. **`Tasks.md` is the board.** Jira-style cards (`LND-<n>`), as small as possible (≤ one session). Every session: update,
   improve, delete done cards. It holds everything needed for version 1.0. Why: one current list of what to do next.
6. **Fix bugs now; ideas become cards.** A bug found during a task is fixed in the same session; new tasks and improvements
   go to `Tasks.md`. Why: no known bugs left lying around.
7. **After every task: CHANGELOG, VERSION, README, CLAUDE.md** — all in English (skill `finish-task`); `VERSION` and
   `pyproject.toml` `version` stay equal. Why: docs never lag.
8. **Commit and push after every task, without asking** (`gh` is logged in; remote `origin` = the public repo above).
   Conventional Commits with scope `site`, e.g. `feat(site): …`; never `--no-verify`. Why: nothing gets lost.
9. **Security is a top priority.** The repo and the site are public: no address, ID numbers, bank details (account, bank, ՀՎՀՀ), private documents, secrets or
   tokens — in files or commit messages. **Only exception: Erik's published contacts** (phone, Telegram, email — Erik,
   2026-12-18) in `app/content/contact.json`; checks and tests allow exactly those values, any other phone or email fails.
   Strict security headers (`_headers`).
   `scripts/checks.py` scans `app/` and `site/`; the git pre-commit hook (`.githooks/`) scans every staged file. Why: anything
   published can be copied forever.
10. **Clean up after task + push:** `uv run scripts/checks.py clean`; temp files go to the session scratchpad.
11. **Save GitHub Actions minutes.** Erik's other repos use Actions. This repo is public (Actions are free here), but it still
    has no workflows: checks run as local hooks; build and deploy go from the laptop (`uv run build.py` →
    `npx wrangler@latest pages deploy site`). A workflow, if ever needed: `paths:` filter, `concurrency`, `timeout-minutes: 5`.
12. **Autonomy.** Rely on yourself: don't ask and wait, don't hand work to Erik. If something is unclear, pick the most
    reasonable option, note the decision and why (card or CHANGELOG), and continue. Only Erik: buying the domain, paying,
    logging in to Cloudflare, approving the published text.
13. **Subagents, hooks, skills** live in `.claude/`. Agents use `model: inherit` and no `effort` field, so they run on the
    model and effort Erik chose for the session.
14. **Three languages by default: AM, RU, EN.** Every visible string exists in all three (one template, texts in
    `app/content/<lang>.json`, built to `site/hy|ru|en/`); `checks.py` and the tests fail on a missing one. Armenian is the
    default. Why: Armenian and Russian-speaking students, plus the world.
15. **Follow the project design** (`.claude/rules/site.md`: IBM Plex + an Armenian-capable fallback, green accent, calm
    cards). Improve UI/UX within that design when possible; never restyle.
16. **Web = Cloudflare.** Hosting on Cloudflare Pages (project `qabasics`), domain `qabasics.com` in Cloudflare Registrar (Erik's, auto-renew).
17. **CLAUDE.md stays short:** about 200 lines, 400 at most (`checks.py` fails above 400). Only these rules, the architecture
    and pointers; details go to `.claude/rules/*.md` with mandatory `paths:` frontmatter (no `@import`); history goes to
    CHANGELOG and git; README uses short lists. Why: this file loads every session.
18. **Microsoft Store:** Erik already has a Microsoft Store developer account with a published app. Not needed for v1.0;
    if a Store app or listing ever links to this site, reuse that account (never create a new one).
19. **uv (Astral) for everything Python — mandatory** (Erik, 2026-12-18): `uv init`, `uv add` / `uv add --dev`, `uv remove`,
    `uv sync`, `uv lock`, `uv run`, `uv tree`, `uv python pin`. Never `pip`, `python -m venv`, `requirements.txt` or a bare
    `python` for project code; hooks call `uv run` too. Why: one fast tool, one lock file, the same env everywhere.

**Texts** (`.claude/rules/writing.md`): short, clear, human, about what the student gets — why read → what you get → what
problem it solves → format, price, contact. Facts only from `docs/facts.md`, topics and prices only from `docs/ad.md`.

## Architecture

| Path | Purpose |
|---|---|
| `app/` | Flask app: `__init__.py` (app factory, seeds the in-memory SQLite, `SITE_URL`, `AD_URL`), `models.py` (Flask-SQLAlchemy `Topic`, `Price`, `Faq`, `Review`, `Article`), `views.py`, `content/<lang>.json`, `content/articles/<lang>/<slug>.json`, `templates/` (Jinja: `index`, `article`, shared `_header`), `static/` (CSS, vanilla JS, fonts) |
| `build.py` | Freezes the app to `site/` (Frozen-Flask; `build(dest)` is reused by the tests) |
| `site/` | Build output = what gets deployed (git-ignored): `hy/`, `ru/`, `en/`, `static/`, `_headers`, `robots.txt`, `sitemap.xml` |
| `tests/` | pytest: build per language, prices = the ad, no personal data, links; `test_blocks.py` — optional blocks shown with data, hidden without (`render` fixture) |
| `docs/` | `content.<lang>.md` (page texts, RU = source), `ad.md` (live ad text, prices), `facts.md` (allowed facts about Erik), `posts.md` (social posts: «Published» = exact texts that went out, full drafts on hold; `tests/test_content.py`), `ads.md` (Reels / Stories scripts and ad channels, LND-27–29; texts approved, launch postponed; `tests/test_ads.py` = prices, lesson counts, Telegram), `assets/og-source.png` (ad image), `assets/story-hy.png` (Story picture, LND-30) |
| `pyproject.toml` · `uv.lock` · `.python-version` | uv project: dependencies with reasons, exact lock, Python pin; `.venv/` is made by `uv sync` |
| `scripts/og.py` | Renders with headless Chrome / Edge (stdlib): the 1200×630 sharing previews per language; `story` → the 1080×1920 Instagram Story `docs/assets/story-hy.png` from the approved Story text in `docs/ads.md` |
| `scripts/checks.py` | Guard rails (stdlib): CLAUDE.md size, rules frontmatter, personal data scan (`app/` + `site/`; whole repo in `pre-commit`), AM/RU/EN parity, versions; `clean` |
| `.githooks/` | `pre-commit` → `checks.py pre-commit` (set once: `git config core.hooksPath .githooks`) |
| `Tasks.md` | Task board (`LND-<n>` cards) up to version 1.0 |
| `.claude/` | Rules, skills, agents, hook config |
| `README.md` · `CHANGELOG.md` · `VERSION` | Docs and history (English) |

## Where the details are

- **Rules** (`.claude/rules/`, loaded by path): `site` (stack, design, i18n, content, performance, a11y), `writing` (texts), `deploy` (Cloudflare Pages, domain, headers).
- **Skills** (`.claude/skills/`): `session-start`, `deps-check`, `finish-task`, `deploy`.
- **Agents** (`.claude/agents/`): `site-reviewer` (read-only: security, personal data, stack, text rule, design, a11y), `translator` (AM / RU / EN parity).
- **Hooks** (`.claude/settings.json`): SessionStart and PostToolUse → `uv run scripts/checks.py`; git `pre-commit` → `.githooks/`.
