# Tasks — qabasics

**Next free ID: LND-18** · Updated: 2026-12-18 · Card line: `Type · Priority · Assignee · Due · Labels`
Stack (Erik): Python (uv) + Flask + Jinja + Flask-SQLAlchemy; plain HTML / CSS / JS, no front-end frameworks; frozen to static HTML.
**Version 1.0 reached 2026-12-18:** https://qabasics.com live in AM / RU / EN (Cloudflare Pages, own domain, `www` → apex).
Now: bring visitors (list.am forbids links from the ad to other sites, so traffic comes from search and posts — LND-16).
Order: In progress → To do (top = next) → Waiting → Backlog. Done cards are deleted (history → CHANGELOG + git).

## To do

### LND-16 · Traffic channels without a link in the ad — search and posts
`Task · P2 · Claude → Erik · now (domain live 2026-12-18) · marketing`
Why: list.am Posting Rules forbid links from an ad to other websites (checked 2026-12-18, https://www.list.am/en/help/30) —
breaking them blocks the account. Post texts are ready and approved by Erik (`docs/posts.md`, AM / RU / EN, 2026-12-18).
Erik's Google Search Console works (English UI, already has another property); the domain is live, so it can start now.
Done when:
- [x] Google Search Console: Domain property `qabasics.com` verified 2026-12-18 (Google added its TXT record via Cloudflare).
- [x] Sitemap submitted 2026-12-18 as the **full URL** `https://qabasics.com/sitemap.xml` (a Domain property has no prefix:
      a first try with `https://qabasics.com/` gave "1 error" — remove it via the sitemap's own page → ⋮ → Remove).
      "Couldn't fetch" with an empty "Last read" right after submitting = not read yet → recheck in 1–3 days for Success, 3 pages.
- [x] Indexing requested for `https://qabasics.com/hy/`, `/ru/`, `/en/` (Erik, 2026-12-18) → check in a few days: Pages report / `site:qabasics.com`.
- [ ] Optional, free, no new account: Cloudflare → the `qabasics.com` zone → Caching → Configuration → **Crawler Hints** on
      (tells Bing and Yandex via IndexNow when a page changes).
- [ ] Erik publishes the posts from `docs/posts.md` on his own pages (his decision and his action).

### LND-17 · Block email spoofing from @qabasics.com
`Task · P2 · Erik · — · security`
Why: the domain has no mailboxes, so anyone could send mail "from" `…@qabasics.com` (e.g. fake payment requests to students).
Done when: Cloudflare → `qabasics.com` → DNS → Records → two TXT records: name `@`, content `v=spf1 -all`; name `_dmarc`,
content `v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s;` — and Claude sees both via DNS (missing on 2026-12-18).

## Waiting

## Backlog

