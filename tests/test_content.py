"""Texts: same structure in every language, prices and format exactly as in the list.am ad (docs/ad.md)."""
from __future__ import annotations

from typing import Any

import pytest

from app import LANGS
from app.models import Price, db


def shape(node: Any, path: str = "") -> set[str]:
    """Every key path, with list lengths, so a missing key or list item in one language shows up."""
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
def test_prices_equal_the_ad(app, lang):
    with app.app_context():
        prices = {p.kind: (p.minutes, p.amd) for p in db.session.scalars(db.select(Price).filter_by(lang=lang))}
    assert prices == {"individual": (60, 5000), "group": (60, 3000)}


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
