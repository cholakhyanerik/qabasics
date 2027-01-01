# Changelog

All notable changes to qabasics (the QA lessons landing page). Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); SemVer.

## [1.16.6] - 2027-01-01

### Changed
- Rule 20 (Erik, 2027-01-01) in `CLAUDE.md` = `AGENTS.md` = `GEMINI.md`: anything outdated in the two instruction files on the Drive is fixed at
  once, without asking.

## [1.16.5] - 2027-01-01

### Fixed
- The Cloudflare sign-in on a clean computer: `npx.cmd`, not `npx` (`README.md`, `.claude/rules/deploy.md`, skill `deploy`). A new Windows does
  not let PowerShell run `npx.ps1`; the other programs of «Clean computer» start under the same policy (tested).

## [1.16.4] - 2027-01-01

### Fixed
- `README.md`, «Clean computer»: what to answer at the GitHub sign-in, the editor with the agent in the list of programs, the name for
  commits (the same as in the history), Git 2.46 or newer (the expiring tokens of `gh` need it).

## [1.16.3] - 2027-01-01

The project comes up on a clean computer by the README; checked on the reinstalled laptop.

### Added
- `README.md`: section «Clean computer» — programs and versions, commands in order, how to check that everything works.
- Rule 20 (Erik, 2027-01-01) in `CLAUDE.md` = `AGENTS.md` = `GEMINI.md`: this section stays current, where new projects live, what counts as
  a copy, databases with other people's data stay outside the project folder. Skills `session-start`, `deps-check`, `finish-task` and `deploy`
  follow it.
- `scripts/checks.py` (`all`, `session-start`): an error while the git hooks are off in a clone; until now it said «all checks OK».

### Fixed
- **A fresh clone on Windows did not work.** Git for Windows writes CRLF by default, so `checks.py` and the commit hook failed («twins out of
  date»), and CSS / JS got other `?v=` hashes than the live site. The new `.gitattributes` keeps LF everywhere.

The site did not change: a build on the reinstalled laptop equals the live one byte for byte → no deploy.

## [1.16.2] - 2027-01-01

### Changed
- **Board = epics, not many small cards** (rule 5, Erik 2027-01-01): one epic is a large, finished part of the project with its goal, steps and
  «Done when», done completely in one session. `CLAUDE.md` = `AGENTS.md` = `GEMINI.md` (rules 5, 6), skills `session-start` and `finish-task`,
  the session-start line of `scripts/checks.py` («open epics»).
- `Tasks.md` rewritten: 7 cards → 5 epics. LND-28 and LND-31 are now inside LND-27; the results of the ads' test week became LND-32.
- `README.md`: the status is a short list; the old version number in it is gone.

### Added
- `.claude/rules/deploy.md`: how the agent reads Cloudflare Web Analytics itself (no dashboard login by Erik) and the trap of sampled old
  data; notes on Google Search Console and Yandex Webmaster, moved from LND-16.
- First numbers: LinkedIn post of 2026-12-19 → about 110–120 visits to `/hy/` in its first week; the Story of 2026-12-20 → about 20 visits or
  fewer from Instagram, none seen from TikTok (1-in-10 sample).
- Private copy of the git-ignored files and the agents' memory on Erik's Google Drive: `check` at session start, `save` at the end,
  `restore` on a new computer (`CLAUDE.md`, skills `session-start` and `finish-task`).

### Removed
- LND-30 (Story picture): posted, in a Highlight, visits counted; views and sticker taps in the apps stayed unknown.

The site did not change → no deploy.

## [1.16.1] - 2026-12-30

### Added
- Cloudflare DNS: TXT record `yandex-verification: …` for Yandex Webmaster; `deploy.md` says to keep it, LND-16 has the
  remaining steps (Verify, sitemap).

The site did not change → no deploy.

## [1.16.0] - 2026-12-26

The project now works the same way in Claude Code and in Gemini (Antigravity).

### Added
- `AGENTS.md` and `GEMINI.md`: the same text as `CLAUDE.md`, byte for byte; the post-edit hook copies an edit of any of them to the other two.
- `.agents/`: pointers for Antigravity — rules and skills are read from `.claude/`, hooks call the same `checks.py`, subagents are
  generated from `.claude/agents/`. One memory for both agents, outside this public repo.
- `scripts/checks.py`: `sync` mode, `agy` hook format, checks of the three rules files, headers, twins and the 24,000-byte limit;
  `tests/test_agents.py`. `.claude/rules/agents.md`: the setup and Antigravity's traps.

### Changed
- Rule 19 = Erik's common rule «best practices of the language»; uv for everything Python stays mandatory inside it.
- Every rules file has a header for both agents (`trigger: model_decision` and `description` next to `paths:`).

### Removed
- Skill `session-start`: the reminder to buy the domain (bought 2026-12-18).

The site did not change → no deploy.

## [1.15.7] - 2026-12-23

### Changed
- `uv.lock`: pygments 2.21.0 → 2.21.1 (a dependency of pytest, tests only). Everything else is already the latest.
- `Tasks.md`: LND-16 and LND-30 say what was checked on 2026-12-23 and which numbers are still missing.

The site did not change → no deploy.

## [1.15.6] - 2026-12-20

### Changed
- **Story posted on TikTok too** (Erik, 2026-12-20): the clean `docs/assets/story-hy.png` as a TikTok Story with TikTok's
  Link sticker → https://qabasics.com/hy/ (the sticker is available on Erik's account). Recorded in `docs/ads.md` and
  LND-30, which now counts views and visits for both networks (Cloudflare referer `tiktok.com` as well).
