"""Content models (Flask-SQLAlchemy, SQLAlchemy 2 style). Data comes from app/content/<lang>.json and is seeded into an
in-memory SQLite when the app starts — no .db file in git, no database on the server (the site is frozen to HTML)."""
from __future__ import annotations

from typing import Any

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import JSON, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)


class Topic(db.Model):
    """One line of «what you will learn»; `block` = manual | auto."""
    id: Mapped[int] = mapped_column(primary_key=True)
    lang: Mapped[str] = mapped_column(String(2), index=True)
    block: Mapped[str] = mapped_column(String(10))
    position: Mapped[int]
    text: Mapped[str]


class Price(db.Model):
    """A lesson format: label, length and price in AMD (numbers are data, formatted by the template)."""
    id: Mapped[int] = mapped_column(primary_key=True)
    lang: Mapped[str] = mapped_column(String(2), index=True)
    position: Mapped[int]
    kind: Mapped[str] = mapped_column(String(20))  # individual | group
    label: Mapped[str]
    minutes: Mapped[int]
    amd: Mapped[int]
    per: Mapped[str | None]  # e.g. «с человека»; None for the individual lesson


class Faq(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    lang: Mapped[str] = mapped_column(String(2), index=True)
    position: Mapped[int]
    question: Mapped[str]
    answer: Mapped[str]


class Review(db.Model):
    """A student's review (LND-24). Only real ones, published with the student's consent, first name only — never invented.
    Empty list → the block is hidden."""
    id: Mapped[int] = mapped_column(primary_key=True)
    lang: Mapped[str] = mapped_column(String(2), index=True)
    position: Mapped[int]
    name: Mapped[str]
    text: Mapped[str]


class Article(db.Model):
    """An article page /<lang>/articles/<slug>/ (LND-25). `body` is a list of blocks: {"h"}, {"h3"}, {"p"}, {"ul": [...]},
    {"link": {"slug", "text"}} — plain text only, rendered with autoescape (no Markdown dependency, no raw HTML)."""
    id: Mapped[int] = mapped_column(primary_key=True)
    lang: Mapped[str] = mapped_column(String(2), index=True)
    slug: Mapped[str] = mapped_column(String(80), index=True)
    position: Mapped[int]
    title: Mapped[str]
    meta_title: Mapped[str]
    description: Mapped[str]
    lead: Mapped[str]
    body: Mapped[list[dict[str, Any]]] = mapped_column(JSON)


def seed(content: dict[str, dict[str, Any]], articles: dict[str, list[dict[str, Any]]] | None = None) -> None:
    """Fill the tables from the per-language JSON (one pass, positions = list order)."""
    rows: list[db.Model] = []
    for lang, t in content.items():
        for block in ("manual", "auto"):
            rows += [Topic(lang=lang, block=block, position=i, text=x) for i, x in enumerate(t["learn"][block]["items"])]
        rows += [Price(lang=lang, position=i, **p) for i, p in enumerate(t["prices"]["items"])]
        rows += [Faq(lang=lang, position=i, question=f["q"], answer=f["a"]) for i, f in enumerate(t["faq"]["items"])]
        rows += [Review(lang=lang, position=i, name=r["name"], text=r["text"]) for i, r in enumerate(t["reviews"]["items"])]
    for lang, items in (articles or {}).items():
        rows += [Article(lang=lang, **a) for a in items]
    db.session.add_all(rows)
    db.session.commit()


def page_data(lang: str) -> dict[str, Any]:
    """Everything the landing page needs from the database, in page order."""
    def rows(model: type[db.Model], **where: str) -> list[Any]:
        return list(db.session.scalars(db.select(model).filter_by(lang=lang, **where).order_by(model.position)))
    return {"manual": rows(Topic, block="manual"), "auto": rows(Topic, block="auto"),
            "prices": rows(Price), "faqs": rows(Faq), "reviews": rows(Review), "articles": rows(Article)}


def find_article(lang: str, slug: str) -> Article | None:
    return db.session.scalar(db.select(Article).filter_by(lang=lang, slug=slug))
