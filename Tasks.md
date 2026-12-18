# Tasks — qabasics

**Next free ID: LND-17** · Updated: 2026-12-18 · Card line: `Type · Priority · Assignee · Due · Labels`
Stack (Erik): Python (uv) + Flask + Jinja + Flask-SQLAlchemy; plain HTML / CSS / JS, no front-end frameworks; frozen to static HTML.
Goal: **version 1.0** = a live one-page site in AM / RU / EN on Cloudflare Pages with its own domain; the site points to the
list.am ad (list.am forbids links from the ad to other sites, so traffic comes from search and posts — LND-16).
Order: In progress → To do (top = next) → Waiting → Backlog. Done cards are deleted (history → CHANGELOG + git).

## To do

## Waiting

### LND-0 · Buy qabasics.com
`Waiting · P1 · Erik · — · domain`
Done when: Erik buys `qabasics.com` in Cloudflare Registrar (≈ $11.17/yr; free on 2026-12-18 — Claude rechecks right before);
Claude connects it (skill `deploy`, step 5) and switches `SITE_URL` in `app/__init__.py` (canonical, hreflang, sitemap).
**Version 1.0 = this card** (site is live on qabasics.pages.dev since 2026-12-18); LND-16 can follow 1.0.

## Backlog

### LND-16 · Traffic channels without a link in the ad
`Task · P3 · Claude → Erik · after LND-0 · marketing`
Why: list.am Posting Rules forbid links from an ad to other websites (checked 2026-12-18, https://www.list.am/en/help/30) —
breaking them blocks the account. Done when: Google Search Console set up for `qabasics.com` and `sitemap.xml` submitted
(Erik logs in); a short AM + RU post text for Erik's own social pages, written by Claude (Erik decides and posts).
