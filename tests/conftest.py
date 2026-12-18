from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))  # `build.py` and `scripts/` are top-level files, not a package

from app import create_app  # noqa: E402
from app.models import db  # noqa: E402


@pytest.fixture(scope="session")
def app():
    app = create_app({"TESTING": True})
    yield app
    with app.app_context():
        db.engine.dispose()


@pytest.fixture(scope="session")
def client(app):
    return app.test_client()


@pytest.fixture(scope="session")
def built(tmp_path_factory) -> Path:
    """The whole site frozen once into a temp folder (never touches site/)."""
    import build
    dest = tmp_path_factory.mktemp("site")
    build.build(dest)
    return dest


@pytest.fixture
def render(app):
    """Render /<lang>/ with some texts changed ({"learn.plan.count.manual": 8}) or rows replaced (reviews=[...]):
    every optional block is tested both with data (shown) and without (hidden)."""
    import copy

    from app.views import render_landing

    def _render(lang: str, changes: dict | None = None, **data) -> str:
        t = copy.deepcopy(app.extensions["content"][lang])
        for path, value in (changes or {}).items():
            node, keys = t, path.split(".")
            for k in keys[:-1]:
                node = node[k]
            node[keys[-1]] = value
        with app.test_request_context(f"/{lang}/"):
            return render_landing(lang, t, **data)
    return _render


@pytest.fixture(scope="session")
def ad() -> dict:
    """docs/ad.md, the live list.am ad: prices from its header lines, and the ad text in Armenian and Russian.
    {"individual": (60, 5000), "group": (60, 3000), "package": (8, 36000, 21600) or None, "text": {"hy": …, "ru": …}}"""
    import re
    text = (ROOT / "docs" / "ad.md").read_text(encoding="utf-8")
    num = lambda s: int(s.replace(" ", "")) if s else None  # noqa: E731
    one = re.search(r"^- \*\*Individual lesson:\*\* (\d+) min, ([\d ]+) AMD · \*\*Group \(2–4 people\):\*\* (\d+) min, "
                    r"([\d ]+) AMD per person$", text, re.M)
    pk = re.search(r"^- \*\*Package:\*\* (\d+) lessons(?: · ([\d ]+) AMD one-to-one)?(?: · ([\d ]+) AMD per person in a group)?$",
                   text, re.M)
    hy, ru = text[text.index("```\n") + 4:text.rindex("\n```")].split("\n---\n")
    return {"individual": (int(one[1]), num(one[2])), "group": (int(one[3]), num(one[4])),
            "package": (int(pk[1]), num(pk[2]), num(pk[3])) if pk else None, "text": {"hy": hy, "ru": ru}}
