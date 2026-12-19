# Posts about the site — for Erik's own social pages (LND-16)

The list.am ad may not link to the site (Posting Rules), so people find it through search and these posts.
Status: **one short Armenian post published on LinkedIn on 2026-12-19** (Erik changed his mind the same day; «Published»
below, no prices). **The full posts (AM / RU / EN) stay on hold:** ready here, and the price test still checks them.
Reels / Stories ads wait for Erik's videos and image (`docs/ads.md`, LND-27, LND-28).
The full posts were approved by Erik 2026-12-18; when the hold ends, he posts them himself. The package lines (LND-19) and
the SQL line (LND-23) were approved by Erik on 2026-12-18 too. Wording reuses the approved page texts
(`docs/content.<lang>.md`); facts only from `docs/facts.md`, topics and prices only from `docs/ad.md` — change them together.

## Published

Every post that went out, with its exact text (one `### <date> · <network> · <lang>` entry each, newest first).
`tests/test_content.py`: each entry links to its own language page; a short post may leave prices out, and any price it
names must be one from the ad.

### 2026-12-19 · LinkedIn · hy

- **Where:** Erik's own LinkedIn page, posted by Erik. **Language:** Armenian. **Link:** https://qabasics.com/hy/
- **No prices** on purpose: the page has them. The first two lines are Reel 1's (`docs/ads.md`, 0–8 s).
- **Visits from it:** LND-16 (Cloudflare Web Analytics, from ~2026-12-26).
- Exact text, hashtags included:

```
Ցանկանո՞ւմ եք դառնալ QA մասնագետ, բայց չգիտեք՝ ինչից սկսել։
Կսովորեցնեմ թեստավորել կայքեր զրոյից՝ օնլայն։ IT-ում փորձ պետք չէ։

Մանրամասներ և գրանցում՝ https://qabasics.com/hy/

#թեստավորում #թեստավորող #QAդասեր #դասընթաց #օնլայնդասեր #ուսուցում #կրթություն #ավտոմատացում #ITՀայաստան #Երևան #Հայաստան
#тестирование #тестировщик #QAинженер #обучениеQA #курсытестировщика #ручноетестирование #автотесты #автоматизациятестирования #ITсНуля #Ереван #Армения #онлайнобучение
#QA #QAEngineer #SoftwareTesting #ManualTesting #TestAutomation #Selenium #Python #Pytest #Postman #SQL #AI #LearnQA #TechCareer #OnlineLearning #Yerevan #Armenia
```

## How to post

- **Only after `qabasics.com` is live** (LND-0). Each post links to its own language page, so the preview picture and the
  page match the post.
- **Where:** Erik's own pages (Facebook, Instagram, LinkedIn, Telegram). A group — only if its rules allow ads.
  Never a link in the list.am ad.
- **Telegram link:** the posts use `https://t.me/cholakhyanerik` (clickable on Facebook and LinkedIn; a bare `@` name is not,
  and on Instagram it points to whoever owns that Instagram name). Inside Telegram itself `@cholakhyanerik` is fine.
