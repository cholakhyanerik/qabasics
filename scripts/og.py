"""Render the site's images with headless Chrome or Edge (stdlib only; fonts as data URIs, so no network).

`uv run scripts/og.py`        → social previews app/static/og/og-<lang>.png (1200×630), texts from app/content/<lang>.json
                                → meta.og; re-run after changing meta.og or the design.
`uv run scripts/og.py story`  → Instagram Story docs/assets/story-hy.png (1080×1920, LND-30; not on the site), text = the
                                approved «## Story» block of docs/ads.md; re-run after changing that block or the design.
"""
from __future__ import annotations

import base64
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "app" / "static" / "fonts"
OUT = ROOT / "app" / "static" / "og"
ADS = ROOT / "docs" / "ads.md"
STORY = ROOT / "docs" / "assets" / "story-hy.png"
STORY_SIZE = (1080, 1920)
LANGS = ("hy", "ru", "en")
BROWSERS = (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            "google-chrome", "chromium", "msedge")
# Site palette (app/static/style.css :root; this script cannot read CSS variables — tests/test_build.py checks the accent)
PALETTE = ":root{--accent:#0f6e52;--accent-dark:#0f4c3a;--accent-bg:#f2f8f5;--text:#2b333a;--muted:#525c66;--ink:#101418}"


def font_faces() -> str:
    faces = []
    for path in sorted(FONTS.glob("*.woff2")):
        family = "Noto Sans Armenian" if path.name.startswith("noto") else "IBM Plex Sans"
        weight = path.stem.rsplit("-", 1)[1]
        data = base64.b64encode(path.read_bytes()).decode()
        faces.append(f'@font-face{{font-family:"{family}";font-weight:{weight};src:url(data:font/woff2;base64,{data}) format("woff2")}}')
    return "\n".join(faces)


def page(lang: str, size: tuple[int, int], css: str, body: str) -> str:
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><style>
{font_faces()}
{PALETTE}
*{{box-sizing:border-box;margin:0}}
body{{width:{size[0]}px;height:{size[1]}px;background:#fff;color:var(--text);
  font-family:"IBM Plex Sans","Noto Sans Armenian",sans-serif;display:flex;flex-direction:column}}
.brand{{font-weight:700;color:var(--ink)}} .brand span{{color:var(--accent)}}
.bar{{height:8px;border-radius:4px;background:var(--accent)}}
{css}
</style></head><body>{body}</body></html>"""


def card(lang: str, og: dict, note: str) -> str:
    e = html.escape
    chips = "".join(f"<li>{e(c)}</li>" for c in og["chips"])
    css = """body{padding:72px 80px} .brand{font-size:30px}
h1{margin-top:56px;font-size:76px;line-height:1.1;font-weight:700;color:var(--accent-dark)}
p{margin-top:18px;font-size:32px;color:var(--muted)}
.bar{width:128px;margin-top:36px}
ul{list-style:none;padding:0;margin-top:auto;display:flex;gap:16px;flex-wrap:wrap}
li{padding:14px 24px;border:2px solid var(--accent);border-radius:12px;background:var(--accent-bg);font-size:26px;font-weight:600;color:var(--accent-dark)}
.note{position:absolute;right:80px;top:76px;font-size:24px;color:var(--accent);font-weight:600}"""
    body = (f'<div class="brand">qa<span>basics</span></div><div class="note">{e(note)}</div>'
            f'<h1>{e(og["title"])}</h1><p>{e(og["subtitle"])}</p><div class="bar"></div><ul>{chips}</ul>')
    return page(lang, (1200, 630), css, body)


def story_text(ads: str) -> tuple[list[str], str]:
    """The approved Story lines of docs/ads.md («## Story» text block) and the URL of its link sticker line."""
    start = ads.index("```\n", ads.index("\n## Story")) + 4
    *lines, sticker = ads[start:ads.index("\n```", start)].splitlines()
    return lines, re.fullmatch(r"\[link sticker → (https://\S+)\]", sticker)[1]


def story(lines: list[str]) -> str:
    """One 9:16 frame: title, a card per stage (label + big lesson count), the price (any « · » parts after it
    go below as lines), then an arrow over an empty spot for the link sticker (y ≈ 1520–1670). Top and bottom 250 px stay clear of Instagram's buttons."""
    e = html.escape
    title, *stages, offer = lines
    price, *more = offer.split(" · ")
    cards = "".join(f"<li><span>{e(label)}՝</span><b>{e(count)}</b></li>"
                    for label, count in (s.rsplit("՝ ", 1) for s in stages))
    css = """body{padding:250px 88px} .brand{font-size:44px}
h1{margin-top:56px;font-size:100px;line-height:1.08;font-weight:700;color:var(--accent-dark);text-wrap:balance}
.bar{width:160px;margin-top:44px}
ul{list-style:none;padding:0;margin-top:52px;display:grid;gap:28px}
li{padding:34px 48px 30px;border:3px solid var(--accent);border-radius:20px;background:var(--accent-bg)}
li span{display:block;font-size:40px;font-weight:600;color:var(--accent-dark)}
li b{display:block;margin-top:2px;font-size:84px;line-height:1.1;font-weight:700;color:var(--accent-dark)}
.price{align-self:flex-start;margin-top:52px;padding:22px 40px;border-radius:16px;background:var(--accent);color:#fff;font-size:52px;font-weight:700}
.free{margin-top:22px;font-size:44px;font-weight:600;color:var(--accent)}
.sticker{margin-top:auto;height:200px;display:flex;justify-content:center}"""
    arrow = ('<svg width="72" height="44" viewBox="0 0 72 44" aria-hidden="true"><path d="M8 8l28 28L64 8" fill="none" '
             'stroke="var(--accent)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    body = (f'<div class="brand">qa<span>basics</span></div><h1>{e(title)}</h1><div class="bar"></div><ul>{cards}</ul>'
            f'<div class="price">{e(price)}</div>{"".join(f'<div class="free">{e(m)}</div>' for m in more)}'
            f'<div class="sticker">{arrow}</div>')
    return page("hy", STORY_SIZE, css, body)


def browser() -> str:
    for b in BROWSERS:
        if Path(b).is_file() or shutil.which(b):
            return b
    sys.exit("Chrome or Edge not found")


def shoot(exe: str, doc: str, target: Path, size: tuple[int, int], tmp: Path) -> None:
    source = tmp / f"{target.stem}.html"
    source.write_text(doc, encoding="utf-8")
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--user-data-dir={tmp / 'profile'}", f"--window-size={size[0]},{size[1]}",
                    f"--screenshot={target}", source.as_uri()], check=True, capture_output=True, timeout=60)
    print(f"{target.relative_to(ROOT).as_posix()}: {target.stat().st_size // 1024} KB")


def main(argv: list[str]) -> int:
    exe = browser()
    with tempfile.TemporaryDirectory() as tmp:
        if argv[1:] == ["story"]:
            lines, _ = story_text(ADS.read_text(encoding="utf-8"))
            shoot(exe, story(lines), STORY, STORY_SIZE, Path(tmp))
            return 0
        OUT.mkdir(parents=True, exist_ok=True)
        for lang in LANGS:
            t = json.loads((ROOT / "app" / "content" / f"{lang}.json").read_text(encoding="utf-8"))
            shoot(exe, card(lang, t["meta"]["og"], t["hero"]["note"]), OUT / f"og-{lang}.png", (1200, 630), Path(tmp))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
