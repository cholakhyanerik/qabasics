# Tasks — qabasics

**Next free ID: LND-27** · Updated: 2026-12-18 · Card line: `Type · Priority · Assignee · Due · Labels`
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
      "Couldn't fetch" with an empty "Last read" right after submitting = not read yet → recheck in 1–3 days for Success,
      **9 pages** (3 landing + 6 articles since the deploy of 2026-12-18).
- [x] Indexing requested for `https://qabasics.com/hy/`, `/ru/`, `/en/` (Erik, 2026-12-18) → check in a few days: Pages report / `site:qabasics.com`.
- [ ] Indexing for the 6 article URLs (live since 2026-12-18, v1.7.2; Erik: URL Inspection → paste the URL → Request indexing):
      `https://qabasics.com/hy/articles/how-to-become-a-tester/`, `/ru/…`, `/en/…` and
      `https://qabasics.com/hy/articles/junior-qa-interview-questions/`, `/ru/…`, `/en/…` → check in a few days like the home pages.
- [ ] Optional, free, no new account: Cloudflare → the `qabasics.com` zone → Caching → Configuration → **Crawler Hints** on
      (tells Bing and Yandex via IndexNow when a page changes).
- [ ] Erik publishes the posts from `docs/posts.md` on his own pages (his decision and his action).

## Waiting

### LND-18 · Study plan: lessons per stage and approximate cost
`Feature · P2 · Erik → Claude · — · content`
Done when: a block in «What you will learn» shows, per stage (manual; automation + AI), about how many lessons and the
approximate cost at the ad's prices (one-to-one and group), worded "about", no job or time promises; shown only when
`plan.lessons` has numbers in all three JSON files (same numbers), hidden otherwise; tests for both states.
Skeleton done 2026-12-18 (v1.1.0, hidden). Waiting for Erik: lessons for manual and for automation + AI → Claude fills `learn.plan.count` in the three JSON files and deploys.

### LND-19 · Discounted package in «Format and prices»
`Feature · P2 · Erik → Claude · — · prices`
Done when: a separate price card (lessons in the package, one-to-one price, group price per person) with numbers in JSON and
the `amd` filter; shown only with data; the package is in `docs/ad.md` and a test checks JSON = ad; `docs/posts.md` updated
with it; Erik reminded to update the list.am ad himself.
Skeleton done 2026-12-18 (v1.2.0, hidden). Waiting for Erik: lessons in the package, one-to-one price, group price per person → Claude adds the line to `docs/ad.md`, the numbers to the three JSON files and the package to `docs/posts.md`; Erik updates the list.am ad himself.

### LND-20 · «What you will have at the end» — final portfolio project
`Feature · P3 · Erik → Claude · — · content`
Done when: a list block in «What you will learn» (e.g. test cases, bug reports, autotests on GitHub — Erik confirms the list),
shown only when `result.items` is not empty; the fact goes to `docs/facts.md` only after Erik answers «yes».
Skeleton done 2026-12-18 (v1.3.0, hidden). Waiting for Erik: final project yes / no and its contents (proposed: test cases, bug reports, autotests on GitHub). Yes → Claude adds «final project» to `docs/facts.md` and the items (3 languages).

### LND-21 · Video example «writing an autotest with AI» — link button
`Feature · P3 · Erik → Claude · — · content`
Done when: a link button (no iframe, no third-party script: CSP and Lighthouse 100 stay) shown only when `video.url` is a
https link; tests for both states.
Skeleton done 2026-12-18 (v1.4.0, hidden). Waiting for Erik: the video link (https) → Claude sets `about.video.url` (one per language, or the same) and deploys.

### LND-22 · Schedule and payment
`Feature · P2 · Erik → Claude · — · prices`
Done when: a short block next to the prices (when lessons run, how to pay) and a FAQ question built from the same data,
both shown only when the data is there; tests for both states.
Skeleton done 2026-12-18 (v1.5.0, hidden). Waiting for Erik: when the lessons run and how students pay → Claude writes `prices.schedule.when` / `.pay` in three languages (translator) and deploys.

### LND-23 · SQL basics in the programme
`Decision · P3 · Erik · — · content`
Done when: Erik answers yes / no. Yes → topics in `docs/ad.md` and `learn.manual.items` (3 languages), «no SQL lessons» removed
from `docs/facts.md`, `docs/posts.md` updated, Erik updates the list.am ad. No → nothing changes, card deleted.
2026-12-18: no answer yet → nothing changed (site, ad, facts, posts as they were).

### LND-24 · Reviews — skeleton only
`Feature · P3 · Erik → Claude · after the first students · trust`
Done when: a `Review` model fed from `reviews.items` in JSON, a template block and tests; the list is empty, so the block is
hidden. Never invented reviews: only real ones, with the student's consent to publish.
Skeleton done 2026-12-18 (v1.6.0, hidden). Waiting for Erik: a real review and the student's OK to publish it (first name) → Claude adds it to `reviews.items` in three languages and deploys.

### LND-26 · Visitor analytics: on or off
`Decision · P3 · Erik → Claude · — · traffic (LND-16), speed`
Why: the `qabasics.com` zone has Cloudflare Web Analytics (automatic setup) on; its beacon is a third-party script that the
CSP blocks, so it collected nothing and logged a console error. v1.7.2 stops all HTML rewriting with `no-transform`, which
also turns off edge compression of HTML (+7–9 KB per page; Lighthouse still 100) and email obfuscation. Search Console
already shows search traffic without any script. Waiting for Erik: analytics yes / no.
Done when:
- No → Erik: Cloudflare → Web Analytics → `qabasics.com` → Manage site → **Disable** → Claude removes `no-transform`
  (compression back), checks with a Chrome user agent that no beacon is injected, Lighthouse 100 on `qabasics.com`.
- Yes → Claude allows `https://static.cloudflareinsights.com` (script-src) and `https://cloudflareinsights.com`
  (connect-src) in the CSP, removes `no-transform`, notes the one exception to «no third-party script» in `site.md`,
  checks the console and Lighthouse on `qabasics.com`.

## Backlog