- `docs/ads.md` «TikTok links»: upload the clean PNG, never a Story saved from Instagram — there the sticker is only
  pixels, not a link (Erik's first try).

The site did not change → no deploy.

## [1.15.5] - 2026-12-20

### Added
- `docs/ads.md` «TikTok links»: where a link can be tapped on TikTok (Erik asked 2026-12-20). Captions, comments and
  ordinary posts: never. TikTok Stories: the Link sticker (rolled out from 2025, maybe not on every account). Bio
  «Website»: 1,000+ followers on a personal account, or a Business account depending on the region. Sources were blogs
  and news; TikTok's own help was not found.

### Changed
- `Tasks.md` LND-30: the Story is in a Highlight (Erik, 2026-12-20).

The site did not change → no deploy.

## [1.15.4] - 2026-12-20

### Changed
- **Story posted** (Erik, 2026-12-20): `docs/assets/story-hy.png` (v1.15.3 text) as an ordinary, unpaid Instagram Story
  with the link sticker → https://qabasics.com/hy/. Recorded at the top of `docs/ads.md`; LND-30 now tracks the
  Highlight, views and link taps before the Story expires (2026-12-21) and the visits from Instagram in Cloudflare
  Web Analytics.

### Fixed
- `docs/ads.md` «Posting the Story with the link»: Story Insights (link taps) exist only on a professional (Business or
  Creator) Instagram account; a personal account has only the viewers list. The note no longer says every account can
  read taps there.

The site did not change → no deploy.

## [1.15.3] - 2026-12-20

### Changed
- **Story title «QA-ի առցանց դասընթաց»** (Erik, 2026-12-20) instead of «QA դասեր՝ զրոյից, օնլայն»: first line of the
  Story block in `docs/ads.md`; `docs/assets/story-hy.png` re-rendered (two lines: «QA-ի առցանց / դասընթաց»).
  The Reels did not change.

The site did not change → no deploy.

## [1.15.2] - 2026-12-20

### Changed
- **Story: «Շտապե՛ք, տեղերը սահմանափակ են» under the price** (Erik, 2026-12-20): added to the Story block of
  `docs/ads.md` as the part after « · » of the offer line, so `scripts/og.py story` puts it below the price button;
  `docs/assets/story-hy.png` re-rendered. Erik's words; Claude added the emphasis mark and the comma, the way the site
  writes «տեսե՛ք». True as stated: a group has 2–4 people (`docs/ad.md`).

The site did not change → no deploy.

## [1.15.1] - 2026-12-20

### Changed
- **Story without «Առաջին 30 րոպեն՝ անվճար»** (Erik, 2026-12-20): the line is gone from the approved Story block of
  `docs/ads.md` and from `docs/assets/story-hy.png` (re-rendered); the price «Դասը՝ 3 000 դրամից» stays. The Reels keep
  their «Առաջին 30 րոպեն՝ անվճար» lines. The status note at the top of `docs/ads.md` records the edit.
- `scripts/og.py story`: the offer line may now have the price alone; any « · » parts after it still go below as lines.

The site did not change → no deploy.

## [1.15.0] - 2026-12-20

### Added
- **Instagram Story picture `docs/assets/story-hy.png`** (LND-30, Erik asked 2026-12-20): 1080×1920, site design (white,
  green accent, IBM Plex + Noto Sans Armenian). Text = the approved «## Story» block of `docs/ads.md`, read by the script
  itself, so the picture cannot drift from it: title, one card per stage (label + big lesson count: 16 / 24 դաս), price
  button «Դասը՝ 3 000 դրամից», «Առաջին 30 րոպեն՝ անվճար», then a green arrow over an empty spot for the link sticker.
  Top and bottom 250 px stay clear of Instagram's buttons. Not on the site.
- `uv run scripts/og.py story` renders it; `tests/test_ads.py::test_story_picture_shows_the_approved_text` (210 tests in
  all): every approved line is in the frame's visible text, the sticker URL is `https://qabasics.com/hy/`, the PNG is
  1080×1920. Seen failing when a word is dropped from the frame.
- `docs/ads.md` «Posting the Story with the link»: Instagram's link sticker steps (only the sticker is tappable, not the
  whole picture; any account, one link per Story; custom sticker text = new ad text → Erik approves), Highlights, where
  to read taps and visits.

### Changed
- `scripts/og.py`: shared `page()` and `shoot()` for both images; colours as CSS variables from one `PALETTE` line (still
  equal to `--accent`, tested). The three sharing previews render byte-for-byte the same as before.
