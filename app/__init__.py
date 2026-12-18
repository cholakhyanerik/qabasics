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
AD_URL = "https://www.list.am/item/995486305"  # direct link to Erik's list.am ad (LND-7); empty → the ad title is shown instead


def load_content() -> dict[str, dict[str, Any]]:
    """Texts per language from app/content/<lang>.json (same keys in every file)."""
    base = Path(__file__).parent / "content"
    return {lang: json.loads((base / f"{lang}.json").read_text(encoding="utf-8")) for lang in LANGS}


def load_contact() -> dict[str, str]:
    """Erik's public contacts (app/content/contact.json) — the only personal data allowed on the site (rule 9)."""
    data = json.loads((Path(__file__).parent / "content" / "contact.json").read_text(encoding="utf-8"))
    return {k: v for k, v in data.items() if not k.startswith("_")}


def create_app(config: dict[str, Any] | None = None) -> Flask:
    app = Flask(__name__)
    app.config.update(
        SITE_URL=SITE_URL,
        AD_URL=AD_URL,
        SQLALCHEMY_DATABASE_URI="sqlite://",  # in-memory, seeded from app/content/ at start-up
        FREEZER_DESTINATION=str(ROOT / "site"),
        FREEZER_RELATIVE_URLS=False,  # root-relative /hy/ links: relative ones end in index.html → extra 308 on Pages
        FREEZER_REMOVE_EXTRA_FILES=True,
    )
    if config:
        app.config.update(config)
    content = app.extensions["content"] = load_content()
    app.config["CONTACT"] = load_contact()

    from .models import db, seed
    db.init_app(app)
    with app.app_context():
        db.create_all()
        seed(content)

    @app.template_filter("amd")
    def amd(n: int) -> str:
        """5000 → «5 000» with a non-breaking space, so a price never wraps."""
        return f"{n:,}".replace(",", "\u00a0")

    from .views import bp
    app.register_blueprint(bp)
    return app
