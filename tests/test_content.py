"""Texts: same structure in every language, prices and format exactly as in the list.am ad (docs/ad.md)."""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path
from typing import Any

import pytest

from app import LANGS
from app.models import Price, db


PLURAL_KEYS = {"zero", "one", "two", "few", "many", "other"}  # CLDR category names (app.plural_form)


def shape(node: Any, path: str = "") -> set[str]:
    """Every key path, with list lengths, so a missing key or list item in one language shows up. The forms of a word
    after a number count as one leaf: ru has 3, en 2, hy 1 (checked in test_blocks.test_month_forms_*)."""
    if isinstance(node, dict) and node and set(node) <= PLURAL_KEYS:
        return {f"{path}<plural>"}
    if isinstance(node, dict):
        return {path} | set().union(*(shape(v, f"{path}.{k}") for k, v in node.items()))
    if isinstance(node, list):
        return {f"{path}[{len(node)}]"} | set().union(*(shape(v, f"{path}[]") for v in node))
    return {path}


def test_languages_have_the_same_keys(app):
    content = app.extensions["content"]
    ru = shape(content["ru"])
    for lang in LANGS:
        assert shape(content[lang]) == ru, f"{lang}.json differs from ru.json"


@pytest.mark.parametrize("lang", LANGS)
def test_prices_equal_the_ad(app, ad, lang):
    """Lesson prices and the discount package on the page = the lines of docs/ad.md (the live list.am ad)."""
    with app.app_context():
        prices = {p.kind: (p.minutes, p.amd) for p in db.session.scalars(db.select(Price).filter_by(lang=lang))}
    assert prices == {"individual": ad["individual"], "group": ad["group"]}
    pk = app.extensions["content"][lang]["prices"]["package"]
    assert (pk["count"], pk["amd"]["individual"], pk["amd"]["group"]) == (ad["package"] or (None, None, None))


def ad_numbers(ad: dict) -> set[str]:
    """Every price the ad states, as written in texts («5 000»), plus the «instead of» sums of the package."""
    fmt = lambda n: f"{n:,}".replace(",", " ")  # noqa: E731
    numbers = {fmt(ad["individual"][1]), fmt(ad["group"][1])}
    if ad["package"]:
        count, one, group = ad["package"]
        numbers |= {fmt(x) for x in (one, group) if x}
        numbers |= {fmt(count * ad[kind][1]) for kind, x in (("individual", one), ("group", group)) if x}
    return numbers


@pytest.mark.parametrize("lang", ("hy", "ru"))
def test_ad_text_states_every_price(ad, lang):
    """The ad text Erik copies to list.am (Armenian and Russian parts) says the same prices as the lines above it."""
    for number in ad_numbers(ad):
        assert number in ad["text"][lang], f"{number} missing in the {lang} ad text"


POSTS = Path(__file__).resolve().parent.parent / "docs" / "posts.md"
FULL_POSTS = {"hy": "Armenian", "ru": "Russian", "en": "English"}  # «## <name>»: the full post of each language (on hold)
PRICE = r"(\d+(?:[\u00a0 ]\d{3})*)\s*(?:դրամ|драм|AMD)"  # «5 000 դրամ», «21 600 драм», «36 000 AMD»


def md_sections(text: str, level: int = 2) -> dict[str, str]:
    """Body of each heading of this level, up to the next one. Exact heading lines: «### 2026-12-19 · LinkedIn · hy»
    is not a «## » heading, and a heading named «Armenian» is never found inside another one."""
    parts = re.split(rf"^{'#' * level} (.+)$", text, flags=re.M)
    assert len(parts[1::2]) == len(set(parts[1::2])), "duplicate heading"
    return dict(zip(parts[1::2], parts[2::2]))


def text_blocks(section: str) -> list[str]:
    """Every ``` text block of a section, without its fences."""
    return re.findall(r"^```\n(.*?)\n```$", section, flags=re.M | re.S)