- `Tasks.md`: LND-30 moved from Backlog to Waiting (picture done; Erik's OK and the posting left); LND-27 — the Story is a
  picture now, Erik films only the two Reels.

The site did not change → no deploy.

## [1.14.3] - 2026-12-19

### Added
- **`docs/posts.md` «Published»** (Erik changed his mind, 2026-12-19): one short Armenian post on Erik's own LinkedIn
  page, linking to https://qabasics.com/hy/, no prices. Recorded with date, network, language, link and the exact text,
  hashtags included (AM / RU / EN tags). Its first two lines are Reel 1's (`docs/ads.md`). One `### <date> · <network> · <lang>`
  entry per post that goes out.
- `tests/test_content.py::test_published_posts` (209 tests in all): every «Published» entry has a valid date, a language
  of the site and exactly one text block; it links to its own language page; a short post may leave prices out, and any
  price it names is a price of the ad.

### Changed
- **`docs/posts.md` status:** the short Armenian LinkedIn post is out (2026-12-19); the full posts (AM / RU / EN, with
  prices) stay on hold under «On hold: the full posts». The hashtag note points to the longer set of the published post.
- **`docs/ads.md` status:** texts approved, launch postponed (Erik, 2026-12-19). The ad texts did not change. The
  «Posts on hold» decision notes the LinkedIn post.
- `test_posts_state_every_price` finds each full post by its exact `## <language>` heading line (a regex split) instead of
  the first `## Armenian` substring, so a «### … Armenian» heading in «Published» can never be read as the full post; it
  still checks every price of the ad. Both checks were seen failing on changed copies of the file (link to `/ru/`, a price
  not in the ad, a price missing from the full post, a malformed entry heading).
- `Tasks.md`: LND-16 — LinkedIn post done; new item: from ~2026-12-26, visits to `/hy/` from `linkedin.com` / `lnkd.in` in
  Cloudflare Web Analytics, the number written in the card. LND-27 and LND-28 → Waiting («videos/image later (Erik,
  2026-12-19)»); LND-29 → Waiting («not launching for now (Erik, 2026-12-19)»).

The site did not change → no deploy.

## [1.14.2] - 2026-12-19

### Added
- **TikTok ending for Reel 1 and Reel 2** (Erik, 2026-12-19; TikTok has no Instagram Direct): voice «Առաջին 30 րոպեն՝
  անվճար։ Գրեք Telegram-ով։», on screen «Telegram՝ @cholakhyanerik · Դասը՝ 3 000 դրամից». The handle is Erik's published
  Telegram (`app/content/contact.json`, allowed by rule 9); the price has a non-breaking space. The open TikTok question in
  the notes is closed.
- `tests/test_ads.py` (11 tests, 208 in all): every clip, the TikTok ending included, shows «… դրամից» = the cheapest
  lesson; the TikTok ending says «Գրեք Telegram-ով», has no «Direct», and its handle = `contact.json`; no other `@` handle
  in the file. The Story check reads only the Story block. Each new check was seen failing on a changed copy of the file.

### Changed
- **Erik approved the ad texts** (2026-12-19): Reel 1, Reel 2 and the Story exactly as in `docs/ads.md`, with the
  reviewers' fixes of 1.14.1. Status «approved by Erik, 2026-12-19».
- Story (Erik's edit): «Manual թեստավորում՝ 16 դաս» and «Ավտոմատացում և AI՝ 24 դաս» on two lines instead of one.
- `Tasks.md`: LND-27 texts approved, now waits for filming; LND-28 has its TikTok ending.

The site did not change → no deploy.

## [1.14.1] - 2026-12-19

### Added
- **`docs/ads.md`: Reels and Stories ads** (Erik's decision, 2026-12-19). Status: draft, waits for Erik's approval.
  Erik's decision recorded: Instagram (Meta) paid Reels and Stories with the objective «Messages» (requests in Instagram
  Direct), no Meta pixel on the site; TikTok only as free posts (paid ads cannot be set up from Armenia), no ad account for
  another country; Google Ads search only after the free Keyword Planner shows demand (Armenia, «All languages»), no
  Google tag on the site; where students come from = Erik asks in the free 30 minutes + Cloudflare Web Analytics.
  Rules for ad texts: the `writing.md` order, lessons as a number (16 / 24) and never months, a bug shown only on our own
  test page or a training site. Erik's Armenian texts: Reel 1 (on camera), Reel 2 (screen recording, DevTools → Network
  → 500), one Story; filming and launch notes (9:16, subtitles, the test-week budget, the TikTok call to action as an
  open question); seed keywords for Keyword Planner.
- `tests/test_ads.py` (6 tests, 203 in all): «… դրամից» = the cheapest lesson of `docs/ad.md`; every dram amount is a
  price of the ad; the lesson counts = `learn.plan.count` (16 / 24) and the Story pairs each stage with its own count; no
  months; thousands with a non-breaking space. Each check was seen failing on a changed copy of the file.
- `Tasks.md`: LND-27 (Instagram test week, Erik), LND-28 (TikTok free posts, Erik), LND-29 (Keyword Planner → launch or
  not, with numbers); backlog: LND-30 (a 1080×1920 Story picture, only if Erik wants it), LND-31 (a local page with a real
  500 for Reel 2, never deployed). Next free ID: LND-32.

### Changed
- **Posts on hold (Erik, 2026-12-19):** `docs/posts.md` status «on hold»; the texts stay and their price test still runs.
  LND-16: the posting step is on hold with the reason; the Search Console steps stay; Web Analytics now watches the ads.
- CLAUDE.md and README: `docs/ads.md` in the architecture and the promotion plan.

### Fixed (independent review of the Armenian texts by `site-reviewer` and `translator`, before Erik's approval)
- Reel 2, 2–12 s: «5xx սխալ» → «սխալ 500». The screen shows 500; «5xx» is hard to say aloud; a number before the noun
  («500 սխալ») would read as «500 errors», while «Սխալ 500» is the form people know from error pages.
- Reel 2, 12–17 s: «Սա սովորում ենք առաջին դասերին» → «… ձեռքով թեստավորման դասերին». No source says DevTools comes
  in the first lessons (in the ad it is topic 5 of 8 of the manual stage); manual testing is true and plain for a beginner.
  If Erik does show DevTools in the very first lessons, he can say so → `docs/facts.md` (dated) and the line goes back.
- Reel 2: the price was missing (`writing.md` ends with price and contact) → on-screen «Դասը՝ 3 000 դրամից» at 17–20 s,
  as in Reel 1.
- Story, line 2: «Manual՝ 16 դաս · Automation և AI՝ 24 դաս» → «Manual թեստավորում՝ 16 դաս · Ավտոմատացում և AI՝ 24 դաս»:
  the ad and the site say «Ավտոմատացում և AI» in Armenian and never a bare «Manual». Line 3 «· առաջին» → «· Առաջին», so
  both lines of the frame start each label with a capital.
- Notes: «from 3 000» = the cheapest *single* lesson (the group package comes to 2 700 a lesson, so it never promises
  less than the ad); the 500 in Reel 2 may come from our own test page or a training site; nothing private in the frame
  (clean browser profile, nothing behind Erik); the goal «Messages» named as the app and Ads Manager call it; the Story
  frame is unpaid, the budget goes to the Reels; more seed keywords (incl. Armenian typed in Latin letters).
- Not taken, Erik's style choices that are correct as written: the topic list in Reel 1 (API, SQL), «կայքեր զրոյից՝
  օնլայն», the order of the Reel 1 lines, an extra on-screen hook at the start of Reel 2.

The site did not change (`site/` is byte-for-byte the same build) → no deploy.

## [1.14.0] - 2026-12-19

### Changed
- **Study plan (`#plan`) is exact, with a month's price** (Erik's task and texts, approved 2026-12-19): manual testing —
  16 lessons, 2 months; automation — 24 lessons, 3 months. Each stage card shows the price a month and in total, one-to-one
  and in a group, e.g. ru «Индивидуально: 40 000 драм в месяц, всего 80 000 драм» · «В группе: 24 000 драм в месяц
  с человека, всего 48 000 драм». No «about / около / примерно / մոտ» left in the block (pace and note reworded too).
- Numbers are computed in the template, never typed: months = `count` ÷ `per_month`; a month = `per_month` × the lesson
  price; the total = `count` × the lesson price. The single-lesson price from the ad is used (not the package), so a month ×
  months = the total. Amounts go through the `amd` filter with a non-breaking space before the unit.
- `learn.plan.individual` / `group` are sentences with `{month}`, `{total}` and `{per}` (= `prices` «с человека»), because
  the word order differs by language; the `about` key is gone; the half-up rounding of months is removed.
