# Tasks — qabasics

**Next free ID: LND-32** · Updated: 2026-12-30 · Card line: `Type · Priority · Assignee · Due · Labels`
Stack (Erik): Python (uv) + Flask + Jinja + Flask-SQLAlchemy; plain HTML / CSS / JS, no front-end frameworks; frozen to static HTML.
**Version 1.0 reached 2026-12-18:** https://qabasics.com live in AM / RU / EN (Cloudflare Pages, own domain, `www` → apex).
Now: bring visitors (list.am forbids links from the ad to other sites). Erik's decisions (2026-12-19): one short Armenian
LinkedIn post published + search (LND-16); Reels and Stories ads later, after the videos (LND-27, LND-28, Waiting;
texts approved in `docs/ads.md`); the Story is out on Instagram and TikTok (LND-30, posted 2026-12-20); Google Ads not launched for now (LND-29, Waiting); the other posts on hold.
Order: In progress → To do (top = next) → Waiting → Backlog. Done cards are deleted (history → CHANGELOG + git).

## To do

### LND-16 · Traffic channels without a link in the ad — search + the LinkedIn post
`Task · P2 · Claude → Erik · now (domain live 2026-12-18) · marketing`
Why: list.am Posting Rules forbid links from an ad to other websites (checked 2026-12-18, https://www.list.am/en/help/30) —
breaking them blocks the account. Erik published one short Armenian post on LinkedIn on 2026-12-19 (`docs/posts.md`
«Published»); the full posts (AM / RU / EN, approved 2026-12-18) stay on hold.
Erik's Google Search Console works (English UI, already has another property); the domain is live, so it can start now.
Done when:
- [x] Google Search Console: Domain property `qabasics.com` verified 2026-12-18 (Google added its TXT record via Cloudflare).
- [x] Sitemap submitted 2026-12-18 as the **full URL** `https://qabasics.com/sitemap.xml` (a Domain property has no prefix:
      a first try with `https://qabasics.com/` gave "1 error" — remove it via the sitemap's own page → ⋮ → Remove).
      "Couldn't fetch" with an empty "Last read" right after submitting = not read yet → recheck in 1–3 days for Success,
      **9 pages** (3 landing + 6 articles since the deploy of 2026-12-18).
- [x] Indexing requested for `https://qabasics.com/hy/`, `/ru/`, `/en/` (Erik, 2026-12-18) → check in a few days: Pages report / `site:qabasics.com`.
- [x] Indexing requested for the 6 article URLs (Erik, 2026-12-18, Search Console → URL Inspection → Request indexing):
      `https://qabasics.com/hy/articles/how-to-become-a-tester/`, `https://qabasics.com/ru/articles/how-to-become-a-tester/`,
      `https://qabasics.com/en/articles/how-to-become-a-tester/`, `https://qabasics.com/hy/articles/junior-qa-interview-questions/`,
      `https://qabasics.com/ru/articles/junior-qa-interview-questions/`, `https://qabasics.com/en/articles/junior-qa-interview-questions/`.
- [ ] In a few days (from ~2026-12-21): Search Console → Indexing → Pages report, or a Google search `site:qabasics.com` —
      all 6 articles (and the 3 home pages) are indexed; any «Discovered / Crawled – currently not indexed» → note it here.
      2026-12-23 (Claude): all 9 sitemap pages answer 200; indexing itself is visible only in Search Console → Erik looks.
- [x] **LinkedIn post published 2026-12-19** (Erik): one short Armenian post on his own page, link
      https://qabasics.com/hy/, no prices; exact text with hashtags in `docs/posts.md` «Published».
- [ ] **A week later (from ~2026-12-26):** Cloudflare Web Analytics (dashboard → Analytics & Logs → Web Analytics →
      `qabasics.com`), range 2026-12-19 – 2026-12-26, path `/hy/`, referer host `linkedin.com` or `lnkd.in` → the number of
      visits written here. Erik opens the dashboard (Cloudflare login is his) and tells Claude the number. The LinkedIn app
      may open links in its own browser and send no referer, so the number is a floor; Erik also asks students in the
      free 30 minutes where they came from.
      Visits from LinkedIn to `/hy/`, 2026-12-19 – 2026-12-26: _not yet checked_.
- [ ] After the ads go out (LND-27, LND-28): Cloudflare Web Analytics (live since 2026-12-18, v1.8.0) → visits by referer
      host and path show how many people come from the ads and from the articles.
- [x] Yandex Webmaster: `https://qabasics.com` verified 2026-12-30 (Erik, TXT record `yandex-verification: …` in Cloudflare DNS).
- [x] Yandex Webmaster: sitemap `https://qabasics.com/sitemap.xml` added 2026-12-30 (Erik). Yandex's notice that day: the file
      stays in «Processing queue» even after it is processed, recrawl and delete are off → don't submit it again.
- [x] Yandex Webmaster: all 9 URLs sent in Indexing → Reindex pages on 2026-12-30 (Erik), status «In queue»; limit 150 URLs a day.
- [ ] From ~2027-01-06: Yandex Webmaster → Indexing → Searchable pages → how many of the 9 are in Yandex.
- [ ] Optional, free, no new account: Cloudflare → the `qabasics.com` zone → Caching → Configuration → **Crawler Hints** on
      (tells Bing and Yandex via IndexNow when a page changes).
- [ ] ⏸ **On hold (Erik, 2026-12-19):** the full posts from `docs/posts.md` (AM / RU / EN, with prices) on Erik's other
      pages. The texts stay ready there; the price test still checks them.

## Waiting

### LND-30 · Story picture 1080×1920 — posted on Instagram and TikTok, count the taps
`Feature · P2 · Erik · 2026-12-21 (the Story expires 24 h after posting) · ads`
Why: Erik asked for the Story picture on 2026-12-20; `og-hy.png` (1200×630) fills only the middle of a 9:16 frame.
Done when:
- [x] `uv run scripts/og.py story` renders `docs/assets/story-hy.png` (1080×1920, not on the site) from the approved
      Story block of `docs/ads.md`; `tests/test_ads.py` checks every line is on the frame and the sticker URL (2026-12-20).
- [x] Erik approved the picture by posting it (2026-12-20), after his edits the same day: Erik removed «Առաջին 30 րոպեն՝ անվճար», then added «Շտապե՛ք, տեղերը սահմանափակ են», title → «QA-ի առցանց դասընթաց» → re-rendered.
- [x] **Posted 2026-12-20** (Erik) as an ordinary Story with the link sticker `https://qabasics.com/hy/` (steps: `docs/ads.md`
      «Posting the Story with the link»).
- [x] Added to a Highlight (Erik, 2026-12-20), so it stays on the profile.
- [x] **TikTok Story posted 2026-12-20** (Erik) from the clean `story-hy.png`, with TikTok's Link sticker → `/hy/`.
- [ ] Viewers and link taps written here (taps only on a professional account; a personal one has
      no Insights). The Stories expired 2026-12-21 → whatever Erik saw or the apps still show; nothing left → write «unknown». Instagram — views: _not yet_ · link taps: _not yet_. TikTok — views: _not yet_.
- [ ] From 2026-12-21: Cloudflare Web Analytics, `/hy/`, referer `instagram.com` / `l.instagram.com` and `tiktok.com`, from
      2026-12-20 → visits written here (Erik opens the dashboard). Instagram: _not yet checked_ · TikTok: _not yet checked_.
      Baseline before the Stories (Erik's screenshot, last 24 h to 2026-12-20 04:18, bots excluded, Erik's own visits
      included): **95 visits, 122 page views**, peaks 08:00–14:00 on 2026-12-19 (the LinkedIn post's day).

### LND-27 · Instagram ads — 2 Reels + 1 Story, one-week test
`Task · P1 · Erik · when Erik has the videos and image · marketing, ads`
⏸ **Waiting: videos/image later (Erik, 2026-12-19).**
Why: Erik's decision (2026-12-19): promotion through photo and video ads, Reels and Stories; requests come to Instagram Direct.
Done when:
- [x] Erik approved the Armenian texts of Reel 1, Reel 2 and the Story on 2026-12-19, as they stand in `docs/ads.md`
      (the Story's stage line in two lines). Status there now: texts approved, launch postponed (Erik, 2026-12-19).
- [ ] Erik films Reel 1 and Reel 2 by `docs/ads.md` (the Story is a picture: LND-30; a bug only on our own test page or a training site;
      nothing private in the frame). Copy the texts from the file: the price has a non-breaking space.
- [ ] One-week test: each Reel 1 500–2 000 AMD a day (21 000–28 000 AMD for both), objective «Messages» (requests in
      Instagram Direct); boost from the app or Ads Manager. No Meta pixel on the site (rule 3).
- [ ] After the week: cost per request of each Reel written here («Cost per messaging conversation started»); only the
      cheaper Reel keeps running.
- [ ] Where students come from: Erik asks in the free 30 minutes; Cloudflare Web Analytics → visits by referer.

### LND-28 · TikTok — the same clips as free posts
`Task · P2 · Erik · after LND-27's clips are filmed · marketing`
⏸ **Waiting: videos/image later (Erik, 2026-12-19).**
Why: paid TikTok ads are not available from Armenia (TikTok's help, updated November 2025: Armenia is not among the
countries where an advertiser can create an ad account on their own). Never register an ad account for another country.
Done when:
- [x] TikTok ending approved by Erik 2026-12-19 (`docs/ads.md` «TikTok ending»), instead of «Գրեք Direct-ով»:
      voice «Առաջին 30 րոպեն՝ անվճար։ Գրեք Telegram-ով։», on screen «Telegram՝ @cholakhyanerik · Դասը՝ 3 000 դրամից»
      (the published Telegram from `app/content/contact.json`, rule 9).
- [ ] Erik posts Reel 1 and Reel 2 with the TikTok ending as ordinary TikTok posts; requests come to Telegram, any visits
      show in Cloudflare Web Analytics (referer tiktok.com).

### LND-29 · Google Ads (search) — Keyword Planner first, then go / no-go
`Task · P3 · Erik → Claude · when Erik decides to launch (was: after LND-27's test week) · marketing, ads`
⏸ **Waiting: not launching for now (Erik, 2026-12-19).**
Why: Erik's decision (2026-12-19): search ads only if people in Armenia actually search for QA lessons.
Done when:
- [ ] Erik checks the free Keyword Planner: location Armenia, language «All languages» (Armenian is not a targeting
      language); seed keywords in `docs/ads.md` (Erik's «QA դասընթաց», «QA դասեր», «курсы тестировщика Ереван» first).
      Needs a Google Ads account on Erik's Google account; a new account with no spend shows ranges (e.g. 10–100),
      enough for the decision.
- [ ] Monthly searches per keyword written here + decision «launch / don't launch» with those numbers.
- [ ] If launch: Claude writes keywords and ad texts (AM / RU) into `docs/ads.md` → Erik approves and launches (Armenia,
      «All languages»). No Google tag on the site (rule 3).

### LND-24 · Reviews — skeleton only
`Feature · P3 · Erik → Claude · after the first students · trust`
Done when: a `Review` model fed from `reviews.items` in JSON, a template block and tests; the list is empty, so the block is
hidden. Never invented reviews: only real ones, with the student's consent to publish.
Skeleton done 2026-12-18 (v1.6.0, hidden). Waiting for Erik: a real review and the student's OK to publish it (first name) → Claude adds it to `reviews.items` in three languages and deploys.

## Backlog


### LND-31 · Local demo page for Reel 2 — a button whose request gets a real 500
`Feature · P3 · Claude · before Reel 2 is filmed, if Erik wants his own page · ads`
⏸ **Not now (Erik, 2026-12-23).** Come back to it when Erik is going to film Reel 2 (LND-27).
Why: Reel 2 shows a real 500 in DevTools → Network, never edited in, and never on somebody else's real site
(`docs/ads.md`). The live site is static (Cloudflare Pages) and must not get a broken endpoint.
Done when: `scripts/demo_500.py` (stdlib `http.server`, no new package) serves one page on `127.0.0.1` whose button
fetches an endpoint that answers 500; run only on the laptop, never built or deployed; a test checks the 500.

