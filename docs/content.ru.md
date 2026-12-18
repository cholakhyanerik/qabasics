# Page texts — Russian (source language)

Source for `app/content/ru.json` (LND-13); Armenian and English mirror it section by section (LND-2).
Order follows the texts rule (`.claude/rules/writing.md`): why read → what you get → what problem it solves → format, prices, contact.
Facts only from `docs/facts.md`, topics and prices only from `docs/ad.md`. Keys in backticks become JSON keys.
Status: **approved by Erik 2026-12-18** (incl. FAQ 2 and 5); reviewed by `site-reviewer`. Changes need Erik's approval again.

## 1. Hero — `hero`

- `hero.title`: Хотите в QA, но не знаете, с чего начать?
- `hero.lead`: Научу тестировать сайты и веб-приложения с нуля — онлайн, на армянском или русском.
  Сначала ручное тестирование, потом автоматизация и AI.
- `hero.cta`: Записаться на бесплатное знакомство
- `hero.note`: Первые 30 минут бесплатно

## 2. Что вы получите — `learn`

- `learn.title`: Что вы будете уметь
- `learn.manual.title`: Ручное тестирование с нуля
- `learn.manual.items`:
  - понимать, что делает тестировщик: виды тестирования, smoke (быстро проверить, что главное работает) и регресс (проверить, что после изменений не сломалось старое)
  - придумывать проверки с помощью тест-дизайна: классы эквивалентности, граничные значения
  - писать чек-листы и тест-кейсы
  - писать баг-репорты: шаги, severity и priority (насколько баг серьёзный и срочный), скриншоты
  - находить ошибки в DevTools (инструменты разработчика в браузере): Console и запросы в Network
  - тестировать API (как сайт обменивается данными с сервером) и делать простые проверки в Postman
  - писать простые запросы на SQL (язык для работы с базой данных): SELECT, WHERE, ORDER BY, JOIN, COUNT и GROUP BY — и проверять данные в базе после действий на сайте (LND-23, approved by Erik 2026-12-18)
  - вести задачи и тест-кейсы в Jira и TestRail, работать в команде по Scrum
- `learn.auto.title`: Автоматизация и AI — после основ
- `learn.auto.items`:
  - понимать, зачем нужны автотесты и что стоит автоматизировать, а что нет
  - пользоваться AI в работе тестировщика: тест-кейсы, тестовые данные, разбор упавших тестов
  - писать автотесты на Python + Pytest + Selenium с помощью AI (Claude Code, Cursor)
  - проверять и чинить код, который написал AI
  - понимать, как устроен фреймворк автотестов: Page Object Model
  - писать API-автотесты
  - запускать тесты автоматически в GitHub Actions и читать отчёты Allure
- `learn.plan` — shown when `count` has numbers (LND-18, Erik 2026-12-18; exact numbers and texts approved by Erik 2026-12-19):
  - `learn.plan.title`: Сколько занятий понадобится
  - `learn.plan.pace`: Темп: 2 занятия в неделю по 60 минут, 8 в месяц.
  - `learn.plan.count`: manual 16, auto 24 · `learn.plan.per_month`: 8 → one card per stage (exact, computed in the template:
    months = count ÷ per_month, must divide evenly — tested; a month = per_month × the lesson price, the total = count × the
    lesson price, single-lesson prices from the ad, not the package, so a month × months = the total):
    «Занятий: 16 · Срок: 2 месяца · Индивидуально: 40 000 драм в месяц, всего 80 000 драм · В группе: 24 000 драм в месяц
    с человека, всего 48 000 драм»;
    «Занятий: 24 · Срок: 3 месяца · Индивидуально: 40 000 драм в месяц, всего 120 000 драм · В группе: 24 000 драм в месяц
    с человека, всего 72 000 драм»
  - `learn.plan.months` (the word changes with the number: «1 месяц · 2 месяца · 5 месяцев», 11–14 → «месяцев»):
    one «Срок: {n} месяц» · few «Срок: {n} месяца» · many «Срок: {n} месяцев»
  - `learn.plan.individual`: Индивидуально: {month} в месяц, всего {total} · `learn.plan.group`: В группе: {month} в месяц
    {per}, всего {total} ({month} / {total} = amount + «драм»; {per} = `prices` «с человека»)
  - `learn.plan.note`: Если вам нужен другой темп, обсудим на бесплатных 30 минутах.
  - `learn.plan.package` (only while there is a package; a link to its card): С пакетом из 8 занятий дешевле — смотрите «Пакет со скидкой».
