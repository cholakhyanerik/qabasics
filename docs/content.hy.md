# Page texts — Armenian (default language)

Source for `app/content/hy.json` (LND-13); mirrors `docs/content.ru.md` (the source language) section by section (LND-2).
Order follows the texts rule (`.claude/rules/writing.md`): why read → what you get → what problem it solves → format, prices, contact.
Facts only from `docs/facts.md`, topics and prices only from `docs/ad.md`. Keys in backticks become JSON keys.
Status: **approved by Erik 2026-12-18** (incl. FAQ 2 and 5); reviewed by `site-reviewer`. Changes need Erik's approval again.
`hero.title` replaced by Erik's choice 2026-12-18 (variant from a native speaker; same meaning as RU / EN).

## 1. Hero — `hero`

- `hero.title`: Ցանկանո՞ւմ եք դառնալ QA մասնագետ, բայց չգիտեք՝ ինչից սկսել։
- `hero.lead`: Կսովորեցնեմ թեստավորել կայքեր և վեբ հավելվածներ՝ զրոյից, օնլայն, հայերեն կամ ռուսերեն։
  Նախ՝ ձեռքով (manual) թեստավորում, հետո՝ ավտոմատացում և AI։
- `hero.cta`: Գրանցվել անվճար ծանոթության
- `hero.note`: Առաջին 30 րոպեն՝ անվճար

## 2. Ինչ կստանաք — `learn`

- `learn.title`: Ինչ կկարողանաք անել
- `learn.manual.title`: Manual թեստավորում՝ զրոյից
- `learn.manual.items`:
  - հասկանալ, թե ինչ է անում թեստավորողը՝ թեստավորման տեսակները, smoke (արագ ստուգել, որ գլխավորն աշխատում է) և regression (ստուգել, որ փոփոխություններից հետո հինը չի կոտրվել)
  - թեստ-դիզայնի օգնությամբ մտածել ստուգումներ՝ համարժեքության դասեր (equivalence classes), սահմանային արժեքներ
  - գրել չեկ-լիստեր և թեստ-քեյսեր
  - գրել բագ-ռեպորտներ՝ քայլեր, severity և priority (որքան լուրջ և հրատապ է բագը), սքրինշոթեր
  - գտնել սխալներ DevTools-ում (բրաուզերի մշակողի գործիքներ)՝ Console-ում և Network-ի հարցումներում
  - թեստավորել API (ինչպես է կայքը տվյալներ փոխանակում սերվերի հետ) և պարզ ստուգումներ անել Postman-ում
  - գրել պարզ SQL հարցումներ (տվյալների բազայի հետ աշխատելու լեզու)՝ SELECT, WHERE, ORDER BY, JOIN, COUNT և GROUP BY, և ստուգել տվյալները բազայում՝ կայքում կատարված գործողություններից հետո (LND-23, approved by Erik 2026-12-18)
  - վարել առաջադրանքներ և թեստ-քեյսեր Jira-ում և TestRail-ում, աշխատել Scrum թիմում
- `learn.auto.title`: Ավտոմատացում և AI՝ հիմունքներից հետո
- `learn.auto.items`:
  - հասկանալ, թե ինչի համար են պետք ավտոթեստերը, ինչն արժե ավտոմատացնել և ինչը՝ ոչ
  - օգտագործել AI-ը թեստավորողի աշխատանքում՝ թեստ-քեյսեր, թեստային տվյալներ, ձախողված թեստերի վերլուծություն
  - AI-ի օգնությամբ (Claude Code, Cursor) գրել ավտոթեստեր՝ Python + Pytest + Selenium
  - ստուգել և ուղղել AI-ի գրած կոդը
  - հասկանալ, թե ինչպես է կառուցված ավտոթեստերի ֆրեյմվորքը՝ Page Object Model
  - գրել API ավտոթեստեր
  - ավտոմատ գործարկել թեստերը GitHub Actions-ում և կարդալ Allure-ի հաշվետվությունները
