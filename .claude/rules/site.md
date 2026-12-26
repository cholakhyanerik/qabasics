---
paths:
  - "app/**"
  - "build.py"
  - "tests/**"
  - "site/**"
trigger: model_decision
description: "Site: stack, design, languages, content, articles, speed, accessibility. Read before changing app/**, build.py, tests/** or anything visible on the pages."
---

# Site: stack, design, languages, content, speed, accessibility (rules 3, 9, 14, 15)

## Stack (Erik, 2026-12-18)
- **Flask** app factory in `app/__init__.py`; one route `/<lang>/` (+ `/` → language pick); **Jinja** templates with a `base.html`
  and autoescape on (never `|safe` on content).
- **Flask-SQLAlchemy** models (`Topic`, `Price`, `Faq`, each with `lang` and `position`) in SQLAlchemy 2 style (`Mapped`,
  `mapped_column`, `db.select`). Data lives in `app/content/<lang>.json` (reviewable in git); `create_app()` seeds an in-memory
  SQLite (`sqlite://`, so `flask run` and the build see the same data); `build.py` freezes. Prices are numbers
  (`amd`, `minutes`), formatted by the `amd` filter (non-breaking space) — no `.db` file in git, no server database.
- Python tooling: **uv only** (rule 19) — `uv add` / `uv remove` / `uv sync` / `uv run`; no pip, no requirements.txt.
- **Frozen-Flask** writes `site/` with root-relative URLs (`/hy/`; `FREEZER_RELATIVE_URLS` off: relative links end in
  `index.html`, which Pages answers with a 308); a register generator yields the three languages. Language pick on `/` is
  `static/pick-lang.js` (a file, not inline: CSP stays `script-src 'self'` without hashes).
- Front end: plain HTML, CSS, vanilla JS (ES modules, no bundler); **no Angular / React / Vue / jQuery / CSS frameworks**.
- **Third-party scripts: none, except Cloudflare Web Analytics** (Erik, 2026-12-18 — to see how many people come from posts
  and articles; Search Console shows only Google). Cookieless and no personal data (no cookies / localStorage /
  sessionStorage / IndexedDB, IP discarded — Cloudflare docs: web-analytics/about, speed/observatory/rum-beacon). The zone
  injects it (our HTML loads only `/static/*` — tested); the CSP allows only its path
  `https://static.cloudflareinsights.com/beacon.min.js/` (tested). Any other third-party script, iframe or embed: no.
- If a dynamic feature is ever needed (e.g. a sign-up form), store no student data without a privacy note; decide with Erik
  first (Cloudflare Pages Function or Worker), never a self-run server.

## Design (rule 15) — same family as Erik's other materials (A4 docs: IBM Plex, green accent)
- Fonts: **IBM Plex Sans** 400/600/700 (Latin + Cyrillic) and **Noto Sans Armenian** 400/600/700 (IBM Plex has no Armenian),
  WOFF2 subsets from Fontsource in `app/static/fonts/` with `unicode-range` and `font-display: swap`; each page preloads
  its main text font. Budget: all fonts ≤ 150 KB (now 140 KB). IBM Plex Mono is not shipped (no code on the page).
  Update: `npm pack @fontsource/ibm-plex-sans @fontsource/noto-sans-armenian` in the scratchpad, copy the 9 files + LICENSE.
- Colours: one **green accent** for links, buttons and highlights; dark text on white; light grey cards. Colours and spacing
  as CSS custom properties in one place (`app/static/style.css` `:root`), never literals elsewhere. Exceptions that cannot
  read CSS variables: `theme-color` in `base.html`, `favicon.svg`, `scripts/og.py` — keep them equal to `--accent` (tested).
- **Light and dark theme** (Erik, 2026-12-18): dark values in one `:root[data-theme="dark"]` block (every colour variable
  of `:root` must have one — tested; contrast ≥ 4.5:1, now ≥ 6.9:1). `static/theme.js` is a classic blocking script in
  `<head>` (no flash): the visitor's choice (localStorage) or the system setting; the toggle button is `hidden` until JS
  runs, `aria-pressed` = dark. Two `theme-color` metas (light / dark media).
