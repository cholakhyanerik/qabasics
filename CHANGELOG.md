# Changelog

All notable changes to qabasics (the QA lessons landing page). Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); SemVer.

## [0.10.0] - 2026-12-18

### Added
- Language switcher (LND-6) in the header of every page: «Հայ / Рус / Eng» links with `hreflang`, `lang`, full name in
  `title`, `aria-current="page"` on the current one, 44 px tap targets; works without JS. `static/switch-lang.js` adds the
  section in view (`#prices`, `#faq` …) to the link, so the visitor lands on the same section in the other language.
- Test: every page links to all three languages and marks exactly its own as current (23 tests).

### Fixed
- `style.css`: button text colour was a literal `#fff` outside `:root` (design rule) → `--on-accent`.

## [0.9.0] - 2026-12-18

### Added
- Self-hosted fonts (LND-5): IBM Plex Sans 400/600/700 (Latin + Cyrillic subsets) and Noto Sans Armenian 400/600/700,
  WOFF2 from Fontsource 5.3.1, `@font-face` with `unicode-range` (a page downloads only the scripts it uses) and
  `font-display: swap`; each language page preloads its main text font. Total 140 KB (budget 150 KB). OFL licences in
  `app/static/fonts/`, noted in README. Checked by screenshots in HY and RU.

### Removed
- `--mono` (IBM Plex Mono) variable: the page has no code, so no mono font is shipped.

## [0.8.1] - 2026-12-18

### Added
- Contact guard (LND-7, prepared): tests fail on any `tel:`, `mailto:`, `sms:`, Telegram, WhatsApp or Viber link and on an
  `AD_URL` that is not a `https://www.list.am/item/<id>` ad. Card moved to Waiting: needs the ad's direct link from Erik.

## [0.8.0] - 2026-12-18

### Added
- `app/static/style.css` (LND-4): project design — palette of Erik's CV (`--accent #0f6e52`, ink, text, muted, rule) and
  spacing as `:root` variables only; mobile-first single column, two cards side by side from 48 rem; cards for the learning
  blocks (automation card on the light-green box colour) and prices; pill buttons ≥ 48 px; FAQ on native `<details>`
  (no JS); visible `:focus-visible` ring; skip link (`skip` text in all three languages); reduced-motion respected.
