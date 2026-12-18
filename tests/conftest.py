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
