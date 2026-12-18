"""Freeze the Flask app to static HTML in site/ (run: `uv run build.py`)."""
from __future__ import annotations

from flask_frozen import Freezer

from app import LANGS, create_app


def build() -> list[str]:
    app = create_app()
    freezer = Freezer(app)

    @freezer.register_generator
    def pages():  # noqa: ANN202 — Frozen-Flask generator: one landing page per language
        for lang in LANGS:
            yield "main.page", {"lang": lang}

    return sorted(freezer.freeze())


if __name__ == "__main__":
    urls = build()
    print(f"built {len(urls)} URL(s) into site/: {', '.join(urls)}")