- `learn.interview.title`: Подготовка к собеседованию
- `learn.interview.text`: Разберём, что спрашивают на собеседовании на Junior QA и Junior QA Automation.
- `learn.result` — shown while `items` is not empty (LND-20, Erik 2026-12-18; approved by Erik 2026-12-18):
  - `learn.result.title`: Что у вас будет в конце
  - `learn.result.text`: Итоговый проект, который можно показать на собеседовании:
  - `learn.result.items`: тест-кейсы · баг-репорты · автотесты на GitHub

## 3. Какую проблему это решает — `why`

- `why.title`: Что мешает начать — и как мы это решим
- `why.items`:
  - **Понятный путь.** Не нужно гадать, что учить и в каком порядке: сначала основы, потом автоматизация.
  - **Код не страшен.** Код пишем вместе с AI, а я учу его читать, проверять и чинить.
  - **Опыт не нужен.** Начинаем с нуля и объясняем простыми словами.

## 4. Кто ведёт — `about`

- `about.title`: Кто ведёт занятия
- `about.text`: Я QA-инженер, в тестировании больше 5 лет: веб-приложения и API, ручное тестирование и автоматизация
  на Python, Pytest и Selenium с помощью AI (Claude Code, Cursor). Учу на тех же инструментах, с которыми работал на реальных проектах.

## 5. Формат и цены — `prices`

- `prices.title`: Формат и цены
- `prices.individual`: Индивидуальное занятие — 60 минут, 5 000 драм
- `prices.group`: Групповое занятие (2–4 человека) — 60 минут, 3 000 драм с человека
- `prices.package` — card shown while the package has numbers (LND-19, Erik 2026-12-18; approved by Erik 2026-12-18; exact «one month» approved 2026-12-19):
  «Пакет со скидкой · Занятий в пакете: 8 · Один месяц при 2 занятиях в неделю. · 36 000 драм индивидуально, за весь пакет
  (вместо 40 000 драм) · 21 600 драм в группе, с человека за весь пакет (вместо 24 000 драм)»
- `prices.free`: Первые 30 минут бесплатно — для знакомства
- `prices.format`: Онлайн
- `prices.language`: Язык — армянский или русский
- `prices.schedule` — two lines under the prices and one FAQ question, shown while `when` / `pay` are filled (LND-22, Erik 2026-12-18; approved by Erik 2026-12-18):
  - `when_label` + `when`: Когда занятия: время выбираем вместе с вами.
  - `pay_label` + `pay`: Оплата: банковским переводом на счёт моего ИП. Реквизиты дам лично после записи.
  - `faq_q` (answer = the two lines): Когда проходят занятия и как их оплатить?

## 6. Вопросы — `faq`

- `faq.title`: Частые вопросы
1. `faq.1.q`: Нужен ли опыт в IT?
   `faq.1.a`: Нет. Начинаем с нуля: что делает тестировщик и как проверять сайт.
2. `faq.2.q`: Что нужно для занятий?
   `faq.2.a`: Компьютер с интернетом. С телефона тестировать сайты и писать автотесты неудобно.
3. `faq.3.q`: Как вы пишете автотесты?
   `faq.3.a`: С помощью AI — Claude Code и Cursor — и так же учу вас. Главное, что вы освоите:
   понимать код, который написал AI, проверять его и исправлять.
4. `faq.4.q`: Гарантируете работу после занятий?
   `faq.4.a`: Нет, этого честно не может обещать никто. Я научу основам и подготовлю к собеседованию на Junior QA,
   а дальше многое зависит от вашей практики.
5. `faq.5.q`: Что будет на бесплатных 30 минутах?
   `faq.5.a`: Познакомимся, вы расскажете, с чего начинаете и чего хотите, и решим, подходят ли вам занятия.
6. `faq.6.q`: Индивидуально или в группе?
   `faq.6.a`: Как вам удобнее: индивидуально или в группе 2–4 человека. Цены — в разделе «Формат и цены».

## 7. Связаться — `contact`

- `contact.title`: Записаться
- `contact.text`: Позвоните или напишите в Telegram, на почту или через list.am — договоримся о времени бесплатных 30 минут.
- `contact.call` / `contact.telegram` / `contact.email`: Позвонить / Написать в Telegram / Написать на почту (values from `app/content/contact.json`)
- `contact.find` (shown while there is no ad link): Найдите его на list.am по названию «Уроки QA: manual, automation, AI».
- `contact.cta`: Объявление на list.am
- `footer.text`: Онлайн-уроки QA: ручное тестирование, автоматизация и AI.

## Notes for Erik (not on the page)

- Prices are numbers in JSON (`"amd": 5000`); the template filter `amd` adds a non-breaking space so they never wrap.
