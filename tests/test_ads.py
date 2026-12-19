"""docs/ads.md (Reels and Stories, LND-27): every price and lesson count in the ad texts = the data it comes from.
«3 000 դրամից» = the cheapest lesson of the ad (docs/ad.md); «16 / 24 դաս» = learn.plan.count in app/content/hy.json."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from test_content import ad_numbers

ADS = Path(__file__).resolve().parent.parent / "docs" / "ads.md"
AMOUNT = r"(\d+(?:[\u00a0 ]\d{3})*)"  # «3 000» with a non-breaking (or, wrongly, an ordinary) space
LESSONS = r"(\d+)\s+դաս(?![\u0561-\u0587])"  # «16 դաս», not «8 դասի» or «դասեր»


@pytest.fixture(scope="module")
def ads() -> str:
    return ADS.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def plan(app) -> dict:
    return app.extensions["content"]["hy"]["learn"]["plan"]["count"]


def test_from_price_is_the_cheapest_lesson(ads, ad):
    """The cheapest single lesson (group, per person). The 8-lesson package costs less a lesson, so «from» never
    promises a price the ad does not give."""
    cheapest = f"{min(ad['individual'][1], ad['group'][1]):,}".replace(",", "\u00a0")
    found = re.findall(AMOUNT + r"\s*դրամից", ads)
    assert found and set(found) == {cheapest}, f"«… դրամից» must be {cheapest!r} (the cheapest lesson), found {found}"


def test_every_dram_amount_is_a_price_of_the_ad(ads, ad):
    found = {n.replace("\u00a0", " ") for n in re.findall(AMOUNT + r"\s*դրամ", ads)}
    assert found and found <= ad_numbers(ad), f"not in docs/ad.md: {found - ad_numbers(ad)}"


def test_lesson_counts_equal_the_plan(ads, plan):
    found = {int(n) for n in re.findall(LESSONS, ads)}
    assert found == {plan["manual"], plan["auto"]}, f"lesson counts {found} ≠ learn.plan.count {plan}"


def test_story_pairs_each_stage_with_its_count(ads, plan):
    """«Manual թեստավորում՝ 16 դաս · ավտոմատացում և AI՝ 24 դաս»: each stage next to its own count, any letter case."""
    manual = re.search(r"(?i)(?:manual|ձեռքով)[^՝\n·]*՝\s*" + LESSONS, ads)
    auto = re.search(r"(?i)(?:automation|ավտոմատացում)[^՝\n·]*՝\s*" + LESSONS, ads)
    assert manual and int(manual[1]) == plan["manual"], manual
    assert auto and int(auto[1]) == plan["auto"], auto


def test_lessons_not_months(ads):
    """Erik, 2026-12-19: the ads give the number of lessons — true at any pace; months depend on the pace."""
    assert "ամիս" not in ads


def test_prices_never_wrap(ads):
    """Thousands always with a non-breaking space, like docs/posts.md: the number never breaks in a narrow feed."""
    assert not re.search(r"\d \d{3}(?!\d)", ads)
