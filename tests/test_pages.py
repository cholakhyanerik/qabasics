from __future__ import annotations

import pytest

from app import LANGS


@pytest.mark.parametrize("lang", LANGS)
def test_page_has_its_language(client, lang):
    r = client.get(f"/{lang}/")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert f'<html lang="{lang}">' in html
    for other in LANGS:  # hreflang links to every language
        assert f'hreflang="{other}"' in html


def test_root_offers_every_language(client):
    html = client.get("/").get_data(as_text=True)
    for lang in LANGS:
        assert f'href="/{lang}/"' in html


def test_unknown_language_is_404(client):
    assert client.get("/de/").status_code == 404
    assert client.get("/404.html").status_code == 200


@pytest.mark.parametrize("lang", LANGS)
def test_language_switcher(client, lang):
    """Every page links to all three languages and marks its own one as current (works without JS)."""
    html = client.get(f"/{lang}/").get_data(as_text=True)
    nav = html[html.index('<ul class="langs">'):html.index("</nav>")]
    for other in LANGS:
        assert f'href="/{other}/"' in nav
    assert nav.count('aria-current="page"') == 1
    assert f'href="/{lang}/" hreflang="{lang}" lang="{lang}" title=' in nav.split('aria-current="page"')[0].rsplit("<li>", 1)[1]


def test_not_found_page(client):
    """Unknown URLs get a real 404 in all three languages (site/404.html on Pages)."""
    r = client.get("/nope/")
    assert r.status_code == 404
    html = r.get_data(as_text=True)
    assert 'content="noindex"' in html
    for lang in LANGS:
        assert f'href="/{lang}/"' in html
