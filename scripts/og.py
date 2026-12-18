"""Make the social preview images app/static/og/og-<lang>.png (1200×630) — run: `uv run scripts/og.py`.

Stdlib only: renders a small HTML card in the site design (fonts as data URIs, texts from app/content/<lang>.json → meta.og)
and screenshots it with headless Chrome or Edge. Re-run after changing meta.og or the design.
"""
from __future__ import annotations

import base64
import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "app" / "static" / "fonts"
OUT = ROOT / "app" / "static" / "og"
LANGS = ("hy", "ru", "en")
BROWSERS = (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            "google-chrome", "chromium", "msedge")


def font_faces() -> str:
    faces = []
    for path in sorted(FONTS.glob("*.woff2")):
        family = "Noto Sans Armenian" if path.name.startswith("noto") else "IBM Plex Sans"
        weight = path.stem.rsplit("-", 1)[1]
        data = base64.b64encode(path.read_bytes()).decode()
        faces.append(f'@font-face{{font-family:"{family}";font-weight:{weight};src:url(data:font/woff2;base64,{data}) format("woff2")}}')
    return "\n".join(faces)


def card(lang: str, og: dict, note: str) -> str:
    e = html.escape
    chips = "".join(f"<li>{e(c)}</li>" for c in og["chips"])
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><style>
{font_faces()}
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;padding:72px 80px;background:#fff;color:#2b333a;
  font-family:"IBM Plex Sans","Noto Sans Armenian",sans-serif;display:flex;flex-direction:column}}
.brand{{font-size:30px;font-weight:700;color:#101418}} .brand span{{color:#0f6e52}}
h1{{margin-top:56px;font-size:76px;line-height:1.1;font-weight:700;color:#0f4c3a}}
p{{margin-top:18px;font-size:32px;color:#525c66}}
.bar{{width:128px;height:8px;border-radius:4px;background:#0f6e52;margin-top:36px}}
ul{{list-style:none;padding:0;margin-top:auto;display:flex;gap:16px;flex-wrap:wrap}}
li{{padding:14px 24px;border:2px solid #0f6e52;border-radius:12px;background:#f2f8f5;font-size:26px;font-weight:600;color:#0f4c3a}}
.note{{position:absolute;right:80px;top:76px;font-size:24px;color:#0f6e52;font-weight:600}}
</style></head><body>
<div class="brand">qa<span>basics</span></div><div class="note">{e(note)}</div>
<h1>{e(og["title"])}</h1><p>{e(og["subtitle"])}</p><div class="bar"></div><ul>{chips}</ul>
</body></html>"""


def browser() -> str:
    for b in BROWSERS:
        if Path(b).is_file() or shutil.which(b):
            return b
    sys.exit("Chrome or Edge not found")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    exe = browser()
    with tempfile.TemporaryDirectory() as tmp:
        for lang in LANGS:
            t = json.loads((ROOT / "app" / "content" / f"{lang}.json").read_text(encoding="utf-8"))
            page = Path(tmp) / f"og-{lang}.html"
            page.write_text(card(lang, t["meta"]["og"], t["hero"]["note"]), encoding="utf-8")
            target = OUT / f"og-{lang}.png"
            subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            f"--user-data-dir={Path(tmp) / 'profile'}", "--window-size=1200,630",
                            f"--screenshot={target}", page.as_uri()], check=True, capture_output=True, timeout=60)
            print(f"{target.relative_to(ROOT).as_posix()}: {target.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
