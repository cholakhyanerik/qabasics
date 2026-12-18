# Tasks — qabasics

**Next free ID: LND-16** · Updated: 2026-12-18 · Card line: `Type · Priority · Assignee · Due · Labels`
Stack (Erik): Python (uv) + Flask + Jinja + Flask-SQLAlchemy; plain HTML / CSS / JS, no front-end frameworks; frozen to static HTML.
Goal: **version 1.0** = a live one-page site in AM / RU / EN on Cloudflare Pages with its own domain, linked from the list.am ad.
Order: In progress → To do (top = next) → Waiting → Backlog. Done cards are deleted (history → CHANGELOG + git).

## To do

### LND-1 · Page outline and texts (RU first)
`Task · P1 · Claude · — · content`
Done when: `docs/content.ru.md` has every section in order (rule 18): hero (for whom + promise), what you get — manual block,
automation + AI block, interview prep — problem it solves, format and prices, first 30 min free, language, FAQ (4–6 honest
answers: "no experience needed?", "do I need a laptop?", "do you write code without AI?"), contact via the list.am ad.
Facts from `docs/facts.md`, topics and prices from `docs/ad.md`; agent `site-reviewer` run on it.

### LND-2 · Armenian and English texts
`Task · P1 · Claude · — · content, i18n`
Done when: `docs/content.hy.md` and `docs/content.en.md` mirror LND-1 section by section (agent `translator`); Armenian checked against the ad's terms.

### LND-3 · Flask app skeleton + build
`Task · P1 · Claude · — · site`
Done when: `app/__init__.py` (app factory, config), `app/views.py` (`/<lang>/` for hy, ru, en; `/` → language pick),
`templates/base.html` + `index.html` (semantic sections, `<html lang>`, `hreflang`), `build.py` freezes to `site/`;
`uv run flask --app app run` and `uv run build.py` work; `checks.py all` green.

### LND-13 · Content models and data
`Task · P1 · Claude · — · site, content`
Done when: `app/models.py` — Flask-SQLAlchemy `Topic`, `Price`, `Faq` (`lang`, `position`, SQLAlchemy 2 style);
`app/content/hy|ru|en.json` with the texts from LND-1/2 (same keys); `build.py` seeds `sqlite://` from them; templates read from the models.

### LND-14 · Tests
`Task · P1 · Claude · — · quality`
Done when: `tests/` with pytest: every language page returns 200 and has its `lang`; the three JSON files have the same keys;
prices equal the ad (5 000 / 3 000 AMD, 60 min, first 30 min free); the built `site/` has no phone or email; all internal links resolve.

### LND-4 · Styles in the project design
`Task · P1 · Claude · — · design`
Done when: `app/static/style.css` with `:root` variables (green accent, greys, spacing), mobile-first one column, cards for
the two blocks and prices, visible focus; looks right at 360 px and 1280 px.

### LND-5 · Fonts: IBM Plex + Noto Sans Armenian
`Task · P2 · Claude · — · design, speed`
Done when: WOFF2 subsets self-hosted in `app/static/fonts/` (Latin + Cyrillic for Plex, Armenian for Noto), `font-display: swap`,
total fonts ≤ 150 KB, licences (OFL) noted in README.

### LND-6 · Language switcher
`Task · P2 · Claude · — · i18n, ux`
Done when: a switcher in the header on every page goes to the same section in the other language; works without JS.

### LND-7 · Contact block without personal data
`Task · P1 · Claude · — · security`
Done when: the only contact is a button to the list.am ad (URL from Erik's ad page); no phone or email anywhere; `checks.py` green.
Decision 2026-12-18: list.am messages keep Erik's number private; revisit only if Erik asks for Telegram.

### LND-8 · Security headers, robots, sitemap
`Task · P2 · Claude · — · security, seo`
Done when: `_headers` per `.claude/rules/deploy.md`, `robots.txt`, `sitemap.xml` (three language URLs) — generated or copied by `build.py`.

### LND-9 · SEO and sharing preview
`Task · P2 · Claude · — · seo`
Done when: title and description per language, Open Graph / Twitter tags, OG image 1200×630 (WebP + PNG) from
`docs/assets/og-source.png`.

### LND-10 · Review and Lighthouse
`Task · P2 · Claude · — · quality`
Done when: agent `site-reviewer` says "OK to deploy"; Lighthouse mobile ≥ 95 in all four categories (local), results in CHANGELOG.

### LND-11 · First deploy to Cloudflare Pages
`Task · P1 · Claude · — · deploy`
Done when: skill `deploy` run; the site answers on `qabasics.pages.dev` in three languages; headers checked with `curl -sI`.
Needs Erik once: `npx wrangler@latest login` if wrangler is not logged in.

### LND-12 · Link the site from the list.am ad
`Task · P3 · Erik · after LND-11 · marketing`
Done when: list.am rules on external links checked (Claude); if allowed, Erik adds the URL to the ad (one line, AM + RU).

## Waiting

### LND-0 · Buy qabasics.com
`Waiting · P1 · Erik · — · domain`
Done when: Erik buys `qabasics.com` in Cloudflare Registrar (≈ $11.17/yr; free on 2026-12-18 — Claude rechecks right before);
Claude connects it (skill `deploy`, step 5).
Version 1.0 = this card + LND-1…LND-14 done.
