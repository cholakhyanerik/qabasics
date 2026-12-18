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
