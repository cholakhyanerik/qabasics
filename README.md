# qabasics

Landing page for Erik Cholakhyan's online QA lessons (manual testing, automation and AI) — AM / RU / EN, Cloudflare Pages.

## Status
- Version: see `VERSION` (history in CHANGELOG). Page texts: `docs/content.<lang>.md`.
- Repo: https://github.com/cholakhyanerik/qabasics (public).
- **Live:** https://qabasics.com/ (AM · RU · EN) — live since 1.0; now 1.14.0 with the study plan (exact months, price a month and in total), discount package, final project, schedule and payment, SQL basics in the programme, two articles per language and cookieless Cloudflare Web Analytics (`/<lang>/articles/<slug>/`). `www` and `qabasics.pages.dev` copies stay out of search. Next: `Tasks.md`.
- **Promotion (Erik, 2026-12-19):** one short Armenian LinkedIn post published (link to `/hy/`, no prices; `docs/posts.md` «Published»), the full posts on hold. Instagram Reels / Stories and the same clips on TikTok later, when the videos and image are ready; Google Ads not for now (`docs/ads.md`: texts approved, launch postponed).

## Stack
- Python 3.15.3 managed with **uv** · Flask 3.1 · Jinja2 3.1 · Flask-SQLAlchemy 3.1 (SQLAlchemy 2.1) · Frozen-Flask 1.0 · pytest 9.
- Front end: plain HTML, CSS, vanilla JavaScript — no Angular / React / Vue. Only third-party script: the Cloudflare Web Analytics beacon.
- The Flask app is frozen to static HTML and hosted on Cloudflare Pages.

## Structure
- `app/` — Flask app: models, views, `content/<lang>.json`, articles in `content/articles/<lang>/<slug>.json`, Jinja `templates/`, `static/`.
- Pages: `/<lang>/` (landing) and `/<lang>/articles/<slug>/` (articles, same slug in every language).
- `build.py` — freezes the site to `site/` (git-ignored); the app seeds its in-memory database from `app/content/`.
- `tests/` — pytest. `scripts/checks.py` — guard rails (`all`, `sync`, `session-start`, `post-edit`, `clean`).
- `pyproject.toml`, `uv.lock`, `.python-version` — the uv project. `docs/` — ad text, allowed facts, ad image, Reels / Stories ad scripts (`ads.md`), social posts (`posts.md`: published log + drafts on hold).
- `.githooks/pre-commit` — blocks personal data and rule breaks before every commit (the repo is public).
- `CLAUDE.md` = `AGENTS.md` = `GEMINI.md` — one text of rules for Claude Code and Gemini (Antigravity); `.agents/` points Gemini to `.claude/`.
- `.claude/` — rules, skills (`session-start`, `deps-check`, `finish-task`, `deploy`), agents (`site-reviewer`, `translator`), hooks.

## Use (uv only)
- Setup: `uv sync` · git hooks once per clone: `git config core.hooksPath .githooks`
- Develop: `uv run flask --app app run --debug` → http://127.0.0.1:5000/hy/
- Test: `uv run pytest` · Check: `uv run scripts/checks.py all`
- Make the rules files and subagent twins equal: `uv run scripts/checks.py sync [CLAUDE.md]`
- Sharing previews: `uv run scripts/og.py` (after changing `meta.og`) · Instagram Story picture: `uv run scripts/og.py story` → `docs/assets/story-hy.png`
- Build: `uv run build.py` · Deploy: `npx wrangler@latest pages deploy site --project-name qabasics --branch main`
- Dependencies: `uv add <pkg>` · `uv add --dev <pkg>` · `uv remove <pkg>` · `uv tree --outdated` · `uv lock --upgrade`

## Licences
- Fonts: IBM Plex Sans (© IBM) and Noto Sans Armenian (© The Noto Project Authors), SIL Open Font License 1.1 —
  texts in `app/static/fonts/OFL-*.txt`; WOFF2 subsets from Fontsource 5.3.1.

## Rules
- Project rules 1–19: `CLAUDE.md`. No personal data on the site except Erik's published contacts (`app/content/contact.json`); texts follow the "reader's benefit" rule; uv for everything Python.
