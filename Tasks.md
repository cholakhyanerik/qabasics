# Tasks — qabasics

**Next free ID: LND-33** · Updated: 2027-01-01 · Line under a title: `Epic · Priority · Assignee · Start · Labels`

**Epics, not small cards** (rule 5; Erik, 2027-01-01). One epic = one large, finished part of the project that fits one session:
- **Goal** — what it is for · **To do** — every step · **Done when** — how we know it is finished · **Facts** — what the session must know.
- A session takes the top epic whose `Start` is met and finishes it completely.
- A new idea goes into the epic it belongs to; no epic fits → a new one. Too big for one session → two epics, each complete by itself.
- Done epics are deleted (history → CHANGELOG + git). IDs are never reused; «Includes» = old cards inside, because docs and tests name them.

Order: In progress → To do (top = next) → Waiting (for Erik or an event).
Where we are: version 1.0 live since 2026-12-18 (https://qabasics.com, AM / RU / EN). Now: bring visitors. list.am forbids links from an ad to
other sites (Posting Rules, https://www.list.am/en/help/30), so visitors come from search, LinkedIn and, later, video ads.
The full posts in `docs/posts.md` stay on hold (Erik, 2026-12-19).

## To do

### LND-16 · Search: all 9 pages are in Google and Yandex
`Epic · P2 · Claude, Erik for two logins · 2027-01-06 (Yandex needs about a week) · marketing, search`

**Goal:** people who search for QA lessons can find the site without ads.

**To do:**
- [ ] Google: Search Console → Indexing → Pages (Erik's login, one screenshot); the public search `site:qabasics.com` as a second look.
- [ ] Yandex: Webmaster → Indexing → Searchable pages (Erik's login, one screenshot).
- [ ] A page is missing → find the reason (status, `noindex`, canonical, hreflang, thin text), fix it, deploy, request indexing again.
- [ ] Cloudflare → zone `qabasics.com` → Caching → Configuration → Crawler Hints on (free; tells Bing and Yandex when a page changes).
- [ ] Visits from search since 2026-12-18, by referer (how: `.claude/rules/deploy.md` «Reading the numbers without Erik»).

**Done when:** for each of the 9 pages it is written here whether Google and Yandex have it; every fault on our side is fixed and live;
Crawler Hints is on, or the reason against it is written down.

**Facts:**
- The laptop was reinstalled on 2027-01-01 and wrangler is not logged in → before a deploy Erik runs `npx wrangler@latest login` once.
- The 9 pages: `/hy/`, `/ru/`, `/en/` and in each `articles/how-to-become-a-tester/`, `articles/junior-qa-interview-questions/`. All answered 200 on 2027-01-01.
- Done by Erik: Google property, sitemap and indexing requests 2026-12-18; Yandex rights, sitemap and all 9 URLs 2026-12-30.
- LinkedIn post of 2026-12-19, first week (to 2026-12-26): about 110–120 visits to `/hy/`, most on the first day (1-in-10 sample); 2026-12-27 – 2027-01-01: 5 more.

## Waiting

### LND-27 · Reels: filmed, published on Instagram and TikTok
`Epic · P1 · Erik films, Claude does the rest · when Erik picks a day to film · marketing, ads`
Includes: LND-28 (TikTok), LND-31 (demo page for Reel 2).

**Goal:** people in Armenia see two short videos and write to Erik about lessons. Erik postponed it on 2026-12-19, until the videos are ready.

**To do:**
- [ ] Claude: `scripts/demo_500.py` (stdlib `http.server`), one page on `127.0.0.1` whose button calls an endpoint that really answers 500, + a test.
      Only on the laptop, never built or deployed. Skip it if Erik films on a training site.
- [ ] Erik films Reel 1 and Reel 2 by `docs/ads.md` (texts approved 2026-12-19), each also with the TikTok ending.
- [ ] Claude checks the clips against `docs/ads.md`: words, price, on-screen text, 9:16, nothing private in the frame.
- [ ] Erik starts the Instagram ads: objective «Messages», 7 days, 1 500–2 000 AMD a day for each Reel (21 000–28 000 AMD for both).
- [ ] Erik posts both clips on TikTok as ordinary free posts.

**Done when:** both Reels run as ads on Instagram and are posted on TikTok; the start date and the budget are written in `docs/ads.md`;
LND-32 has its start date.

**Facts:**
- Copy texts from `docs/ads.md`: the price has a non-breaking space. Instagram → Direct, TikTok → Telegram.
- TikTok ads can't be bought from Armenia; never register an ad account for another country. No Meta pixel on the site (rule 3).
- The bug in Reel 2 must be real and on our own page or a training site, never on somebody else's site.

### LND-32 · Reels: results of the test week, the better one stays
`Epic · P1 · Claude, Erik for the ad numbers · 7 days after the ads of LND-27 start · marketing, ads`

**Goal:** money goes only to the video that brings requests.

**To do:**
- [ ] Erik: one screenshot of Ads Manager («Cost per messaging conversation started» for each Reel) and the number of requests in Direct and Telegram.
- [ ] Claude: visits by referer and page for the same 7 days. Read them within a week: older data is only a sample (`.claude/rules/deploy.md`).
- [ ] Compare the Reels: cost per request, requests, visits. Write the table and the decision in `docs/ads.md`.
- [ ] Erik stops the more expensive Reel, or both if nobody wrote.

**Done when:** the table and the decision are in `docs/ads.md`, and only the chosen Reel is running (or none).

**Facts:** Erik also asks every student in the free 30 minutes where they came from; the site's numbers are a floor (apps often hide the referer).

### LND-29 · Google Ads: launch or not, decided by numbers
`Epic · P3 · Claude, Erik for the Google Ads account · when Erik wants to launch (2026-12-19: not now) · marketing, ads`

**Goal:** pay for search ads only if people in Armenia really search for QA lessons.

**To do:**
- [ ] Erik: free Keyword Planner, location Armenia, «All languages», seed keywords from `docs/ads.md` → export or screenshot.
- [ ] Claude: table of monthly searches per keyword and the recommendation «launch / don't launch» in `docs/ads.md`.
- [ ] If launch: keywords, negative keywords and ad texts (AM / RU) in `docs/ads.md`, tests for prices → Erik approves and launches.

**Done when:** the numbers and Erik's decision are in `docs/ads.md`; if it is «launch», the campaign is running with approved texts.

**Facts:** needs a Google Ads account on Erik's Google account; without spending it shows ranges (10–100), which is enough. Armenian is not a
targeting language. No Google tag on the site (rule 3).

### LND-24 · Reviews: the first real ones are on the page
`Epic · P3 · Claude, Erik for the review · when a student has agreed to publish · trust`

**Goal:** a future student sees what real students say.

**To do:**
- [ ] Erik: the review and the student's OK to publish it (first name only).
- [ ] Claude: put it into `reviews.items` in the three languages (`translator` agent), run tests and `site-reviewer`, deploy.

**Done when:** the block is live in AM / RU / EN with real reviews only, and every student in it has agreed.

**Facts:** model, template and tests exist since 1.6.0; the empty list keeps the block hidden. Never invent a review.