- Calm, readable layout: one column on phones, max ~70 characters per line, big tap targets (≥ 44 px).
- Improve UI/UX inside this design; never restyle.

## Languages (rule 14)
- One template for all languages; texts in `app/content/<lang>.json` with the same keys; output `site/hy|ru|en/` holds the same files; `<html lang="hy|ru|en">`; `hreflang` links between them.
- **A word after a number** (e.g. «2 месяца / 5 месяцев»): a dict of forms keyed by CLDR category, filled with
  `{{ forms | plural(n, lang) }}` (`app.plural_form`): ru `one` / `few` / `many`, en `one` / `other`, hy `other` only (the
  noun stays singular). The one allowed key difference between languages (tested); never «месяцев» for every n.
- Sentences whose word order differs by language take placeholders (`{month}`, `{total}`, `{per}`) filled with `.format()`
  in the template; the numbers come from data, never typed into the text (`learn.plan`).
- `/` (`site/index.html`) sends the visitor to `/hy/` by default (`Accept-Language` is not available on static Pages →
  `static/pick-lang.js` picks `ru` / `en` from `navigator.languages`; without JS the page shows three language links).
- Armenian terms as in the ad (`docs/ad.md`); English is plain and simple.
- `scripts/checks.py` fails when a file exists in one language only.

## Content (`writing.md` + facts)
- Order on the page: why read (for beginners who want to get into QA) → what you get (manual block, automation + AI block,
  interview prep) → what problem it solves (don't know where to start, fear of code) → format, prices, first 30 min free,
  language, how to get in touch.
- Prices and topics exactly as in the live ad; change both together.
- **Optional blocks** (plan, package, final project, schedule, reviews) render only when their JSON data is
  filled; empty = hidden, never invented (tests in `tests/test_blocks.py`). Reviews: only real ones, with the student's
  consent, first name only.
- Honest: facts only from `docs/facts.md` (automation always "with AI tools"); editorial policy there (no job guarantee,
  no mobile). Personal data: only the published contacts in `app/content/contact.json` (rule 9) — phone (main button), Telegram,
  email, plus the list.am ad; one big button each in `#contact`.

## Articles (LND-25)
- One JSON per article and language: `app/content/articles/<lang>/<slug>.json` — `position`, `title`, `meta_title` (ends with
  ` | qabasics`, ≤ 70), `description` (50–160), `lead`, `body` = blocks `{"h"}`, `{"h3"}`, `{"p"}`, `{"ul": [...]}`,
  `{"link": {"slug", "text"}}`; plain text, autoescaped (no Markdown dependency, no raw HTML). Russian is the source;
  the other two mirror it block by block (tested). The slug is English and the same in every language.
- Each article: canonical, hreflang to its translations (x-default → Armenian), `og:type` article, `og-<lang>.png`, the
  language switch keeps the article; listed on the landing page (`#articles`) and in `sitemap.xml`. Facts about Erik only
  from `docs/facts.md`; texts follow `writing.md` and end with the sign-up call to action.

## Speed and accessibility (rule 3)
- Target: Lighthouse ≥ 95 in all four categories on mobile, measured on `qabasics.com` (the zone adds the beacon). No
  front-end framework; JS only where it helps (language pick, theme).
- Images: WebP/AVIF with width/height set. Sharing previews `app/static/og/og-<lang>.png` (1200×630, PNG because link
  scrapers read it everywhere) are made by `uv run scripts/og.py` from `meta.og` in the JSON, in the look of
  `docs/assets/og-source.png` (4:3, so not cropped); re-run after changing `meta.og` or the palette. The same script's
  `story` mode renders the Instagram Story `docs/assets/story-hy.png` (1080×1920, not on the site) from `docs/ads.md`.
- SEO: per-language `meta.title` ≤ 70 and `meta.description` ≤ 160 chars (tested); OG + Twitter tags live in `base.html`, so `/` has a preview too.
- Semantic HTML (`header`, `main`, `section`, `h1`–`h3` in order), alt texts, visible focus, contrast ≥ 4.5:1.
