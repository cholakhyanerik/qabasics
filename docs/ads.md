# Ads: Reels and Stories (LND-27, LND-28, LND-29)

Status: **texts approved, launch postponed (Erik, 2026-12-19)**: Reel 1, Reel 2, the Story and the TikTok ending, exactly as below.
**Story posted 2026-12-20** (Erik): `docs/assets/story-hy.png` as an ordinary, unpaid Instagram Story, link sticker
→ https://qabasics.com/hy/; the same day as a **TikTok Story** with TikTok's Link sticker (it works on Erik's account).
Result (Cloudflare Web Analytics, read 2027-01-01): about 20 visits or fewer from Instagram on 2026-12-20, none seen from TikTok (1-in-10 sample:
a few visits can be missing). Views and sticker taps in the apps: unknown.
The Reels: launch still postponed.
Reviewed 2026-12-19 by the `site-reviewer` and `translator` agents; what they changed in Erik's texts: CHANGELOG 1.14.1.
Erik's last edits the same day: the Story's stage line split in two, the TikTok ending added (CHANGELOG 1.14.2).
Erik's edit 2026-12-20: «Առաջին 30 րոպեն՝ անվճար» removed from the Story (picture); the Reels keep it (CHANGELOG 1.15.1). Then «Շտապե՛ք, տեղերը սահմանափակ են» added under
the price (Erik's words; emphasis mark and comma as on the site; groups are 2–4 people, so places are limited; CHANGELOG 1.15.2). Title «QA դասեր՝ զրոյից, օնլայն» → «QA-ի առցանց դասընթաց» (Erik, CHANGELOG 1.15.3).

## Erik's decision (2026-12-19)

- **Posts on hold:** nothing goes to LinkedIn or Telegram for now; the texts stay in `docs/posts.md`. (Changed the same
  day: Erik published one short Armenian LinkedIn post — `docs/posts.md` «Published»; the full posts stay on hold.)
- **Promotion = photo and video ads: Reels and Stories.**
- **Instagram (Meta), paid** (LND-27): Reels and Stories, launched by boosting from the app or in Ads Manager. Goal
  «Messages»: requests arrive in Instagram Direct (a boost in the app: «More messages»; in Ads Manager the objective is
  Engagement, with messages to Instagram). **No Meta pixel on the site:** rule 3 (no third-party scripts) stays.
- **TikTok, free posts only** (LND-28): the same clips. Paid ads are not available: TikTok's help (updated November 2025)
  does not list Armenia among the countries where an advertiser can create an ad account on their own. Never register an
  ad account for another country.
- **Google Ads (search), second step** (LND-29): first the free Keyword Planner. Are there searches like «QA դասընթաց»,
  «QA դասեր», «курсы тестировщика Ереван»? Hardly any → no Google Ads. Targeting: Armenia, language «All languages»
  (Armenian is not among Google Ads' targeting languages). **No Google tag on the site** (rule 3).
- **Where a student came from:** Erik asks in the free 30 minutes; Cloudflare Web Analytics shows visits to the site by referer.

## Rules for every ad text

- **Order** (`.claude/rules/writing.md`): why watch, from the first second → what you get → what problem it solves →
  price and contact.
- **Lessons, not months:** 16 / 24 lessons (`learn.plan.count` in `app/content/hy.json`), never months: the number is true
  at any pace.
- **Errors only on our own pages:** show a bug on our own test page or on a training site made for testing practice, never
  on somebody else's real website.
- **Truth first:** facts only from `docs/facts.md`, topics and prices only from `docs/ad.md`. «3 000 դրամից» = the cheapest
  single lesson in the ad (group, per person; one-to-one is 5 000). In the 8-lesson group package a lesson comes to
  2 700, so «from 3 000» never promises less than the ad gives. `tests/test_ads.py` fails when a price or a lesson count
  here stops matching.
- Prices use a non-breaking space (`3 000`), like `docs/posts.md`: copy the text as is.

## Reel 1: Erik on camera, 15–20 s

```
0–2 s:   Ցանկանո՞ւմ եք դառնալ QA մասնագետ, բայց չգիտեք՝ ինչից սկսել։
2–8 s:   Կսովորեցնեմ թեստավորել կայքեր զրոյից՝ օնլայն։ IT-ում փորձ պետք չէ։
8–14 s:  16 դաս՝ չեկ-լիստեր, թեստ-քեյսեր, բագ-ռեպորտներ, API և SQL։
14–18 s: Առաջին 30 րոպեն՝ անվճար։ Գրեք Direct-ով։
On-screen text: Դասը՝ 3 000 դրամից
```

## Reel 2: screen recording with voice, 20 s

```
0–2 s:   Այս կոճակը չի աշխատում։ Ինչո՞ւ։
2–12 s:  (screen: DevTools → Network → response 500) Թեստավորողը բացում է DevTools-ը և Network ներդիրում տեսնում է սխալ 500՝ խնդիրը սերվերում է։
12–17 s: Սա սովորում ենք ձեռքով թեստավորման դասերին։ Զրոյից, օնլայն։
17–20 s: Առաջին 30 րոպեն՝ անվճար։ Գրեք Direct-ով։
On-screen text (17–20 s): Դասը՝ 3 000 դրամից
```

## Story: one frame, the picture `docs/assets/story-hy.png` (or a photo)

```
QA-ի առցանց դասընթաց
Manual թեստավորում՝ 16 դաս
Ավտոմատացում և AI՝ 24 դաս
Դասը՝ 3 000 դրամից · Շտապե՛ք, տեղերը սահմանափակ են
[link sticker → https://qabasics.com/hy/]
```

## TikTok ending for Reel 1 and Reel 2 (LND-28)

TikTok has no Instagram Direct. On TikTok the last line of each Reel (Reel 1: 14–18 s, Reel 2: 17–20 s) and its on-screen
text are these; everything before them stays the same. Telegram = Erik's published contact (`app/content/contact.json`,
rule 9).

```
Voice:          Առաջին 30 րոպեն՝ անվճար։ Գրեք Telegram-ով։
On-screen text: Telegram՝ @cholakhyanerik · Դասը՝ 3 000 դրամից
```

## Filming and launch notes

- **Format:** vertical 9:16 (1080×1920) for Reels and the Story. **Story picture: `docs/assets/story-hy.png`** (LND-30,
  2026-12-20), rendered from the Story block above by `uv run scripts/og.py story` (re-run after changing the block; a test
  checks that every line is on the frame). The empty spot under the green arrow (y ≈ 1520–1670) is for the link sticker.
- **Posting the Story with the link** (Instagram app; the whole picture cannot be a link, only the sticker is tappable):
  Story → pick `story-hy.png` from the gallery → sticker icon (square smiley, top) → **Link** → paste
  `https://qabasics.com/hy/` → Done → drag the sticker under the arrow; tap it to switch its colours → **Your story**.
  Any account can add a link sticker (no follower minimum); one link per Story. Without custom text the sticker shows the
  domain (QABASICS.COM); a custom sticker text is new ad text → Erik approves it first. Stories last 24 h: add it to a
  Highlight to keep it on the profile. Taps: Story Insights → link / sticker taps, only on a professional (Business or
  Creator) account — a personal account has no Insights, only the viewers list; read them while the Story is live;
  visits: Cloudflare Web Analytics, referer `instagram.com` / `l.instagram.com`.
- **Subtitles:** put the spoken lines on screen too; many people watch without sound. Keep text away from the top and
  bottom edges, where Instagram's buttons and caption cover the frame.
- **Reel 2:** the 500 response in Network must be real, from our own test page (LND-31) or a training site made for
  testing practice; never edited in afterwards.
- **Nothing private in the frame:** record the screen in a clean browser profile (no bookmarks bar, other tabs, logged-in
  accounts or notifications); in Reel 1, no documents, addresses or other screens behind Erik.
- **Test week** (LND-27): each Reel 1 500–2 000 AMD a day for 7 days = 10 500–14 000 AMD per Reel, 21 000–28 000 AMD for
  both. The budget goes to the two Reels only (Meta may also show them in the Stories placement); the Story frame goes
  out as an ordinary, unpaid story with the link sticker. After the week, keep the Reel with the cheapest request
  (Meta's «Cost per messaging conversation started»).
- **TikTok links** (checked 2026-12-20, blogs and news; TikTok's own help not found): links in captions, comments and
  ordinary posts are plain text, never tappable. Tappable: (1) the **Link sticker in TikTok Stories** (rolled out from
  2025, maybe not on every account yet — look for «Link» in the Story's sticker tray); the Story picture fits a TikTok
  Story as is (the arrow points at the sticker). Upload the clean `story-hy.png`, never a Story saved from Instagram:
  its sticker is only pixels there, not a link (Erik's first try, 2026-12-20). (2) The bio's **Website** field: a personal account needs 1,000+
  followers; a Business account may skip that, depending on the region (switching is Erik's decision; Business accounts
  get only the commercial music library). Without them: `qabasics.com` as text in the bio, the Telegram ending above.
- **TikTok** (LND-28): «Direct» is Instagram's word, so the TikTok versions end with Telegram (section above; Erik,
  2026-12-19). Film that last line once more, or swap only the end of the clip.

## Google Ads: search (LND-29, only after Keyword Planner)

Nothing here yet. Claude writes the keywords and ad texts (AM / RU) only if Keyword Planner shows enough searches.
Seed keywords (location Armenia, language «All languages»): Erik's «QA դասընթաց», «QA դասեր», «курсы тестировщика Ереван»,
plus «QA դասընթացներ», «QA դասընթացներ Երևանում», «թեստավորման դասընթաց», «QA կուրսեր», «курсы QA»,
«курсы тестировщика с нуля», «QA course Yerevan» and Armenian typed in Latin letters, e.g. «qa dasyntacner»,
«testavorman dasyntac» (guesses to test, not facts).
