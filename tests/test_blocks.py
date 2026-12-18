"""Optional blocks (LND-18…LND-24): each is shown only when app/content/<lang>.json has its data, otherwise hidden.
Every block is tested both ways; texts are never invented — empty data means no block."""
from __future__ import annotations

import pytest

from app import LANGS

ABOUT = {"hy": "մոտ", "ru": "примерно", "en": "about"}


# LND-18 · study plan: lessons per stage and the approximate cost at the ad's prices
@pytest.mark.parametrize("lang", LANGS)
def test_plan_hidden_without_numbers(render, lang):
    assert 'id="plan"' not in render(lang, {"learn.plan.count.manual": None, "learn.plan.count.auto": None})


@pytest.mark.parametrize("lang", LANGS)
def test_plan_shows_lessons_and_cost(render, lang):
    html = render(lang, {"learn.plan.count.manual": 8, "learn.plan.count.auto": 10})
    plan = html[html.index('id="plan"'):html.index("</div>\n      <p class=\"note\">")]
    assert plan.count('class="card"') == 2
    for n in (8, 10):  # lessons × the ad's prices: 5 000 one-to-one, 3 000 per person in a group
        assert f"{ABOUT[lang]} {n}<" in plan
        assert f"{n * 5:,}".replace(",", "\u00a0") + "\u00a0000" in plan and f"{n * 3:,}".replace(",", "\u00a0") + "\u00a0000" in plan
    assert plan.count(ABOUT[lang]) == 6  # every number says "about"


def test_plan_only_shows_stages_with_a_number(render):
    html = render("ru", {"learn.plan.count.manual": 8, "learn.plan.count.auto": None})
    assert 'id="plan"' in html and html.count("Занятий: примерно") == 1


def test_plan_numbers_are_the_same_in_every_language(app):
    counts = {lang: app.extensions["content"][lang]["learn"]["plan"]["count"] for lang in LANGS}
    assert counts["hy"] == counts["ru"] == counts["en"], counts
    for n in counts["ru"].values():
        assert n is None or (isinstance(n, int) and 0 < n < 100), n


@pytest.mark.parametrize("lang", LANGS)
def test_plan_promises_no_job_or_deadline(app, lang):
    note = app.extensions["content"][lang]["learn"]["plan"]["note"].lower()
    for word in ("гарант", "работ", "guarantee", "job", "երաշխ", "աշխատանք"):
        assert word not in note
