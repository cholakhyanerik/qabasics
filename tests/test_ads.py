"""docs/ads.md (Reels and Stories, LND-27, LND-28): every price, lesson count and contact in the ad texts = its source.
«3 000 դրամից» = the cheapest lesson of the ad (docs/ad.md); «16 / 24 դաս» = learn.plan.count in app/content/hy.json;
Telegram = Erik's published handle in app/content/contact.json (rule 9)."""
from __future__ import annotations

import json
import re
import struct
from pathlib import Path

import pytest

from test_content import ad_numbers

ROOT = Path(__file__).resolve().parent.parent
ADS = ROOT / "docs" / "ads.md"
AMOUNT = r"(\d+(?:[\u00a0 ]\d{3})*)"  # «3 000» with a non-breaking (or, wrongly, an ordinary) space
LESSONS = r"(\d+)\s+դաս(?![\u0561-\u0587])"  # «16 դաս», not «8 դասի» or «դասեր»
CLIPS = ("Reel 1", "Reel 2", "Story", "TikTok ending")  # headings «## <name>…», each followed by its text block


@pytest.fixture(scope="module")
def ads() -> str:
    return ADS.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def plan(app) -> dict:
    return app.extensions["content"]["hy"]["learn"]["plan"]["count"]


@pytest.fixture(scope="module")
def cheapest(ad) -> str:
    """The cheapest single lesson (group, per person) as the texts write it: «3 000» with a non-breaking space.
    The 8-lesson package costs less a lesson, so «from» never promises a price the ad does not give."""
    return f"{min(ad['individual'][1], ad['group'][1]):,}".replace(",", "\u00a0")


def block(ads: str, name: str) -> str:
    """The first ``` text block under the heading «## <name>…»."""
    start = ads.index("```\n", ads.index(f"\n## {name}")) + 4
    return ads[start:ads.index("\n```", start)]


def test_from_price_is_the_cheapest_lesson(ads, cheapest):
    found = re.findall(AMOUNT + r"\s*դրամից", ads)
    assert found and set(found) == {cheapest}, f"«… դրամից» must be {cheapest!r} (the cheapest lesson), found {found}"


@pytest.mark.parametrize("clip", CLIPS)
def test_every_clip_gives_the_price(ads, cheapest, clip):
    """writing.md ends with price and contact: each clip, the TikTok ending too, shows «… դրամից» = the cheapest lesson."""
    assert re.findall(AMOUNT + r"\s*դրամից", block(ads, clip)) == [cheapest], block(ads, clip)


def test_every_dram_amount_is_a_price_of_the_ad(ads, ad):
    found = {n.replace("\u00a0", " ") for n in re.findall(AMOUNT + r"\s*դրամ", ads)}
    assert found and found <= ad_numbers(ad), f"not in docs/ad.md: {found - ad_numbers(ad)}"


def test_lesson_counts_equal_the_plan(ads, plan):
    found = {int(n) for n in re.findall(LESSONS, ads)}
    assert found == {plan["manual"], plan["auto"]}, f"lesson counts {found} ≠ learn.plan.count {plan}"


def test_story_pairs_each_stage_with_its_count(ads, plan):
    """«Manual թեստավորում՝ 16 դաս» and «Ավտոմատացում և AI՝ 24 դաս»: each stage next to its own count, any letter case."""
    story = block(ads, "Story")
    manual = re.search(r"(?i)(?:manual|ձեռքով)[^՝\n·]*՝\s*" + LESSONS, story)
    auto = re.search(r"(?i)(?:automation|ավտոմատացում)[^՝\n·]*՝\s*" + LESSONS, story)
    assert manual and int(manual[1]) == plan["manual"], manual
    assert auto and int(auto[1]) == plan["auto"], auto


def test_tiktok_ending_sends_to_the_published_telegram(ads):
    """LND-28 (Erik, 2026-12-19): TikTok has no Instagram Direct, so the Reels end with Telegram — Erik's published
    handle, the only Telegram allowed in the repo (rule 9)."""
    handle = json.loads((ROOT / "app" / "content" / "contact.json").read_text(encoding="utf-8"))["telegram"]
    ending = block(ads, "TikTok ending")
    assert "Գրեք Telegram-ով։" in ending and "Direct" not in ending, ending
    assert re.findall(r"@(\w+)", ending) == [handle], ending
    assert set(re.findall(r"@(\w+)", ads)) == {handle}, "only the published Telegram handle (rule 9)"


def test_lessons_not_months(ads):
    """Erik, 2026-12-19: the ads give the number of lessons — true at any pace; months depend on the pace."""
    assert "ամիս" not in ads


def test_prices_never_wrap(ads):
    """Thousands always with a non-breaking space, like docs/posts.md: the number never breaks in a narrow feed."""
    assert not re.search(r"\d \d{3}(?!\d)", ads)


def test_story_picture_shows_the_approved_text(ads):
    """LND-30: docs/assets/story-hy.png is rendered by `uv run scripts/og.py story` from the «## Story» block itself, so
    every part of every approved line is on the frame; the link sticker goes to the Armenian page; the PNG is 9:16."""
    from app import SITE_URL
    from scripts import og
    lines, url = og.story_text(ads)
    assert lines == block(ads, "Story").splitlines()[:-1] and url == f"{SITE_URL}/hy/"
    shown = " ".join(re.sub(r"<[^>]+>", " ", og.story(lines).split("<body>")[1]).split())  # the frame's visible text
    for line in lines:  # the « · » of the offer line becomes two blocks; everything else word for word
        assert " ".join(line.replace(" · ", " ").split()) in shown, line
    png = og.STORY.read_bytes()
    assert png[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", png[16:24]) == og.STORY_SIZE == (1080, 1920)