- `learn.plan` — shown when `count` has numbers (LND-18, Erik 2026-12-18; exact numbers and texts approved by Erik 2026-12-19):
  - `learn.plan.title`: Քանի դաս կպահանջվի
  - `learn.plan.pace`: Տեմպը՝ շաբաթական 2 դաս՝ 60-ական րոպե, ամսական 8 դաս։
  - `learn.plan.count`: manual 16, auto 24 · `learn.plan.per_month`: 8 → one card per stage (exact, computed in the template:
    months = count ÷ per_month, must divide evenly — tested; a month = per_month × the lesson price, the total = count × the
    lesson price, single-lesson prices from the ad, not the package, so a month × months = the total):
    «Դասեր՝ 16 · Տևողությունը՝ 2 ամիս · Անհատական՝ ամսական 40 000 դրամ, ընդամենը՝ 80 000 դրամ · Խմբով՝ ամսական
    24 000 դրամ մեկ հոգու համար, ընդամենը՝ 48 000 դրամ»;
    «Դասեր՝ 24 · Տևողությունը՝ 3 ամիս · Անհատական՝ ամսական 40 000 դրամ, ընդամենը՝ 120 000 դրամ · Խմբով՝ ամսական
    24 000 դրամ մեկ հոգու համար, ընդամենը՝ 72 000 դրամ»
  - `learn.plan.months` (the noun stays singular after any number → one form): other «Տևողությունը՝ {n} ամիս»
  - `learn.plan.individual`: Անհատական՝ ամսական {month}, ընդամենը՝ {total} · `learn.plan.group`: Խմբով՝ ամսական {month}
    {per}, ընդամենը՝ {total} ({month} / {total} = amount + «դրամ»; {per} = `prices` «մեկ հոգու համար»)
  - `learn.plan.note`: Եթե ձեզ այլ տեմպ է պետք, կքննարկենք անվճար 30 րոպեի ընթացքում։
  - `learn.plan.package` (only while there is a package; a link to its card): 8 դասի փաթեթով ավելի էժան է՝ տեսե՛ք «Զեղչված փաթեթ»։
- `learn.interview.title`: Նախապատրաստում հարցազրույցին
- `learn.interview.text`: Կքննարկենք, թե ինչ են հարցնում Junior QA և Junior QA Automation հարցազրույցներում։
- `learn.result` — shown while `items` is not empty (LND-20, Erik 2026-12-18; approved by Erik 2026-12-18):
  - `learn.result.title`: Ինչ կունենաք վերջում
  - `learn.result.text`: Ավարտական նախագիծ, որը կարող եք ցույց տալ հարցազրույցում՝
  - `learn.result.items`: թեստ-քեյսեր · բագ-ռեպորտներ · ավտոթեստեր GitHub-ում

## 3. Ինչ խնդիր է լուծում — `why`

- `why.title`: Ինչն է խանգարում սկսել, և ինչպես դա կլուծենք
- `why.items`:
  - **Հստակ ճանապարհ։** Պետք չէ գուշակել, թե ինչ սովորել և ինչ հերթականությամբ՝ նախ հիմունքներ, հետո ավտոմատացում։
  - **Կոդը վախենալու չէ։** Կոդը գրում ենք AI-ի հետ միասին, իսկ ես սովորեցնում եմ այն կարդալ, ստուգել և ուղղել։
  - **Փորձ պետք չէ։** Սկսում ենք զրոյից և բացատրում պարզ բառերով։

## 4. Ով է վարում — `about`

- `about.title`: Ով է վարում դասերը
- `about.text`: Ես QA ինժեներ եմ, թեստավորման 5-ից ավելի տարվա փորձով՝ վեբ հավելվածներ և API, ձեռքով թեստավորում և ավտոմատացում
  Python-ով, Pytest-ով և Selenium-ով՝ AI-ի օգնությամբ (Claude Code, Cursor)։ Սովորեցնում եմ նույն գործիքներով, որոնցով աշխատել եմ իրական նախագծերում։

## 5. Ձևաչափ և գներ — `prices`

- `prices.title`: Ձևաչափ և գներ
- `prices.individual`: Անհատական դաս՝ 60 րոպե, 5 000 դրամ
- `prices.group`: Խմբային դաս (2–4 հոգի)՝ 60 րոպե, 3 000 դրամ մեկ հոգու համար
- `prices.package` — card shown while the package has numbers (LND-19, Erik 2026-12-18; approved by Erik 2026-12-18; exact «one month» approved 2026-12-19):
  «Զեղչված փաթեթ · Դասեր փաթեթում՝ 8 · Մեկ ամիս՝ շաբաթական 2 դասով։ · 36 000 դրամ անհատապես, ամբողջ փաթեթի դիմաց
  (40 000 դրամի փոխարեն) · 21 600 դրամ խմբով, մեկ հոգու համար, ամբողջ փաթեթի դիմաց (24 000 դրամի փոխարեն)»
