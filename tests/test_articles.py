"""Articles (LND-25): /<lang>/articles/<slug>/ in every language, with canonical, hreflang, preview, links from home."""
from __future__ import annotations

import re

import pytest

from app import LANGS, SITE_URL
from tests.test_content import shape

SLUGS = ("how-to-become-a-tester", "junior-qa-interview-questions")
PAGES = [(lang, slug) for lang in LANGS for slug in SLUGS]


def test_every_article_exists_in_every_language_with_the_same_structure(app):
    arts = app.extensions["articles"]
    for lang in LANGS:
        assert tuple(a["slug"] for a in arts[lang]) == SLUGS, lang
    for i, slug in enumerate(SLUGS):
        ru = arts["ru"][i]
        for lang in LANGS:  # same blocks in the same order, same internal links
            a = arts[lang][i]
            assert [list(b) for b in a["body"]] == [list(b) for b in ru["body"]], (lang, slug)
            assert shape(a) == shape(ru), (lang, slug)
            assert [b["link"]["slug"] for b in a["body"] if "link" in b] == [b["link"]["slug"] for b in ru["body"] if "link" in b]


@pytest.mark.parametrize(("lang", "slug"), PAGES)
def test_article_page(client, lang, slug):
    r = client.get(f"/{lang}/articles/{slug}/")
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    url = f"{SITE_URL}/{lang}/articles/{slug}/"
    assert f'<html lang="{lang}">' in html
    assert f'<link rel="canonical" href="{url}">' in html
    for other in LANGS:  # hreflang points to the same article in every language
        assert f'hreflang="{other}" href="{SITE_URL}/{other}/articles/{slug}/"' in html
    assert f'hreflang="x-default" href="{SITE_URL}/hy/articles/{slug}/"' in html
    assert f'property="og:url" content="{url}"' in html and 'property="og:type" content="article"' in html
    assert f'/static/og/og-{lang}.png"' in html
    assert html.count("<h1") == 1 and 'href="/' + lang + '/#contact"' in html  # one heading, a way to sign up


@pytest.mark.parametrize(("lang", "slug"), PAGES)
def test_article_language_switch_keeps_the_article(client, lang, slug):
    html = client.get(f"/{lang}/articles/{slug}/").get_data(as_text=True)
    nav = html[html.index('<ul class="langs">'):html.index("</nav>")]
    for other in LANGS:
        assert f'href="/{other}/articles/{slug}/"' in nav
    assert nav.count('aria-current="page"') == 1


@pytest.mark.parametrize("lang", LANGS)
def test_article_snippet_lengths(app, lang):
    for a in app.extensions["articles"][lang]:
        assert 20 <= len(a["meta_title"]) <= 70 and a["meta_title"].endswith(" | qabasics"), a["meta_title"]
        assert 50 <= len(a["description"]) <= 160, a["description"]


@pytest.mark.parametrize("lang", LANGS)
def test_home_links_to_every_article(client, lang):
    html = client.get(f"/{lang}/").get_data(as_text=True)
    block = html[html.index('id="articles"'):html.index('id="contact"')]
    for slug in SLUGS:
        assert f'href="/{lang}/articles/{slug}/"' in block


def test_unknown_article_is_404(client):
    assert client.get("/ru/articles/nope/").status_code == 404
    assert client.get("/de/articles/how-to-become-a-tester/").status_code == 404


@pytest.mark.parametrize("lang", LANGS)
def test_articles_promise_no_job(app, lang):
    """Editorial policy (docs/facts.md): no job guarantee anywhere."""
    for a in app.extensions["articles"][lang]:
        text = str(a).lower()
        for word in ("гарантир", "guarantee", "երաշխավոր"):
            assert word not in text, (lang, a["slug"], word)


def test_articles_are_plain_text(app):
    """Bodies are text blocks rendered with autoescape — no raw HTML in the sources."""
    for lang in LANGS:
        for a in app.extensions["articles"][lang]:
            assert not re.search(r"<[a-z/]", str(a)), (lang, a["slug"])
