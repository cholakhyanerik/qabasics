"""The frozen site: every language, no personal data, every internal link resolves."""
from __future__ import annotations

import re
from pathlib import Path

from app import LANGS
from scripts.checks import personal_hits

LINK = re.compile(r'(?:href|src)="(/[^"#?]*)')


def test_every_language_is_built(built: Path):
    assert (built / "index.html").is_file()
    for lang in LANGS:
        assert f'lang="{lang}"' in (built / lang / "index.html").read_text(encoding="utf-8")


def test_no_personal_data(built: Path):
    for path in built.rglob("*"):
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            assert not personal_hits(text), f"{personal_hits(text)} in {path.relative_to(built)}"


def test_internal_links_resolve(built: Path):
    for page in built.rglob("*.html"):
        for url in LINK.findall(page.read_text(encoding="utf-8")):
            target = built / url.lstrip("/")
            assert (target / "index.html" if url.endswith("/") else target).is_file(), f"{page.relative_to(built)} → {url}"


def test_contact_links_are_only_the_published_ones(app, built: Path):
    """Contacts (rule 9): exactly Erik's published phone, Telegram and email (app/content/contact.json) — no others."""
    c = app.config["CONTACT"]
    for lang in LANGS:
        html = (built / lang / "index.html").read_text(encoding="utf-8")
        assert re.findall(r'href="tel:([^"]+)"', html) == [c["phone"]]
        assert re.findall(r'href="mailto:([^"]+)"', html) == [c["email"]]
        assert re.findall(r'href="https://t\.me/([^"]+)"', html) == [c["telegram"]]
        for scheme in ("sms:", "wa.me/", "viber:"):
            assert scheme not in html


def test_other_phones_and_emails_are_still_caught():
    fake_phone, fake_mail = "+374" + " 99 12 34 56", "someone" + "@" + "example.com"  # split: the repo scan must not see them
    assert len(personal_hits(f"call {fake_phone}, mail {fake_mail}")) == 2
    assert not personal_hits("+374 41 176 871 · +37441176871 · cholakhyanerik@gmail.com")


def test_bank_details_are_caught():
    """Erik gives bank details only personally (LND-22): an account / card number or a tax ID fails the checks."""
    account, tin = "2470" + "0123 4567 8901", "ՀՎՀՀ" + " 0123" + "4567"  # split: the repo scan must not see them
    hits = [kind for kind, _ in personal_hits(f"pay to {account} / {account.replace(' ', '')}, {tin}")]
    assert hits == ["bank account or card number", "bank account or card number", "tax ID (ՀՎՀՀ / ИНН / TIN)"]
    assert not personal_hits("8 lessons · 36 000 AMD · 21 600 AMD · 2026-12-18 · 60 minutes")


def test_bank_names_swift_and_long_tax_ids_are_caught():
    """Erik, 2026-12-18: not even the bank's name goes on the site or into the repo."""
    names = ["Amer" + "iabank", "Ards" + "hinbank", "AC" + "BA", "Ինեկո" + "բանկ", "Эвока" + " Банк", "Convers" + "e Bank"]
    swift, tin = "ARMI" + "AM22", "ИНН" + ": 0123" + " 4567 89"
    for text in [*names, f"SWIFT {swift}", tin]:
        assert personal_hits(f"pay at {text} please"), text
    assert not personal_hits("Bank transfer to my account · банковским переводом · բանկային փոխանցումով · PROGRAMME · STREAMING")

def test_ad_url_is_a_list_am_ad():
    from app import AD_URL
    assert AD_URL == "" or re.fullmatch(r"https://www\.list\.am/(?:[a-z]{2}/)?item/\d+", AD_URL), AD_URL


def test_sharing_preview(built: Path):
    """Every page names its own 1200×630 PNG preview, and the file exists with that size."""
    import struct
    for lang in LANGS:
        for page in (built / lang).rglob("index.html"):  # the landing page and every article
            html = page.read_text(encoding="utf-8")
            assert f'/static/og/og-{lang}.png"' in html and 'property="og:title"' in html and "summary_large_image" in html, page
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


def test_css_and_js_urls_change_with_their_content(built: Path):
    """Every CSS / JS link carries ?v=<hash of the file>, so new HTML never meets an old cached file."""
    import hashlib
    for page in built.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        for path, v in re.findall(r'(?:href|src)="(/static/[^"?]+\.(?:css|js))\?v=([0-9a-f]+)"', html):
            assert hashlib.sha256((built / path.lstrip("/")).read_bytes()).hexdigest().startswith(v), (page, path)
        assert not re.search(r'(?:href|src)="/static/[^"?]+\.(?:css|js)"', html), f"unversioned CSS/JS in {page}"


def test_rule_1_version_notes_are_found():
    """checks.py compares the system Python and Node with CLAUDE.md rule 1, so both notes must match its patterns
    (until 2026-12-19 neither did, and a Node update went unnoticed)."""
    from scripts.checks import ROOT, VERSION_NOTES
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    for name, _cmd, rx in VERSION_NOTES:
        assert re.search(rx, text), f"CLAUDE.md rule 1 has no {name} version note"
