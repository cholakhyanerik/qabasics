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
