"""Security headers, robots.txt and sitemap.xml at the site root (LND-8, .claude/rules/deploy.md)."""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from app import LANGS


def rules(text: str) -> dict[str, list[str]]:
    """Parse _headers: path pattern → header lines."""
    out: dict[str, list[str]] = {}
    current = None
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if line[0].isspace():
            out[current].append(line.strip())
        else:
            current = line.strip()
            out[current] = []
    return out


def test_security_headers(built: Path):
    r = rules((built / "_headers").read_text(encoding="utf-8"))
    every = "\n".join(r["/*"])
    for header in ("Content-Security-Policy:", "X-Content-Type-Options: nosniff", "Referrer-Policy: strict-origin-when-cross-origin",
                   "Permissions-Policy:", "X-Frame-Options: DENY"):
        assert header in every
    csp = next(h for h in r["/*"] if h.startswith("Content-Security-Policy:"))
    assert "unsafe-inline" not in csp and "unsafe-eval" not in csp and "script-src 'self'" in csp
    assert all(len(line) <= 2000 for lines in r.values() for line in lines)  # Pages limit per line


def test_no_conflicting_cache_control(built: Path):
    """Pages joins a header set by several matching rules → every narrower rule that sets Cache-Control detaches it first."""
    r = rules((built / "_headers").read_text(encoding="utf-8"))
    for pattern, lines in r.items():
        if any(h.startswith("Cache-Control:") for h in lines):
            assert lines[0] == "! Cache-Control", pattern
    assert r["/static/fonts/*"][0] == "! Cache-Control"


def test_html_keeps_pages_default_cache_and_compression(built: Path):
    """No `no-transform` anywhere (1.7.2 → 1.8.0): it switched off edge compression of HTML (13 KB instead of 4 KB);
    HTML keeps Pages' default Cache-Control (revalidate)."""
    text = (built / "_headers").read_text(encoding="utf-8")
    assert "no-transform" not in text
    assert not any(h.startswith("Cache-Control") for h in rules(text)["/*"])


# The only third-party script (Erik, 2026-12-18): Cloudflare Web Analytics, injected by the qabasics.com zone as
# …/beacon.min.js/v<hash>. The trailing "/" allows that one path only (a path without "/" must match exactly → blocked).
BEACON = "https://static.cloudflareinsights.com/beacon.min.js/"


def csp(built: Path) -> dict[str, list[str]]:
    """CSP of every page: directive → its sources."""
    line = next(h for h in rules((built / "_headers").read_text(encoding="utf-8"))["/*"] if h.startswith("Content-Security-Policy:"))
    return {name: sources for name, *sources in (part.split() for part in line.split(":", 1)[1].split(";"))}


def test_csp_allows_exactly_one_external_source_the_analytics_beacon(built: Path):
    d = csp(built)
    external = [(name, src) for name, sources in d.items() for src in sources if src not in ("'self'", "'none'")]
    assert external == [("script-src", BEACON)]  # no other host, scheme, wildcard, 'unsafe-*', hash or nonce
    assert d["default-src"] == ["'none'"] and d["script-src"] == ["'self'", BEACON]
    assert d["connect-src"] == ["'self'"]  # beacon data goes to our own /cdn-cgi/rum (proxied zone)


def test_html_has_no_inline_script_or_style(built: Path):
    """Our pages load only their own files; the beacon is added by the Cloudflare zone, never by our HTML."""
    for page in built.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        assert not re.search(r"<script(?![^>]*\bsrc=)[^>]*>", html), page
        assert all(src.startswith("/static/") for src in re.findall(r'<script[^>]*\bsrc="([^"]+)"', html)), page
        assert "<style" not in html and " style=" not in html and " on" + "click=" not in html, page


def test_robots_and_sitemap(app, built: Path):
    """Every page in every language: the landing pages first, then each article (LND-25); each URL lists its translations."""
    site = app.config["SITE_URL"]
    assert f"Sitemap: {site}/sitemap.xml" in (built / "robots.txt").read_text(encoding="utf-8")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    paths = ["", *(f"articles/{a['slug']}/" for a in app.extensions["articles"]["hy"])]
    assert len(paths) == 3  # the landing page + two articles
    urls = ET.parse(built / "sitemap.xml").getroot().findall("s:url", ns)
    assert [u.find("s:loc", ns).text for u in urls] == [f"{site}/{lang}/{path}" for path in paths for lang in LANGS]
    for u in urls:  # every built page exists, and its alternates are the same page in each language
        loc = u.find("s:loc", ns).text
        assert (built / loc.removeprefix(site + "/") / "index.html").is_file(), loc
        path = loc.removeprefix(site + "/").split("/", 1)[1]
        alts = {a.get("hreflang"): a.get("href") for a in u.findall("x:link", ns)}
        assert alts == {**{l: f"{site}/{l}/{path}" for l in LANGS}, "x-default": f"{site}/" + (f"hy/{path}" if path else "")}


def test_pages_dev_copy_is_kept_out_of_search(app, built: Path):
    """Own domain live (LND-0) → only qabasics.pages.dev says noindex, never the real site (no duplicate in search)."""
    assert not app.config["SITE_URL"].endswith(".pages.dev")
    r = rules((built / "_headers").read_text(encoding="utf-8"))
    assert r["https://qabasics.pages.dev/*"] == ["X-Robots-Tag: noindex"]
    others = [h for pattern, hs in r.items() if pattern != "https://qabasics.pages.dev/*" for h in hs]
    assert not any(h.lower().startswith("x-robots-tag") for h in others)


def test_csp_lets_the_page_read_its_own_robots_txt(built: Path):
    """Lighthouse fetches /robots.txt from the page; with default-src 'none' that needs connect-src 'self'."""
    csp = next(h for h in rules((built / "_headers").read_text(encoding="utf-8"))["/*"] if h.startswith("Content-Security-Policy:"))
    assert "connect-src 'self'" in csp
    assert (built / "robots.txt").read_text(encoding="utf-8").endswith("\n")
