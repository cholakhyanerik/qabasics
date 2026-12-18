"""Freeze the Flask app to static HTML in site/ (run: `uv run build.py`)."""
from __future__ import annotations

from pathlib import Path

from flask_frozen import Freezer

from app import LANGS, create_app
from app.models import db


def build(destination: Path | None = None) -> list[str]:
    """Freeze to site/ (or `destination`, used by the tests); returns the built URLs."""
    app = create_app({"FREEZER_DESTINATION": str(destination)} if destination else None)
    freezer = Freezer(app)

    @freezer.register_generator
    def pages():  # noqa: ANN202 — Frozen-Flask generator: the landing page and every article, per language
        for lang in LANGS:
            yield "main.page", {"lang": lang}
            for a in app.extensions["articles"][lang]:
                yield "main.article", {"lang": lang, "slug": a["slug"]}

    urls = sorted(freezer.freeze())
    with app.app_context():
        db.engine.dispose()  # close the in-memory SQLite cleanly
    return urls


if __name__ == "__main__":
    urls = build()
    print(f"built {len(urls)} URL(s) into site/: {', '.join(urls)}")