- **Instagram:** a post needs a picture → attach `app/static/og/og-<lang>.png` (1200×630 fits Instagram's 1.91:1). Links in
  captions are not clickable → put `https://qabasics.com` in the profile and replace only the site line with
  «Հղումը՝ պրոֆիլում։» / «Ссылка — в профиле.» / "Link in profile."; keep the Telegram line.
- **Hashtags** (optional, LinkedIn / Instagram): AM `#թեստավորում`, RU `#тестирование`, EN `#SoftwareTesting`, plus `#QA #Yerevan`.
  The LinkedIn post of 2026-12-19 used Erik's longer set in all three languages (see «Published»).
- Prices use a non-breaking space (`5 000`), so the number never wraps in a narrow feed — copy the text as is.

## On hold: the full posts

The three posts below (Armenian, Russian, English) are not published yet: on hold since 2026-12-19.

## Armenian

```
Ցանկանո՞ւմ եք դառնալ QA մասնագետ, բայց չգիտեք՝ ինչից սկսել։

Կսովորեցնեմ թեստավորել կայքեր և վեբ հավելվածներ՝ զրոյից, օնլայն։ Նախ՝ ձեռքով (manual) թեստավորում, հետո՝ ավտոմատացում և AI։

Ինչ կկարողանաք անել
• գրել չեկ-լիստեր, թեստ-քեյսեր և բագ-ռեպորտներ
• գտնել սխալներ DevTools-ում (բրաուզերի մշակողի գործիքներ)
• թեստավորել API (ինչպես է կայքը տվյալներ փոխանակում սերվերի հետ) և պարզ ստուգումներ անել Postman-ում
• գրել պարզ SQL հարցումներ (տվյալների բազայի հետ աշխատելու լեզու) և ստուգել տվյալները բազայում
• վարել առաջադրանքներ և թեստ-քեյսեր Jira-ում և TestRail-ում
• AI-ի օգնությամբ (Claude Code, Cursor) գրել ավտոթեստեր՝ Python + Pytest + Selenium, և ստուգել AI-ի գրած կոդը
• իմանալ, թե ինչ են հարցնում Junior QA և Junior QA Automation հարցազրույցներում

IT-ում փորձ պետք չէ։ Սկսում ենք զրոյից և բացատրում պարզ բառերով։
Կոդը վախենալու չէ։ Այն գրում ենք AI-ի հետ միասին, իսկ ես սովորեցնում եմ այն կարդալ, ստուգել և ուղղել։

Ես QA ինժեներ եմ, թեստավորման 5-ից ավելի տարվա փորձով։

Անհատական դաս՝ 60 րոպե, 5 000 դրամ։
Խմբային դաս (2–4 հոգի)՝ 60 րոպե, 3 000 դրամ մեկ հոգու համար։
8 անհատական դասի փաթեթ՝ 36 000 դրամ (40 000-ի փոխարեն)։
8 խմբային դասի փաթեթ՝ 21 600 դրամ մեկ հոգու համար (24 000-ի փոխարեն)։
Առաջին 30 րոպեն՝ անվճար, ծանոթության համար։
Լեզուն՝ հայերեն կամ ռուսերեն։

Մանրամասներ և գրանցում՝ https://qabasics.com/hy/
Կամ գրեք Telegram-ով՝ https://t.me/cholakhyanerik
```

## Russian

```
Хотите в QA, но не знаете, с чего начать?

Научу тестировать сайты и веб-приложения с нуля, онлайн. Сначала ручное тестирование, потом автоматизация и AI.

Что вы будете уметь:
• писать чек-листы, тест-кейсы и баг-репорты
• находить ошибки в DevTools (инструменты разработчика в браузере)
• тестировать API (как сайт обменивается данными с сервером) и делать простые проверки в Postman
• писать простые запросы на SQL (язык для работы с базой данных) и проверять данные в базе
• вести задачи и тест-кейсы в Jira и TestRail
• писать автотесты на Python + Pytest + Selenium с помощью AI (Claude Code, Cursor) и проверять код, который написал AI
• знать, что спрашивают на собеседовании на Junior QA и Junior QA Automation

Опыт в IT не нужен: начинаем с нуля и объясняем простыми словами.
Код не страшен: пишем его вместе с AI, а я учу его читать, проверять и чинить.

Я QA-инженер, в тестировании больше 5 лет.

Индивидуальное занятие — 60 минут, 5 000 драм.
Групповое занятие (2–4 человека) — 60 минут, 3 000 драм с человека.
Пакет из 8 индивидуальных занятий — 36 000 драм (вместо 40 000).
Пакет из 8 групповых занятий — 21 600 драм с человека (вместо 24 000).
Первые 30 минут бесплатно, для знакомства.
Язык — армянский или русский.

Подробности и запись: https://qabasics.com/ru/
Или напишите в Telegram: https://t.me/cholakhyanerik
```

## English

```
Want to get into QA but don't know where to start?

I'll teach you to test websites and web apps from zero, online. First manual testing, then automation and AI.

What you will be able to do:
• write checklists, test cases and bug reports
• find errors in DevTools (the browser's developer tools)
• test APIs (how a website exchanges data with its server) and make simple checks in Postman
• write simple SQL queries (the language for working with databases) and check the data in the database
• keep tasks and test cases in Jira and TestRail
• write automated tests in Python + Pytest + Selenium with the help of AI (Claude Code, Cursor), and check the code AI wrote
• know what they ask at Junior QA and Junior QA Automation interviews

No IT experience needed: we start from zero and explain things in simple words.
Code is not scary: we write it together with AI, and I teach you to read, check and fix it.

I'm a QA engineer with more than 5 years in testing.

One-to-one lesson — 60 minutes, 5 000 AMD.
Group lesson (2–4 people) — 60 minutes, 3 000 AMD per person.
Package of 8 one-to-one lessons — 36 000 AMD (instead of 40 000).
Package of 8 group lessons — 21 600 AMD per person (instead of 24 000).
The first 30 minutes are free — to get to know each other.
Lessons are in Armenian or Russian (not in English).

Details and sign-up: https://qabasics.com/en/
Or message me on Telegram: https://t.me/cholakhyanerik
```
