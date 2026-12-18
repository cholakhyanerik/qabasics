"""Optional blocks (LND-18…LND-24): each is shown only when app/content/<lang>.json has its data, otherwise hidden.
Every block is tested both ways; texts are never invented — empty data means no block."""
from __future__ import annotations

import pytest

from app import LANGS, plural_form

# Erik's approved texts (2026-12-19): exact lessons, months and prices — the plan and the package say no «about».
APPROX = {"hy": ("մոտ",), "ru": ("около", "примерно"), "en": ("about",)}
UNIT = {"hy": "դրամ", "ru": "драм", "en": "AMD"}
DURATION = {"hy": "Տևողությունը՝ {}", "ru": "Срок: {}", "en": "Duration: {}"}
COST = {  # one-to-one, group; {month} / {total} = an amount and its unit, «40 000 драм»
    "hy": ("Անհատական՝ ամսական {month}, ընդամենը՝ {total}", "Խմբով՝ ամսական {month} մեկ հոգու համար, ընդամենը՝ {total}"),
    "ru": ("Индивидуально: {month} в месяц, всего {total}", "В группе: {month} в месяц с человека, всего {total}"),
    "en": ("One-to-one: {month} a month, {total} in total", "In a group: {month} a month per person, {total} in total"),
}
MONTH_FORMS = {  # months → «N <noun>» in hy, ru, en: Russian picks the noun by the last digits (11–14 → «месяцев»)
    1: ("1 ամիս", "1 месяц", "1 month"), 2: ("2 ամիս", "2 месяца", "2 months"), 3: ("3 ամիս", "3 месяца", "3 months"),
    4: ("4 ամիս", "4 месяца", "4 months"), 5: ("5 ամիս", "5 месяцев", "5 months"),
    11: ("11 ամիս", "11 месяцев", "11 months"), 12: ("12 ամիս", "12 месяцев", "12 months"),
    14: ("14 ամիս", "14 месяцев", "14 months"), 21: ("21 ամիս", "21 месяц", "21 months"),
    22: ("22 ամիս", "22 месяца", "22 months"), 25: ("25 ամիս", "25 месяцев", "25 months"),
    101: ("101 ամիս", "101 месяц", "101 months"), 111: ("111 ամիս", "111 месяцев", "111 months"),
    112: ("112 ամիս", "112 месяцев", "112 months"), 122: ("122 ամիս", "122 месяца", "122 months"),
}
PACKAGE_NOTE = {"hy": "Մեկ ամիս՝ շաբաթական 2 դասով։", "ru": "Один месяц при 2 занятиях в неделю.",
                "en": "One month at 2 lessons a week."}


def amd(n: int) -> str:
    """Like the template's `amd` filter: 80000 → «80 000» with a non-breaking space."""
    return f"{n:,}".replace(",", "\u00a0")


def money(n: int, lang: str) -> str:
    """An amount with its unit, never wrapped: «80 000 драм»."""
    return f"{amd(n)}\u00a0{UNIT[lang]}"


def plan_block(html: str) -> str:
    """The plan's stage cards (up to its notes)."""
    return html[html.index('id="plan"'):html.index("</div>\n      <p class=\"note\">")]


def plan_div(html: str) -> str:
    """The whole plan block: pace, cards, notes and the link to the package."""
    start = html.index('id="plan"')
    return html[start:html.index("<h3>", html.index('class="note"', start))]


def package_card(html: str) -> str:
    card = html[html.index('id="package"'):]
    return card[:card.index("</article>")]