- Checked by screenshots at 360 px (iframe: headless Chrome won't go below ~500 px) and 1280 px in RU and HY.

## [0.7.0] - 2026-12-18

### Added
- pytest suite (LND-14), 18 tests: every language page is 200 with its `<html lang>` and `hreflang` links, `/` offers all
  three, unknown language → 404; the three JSON files have the same keys and list lengths; prices equal the ad
  (60 min, 5 000 / 3 000 AMD) and never wrap; "first 30 minutes free" is said; the frozen site (built into a temp folder)
  has every language, no personal data (patterns from `checks.py`) and no broken internal link.
- `pyproject.toml` `[tool.pytest.ini_options]`: warnings are errors, so a deprecation shows up at once.
  Mutation check: a wrong price in `en.json` fails two tests.

## [0.6.0] - 2026-12-18

### Added
- Content models (LND-13): `app/models.py` — Flask-SQLAlchemy `Topic`, `Price`, `Faq` (SQLAlchemy 2 style, `lang` + `position`),
  `seed()` and `page_data()`; `app/content/hy|ru|en.json` hold the full texts from `docs/content.<lang>.md` (same keys);
  `index.html` renders every section (hero, learn, why, about, prices, FAQ as `<details>`, contact, footer) from the models.
- Template filter `amd`: prices are numbers in JSON and get a non-breaking space (`5 000`), so they never wrap.
- `AD_URL` config: the contact button appears only once the list.am ad link is set (LND-7).

### Decisions
- Seeding happens in `create_app()`, not in `build.py`, so `flask run` and the frozen build show the same data.

## [0.5.1] - 2026-12-18

### Added
- `docs/content.hy.md` and `docs/content.en.md` (LND-2): the page texts in Armenian and English, same keys and items as
  `content.ru.md` (agent `translator`). Armenian terms follow the Armenian half of the ad; the English page says plainly that
  lessons are in Armenian or Russian.

## [0.5.0] - 2026-12-18

### Added
- Flask app skeleton (LND-3): `app/__init__.py` (app factory, `LANGS`, `SITE_URL`), `app/views.py` (`/` language pick,
  `/<lang>/` page, 404 for other languages), Jinja `base.html` (`<html lang>`, `hreflang` + `x-default`), `index.html`
  (canonical, first section), `pick.html` + `static/pick-lang.js` (browser language → `/hy|ru|en/`; plain links without JS),
  placeholder `app/content/<lang>.json`; `build.py` freezes everything to `site/` with Frozen-Flask.

### Decisions
- Root-relative URLs (`/hy/`), not `FREEZER_RELATIVE_URLS`: relative links end in `index.html`, which Pages answers with a 308.
- Language pick is a static JS file, not an inline script, so the CSP stays `script-src 'self'` with no hashes.
- `SITE_URL` = `https://qabasics.pages.dev` until `qabasics.com` is live (LND-0).

## [0.4.1] - 2026-12-18

### Added
- `docs/content.ru.md` — the page texts in Russian (LND-1), section by section with JSON keys: hero, what you will learn
  (manual, automation + AI, interview prep), what stops you and how we solve it, who teaches, format and prices, FAQ (6), contact.
  Checked by `site-reviewer`: honesty fixes applied (automation always "with AI", no unconfirmed "every day" claim, no
  "at your pace" for groups), beginner terms explained in place. Waiting for Erik's approval.

## [0.4.0] - 2026-12-18

### Added
- Own **public** GitHub repo `cholakhyanerik/qabasics` (Erik's request); the folder stays in Erik's workspace, which ignores it.
- `docs/ad.md` (the live list.am ad: topics, prices), `docs/facts.md` (what the site may say about Erik + editorial policy),
  `docs/assets/og-source.png`, `.claude/rules/writing.md` (texts rule) — the repo no longer points to private files.
- `.githooks/pre-commit` → `checks.py pre-commit`: personal-data scan of every file in the repo.

### Changed
- `checks.py`: generic passport-like number pattern; `pre-commit` mode; error paths relative to the repo.
- Rules, agents and skills: public-repo wording (no private notes), commits go to the own `origin`.

## [0.3.0] - 2026-12-18

### Changed
- Project named **qabasics** (Erik's choice: `qabasics.com`); folder `qa-lessons-site/` → `qabasics/`, Pages project `qabasics`.
- Rule 19 (Erik): **uv for everything Python** — `pyproject.toml` (dependency reasons as comments), `uv.lock`,
  `.python-version` = 3.15.3; `requirements.txt` and the pip-made `.venv` removed; skills, rules, README use `uv run` /
  `uv sync` / `uv add` / `uv tree --outdated`. `VERSION` and `pyproject.toml` version kept equal.
- Hooks in `.claude/settings.json` run `uv run --project … scripts/checks.py` (edited by Erik: auto mode does not let Claude change hook config).
- Domain card LND-0: buy `qabasics.com`; card LND-15 (rename) done and removed.

## [0.2.0] - 2026-12-18

### Added
- Stack chosen by Erik: Python + Flask + Jinja + Flask-SQLAlchemy; plain HTML / CSS / vanilla JS (no Angular, React, Vue).
  `requirements.txt` pinned (Flask 3.1.3, Flask-SQLAlchemy 3.1.1, SQLAlchemy 2.1.10, Jinja2 3.1.6, Frozen-Flask 1.0.2, pytest 9.2.0),
  `.venv` on Python 3.15.3; the whole chain (model → Jinja → frozen static HTML in three languages) smoke-tested with
  DeprecationWarnings as errors.
- Cards LND-13 (content models), LND-14 (tests), LND-15 (rename once Erik picks the name).

### Changed
- Rules, skills, agents and README describe the Flask app in `app/`, `build.py` → `site/` (now git-ignored build output).
- `scripts/checks.py` scans `app/` sources as well as `site/` for personal data; `clean` skips `.venv`.

### Decisions
- Cloudflare Pages serves static files only → the Flask app is frozen with Frozen-Flask at build time (no server to run or
  secure); content lives in `app/content/<lang>.json` and is seeded into an in-memory SQLite by `build.py`.

## [0.1.0] - 2026-12-18

### Added
- Project set up inside Erik's workspace: `CLAUDE.md` with rules 1–18, `Tasks.md` with the plan to version 1.0 (LND-0…LND-12),
  README, empty `site/` for the landing page.
- `scripts/checks.py` (stdlib): CLAUDE.md size, rules frontmatter, personal-data scan of `site/`, AM/RU/EN parity, versions, cleanup.
- `.claude/`: hooks (SessionStart, PostToolUse → `checks.py`), rules `site` and `deploy`, skills `session-start`, `deps-check`,
  `finish-task`, `deploy`, agents `site-reviewer` and `translator` (`model: inherit`, no `effort`).

### Decisions
- Folder inside Erik's workspace (Erik's request); deploy by direct upload with wrangler, no GitHub Actions (rule 11).
- Plain HTML/CSS, no framework or build step (rule 3); Noto Sans Armenian as the Armenian fallback for IBM Plex.
- Contact only through the list.am ad — no phone or email on the public site (rule 9).
