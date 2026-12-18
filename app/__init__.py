"""qabasics — Flask app factory. The app is frozen to static HTML by `build.py` (Cloudflare Pages serves files only)."""
from __future__ import annotations

import hashlib
import json
from functools import cache
from pathlib import Path
from typing import Any

from flask import Flask

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("hy", "ru", "en")  # Armenian first: the default language (rule 14)
DEFAULT_LANG = "hy"
SITE_URL = "https://qabasics.com"  # own domain since 2026-12-18 (LND-0); qabasics.pages.dev gets noindex (_headers)
AD_URL = "https://www.list.am/item/995486305"  # direct link to Erik's list.am ad (LND-7); empty → the ad title is shown instead


def plural_form(lang: str, n: int) -> str:
    """Which form of a noun follows the whole number n (CLDR category names): ru «1 месяц / 2 месяца / 5 месяцев»
    (one / few / many by the last digits; 11–14 are «many»), en «1 month / 2 months» (one / other); Armenian keeps the
    noun singular after any number (2 ամիս), so it has one form, «other». The JSON holds exactly these keys (tested)."""
    if lang == "ru":
        if n % 10 == 1 and n % 100 != 11:
            return "one"
        return "few" if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else "many"
    return "one" if lang == "en" and n == 1 else "other"


def load_content() -> dict[str, dict[str, Any]]:
    """Texts per language from app/content/<lang>.json (same keys in every file, except the forms of a word after a
    number: their keys are the language's `plural_form` categories)."""
    base = Path(__file__).parent / "content"
    return {lang: json.loads((base / f"{lang}.json").read_text(encoding="utf-8")) for lang in LANGS}


def load_articles() -> dict[str, list[dict[str, Any]]]:
    """Articles per language from app/content/articles/<lang>/<slug>.json (LND-25), in `position` order; the file name is
    the slug, the same in every language (tested)."""
    base = Path(__file__).parent / "content" / "articles"
    return {lang: sorted(({"slug": f.stem, **json.loads(f.read_text(encoding="utf-8"))} for f in (base / lang).glob("*.json")),
                         key=lambda a: a["position"]) for lang in LANGS}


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
    articles = app.extensions["articles"] = load_articles()
    app.config["CONTACT"] = load_contact()

    from .models import db, seed
    db.init_app(app)
    with app.app_context():
        db.create_all()
        seed(content, articles)

    @cache
    def fingerprint(filename: str) -> str:
        return hashlib.sha256((Path(app.static_folder) / filename).read_bytes()).hexdigest()[:10]

    @app.url_defaults
    def bust_cache(endpoint: str, values: dict[str, Any]) -> None:
        """CSS and JS get ?v=<content hash>: a changed file gets a new URL, so a browser never pairs new HTML with an old
        cached style.css (2026-12-18: Chrome kept the old CSS and the theme button broke). Fonts are left alone: the
        preload URL must equal the one in style.css."""
        if endpoint == "static" and values.get("filename", "").endswith((".css", ".js")) and "v" not in values:
            values["v"] = fingerprint(values["filename"])

    @app.template_filter("amd")
    def amd(n: int) -> str:
        """5000 → «5 000» with a non-breaking space, so a price never wraps."""
        return f"{n:,}".replace(",", "\u00a0")

    @app.template_filter("plural")
    def plural(forms: dict[str, str], n: int, lang: str) -> str:
        """{"one": "Срок: {n} месяц", "few": …, "many": …} | plural(5, "ru") → «Срок: 5 месяцев»."""
        return forms[plural_form(lang, n)].format(n=n)

    from .views import bp
    app.register_blueprint(bp)
    return app