def stage_lines(lang: str, n: int, per_month: int, one: int, group: int) -> list[str]:
    """What a stage card must say: duration, then a month and the total at the single-lesson prices."""
    return [DURATION[lang].format(MONTH_FORMS[n // per_month][LANGS.index(lang)])] + [
        line.format(month=money(per_month * price, lang), total=money(n * price, lang))
        for line, price in zip(COST[lang], (one, group))]


# LND-18 · study plan: lessons per stage, exact months, a month's and the total price, one-to-one and in a group
@pytest.mark.parametrize("lang", LANGS)
def test_plan_hidden_without_numbers(render, lang):
    assert 'id="plan"' not in render(lang, {"learn.plan.count.manual": None, "learn.plan.count.auto": None})


@pytest.mark.parametrize("lang", LANGS)
def test_plan_shows_lessons_months_and_prices(render, app, lang):
    html = render(lang, {"learn.plan.count.manual": 16, "learn.plan.count.auto": 24, "learn.plan.per_month": 8})
    plan, lessons = plan_block(html), app.extensions["content"][lang]["learn"]["plan"]["lessons"]
    assert plan.count('class="card"') == 2
    for n in (16, 24):  # the ad's prices: 5 000 one-to-one, 3 000 per person in a group
        assert f">{lessons} {n}<" in plan
        assert all(f">{line}<" in plan for line in stage_lines(lang, n, 8, 5000, 3000)), stage_lines(lang, n, 8, 5000, 3000)


@pytest.mark.parametrize("months", sorted(MONTH_FORMS))
@pytest.mark.parametrize("lang", LANGS)
def test_plan_months_take_the_right_word_form(render, lang, months):
    """«2 месяца», «5 месяцев», «21 месяц»; «1 month», «2 months»; Armenian keeps «ամիս» — for any number of months."""
    plan = plan_block(render(lang, {"learn.plan.count.manual": months * 8, "learn.plan.count.auto": None,
                                    "learn.plan.per_month": 8}))
    assert ">" + DURATION[lang].format(MONTH_FORMS[months][LANGS.index(lang)]) + "<" in plan


@pytest.mark.parametrize("lang", LANGS)
def test_month_forms_are_the_ones_the_language_needs(app, lang):
    """`learn.plan.months` holds one text per word form the language uses after a number: ru 3, en 2, hy 1."""
    forms = app.extensions["content"][lang]["learn"]["plan"]["months"]
    assert set(forms) == {plural_form(lang, n) for n in range(1000)}
    assert all(text.count("{n}") == 1 for text in forms.values())


def test_plan_only_shows_stages_with_a_number(render):
    html = render("ru", {"learn.plan.count.manual": 16, "learn.plan.count.auto": None})
    assert 'id="plan"' in html and plan_block(html).count('class="card"') == 1


def test_plan_numbers_are_the_same_in_every_language(app):
    plans = {lang: app.extensions["content"][lang]["learn"]["plan"] for lang in LANGS}
    numbers = {lang: (p["count"], p["per_month"]) for lang, p in plans.items()}
    assert numbers["hy"] == numbers["ru"] == numbers["en"], numbers
    for n in plans["ru"]["count"].values():
        assert n is None or (isinstance(n, int) and 0 < n < 100), n


@pytest.mark.parametrize("lang", LANGS)
def test_plan_lessons_fill_whole_months(app, lang):
    """Months are exact (16 ÷ 8 = 2, 24 ÷ 8 = 3): every stage is a whole number of months, never rounded."""
    plan = app.extensions["content"][lang]["learn"]["plan"]
    for block, n in plan["count"].items():
        assert n is None or n % plan["per_month"] == 0, f"{block}: {n} lessons is not a whole number of months"


@pytest.mark.parametrize("lang", LANGS)
def test_plan_pace_matches_its_numbers(app, lang):
    """The pace sentence names the lessons a month the months are counted with, and the lesson length from the prices."""
    plan = app.extensions["content"][lang]["learn"]["plan"]
    minutes = {p["minutes"] for p in app.extensions["content"][lang]["prices"]["items"]}
    assert str(plan["per_month"]) in plan["pace"] and all(str(m) in plan["pace"] for m in minutes)


@pytest.mark.parametrize("lang", LANGS)
def test_live_plan_prices_follow_the_ad(client, app, lang):
    """The real page: every stage shows its exact months, and a month (lessons a month × price) and the total (lessons ×
    price), one-to-one and in a group, at the ad's single-lesson prices — so a month × months = the total."""
    t = app.extensions["content"][lang]
    plan, price = t["learn"]["plan"], {p["kind"]: p["amd"] for p in t["prices"]["items"]}
    html = client.get(f"/{lang}/").get_data(as_text=True)
    counts = [n for n in plan["count"].values() if n]
    assert ('id="plan"' in html) == bool(counts)
    for n in counts:
        assert all(f">{line}<" in html for line in stage_lines(lang, n, plan["per_month"], price["individual"], price["group"]))
    for total in (40000, 80000, 24000, 48000, 120000, 72000):  # Erik's numbers (2026-12-19) for 16 and 24 lessons
        assert money(total, lang) in plan_block(html)


@pytest.mark.parametrize("lang", LANGS)
def test_plan_and_package_are_exact(client, lang):
    """No «about / около / примерно / մոտ» left in the plan block or the package card (Erik, 2026-12-19)."""
    html = client.get(f"/{lang}/").get_data(as_text=True)
    text = (plan_div(html) + package_card(html)).lower()
    assert not [word for word in APPROX[lang] if word in text]


@pytest.mark.parametrize("lang", LANGS)
def test_plan_promises_no_job_or_deadline(app, lang):
    note = app.extensions["content"][lang]["learn"]["plan"]["note"].lower()
    for word in ("гарант", "работ", "guarantee", "job", "երաշխ", "աշխատանք"):
        assert word not in note


# LND-19 · discount package: shown only with data (its numbers = docs/ad.md: test_content.test_prices_equal_the_ad)
@pytest.mark.parametrize("lang", LANGS)
def test_package_hidden_without_data(render, lang):
    assert 'id="package"' not in render(lang, {"prices.package.count": None})


@pytest.mark.parametrize("lang", LANGS)
def test_package_card_shows_prices_and_saving(render, lang):
    html = render(lang, {"prices.package.count": 8, "prices.package.amd": {"individual": 36000, "group": 21600}})
    card = package_card(html)
    assert "36\u00a0000" in card and "21\u00a0600" in card  # numbers through the amd filter: never wrap
    assert "40\u00a0000" in card and "24\u00a0000" in card  # «instead of» = 8 × the single-lesson price
    assert PACKAGE_NOTE[lang] in card  # 8 lessons = one month at 2 a week


@pytest.mark.parametrize("lang", LANGS)
def test_plan_points_to_the_package_only_while_there_is_one(render, app, lang):
    """The plan's prices use the single-lesson price (so a month × months = the total); with a package it adds one link
    to the cheaper card."""
    plan, pk = (app.extensions["content"][lang][k] for k in ("learn", "prices"))
    hint = plan["plan"]["package"]
    assert str(pk["package"]["count"]) in hint and pk["package"]["label"] in hint
    shown = render(lang, {"learn.plan.count.manual": 16, "prices.package.count": 8,
                          "prices.package.amd": {"individual": 36000, "group": 21600}})
    assert f'<a href="#package">{hint}</a>' in shown.replace("&#34;", '"').replace("&#39;", "'")
    hidden = render(lang, {"learn.plan.count.manual": 16, "prices.package.count": None})
    assert 'href="#package"' not in hidden


@pytest.mark.parametrize("lang", LANGS)
def test_package_note_matches_the_plan(app, lang):
    """«One month at 2 lessons a week»: the package's lessons = the plan's lessons a month, and the per-week number in
    the note is the one in the pace sentence."""
    import re
    t = app.extensions["content"][lang]
    pk, plan = t["prices"]["package"], t["learn"]["plan"]
    if pk["count"]:
        assert pk["count"] == plan["per_month"]
        assert set(re.findall(r"\d+", pk["note"])) <= set(re.findall(r"\d+", plan["pace"]))


def test_package_without_group_price(render):
    html = render("ru", {"prices.package.count": 8, "prices.package.amd": {"individual": 36000, "group": None}})
    assert "с человека за весь пакет" not in package_card(html)


# LND-20 · «what you will have at the end»: only after Erik confirms the final project (then also docs/facts.md)
@pytest.mark.parametrize("lang", LANGS)
def test_result_hidden_while_empty(render, lang):
    assert 'id="result"' not in render(lang, {"learn.result.items": []})


@pytest.mark.parametrize("lang", LANGS)
def test_result_lists_its_items(render, lang):
    html = render(lang, {"learn.result.text": "LEAD-X", "learn.result.items": ["A", "<b>B</b>"]})
    block = html[html.index('id="result"'):]
    block = block[:block.index("</ul>")]
    assert "<p>LEAD-X</p>" in block
    assert block.count("<li>") == 2 and "&lt;b&gt;B&lt;/b&gt;" in block  # autoescaped, never raw HTML


@pytest.mark.parametrize("lang", LANGS)
def test_result_is_what_erik_confirmed(client, app, lang):
    """The live page lists the final project Erik confirmed (2026-12-18): test cases, bug reports, autotests on GitHub."""
    items = app.extensions["content"][lang]["learn"]["result"]["items"]
    assert len(items) == 3 and "GitHub" in items[2]
    html = client.get(f"/{lang}/").get_data(as_text=True)
    block = html[html.index('id="result"'):html.index("</ul>", html.index('id="result"'))]
    assert all(f"<li>{item}</li>" in block for item in items)


def test_result_needs_the_fact_first(app):
    """A final project may be promised only once docs/facts.md says so (Erik's «yes»)."""
    from pathlib import Path
    facts = (Path(__file__).resolve().parent.parent / "docs" / "facts.md").read_text(encoding="utf-8").lower()
    if any(app.extensions["content"][lang]["learn"]["result"]["items"] for lang in LANGS):
        assert "final project" in facts


# LND-22 · schedule and payment: a short block next to the prices + one FAQ question, from the same data
@pytest.mark.parametrize("lang", LANGS)
def test_schedule_hidden_without_data(render, lang):
    html = render(lang, {"prices.schedule.when": "", "prices.schedule.pay": ""})
    assert 'id="schedule"' not in html and 'id="faq-schedule"' not in html


@pytest.mark.parametrize("lang", LANGS)
def test_schedule_block_and_faq_question(render, lang):
    html = render(lang, {"prices.schedule.when": "WHEN-X", "prices.schedule.pay": "PAY-Y"})
    prices = html[html.index('id="prices"'):html.index('id="faq"')]
    faq = html[html.index('id="faq"'):html.index('id="contact"')]
    for part in (prices, faq):
        assert "WHEN-X" in part and "PAY-Y" in part
    assert 'id="schedule"' in prices and 'id="faq-schedule"' in faq


@pytest.mark.parametrize("lang", LANGS)
def test_schedule_is_eriks_and_has_no_bank_details(client, app, lang):
    """Erik, 2026-12-18: time chosen together; bank transfer to his IP (ԱՁ / ИП). Account number, bank and ՀՎՀՀ never go on
    the site (rule 9) — he gives them personally, so the texts hold no digits at all."""
    import re
    sc = app.extensions["content"][lang]["prices"]["schedule"]
    assert {"hy": "ԱՁ", "ru": "ИП", "en": "individual entrepreneur"}[lang] in sc["pay"]
    assert not re.search(r"\d", sc["when"] + sc["pay"])
    html = client.get(f"/{lang}/").get_data(as_text=True)
    assert 'id="schedule"' in html and 'id="faq-schedule"' in html


def test_schedule_with_payment_only(render):
    html = render("ru", {"prices.schedule.when": "", "prices.schedule.pay": "PAY-Y"})
    block = html[html.index('id="schedule"'):html.index("</ul>", html.index('id="schedule"'))]
    assert "PAY-Y" in block and "Когда занятия:" not in block


# LND-24 · reviews: skeleton only — real reviews with the student's consent, never invented; empty → hidden
@pytest.mark.parametrize("lang", LANGS)
def test_reviews_hidden_while_there_are_none(client, lang):
    assert 'id="reviews"' not in client.get(f"/{lang}/").get_data(as_text=True)


@pytest.mark.parametrize("lang", LANGS)
def test_reviews_render_escaped(render, lang):
    from types import SimpleNamespace as R
    html = render(lang, reviews=[R(name="Ani", text="Very <b>clear</b>"), R(name="Tigran", text="Good")])
    block = html[html.index('id="reviews"'):html.index("</section>", html.index('id="reviews"'))]
    assert block.count('class="card review"') == 2 and "Very &lt;b&gt;clear&lt;/b&gt;" in block and "Tigran" in block


@pytest.mark.parametrize("lang", LANGS)
def test_review_entries_have_a_name_and_a_text(app, lang):
    for r in app.extensions["content"][lang]["reviews"]["items"]:
        assert r["name"].strip() and r["text"].strip()