@pytest.fixture(scope="module")
def posts() -> dict[str, str]:
    return md_sections(POSTS.read_text(encoding="utf-8"))


@pytest.mark.parametrize("lang", LANGS)
def test_posts_state_every_price(posts, ad, lang):
    """docs/posts.md: each language's full post repeats every price of the ad (non-breaking spaces allowed)."""
    [post] = text_blocks(posts[FULL_POSTS[lang]])
    post = post.replace("\u00a0", " ")
    for number in ad_numbers(ad):
        assert number in post, f"{number} missing in the {lang} post"


def test_published_posts(posts, ad):
    """«## Published» (LND-16): one «### <date> · <network> · <lang>» entry per post that went out, with its exact text.
    A short post may leave prices out (LinkedIn, 2026-12-19); it links to its own language page, and any price it names
    is a price of the ad."""
    entries = md_sections(posts["Published"], level=3)
    assert entries, "no published post recorded"
    for heading, body in entries.items():
        day, network, lang = heading.split(" · ")
        assert date.fromisoformat(day) and network and lang in LANGS, heading
        [text] = text_blocks(body)
        assert f"https://qabasics.com/{lang}/" in text, f"{heading}: no link to its own language page"
        prices = {n.replace("\u00a0", " ") for n in re.findall(PRICE, text)}
        assert prices <= ad_numbers(ad), f"{heading}: not in docs/ad.md: {prices - ad_numbers(ad)}"


@pytest.mark.parametrize("lang", LANGS)
def test_price_never_wraps(client, lang):
    html = client.get(f"/{lang}/").get_data(as_text=True)
    assert "5\u00a0000" in html and "3\u00a0000" in html


@pytest.mark.parametrize("lang", LANGS)
def test_first_30_minutes_free_is_said(app, lang):
    assert any("30" in note for note in app.extensions["content"][lang]["prices"]["notes"])


@pytest.mark.parametrize("lang", LANGS)
def test_search_snippet_lengths(app, lang):
    """Titles and descriptions short enough not to be cut in search results and link previews."""
    meta = app.extensions["content"][lang]["meta"]
    assert 20 <= len(meta["title"]) <= 70, meta["title"]
    assert 50 <= len(meta["description"]) <= 160, meta["description"]


SQL_TOPICS = ("SQL", "SELECT", "WHERE", "ORDER BY", "JOIN", "COUNT", "GROUP BY")


@pytest.mark.parametrize("lang", LANGS)
def test_sql_basics_are_part_of_manual_testing(app, lang):
    """LND-23 (Erik, 2026-12-18): SQL basics are taught in the manual-testing stage, not in automation."""
    learn = app.extensions["content"][lang]["learn"]
    manual, auto = (" ".join(learn[block]["items"]) for block in ("manual", "auto"))
    assert all(topic in manual for topic in SQL_TOPICS) and "SQL" not in auto


@pytest.mark.parametrize("lang", ("hy", "ru"))
def test_ad_text_teaches_sql_in_the_manual_part(ad, lang):
    text = ad["text"][lang]
    automation = text.index({"hy": "Ավտոմատացում և AI", "ru": "Автоматизация и AI"}[lang])
    assert all(0 <= text.find(topic) < automation for topic in SQL_TOPICS)


def test_facts_no_longer_rule_out_sql():
    from pathlib import Path
    facts = (Path(__file__).resolve().parent.parent / "docs" / "facts.md").read_text(encoding="utf-8")
    assert "SQL lessons" not in facts and "no mobile-app lessons" in facts


@pytest.mark.parametrize("lang", ("hy", "ru"))
def test_ad_text_states_the_final_project(app, ad, lang):
    """LND-20: the ad (Erik's edit, 2026-12-18) lists the same final project as the page — each item word for word."""
    items = app.extensions["content"][lang]["learn"]["result"]["items"]
    line = next(x for x in ad["text"][lang].splitlines() if "GitHub" in x and items[0] in x)
    assert all(item in line for item in items), line
