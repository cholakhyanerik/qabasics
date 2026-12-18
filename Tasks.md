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
**Bought by Erik 2026-12-18** (Cloudflare Registrar, auto-renew on, Cloudflare nameservers). `SITE_URL` switched to
`https://qabasics.com` and deployed the same day (canonical, hreflang, sitemap, OG; `pages.dev` answers `noindex`).
Done when: Erik attaches the domain in the dashboard (Workers & Pages → qabasics → Custom domains → `qabasics.com`; then
`www` → apex redirect: proxied `A www 192.0.2.1` + Redirect Rule `http*://www.*` → `https://${2}`, 301) and
`https://qabasics.com/hy/` answers 200.
**Version 1.0 = this card** (site is live on qabasics.pages.dev since 2026-12-18); LND-16 can follow 1.0.

## Backlog

### LND-16 · Traffic channels without a link in the ad — search and posts
`Task · P3 · Claude → Erik · right after LND-0 · marketing`
Why: list.am Posting Rules forbid links from an ad to other websites (checked 2026-12-18, https://www.list.am/en/help/30) —
breaking them blocks the account. Post texts are ready and approved by Erik (`docs/posts.md`, AM / RU / EN, 2026-12-18).
Erik's Google Search Console works (English UI, already has another property) — the `qabasics.com` property needs the
bought domain (DNS check). Order: domain → `SITE_URL` switched and deployed → Search Console (else the sitemap still lists
`pages.dev` URLs, which Google rejects for this property).
Done when, once `qabasics.com` is live:
- [ ] Google Search Console: property menu (top left) → Add property → **Domain** `qabasics.com` → TXT record
      from Google added in Cloudflare DNS (type TXT, name `@`) → Verify; Sitemaps → `https://qabasics.com/sitemap.xml`; URL inspection →
      request indexing for `/hy/`, `/ru/`, `/en/`.
- [ ] Optional, free, no new account: Cloudflare → the `qabasics.com` zone → Caching → Configuration → **Crawler Hints** on
      (tells Bing and Yandex via IndexNow when a page changes).
- [ ] Erik publishes the posts from `docs/posts.md` on his own pages (his decision and his action).
