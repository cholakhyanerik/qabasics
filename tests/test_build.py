"""The frozen site: every language, no personal data, every internal link resolves."""
from __future__ import annotations

import re
from pathlib import Path

from app import LANGS
from scripts.checks import PERSONAL

LINK = re.compile(r'(?:href|src)="(/[^"#]*)"')


def test_every_language_is_built(built: Path):
    assert (built / "index.html").is_file()
    for lang in LANGS:
        assert f'lang="{lang}"' in (built / lang / "index.html").read_text(encoding="utf-8")


def test_no_personal_data(built: Path):
    for path in built.rglob("*"):
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            for what, rx in PERSONAL.items():
                assert not rx.search(text), f"{what} in {path.relative_to(built)}"


def test_internal_links_resolve(built: Path):
    for page in built.rglob("*.html"):
        for url in LINK.findall(page.read_text(encoding="utf-8")):
            target = built / url.lstrip("/")
            assert (target / "index.html" if url.endswith("/") else target).is_file(), f"{page.relative_to(built)} → {url}"


def test_no_direct_contact_links(built: Path):
    """Contact goes only through the list.am ad (rule 9): no tel:, mailto: or messenger links."""
    for page in built.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        for scheme in ("tel:", "mailto:", "sms:", "t.me/", "wa.me/", "viber:"):
            assert scheme not in html, f"{scheme} in {page.relative_to(built)}"


def test_ad_url_is_a_list_am_ad():
    from app import AD_URL
    assert AD_URL == "" or re.fullmatch(r"https://www\.list\.am/(?:[a-z]{2}/)?item/\d+", AD_URL), AD_URL


def test_sharing_preview(built: Path):
    """Every page names its own 1200×630 PNG preview, and the file exists with that size."""
    import struct
    for lang in LANGS:
        html = (built / lang / "index.html").read_text(encoding="utf-8")
        assert f'/static/og/og-{lang}.png"' in html and 'property="og:title"' in html and "summary_large_image" in html
        png = (built / "static" / "og" / f"og-{lang}.png").read_bytes()
        assert png[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", png[16:24]) == (1200, 630)
    assert (built / "static" / "favicon.svg").is_file()


def test_accent_colour_is_the_same_everywhere():
    """theme-color, favicon and the preview script cannot read CSS variables → they must equal --accent."""
    root = Path(__file__).resolve().parent.parent
    accent = re.search(r"--accent:\s*(#[0-9a-f]{6})", (root / "app/static/style.css").read_text(encoding="utf-8")).group(1)
    for f in ("app/templates/base.html", "app/static/favicon.svg", "scripts/og.py"):
        assert accent in (root / f).read_text(encoding="utf-8"), f


def test_contact_button_opens_the_ad_in_the_page_language(built: Path):
    from app import AD_URL
    if not AD_URL:
        return
    item = AD_URL.rsplit("/", 1)[1]
    for lang in LANGS:
        html = (built / lang / "index.html").read_text(encoding="utf-8")
        prefix = "" if lang == "hy" else f"{lang}/"
        assert f'href="https://www.list.am/{prefix}item/{item}"' in html, lang
