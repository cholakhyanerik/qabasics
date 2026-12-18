"""Routes: `/` picks a language, `/<lang>/` is the landing page in that language."""
from __future__ import annotations

from flask import Blueprint, abort, current_app, render_template

from . import DEFAULT_LANG, LANGS
from .models import page_data

bp = Blueprint("main", __name__)


@bp.get("/")
def pick_language() -> str:
    return render_template("pick.html", langs=LANGS, default=DEFAULT_LANG,
                           content=current_app.extensions["content"])


@bp.get("/<lang>/")
def page(lang: str) -> str:
    if lang not in LANGS:
        abort(404)
    return render_template("index.html", lang=lang, langs=LANGS, t=current_app.extensions["content"][lang],
                           content=current_app.extensions["content"], **page_data(lang))
