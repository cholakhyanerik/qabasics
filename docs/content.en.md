# Page texts — English

Source for `app/content/en.json` (LND-13); mirrors `docs/content.ru.md` (the source language) section by section (LND-2).
Order follows the texts rule (`.claude/rules/writing.md`): why read → what you get → what problem it solves → format, prices, contact.
Facts only from `docs/facts.md`, topics and prices only from `docs/ad.md`. Keys in backticks become JSON keys.
Status: translated from `content.ru.md` 2026-12-18; not yet reviewed by `site-reviewer`; draft for Erik's approval (only Erik approves the published text, rule 12).

## 1. Hero — `hero`

- `hero.title`: Want to get into QA but don't know where to start?
- `hero.lead`: I'll teach you to test websites and web apps from zero — online, in Armenian or Russian.
  First manual testing, then automation and AI.
- `hero.cta`: Book a free intro session
- `hero.note`: The first 30 minutes are free

## 2. What you get — `learn`

- `learn.title`: What you will be able to do
- `learn.manual.title`: Manual testing from zero
- `learn.manual.items`:
  - understand what a tester does: types of testing, smoke (a quick check that the main things work) and regression (checking that nothing old broke after changes)
  - come up with checks using test design: equivalence classes, boundary values
  - write checklists and test cases
  - write bug reports: steps, severity and priority (how serious and how urgent a bug is), screenshots
  - find errors in DevTools (the browser's developer tools): the Console and requests in Network
  - test APIs (how a website exchanges data with its server) and make simple checks in Postman
  - keep tasks and test cases in Jira and TestRail, work in a Scrum team
- `learn.auto.title`: Automation and AI — after the basics
- `learn.auto.items`:
  - understand why automated tests are needed, and what is worth automating and what is not
  - use AI in a tester's work: test cases, test data, analysing failed tests
  - write automated tests in Python + Pytest + Selenium with the help of AI (Claude Code, Cursor)
  - check and fix code that AI wrote
  - understand how a test automation framework is built: Page Object Model
  - write automated API tests
  - run tests automatically in GitHub Actions and read Allure reports
- `learn.interview.title`: Interview preparation
- `learn.interview.text`: We'll go through what they ask at Junior QA and Junior QA Automation interviews.

## 3. What problem it solves — `why`

- `why.title`: What stops you from starting — and how we fix it
- `why.items`:
  - **A clear path.** No guessing what to learn and in what order: first the basics, then automation.
  - **Code is not scary.** We write code together with AI, and I teach you to read, check and fix it.
  - **No experience needed.** We start from zero and explain things in simple words.

## 4. Who teaches — `about`

- `about.title`: Who teaches the lessons
- `about.text`: I'm a QA engineer with more than 5 years in testing: web apps and APIs, manual testing and automation
  in Python, Pytest and Selenium with the help of AI (Claude Code, Cursor). I teach with the same tools I used on real projects.

## 5. Format and prices — `prices`

- `prices.title`: Format and prices
- `prices.individual`: One-to-one lesson — 60 minutes, 5 000 AMD
- `prices.group`: Group lesson (2–4 people) — 60 minutes, 3 000 AMD per person
- `prices.free`: The first 30 minutes are free — to get to know each other
- `prices.format`: Online
- `prices.language`: Language: Armenian or Russian (lessons are not in English)

## 6. Questions — `faq`

- `faq.title`: Frequently asked questions
1. `faq.1.q`: Do I need IT experience?
   `faq.1.a`: No. We start from zero: what a tester does and how to check a website.
2. `faq.2.q`: What do I need for the lessons?
   `faq.2.a`: A computer with internet. Testing websites and writing automated tests on a phone is not convenient.
3. `faq.3.q`: How do you write automated tests?
   `faq.3.a`: With AI — Claude Code and Cursor — and that is how I teach you too. The main thing you will learn:
   to understand code that AI wrote, check it and fix it.
4. `faq.4.q`: Do you guarantee a job after the lessons?
   `faq.4.a`: No. To be honest, nobody can promise that. I'll teach you the basics and prepare you for a Junior QA interview,
   and after that a lot depends on your own practice.
5. `faq.5.q`: What happens in the free 30 minutes?
   `faq.5.a`: We get to know each other, you tell me where you are starting from and what you want, and we decide if the lessons suit you.
6. `faq.6.q`: One-to-one or in a group?
   `faq.6.a`: Whichever suits you: one-to-one or in a group of 2–4 people. Prices are in "Format and prices".

## 7. Contact — `contact`

- `contact.title`: Sign up
- `contact.text`: Message me through the ad on list.am, and we'll agree on a time for the free 30 minutes.
- `contact.find` (shown while there is no ad link): Find it on list.am by its title: “QA դասեր manual, automation, AI / Уроки QA: manual, automation, AI”.
- `contact.cta`: Open the ad on list.am
- `footer.text`: Online QA lessons: manual testing, automation and AI.

## Notes for Erik (not on the page)

- FAQ 2 ("a computer with internet") and FAQ 5 ("we decide if the lessons suit you") are reasonable assumptions, not in the ad — confirm or change.
- Prices are numbers in JSON (`"amd": 5000`); the template filter `amd` adds a non-breaking space so they never wrap.
- The contact button needs the direct URL of the list.am ad (LND-7).
- `prices.language` adds "(lessons are not in English)" so English-speaking visitors are not misled; the RU and HY lines do not need it.
