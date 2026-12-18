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