- `prices.free`: Առաջին 30 րոպեն՝ անվճար, ծանոթության համար
- `prices.format`: Օնլայն
- `prices.language`: Լեզուն՝ հայերեն կամ ռուսերեն
- `prices.schedule` — two lines under the prices and one FAQ question, shown while `when` / `pay` are filled (LND-22, Erik 2026-12-18; approved by Erik 2026-12-18):
  - `when_label` + `when`: Դասերի ժամը՝ ընտրում ենք ձեզ հետ միասին։
  - `pay_label` + `pay`: Վճարում՝ բանկային փոխանցումով իմ ԱՁ-ի հաշվին։ Հաշվի տվյալները կտամ անձամբ՝ գրանցվելուց հետո։
  - `faq_q` (answer = the two lines): Ե՞րբ են դասերը, և ինչպե՞ս վճարել։

## 6. Հարցեր — `faq`

- `faq.title`: Հաճախ տրվող հարցեր
1. `faq.1.q`: IT-ում փորձ պե՞տք է։
   `faq.1.a`: Ոչ։ Սկսում ենք զրոյից՝ ինչ է անում թեստավորողը և ինչպես ստուգել կայքը։
2. `faq.2.q`: Ի՞նչ է պետք դասերի համար։
   `faq.2.a`: Համակարգիչ և ինտերնետ։ Հեռախոսով կայքեր թեստավորելն ու ավտոթեստեր գրելը հարմար չէ։
3. `faq.3.q`: Ինչպե՞ս եք գրում ավտոթեստերը։
   `faq.3.a`: AI-ի օգնությամբ՝ Claude Code և Cursor, և նույն կերպ սովորեցնում եմ ձեզ։ Գլխավորը, որ կսովորեք՝
   հասկանալ AI-ի գրած կոդը, ստուգել այն և ուղղել։
4. `faq.4.q`: Երաշխավորո՞ւմ եք աշխատանք դասերից հետո։
   `faq.4.a`: Ոչ, ազնվորեն ասած՝ դա ոչ ոք չի կարող խոստանալ։ Ես կսովորեցնեմ հիմունքները և կնախապատրաստեմ Junior QA հարցազրույցին,
   իսկ հետո շատ բան կախված է ձեր պրակտիկայից։
5. `faq.5.q`: Ի՞նչ կլինի անվճար 30 րոպեի ընթացքում։
   `faq.5.a`: Կծանոթանանք, կպատմեք, թե որտեղից եք սկսում և ինչ եք ուզում, ու կորոշենք, թե արդյոք դասերը ձեզ հարմար են։
6. `faq.6.q`: Անհատակա՞ն, թե՞ խմբով։
   `faq.6.a`: Ինչպես ձեզ հարմար է՝ անհատական կամ 2–4 հոգանոց խմբով։ Գները՝ «Ձևաչափ և գներ» բաժնում։

## 7. Կապ — `contact`

- `contact.title`: Գրանցվել
- `contact.text`: Զանգահարեք կամ գրեք Telegram-ով, էլ. փոստով կամ list.am-ի միջոցով, և կպայմանավորվենք անվճար 30 րոպեի ժամը։
- `contact.call` / `contact.telegram` / `contact.email`: Զանգահարել / Գրել Telegram-ով / Գրել էլ. փոստով (values from `app/content/contact.json`)
- `contact.find` (shown while there is no ad link): Գտեք այն list.am-ում՝ «QA դասեր manual, automation, AI» անունով։
- `contact.cta`: Հայտարարությունը list.am-ում
- `footer.text`: QA օնլայն դասեր՝ manual թեստավորում, ավտոմատացում և AI։

## Notes for Erik (not on the page)

- Prices are numbers in JSON (`"amd": 5000`); the template filter `amd` adds a non-breaking space so they never wrap.
- Terms follow the Armenian half of the ad (manual, smoke, regression, severity, priority stay in English, as there); questions carry `՞` on the stressed word and end with `։`.
