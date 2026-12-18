"""Optional blocks (LND-18…LND-24): each is shown only when app/content/<lang>.json has its data, otherwise hidden.
Every block is tested both ways; texts are never invented — empty data means no block."""
from __future__ import annotations

import pytest

from app import LANGS

ABOUT = {"hy": "մոտ", "ru": "примерно", "en": "about"}
MONTHS = {"hy": "մոտ {n} ամիս", "ru": "около {n} месяцев", "en": "about {n} months"}
PACKAGE_NOTE = {"hy": "Մոտ մեկ ամիս՝ շաբաթական 2 դասով։", "ru": "Около месяца при 2 занятиях в неделю.",
                "en": "About a month at 2 lessons a week."}


def amd(n: int) -> str:
    """Like the template's `amd` filter: 80000 → «80 000» with a non-breaking space."""
    return f"{n:,}".replace(",", "\u00a0")


def plan_block(html: str) -> str:
    return html[html.index('id="plan"'):html.index("</div>\n      <p class=\"note\">")]


# LND-18 · study plan: lessons per stage, about how long, and the approximate cost at the ad's prices
@pytest.mark.parametrize("lang", LANGS)
def test_plan_hidden_without_numbers(render, lang):
    assert 'id="plan"' not in render(lang, {"learn.plan.count.manual": None, "learn.plan.count.auto": None})


@pytest.mark.parametrize("lang", LANGS)
def test_plan_shows_lessons_months_and_cost(render, lang):
    html = render(lang, {"learn.plan.count.manual": 16, "learn.plan.count.auto": 24, "learn.plan.per_month": 8})
    plan = plan_block(html)
    assert plan.count('class="card"') == 2
    for n, months in ((16, 2), (24, 3)):  # lessons × the ad's prices: 5 000 one-to-one, 3 000 per person in a group
        assert f"{ABOUT[lang]} {n}<" in plan and MONTHS[lang].format(n=months) + "<" in plan
        assert f"{ABOUT[lang]} {amd(n * 5000)}&nbsp;" in plan and f"{ABOUT[lang]} {amd(n * 3000)}&nbsp;" in plan


@pytest.mark.parametrize("lang", LANGS)
def test_plan_months_are_rounded_to_whole_months(render, lang):
    plan = plan_block(render(lang, {"learn.plan.count.manual": 20, "learn.plan.count.auto": None, "learn.plan.per_month": 8}))
    assert MONTHS[lang].format(n=3) in plan  # half up: 2.5 → «about 3», never «2.5» or «2.0» (Jinja's round() would give 2)


def test_plan_only_shows_stages_with_a_number(render):
    html = render("ru", {"learn.plan.count.manual": 16, "learn.plan.count.auto": None})
    assert 'id="plan"' in html and html.count("Занятий: примерно") == 1


def test_plan_numbers_are_the_same_in_every_language(app):
    plans = {lang: app.extensions["content"][lang]["learn"]["plan"] for lang in LANGS}
    numbers = {lang: (p["count"], p["per_month"]) for lang, p in plans.items()}
    assert numbers["hy"] == numbers["ru"] == numbers["en"], numbers
    for n in plans["ru"]["count"].values():
        assert n is None or (isinstance(n, int) and 0 < n < 100), n


@pytest.mark.parametrize("lang", LANGS)
def test_plan_pace_matches_its_numbers(app, lang):
    """The pace sentence names the lessons a month used for «about N months», and the lesson length from the prices."""
    plan = app.extensions["content"][lang]["learn"]["plan"]
    minutes = {p["minutes"] for p in app.extensions["content"][lang]["prices"]["items"]}
    assert str(plan["per_month"]) in plan["pace"] and all(str(m) in plan["pace"] for m in minutes)
    for n in plan["count"].values():  # «месяцев» / «months» are right only from 2 on
        assert n is None or int(n / plan["per_month"] + 0.5) >= 2


@pytest.mark.parametrize("lang", LANGS)
def test_live_plan_costs_follow_the_ad_prices(client, app, lang):
    """The real page: every stage with a number shows lessons × the one-to-one and the group price (both from the ad)."""
    t = app.extensions["content"][lang]
    price = {p["kind"]: p["amd"] for p in t["prices"]["items"]}
    html = client.get(f"/{lang}/").get_data(as_text=True)
    counts = [n for n in t["learn"]["plan"]["count"].values() if n]
    assert ('id="plan"' in html) == bool(counts)
    for n in counts:
        assert f"{ABOUT[lang]} {amd(n * price['individual'])}&nbsp;" in html and f"{ABOUT[lang]} {amd(n * price['group'])}&nbsp;" in html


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
    card = html[html.index('id="package"'):]
    card = card[:card.index("</article>")]
    assert "36\u00a0000" in card and "21\u00a0600" in card  # numbers through the amd filter: never wrap
    assert "40\u00a0000" in card and "24\u00a0000" in card  # «instead of» = 8 × the single-lesson price
    assert PACKAGE_NOTE[lang] in card  # 8 lessons ≈ a month at 2 a week


@pytest.mark.parametrize("lang", LANGS)
def test_plan_points_to_the_package_only_while_there_is_one(render, app, lang):
    """The plan's costs use single-lesson prices (the upper estimate); with a package it adds one link to the cheaper card."""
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
    """«About a month at 2 lessons a week»: the package's lessons = the plan's lessons a month, and the per-week number in
    the note is the one in the pace sentence."""
    import re
    t = app.extensions["content"][lang]
    pk, plan = t["prices"]["package"], t["learn"]["plan"]
    if pk["count"]:
        assert pk["count"] == plan["per_month"]
        assert set(re.findall(r"\d+", pk["note"])) <= set(re.findall(r"\d+", plan["pace"]))


def test_package_without_group_price(render):
    html = render("ru", {"prices.package.count": 8, "prices.package.amd": {"individual": 36000, "group": None}})
    card = html[html.index('id="package"'):]
    assert "с человека за весь пакет" not in card[:card.index("</article>")]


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