- Discount package card: «One month at 2 lessons a week» (no «about») in AM / RU / EN; `docs/ad.md` note to match.
- `docs/content.<lang>.md`: the plan and package texts as approved.

### Added
- `plural` template filter and `app.plural_form(lang, n)`: the right word after any number — ru «1 месяц · 2 месяца ·
  5 месяцев · 11 месяцев · 21 месяц», en «1 month · 2 months», Armenian keeps «ամիս». `learn.plan.months` is a dict of
  forms keyed by CLDR category (ru one / few / many, en one / other, hy other); the parity test treats it as one leaf.
- Tests (197): exact approved sentences in the three languages, stage lessons divide evenly into months (replaces the
  rounding test), month forms for 1–5, 11–14, 21, 22, 25, 101–122 months, the forms in the JSON = what the language needs,
  Erik's six amounts on the live page, no «about»-word in the plan block or the package card.

### Fixed
- `scripts/checks.py` `versions()`: its patterns matched neither version note in CLAUDE.md rule 1 (a comma after the Python
  version, a line break before Node's «(now»), so version drift was never reported. Now both match, a lost note is a
  warning, and a test keeps them matching. It found Node 26.15.1 at once → CLAUDE.md rule 1 updated.

Deployed 2026-12-19 (wrangler direct upload). Live check on https://qabasics.com/, AM / RU / EN: 200; every approved plan
sentence (16 lessons · 2 months · 40 000 a month / 80 000 in total one-to-one · 24 000 / 48 000 per person in a group;
24 lessons · 3 months · 40 000 / 120 000 · 24 000 / 72 000), the new pace and note, and the package's «one month» are on
the page, no «about»-word in the plan or the package; `www` → 301 to the apex, `qabasics.pages.dev` sends
`X-Robots-Tag: noindex`, the own domain does not; CSP unchanged. Lighthouse 13.9 mobile on `/hy/`, `/ru/`, `/en/`:
**100 / 100 / 100 / 100**, LCP 0.9 s, CLS 0, no console errors.

## [1.13.2] - 2026-12-18

### Changed
- **Erik approved every new text** (plan, package, final project, schedule and payment, SQL; incl. the decisions taken under
  rule 12) with three exact edits:
  - hy `prices.schedule.pay`: «իմ ԱՁ-ի հաշվին» (Erik's wording, instead of the reviewers' «հաշվեհամարին»);
  - hy `learn.result.text`: «Ավարտական նախագիծ» instead of «Ամփոփիչ նախագիծ» (also in `docs/content.hy.md`);
  - `docs/ad.md`: the final-project line after the interview line in the Armenian and Russian ad text — Erik updated the
    live list.am ad with this text on 2026-12-18.
- `docs/content.<lang>.md` and `docs/posts.md`: «waits for Erik's approval» markers replaced by «approved 2026-12-18».
- Test: the ad text (AM / RU) lists the page's final-project items word for word (145 tests).

Deployed 2026-12-18 (1.9.0–1.13.2 go live together). Live check on `qabasics.com`, AM / RU / EN (browser user agent):
200; the plan (16 / 24 lessons, about 2 / 3 months, 80 000 / 48 000 and 120 000 / 72 000 AMD), the package card
(36 000 / 21 600, instead of 40 000 / 24 000), the final project, schedule and payment (+ FAQ question) and the SQL item
are shown; no video block; reviews hidden; Erik's hy wording live. `www` → 301 to the apex (path and query kept),
`qabasics.pages.dev` sends `X-Robots-Tag: noindex`, the own domain does not; CSP unchanged. Lighthouse 13.9 mobile on
`/hy/`, `/ru/`, `/en/`: **100 / 100 / 100 / 100**, LCP 0.9 s, CLS 0, no console errors, Web Analytics beacon 200 and
`/cdn-cgi/rum` 204. Cards LND-18, 19, 20, 22, 23 closed. The live list.am ad could not be checked (list.am answers
automated fetches with 403) — Erik compares it himself.

## [1.13.1] - 2026-12-18

### Changed
- Texts after an independent review (site-reviewer + translator, before Erik's approval):
  - hy payment: «բանկային փոխանցումով իմ ԱՁ-ի հաշվեհամարին» (the old «հաշվին» could read as «at my IP's expense»);
    label «Դասերի ժամը՝» instead of the question-like «Երբ են դասերը՝»; polite «տեսե՛ք» in the plan's package link.
  - Pace: «Обычный темп» / «Սովորական տեմպը» / "Usual pace" — the plan's note says everything depends on the student's pace.
  - ru «Срок: около {n} месяцев» instead of «По времени»; en SQL item and package link reworded.
  - `docs/ad.md` (hy SQL bullet: no comma that read as one more keyword); `docs/posts.md`: the SQL line explains SQL for
    beginners, like the API line; `docs/facts.md`: the final project can be shown «e.g. at an interview».

### Security
- `scripts/checks.py` also catches Armenian bank names (Latin, Armenian, Cyrillic), SWIFT codes of Armenian banks and
  10–12-digit or spaced tax IDs — Erik: no account number, bank or ՀՎՀՀ anywhere. CLAUDE.md rule 9 names bank details.
- Tests: bank names, SWIFT and long tax IDs caught, ordinary text not; the package card's «about a month» = the plan's
  lessons a month (143 tests).

Not deployed: waits for Erik's OK on the texts.

## [1.13.0] - 2026-12-18

### Added
- **SQL basics in the programme** (LND-23, Erik's «yes»): a new item in «Manual testing from zero», right after API testing —
  write simple SQL queries (SELECT, WHERE, ORDER BY, JOIN, COUNT and GROUP BY) and check the data in the database after
  actions on the website (AM / RU / EN). It belongs to the manual stage of the study plan (about 16 lessons).
- `docs/ad.md`: the SQL bullet in the Armenian and Russian ad text (version 2.2 now = package + SQL; Erik updates list.am
  himself). `docs/posts.md`: one SQL line in each post (waits for Erik's approval). `docs/facts.md`: SQL basics are a lesson
  topic.
- Tests: SQL topics in the manual stage of every language and not in automation; in the manual part of both ad texts;
  facts no longer rule SQL out (139 tests).

### Changed
- Editorial policy (`docs/facts.md`, `site.md`, `site-reviewer` agent): «no SQL lessons» removed; «no mobile-app lessons» stays.

Not deployed: waits for Erik's OK on the texts.

## [1.12.0] - 2026-12-18

### Added
- **Schedule and payment shown** (LND-22, Erik's answers) under «Format and prices» and as one FAQ question built from the
  same data: «When: we choose the time together» and «Payment: bank transfer to my account as an individual entrepreneur
  (hy ԱՁ, ru ИП); I'll give you the bank details personally after you sign up» (AM / RU / EN).
- `docs/facts.md`: schedule and payment are allowed facts; bank details (account number, bank, ՀՎՀՀ) never on the site or
  in the repo — Erik gives them personally.

### Security
- `scripts/checks.py` also catches a 16-digit bank account or card number and a tax ID (ՀՎՀՀ / ИНН / TIN + 8 digits) —
  on the site and, in `pre-commit`, in the whole public repo. Tests: both caught, prices and dates not; the schedule texts
  hold no digits and name the IP; the live page shows the block and the FAQ question (133 tests).

### Fixed
- CHANGELOG 1.11.1 named 133 tests; that run had 129.

Not deployed: waits for Erik's OK on the texts.

## [1.11.1] - 2026-12-18

### Removed
- **Video example block** (LND-21 cancelled by Erik, 2026-12-18): the hidden «watch how I write an autotest with AI» link
  button — its template block, the `about.video` keys (text, button, url) in AM / RU / EN and its three tests. It was
  never shown (no link), so the live page does not change. Card LND-21 deleted; `site.md` lists the optional blocks
  without it. The CSP (`default-src 'none'`, no frames) is unchanged (129 tests).

## [1.11.0] - 2026-12-18

### Added
- **Final project shown** (LND-20, Erik's «yes»): «What you will have at the end» in «What you will learn» — a lead line
  («A final project you can show at an interview») and three items: test cases, bug reports, automated tests on GitHub
  (AM / RU / EN). New key `learn.result.text`.
- `docs/facts.md`: the final project is now an allowed fact (Erik, 2026-12-18); the header says facts come from the CV and
  the ad or are confirmed by Erik for the site.
- Tests: the lead line renders, the live page lists exactly Erik's three items in every language (136 tests).

Not deployed: waits for Erik's OK on the texts.

## [1.10.0] - 2026-12-18

### Added
- **Discount package shown** (LND-19, Erik's prices) in «Format and prices»: 8 lessons, about a month at 2 lessons a week —
  36 000 AMD one-to-one instead of 40 000, 21 600 AMD per person in a group instead of 24 000 (10 % off). New key
  `prices.package.note` (the month line) in AM / RU / EN.
- Study plan: one link to the package card under the plan, shown only while there is a package
  (`learn.plan.package`) — the stage costs stay at single-lesson prices (the upper estimate).
- `docs/ad.md`: the `Package` line and two package lines in the Armenian and Russian ad text (version 2.2; Erik updates the
  live list.am ad himself). `docs/posts.md`: the same two lines in AM / RU / EN (wait for Erik's approval).

### Changed
- Test «prices = the ad» now reads `docs/ad.md` (no hard-coded prices) and checks the package too; new tests: the ad text
  (AM / RU) and every post (AM / RU / EN) state every price, «instead of» sums included; the plan links to the package only
  while there is one. Shared `ad` fixture parses `docs/ad.md` (133 tests; a changed price in the ad or a post fails them).

Not deployed: waits for Erik's OK on the texts.

## [1.9.0] - 2026-12-18

### Added
- **Study plan shown** (LND-18, Erik's numbers): «How many lessons you will need» in «What you will learn» — the pace
  (2 lessons a week, 60 minutes each, about 8 a month), then per stage: lessons, about how many months and the approximate
  cost at the ad's prices. Manual testing: about 16 lessons, about 2 months, about 80 000 AMD one-to-one / 48 000 AMD per
  person in a group. Automation and AI: about 24 lessons, about 3 months, about 120 000 / 72 000 AMD.
- `learn.plan.pace`, `learn.plan.months` («about {n} months»; months = lessons ÷ `per_month`, rounded half up) and
  `learn.plan.per_month` (8) in AM / RU / EN; `docs/content.<lang>.md` list the new texts (waiting for Erik's approval).
- Tests: lessons, months and cost per stage; half-up rounding (Jinja's `round` is banker's: 2.5 → 2); the pace sentence
  names `per_month` and the lesson length; the live page's costs = lessons × the ad's prices (128 tests).

Decision (rule 12): stage costs use the single-lesson prices (the upper estimate, as the card asked); the cheaper package
comes with LND-19. Not deployed: waits for Erik's OK on the texts.

## [1.8.0] - 2026-12-18

### Added
- **Cloudflare Web Analytics on** (Erik's decision, LND-26): to see how many people come from posts and articles (LND-16);
  Search Console shows only Google. The only third-party script on the site. Checked first in Cloudflare's docs: no
  cookies, localStorage, sessionStorage or IndexedDB, IP discarded, no personal data, no fingerprinting. The
  `qabasics.com` zone injects the beacon (our HTML still loads only `/static/*` — tested); its data goes to our own
  `/cdn-cgi/rum`, so `connect-src` stays `'self'`.

### Changed
- CSP `script-src 'self' https://static.cloudflareinsights.com/beacon.min.js/` — the beacon's path only, not the host.
  The trailing `/` is required: the zone loads `…/beacon.min.js/v<hash>`, and a CSP path without `/` must match exactly
  (headless Chrome: exact path → blocked, with `/` → loaded). Still no `'unsafe-*'`, no inline script.
- `no-transform` removed (from 1.7.2): HTML is compressed at the edge again and Cloudflare's email obfuscation is back.
- Rules: CLAUDE.md rule 3, `site.md`, `deploy.md` — no third-party scripts except Cloudflare Web Analytics.
- Tests: the CSP has exactly one external source (the beacon path) and nothing else external; no `no-transform`;
  every rule that sets `Cache-Control` detaches it first; page scripts are local only (119 tests).
- LND-16: indexing of the 6 article URLs requested by Erik (2026-12-18); check in a few days. LND-26 closed.

Deployed 2026-12-18. Live check on `qabasics.com` (headless Chrome with a desktop Chrome user agent): home and both articles
in AM / RU / EN — no console errors, beacon loaded (200), `POST /cdn-cgi/rum` 204; 404 pages (`/hy|ru|en/no-such-page/`)
— 404, beacon 200, rum 204, only the browser's own «Failed to load resource: 404» for the page itself (expected for a 404).
HTML compressed again (`br`; `gzip` for gzip-only clients). `www` → 301 to the apex (path and query kept),
`qabasics.pages.dev` sends `X-Robots-Tag: noindex`, the own domain does not. Lighthouse 13.9 mobile (`/hy/`,
`/ru/articles/junior-qa-interview-questions/`): **100 / 100 / 100 / 100**, LCP 0.9 s, CLS 0.

## [1.7.2] - 2026-12-18

### Fixed
- **Console error on every page of qabasics.com** (found by the first Lighthouse run on the own domain; `pages.dev` never
  had it): the zone's Cloudflare Web Analytics (automatic setup) injected its beacon from `static.cloudflareinsights.com`,
  which the CSP (`script-src 'self'`) blocks → Lighthouse Best Practices 92. `_headers`: pages now send
  `Cache-Control: public, max-age=0, must-revalidate, no-transform` (Pages' default + `no-transform`), so Cloudflare no
  longer rewrites them; `/static/*` detaches it first and keeps its own cache (1 day; fonts, CSS, JS 1 year).
  Side effects: HTML is no longer compressed at the edge (13 KB instead of 4 KB per page) and Cloudflare's email
  obfuscation is off (the email is a published contact). Analytics on or off → Erik (LND-26).
- Tests: `no-transform` on pages; every narrower rule that sets `Cache-Control` detaches it first (118 tests).

Deployed 2026-12-18 together with 1.7.1 (the articles go live). Live check: home and both articles in AM / RU / EN 200,
`www` → 301 to `https://qabasics.com/…` (path and query kept), `qabasics.pages.dev` sends `X-Robots-Tag: noindex` (the
own domain does not), sitemap lists all 9 pages, Erik's edits visible. Lighthouse 13.9 mobile on `qabasics.com/hy/` and
`/hy/articles/how-to-become-a-tester/`: **100 / 100 / 100 / 100**, LCP 0.9 s.

## [1.7.1] - 2026-12-18

### Changed
- Articles (LND-25), Erik's approved edits before the first deploy:
  - «Junior QA interview questions», Postman answer (AM / RU / EN): simple checks go in **Scripts → Post-response**
    («it used to be called Tests»); since Postman v11 there is no Tests tab.
  - «How to become a tester from zero», step 4 «Tools» (AM / RU / EN): new last item «SQL basics — Junior QA job ads often
    ask you to write a simple database query». A tip for readers, not a lesson topic: `docs/facts.md`, `docs/ad.md` and
    `learn.*` unchanged (LND-23 still open). Russian list punctuation kept (`;` between items, `.` after the last).
  - Armenian wording by Erik: six phrases in «How to become a tester», three in «Junior QA interview questions»; home
    section title «Օգտակար ընթերցանություն» → «Օգտակար հոդվածներ».
- uv 0.13.17 → 0.14.0 (system tool); `uv.lock` unchanged apart from the project version.

## [1.7.0] - 2026-12-18

### Added
- **Articles** (LND-25): «How to become a tester from zero» (`/<lang>/articles/how-to-become-a-tester/`) and «Junior QA
  interview questions» (`/<lang>/articles/junior-qa-interview-questions/`) in Armenian, Russian and English (Russian
  source, translator agent for AM / EN). `Article` model seeded from `app/content/articles/<lang>/<slug>.json` — plain-text
  blocks (`h`, `h3`, `p`, `ul`, `link`) rendered with autoescape, no new dependency. Each page: canonical, hreflang to its
  translations (x-default → Armenian), `og:type` article, `og-<lang>.png`, language switch that keeps the article, link
  home and a sign-up call to action (facts only from `docs/facts.md`). Home page: «Worth reading» section with both.
- `sitemap.xml` lists every page in every language (landing + articles) with their alternates; the sitemap test now checks
  all of them (not only the three landing pages) and that each listed page is built.
- Tests: article structure equal in every language, page tags, language switch, snippet lengths, home links, 404 for an
  unknown slug, no job guarantee, plain text only (117 tests).

### Changed
- Header (skip link, theme toggle, language switch) moved to `_header.html`, shared by the landing page and the articles;
  on article pages the brand links home. `base.html`: hreflang and `og:title` / `og:description` / `og:type` per page.
- Translator review of the new AM / EN labels (video line, package wording, plan note).

Not deployed yet: waits for Erik's OK on the Russian texts.

## [1.6.0] - 2026-12-18

### Added
- **Reviews skeleton** (LND-24): `Review` model seeded from `reviews.items` in JSON, a reviews section (cards with quote and
  first name) between «Who teaches» and «Format and prices», tests (hidden while empty, escaped text, name + text
  required). The list is empty, so nothing shows. Rule in `site.md`: only real reviews, with the student's consent,
  first name only — never invented.

## [1.5.0] - 2026-12-18

### Added
- **Schedule and payment** (LND-22): a short list next to the prices («When:», «Payment:») and a FAQ question built from
  the same data (`prices.schedule`); each line only when it has a value, nothing when both are empty (now → hidden).
  Waits for Erik's schedule and payment methods.

## [1.4.0] - 2026-12-18

### Added
- **Video example link** (LND-21) in «Who teaches»: a short line and a link button, shown only when `about.video.url` is an
  `https://` link; no iframe and no third-party script, so the CSP and Lighthouse stay unchanged (tested). Empty now →
  hidden; waits for Erik's video link.

## [1.3.0] - 2026-12-18

### Added
- **«What you will have at the end» block** (LND-20) in «What you will learn»: a list, shown only when `learn.result.items`
  is not empty; empty now → hidden. A test allows items only once `docs/facts.md` states the final project (Erik's «yes»
  still missing, so `facts.md` is unchanged).

## [1.2.0] - 2026-12-18

### Added
- **Discount package card** (LND-19) in «Format and prices»: lessons in the package, one-to-one price and group price per
  person (numbers in JSON, `amd` filter), plus «instead of …» computed from the single-lesson prices. Shown only with data;
  empty now → hidden. `docs/ad.md` says how to add the package line; a test checks JSON = ad (both empty now).
  Waits for Erik's numbers; then the list.am ad (Erik) and `docs/posts.md` change too.

## [1.1.0] - 2026-12-18

### Added
- **Study plan block** (LND-18) in «What you will learn»: per stage (manual; automation + AI) about how many lessons and the
  approximate cost at the ad's prices (one-to-one and group, computed from the price rows, `amd` filter), with a note that it
  is a rough plan — no job or deadline promises. Shown only when `learn.plan.count` has numbers (same in all three
  languages); empty now → hidden. Waits for Erik's numbers.
- Tests can render the landing page with changed texts or rows (`render` fixture, `render_landing` in `views.py`), so
  every optional block is tested both shown and hidden (`tests/test_blocks.py`, 53 tests). `h4` joins the heading scale.

## [1.0.3] - 2026-12-18

### Changed
- **Armenian hero heading** (Erik's choice from a native speaker's variants): «Ցանկանո՞ւմ եք դառնալ QA մասնագետ, բայց
  չգիտեք՝ ինչից սկսել։» — same meaning as the RU / EN headings. Also the first line of the Armenian post (`docs/posts.md`).

## [1.0.2] - 2026-12-18

### Security
- **No spoofed mail from `@qabasics.com`** (LND-17): Erik added TXT `v=spf1 -all` and `_dmarc`
  `v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s;` in Cloudflare DNS; checked via Cloudflare and Google DNS.

### Changed
- LND-16: Search Console verified, sitemap submitted (full URL), indexing requested for the three language pages.

## [1.0.1] - 2026-12-18

### Changed
- Deploy rule, DNS-cache trap: the home router also cached "no such domain" from the pre-purchase check — Chrome failed
  (`DNS_PROBE_FINISHED_NXDOMAIN`) while Firefox (own secure DNS) worked; public DNS (Cloudflare, Google) already
  resolved it. Fix: Chrome secure DNS → Cloudflare + clear Chrome's host cache, or wait / restart the router.

## [1.0.0] - 2026-12-18

### Added
- **Version 1.0 — https://qabasics.com is live** in Armenian, Russian and English. Erik attached the domain to the Pages
  project (`CNAME @ → qabasics.pages.dev`, proxied) and added the `www` redirect (proxied `A www 192.0.2.1` + Redirect Rule
  `http*://www.*` → `https://${2}`, 301, query string kept). Checked live: `/hy/`, `/ru/`, `/en/`, sitemap, robots and
  OG image 200; unknown URL 404; `http://` and `www` → 301 to `https://qabasics.com/…`; CSP, HSTS, nosniff,
  `X-Frame-Options` present; canonical = own domain; only `qabasics.pages.dev` sends `noindex`.
- Card LND-17: SPF `-all` + DMARC `reject` so nobody can send mail "from" `@qabasics.com`.

### Changed
- LND-16 (Search Console, posts) moved to To do — it can start now. Deploy rule and skill describe the live domain setup
  and the DNS-cache trap (a domain checked before purchase stays "not found" locally for a while).

## [0.17.0] - 2026-12-18

### Changed
- **Own domain** (LND-0): Erik bought `qabasics.com` (Cloudflare Registrar). `SITE_URL` is now `https://qabasics.com`, so
  canonical, hreflang, sitemap, robots and OG links point to it; `qabasics.pages.dev` answers `X-Robots-Tag: noindex`
  (no duplicate in search). Deployed; the domain is being attached to the Pages project.

### Added
- Test: only the `pages.dev` copy carries `noindex`, never the real site (42 tests).

## [0.16.3] - 2026-12-18

### Changed
- Social posts (`docs/posts.md`) approved by Erik; LND-16 states the order: domain → `SITE_URL` switch and deploy →
  Search Console (Add property → Domain → TXT record in Cloudflare DNS → sitemap → request indexing).

## [0.16.2] - 2026-12-18

### Added
- **Social post drafts** (LND-16): `docs/posts.md` — one post per language (AM / RU / EN) for Erik's own pages, in the
  text-rule order, wording reused from the approved page texts; each links to its language page on `qabasics.com`.
  Notes: post only after the domain is live, groups only where ads are allowed, never a link in the list.am ad,
  Instagram links go in the profile (attach the language's `og-<lang>.png`). Reviewed against the facts, the ad, the text
  rule and AM / RU / EN parity; fixes: clickable `https://t.me/…` link instead of a bare `@` name, "(not in English)" in
  the EN post as on the page, hashtags per language, non-breaking spaces in prices. Waits for Erik's approval.

### Changed
- LND-16 now lists the steps right after the domain: Google Search Console (Domain property, TXT record in Cloudflare DNS,
  sitemap, request indexing for the three languages), optional Cloudflare Crawler Hints (IndexNow for Bing / Yandex, free),
  Erik publishes the posts. `qabasics.com` rechecked: still free (RDAP 404).

## [0.16.1] - 2026-12-18

### Fixed
- **Theme toggle broken in Chrome** (Erik): after the theme deploy Chrome used its cached old `style.css` (1 h cache,
  fixed file name) with the new HTML, so the button had no styles and the dark palette was missing. CSS and JS are now
  linked as `file?v=<content hash>` (`url_defaults` in the app factory) and cached for a year as immutable; HTML still
  revalidates, so a new page always loads its own CSS. Other static files 1 day; fonts unchanged.
- Theme icons have `width` / `height` in the HTML, so the button keeps its size even without CSS.
- Test: every CSS / JS link carries the hash of the file it points to (41 tests). Deployed and checked live.

## [0.16.0] - 2026-12-18

### Added
- **Sign-up contacts** (Erik's request): the «Sign up» block has one big button per way — call (main, `tel:`),
  Telegram, email (`mailto:`) and the list.am ad — with the value shown next to the label; text in AM / RU / EN.
  Single source: `app/content/contact.json`. Deployed to https://qabasics.pages.dev/.
- Tests: the pages link exactly the published phone, Telegram and email and nothing else (no WhatsApp / Viber / SMS);
  any other phone or email is still caught (40 tests).

### Changed
- **Rule 9** (Erik, 2026-12-18): Erik's phone, Telegram and email may be published; they are the only allowed personal
  contacts. `checks.py` (site scan and git pre-commit) and the tests allow exactly the values in `contact.json` and fail
  on any other. CLAUDE.md, `site.md`, `writing.md`, `docs/facts.md`, agent `site-reviewer`, README updated; decision of
  LND-7 ("list.am only") replaced.

## [0.15.0] - 2026-12-18

### Added
- **Light and dark theme** (Erik's request): dark palette in the same design (near-black background, lighter green accent;
  every text/background pair ≥ 6.9:1), toggle button with moon / sun icon in the header (44 px, `aria-pressed`,
  label in AM / RU / EN), choice kept in `localStorage`, otherwise the system setting (live on system change).
  `static/theme.js` runs in `<head>` before the first paint, so there is no flash of the wrong theme; without JS the
  page stays light and the button is hidden. Two `theme-color` metas (light / dark).
- Tests: toggle markup per language, `theme.js` loaded before paint, the dark palette covers every colour (39 tests).
  Lighthouse mobile still 100 × 4; deployed to https://qabasics.pages.dev/.

## [0.14.0] - 2026-12-18

### Added
- **Site is live: https://qabasics.pages.dev/** (LND-11) — first deploys by direct upload with wrangler 4.176.
  Live check: `/`, `/hy/`, `/ru/`, `/en/` 200; all `_headers` rules applied (CSP, nosniff, frame, referrer, permissions,
  COOP, HSTS; fonts 1 year immutable, other static 1 h, HTML revalidate); Lighthouse mobile on the live pages
  **100 / 100 / 100 / 100** in all three languages, LCP 0.9 s.
- Contact button (LND-7): `AD_URL` = Erik's list.am ad (tracking parameter dropped); it opens the ad in the page's
  language (`/item/…`, `/ru/item/…`, `/en/item/…`) — tested.
- `404.html` in three languages with `noindex` (route + Flask error handler): unknown URLs now answer 404 instead of
  the home page with 200 (Pages' SPA fallback).

### Fixed
- CSP: `connect-src 'self'` restored — without it Lighthouse could not read `/robots.txt` (SEO 92 → 100).
- Generated `robots.txt`, `sitemap.xml`, `_headers` end with a newline (Jinja dropped it). 35 tests.

## [0.13.2] - 2026-12-18

### Changed
- Page texts **approved by Erik** (AM / RU / EN, incl. FAQ 2 "a computer with internet" and FAQ 5 "we decide if the lessons
  suit you"); status lines in `docs/content.<lang>.md` updated.
- Cloudflare Pages project `qabasics` created (classic Pages, `qabasics.pages.dev`). First deploy stopped: wrangler's
  OAuth token expired; waits for Erik's `wrangler login` (LND-11). Skill `deploy` notes the `--force` trap and token expiry.

## [0.13.1] - 2026-12-18

### Decisions
- **No link from the list.am ad to the site:** list.am Posting Rules forbid links from an ad to other websites and block
  accounts that break them (https://www.list.am/en/help/30, checked 2026-12-18). Card LND-12 dropped; the site links to
  the ad instead, and traffic comes from search and Erik's own posts (new card LND-16). Goal for 1.0 updated.
- LND-11 (first deploy) waits for Erik's approval of the texts (rule 12); wrangler is logged in, token lacks some scopes.

## [0.13.0] - 2026-12-18

### Added
- Review and Lighthouse (LND-10). `site-reviewer`: **OK to deploy** (no personal data, CSP matches the page, claims match
  facts and the ad, AM/RU/EN parity, contrast ≥ 6:1, tap targets ≥ 44 px). Lighthouse 13.9 mobile, local build:
  **100 / 100 / 100 / 100** (performance, accessibility, best practices, SEO) on `/hy/`, `/ru/`, `/en/` and `/`.
- `contact.find` (AM/RU/EN): while `AD_URL` is empty, the contact block names the ad's list.am title, so a visitor
  from search is never at a dead end.
- Test: `theme-color`, `favicon.svg` and `scripts/og.py` use the same colour as `--accent` (32 tests).

### Fixed
- Wrong beginner glosses: smoke = quick check that the main things work, regression = nothing old broke after changes
  (was "a quick and a full re-check"), in all three languages.
- "About": "the tools I use in my testing work" implied a current job → "the tools I used on real projects".
- More glosses for beginners: DevTools, Jira / TestRail (tasks and test cases), GitHub Actions (automatic runs).
- `pick-lang.js`: Armenian or Russian anywhere in `navigator.languages` wins over a first `en-US` (lessons are not in English).
- `switch-lang.js`: plain loop instead of `findLast` (older Safari / Android WebView).
- FAQ "+ / −" icons have empty alt text for screen readers; CSP drops unused `connect-src` / `manifest-src`.

## [0.12.0] - 2026-12-18

### Added
- SEO and sharing preview (LND-9): per-language title and description (≤ 70 / ≤ 160 chars, tested); Open Graph
  (type, site name, title, description, URL, image 1200×630 + alt, locale + alternates) and `twitter:card` in `base.html`,
  so `/` has a preview too; `favicon.svg` (white check mark on the green accent) and `theme-color`.
- `scripts/og.py` (stdlib + headless Chrome / Edge): renders `app/static/og/og-<lang>.png` (≈ 39 KB each) from `meta.og`
  in the look of `docs/assets/og-source.png`, with the site fonts as data URIs.
- Tests: preview tag and a real 1200×630 PNG for every language, favicon present, snippet lengths (31 tests).

### Decisions
- PNG only for previews (no WebP): every link scraper reads PNG. The 4:3 source image is not cropped; the card is
  re-composed at 1.91:1 in the same design.

## [0.11.0] - 2026-12-18

### Added
- Root files generated by the app and frozen by `build.py` (LND-8): `_headers` (CSP `default-src 'none'` with `'self'`
  for scripts, styles, fonts, images; `nosniff`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, COOP, HSTS;
  1 h cache for `/static/*`, 1 year immutable for fonts with `! Cache-Control` detach first — Pages joins duplicate
  headers; `noindex` on `qabasics.pages.dev` once the own domain is live), `robots.txt`, `sitemap.xml` (three languages
  with `hreflang` alternates), all built from `SITE_URL`.
- `tests/test_headers.py`: required headers present, CSP without `unsafe-*`, no line over the Pages 2 000-char limit,
  no conflicting `Cache-Control`, no inline script / style / handler in any page, robots and sitemap URLs (27 tests).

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
