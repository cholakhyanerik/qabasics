from __future__ import annotations

import re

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


@pytest.mark.parametrize("lang", LANGS)
def test_theme_toggle(client, lang):
    """Light / dark: the toggle is a real button with a label, hidden until theme.js runs; theme.js loads before paint."""
    html = client.get(f"/{lang}/").get_data(as_text=True)
    assert '<button class="theme" type="button" aria-pressed="false" aria-label="' in html and " hidden>" in html
    head = html[:html.index("</head>")]
    assert re.search(r'<script src="/static/theme\.js\?v=[0-9a-f]+"></script>', head)  # classic, blocking: no flash
    assert head.count('name="theme-color"') == 2


def test_dark_palette_is_complete():
    """Every colour variable of the light theme has a dark value."""
    import re
    from pathlib import Path
    css = (Path(__file__).resolve().parent.parent / "app/static/style.css").read_text(encoding="utf-8")
    light = css[css.index(":root {"):css.index("}", css.index(":root {"))]
    dark = css[css.index(':root[data-theme="dark"]'):]
    dark = dark[:dark.index("}")]
    colours = {m for m in re.findall(r"(--[\w-]+):\s*#", light)}
    assert colours == {m for m in re.findall(r"(--[\w-]+):\s*#", dark)}
