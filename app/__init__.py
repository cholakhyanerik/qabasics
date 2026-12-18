"""qabasics — Flask app factory. The app is frozen to static HTML by `build.py` (Cloudflare Pages serves files only)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from flask import Flask

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("hy", "ru", "en")  # Armenian first: the default language (rule 14)
DEFAULT_LANG = "hy"
SITE_URL = "https://qabasics.pages.dev"  # switch to https://qabasics.com once the domain is live (LND-0)


def load_content() -> dict[str, dict[str, Any]]:
    """Texts per language from app/content/<lang>.json (same keys in every file)."""
    base = Path(__file__).parent / "content"
    return {lang: json.loads((base / f"{lang}.json").read_text(encoding="utf-8")) for lang in LANGS}


def create_app(config: dict[str, Any] | None = None) -> Flask:
    app = Flask(__name__)
    app.config.update(
        SITE_URL=SITE_URL,
        FREEZER_DESTINATION=str(ROOT / "site"),
        FREEZER_RELATIVE_URLS=False,  # root-relative /hy/ links: relative ones end in index.html → extra 308 on Pages
        FREEZER_REMOVE_EXTRA_FILES=True,
    )
    if config:
        app.config.update(config)
    app.extensions["content"] = load_content()

    from .views import bp
    app.register_blueprint(bp)
    return app
