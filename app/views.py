"""Routes: `/` picks a language, `/<lang>/` is the landing page in that language."""
from __future__ import annotations

import mimetypes
from typing import Any

from flask import Blueprint, Response, abort, current_app, render_template

from . import DEFAULT_LANG, LANGS
from .models import find_article, page_data

bp = Blueprint("main", __name__)


@bp.get("/")
def pick_language() -> str:
    return render_template("pick.html", langs=LANGS, default=DEFAULT_LANG,
                           content=current_app.extensions["content"])


@bp.get("/404.html")
def not_found_page() -> str:
    """Frozen to site/404.html: Cloudflare Pages answers unknown URLs with it and status 404 (without it Pages serves
    the home page with 200 — a "soft 404" that search engines dislike)."""
    return render_template("404.html", langs=LANGS, default=DEFAULT_LANG, content=current_app.extensions["content"])


@bp.app_errorhandler(404)
def not_found(_error: Exception) -> tuple[str, int]:
    return not_found_page(), 404


def render_landing(lang: str, t: dict[str, Any] | None = None, **data: Any) -> str:
    """The landing page; tests pass changed texts (`t`) or rows (`data`) to check a block both shown and hidden."""
    content = current_app.extensions["content"]
    return render_template("index.html", lang=lang, langs=LANGS, t=t or content[lang], content=content,
                           **(page_data(lang) | data))


@bp.get("/<lang>/")
def page(lang: str) -> str:
    if lang not in LANGS:
        abort(404)
    return render_landing(lang)


@bp.get("/<lang>/articles/<slug>/")
def article(lang: str, slug: str) -> str:
    """An article (LND-25): same slug in every language, so hreflang and the language switch point to its translations."""
    found = find_article(lang, slug) if lang in LANGS else None
    if found is None:
        abort(404)
    content = current_app.extensions["content"]
    return render_template("article.html", lang=lang, langs=LANGS, t=content[lang], content=content, article=found,
                           page_path=f"articles/{slug}/")


def site_paths() -> list[str]:
    """Every page under /<lang>/: the landing page, then the articles (sitemap order)."""
    return ["", *(f"articles/{a['slug']}/" for a in current_app.extensions["articles"][DEFAULT_LANG])]


def _file(template: str, name: str) -> Response:
    """A generated file at the site root; the MIME type is what Frozen-Flask expects for that file name."""
    mimetype = mimetypes.guess_type(name)[0] or "application/octet-stream"
    body = render_template(template, langs=LANGS, paths=site_paths()).rstrip("\n") + "\n"  # Jinja drops the final newline
    return Response(body, mimetype=mimetype)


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
