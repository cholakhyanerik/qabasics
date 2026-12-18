"""Routes: `/` picks a language, `/<lang>/` is the landing page in that language."""
from __future__ import annotations

import mimetypes

from flask import Blueprint, Response, abort, current_app, render_template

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


def _file(template: str, name: str) -> Response:
    """A generated file at the site root; the MIME type is what Frozen-Flask expects for that file name."""
    mimetype = mimetypes.guess_type(name)[0] or "application/octet-stream"
    return Response(render_template(template, langs=LANGS), mimetype=mimetype)


@bp.get("/_headers")
def headers() -> Response:
    """Cloudflare Pages reads this file and does not serve it."""
    return _file("_headers.txt", "_headers")


@bp.get("/robots.txt")
def robots() -> Response:
    return _file("robots.txt", "robots.txt")


@bp.get("/sitemap.xml")
def sitemap() -> Response:
    return _file("sitemap.xml", "sitemap.xml")
