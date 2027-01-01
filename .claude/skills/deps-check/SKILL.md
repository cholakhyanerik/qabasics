---
name: deps-check
description: Keep qabasics on the system Python and Node and its dependencies up to date with uv (rules 1, 2, 4, 19) — compare versions with CLAUDE.md, uv tree --outdated, upgrade the lock, adapt the code, re-run tests and build. Use at session start and when checks.py warns about versions.
---

# Dependencies check (uv only — rule 19)

1. **Versions (rule 1):** `python --version` (system), `node --version`, `uv --version`, `uv run python --version` (project).
   System Python changed → `uv python pin <new>`, set `requires-python = ">=<new>"` in `pyproject.toml`, `uv sync`;
   update the numbers in CLAUDE.md rule 1 and README (Stack, «Clean computer»: also the first uv that knows this Python, from uv's
   releases on GitHub, and the Node that wrangler needs: `npm view wrangler engines.node`) (rule 20).
   uv itself is a system tool: update it the way it was installed. `where.exe uv` shows `…\Python3xx\Scripts\uv.exe` → it came with pip:
   `python -m pip install -U uv` (the one allowed pip call: it is not project code); otherwise → `winget upgrade astral-sh.uv`.
2. **Packages (rule 2):** `uv tree --outdated --depth 1`. Updates → `uv lock --upgrade` (or `uv add "pkg>=new"` to raise the
   floor), `uv sync`; read the release notes for breaking changes (Flask, Werkzeug, SQLAlchemy, Flask-SQLAlchemy, Frozen-Flask),
   adapt the code; keep the reason comment of each dependency in `pyproject.toml`.
   `wrangler` always runs as `npx wrangler@latest` → nothing to pin.
   Fonts (`app/static/fonts/`): check for a newer IBM Plex / Noto Sans Armenian release about once a month.
3. **Prove nothing broke (rule 4):** `uv run pytest`, `uv run build.py`, `uv run scripts/checks.py all`;
   open `/hy/`, `/ru/`, `/en/` locally.
Trap: a VS Code terminal may export `VIRTUAL_ENV` of another venv (another project's `.venv`) → uv warns and ignores it;
harmless, never pass `--active`.
4. Record updates in CHANGELOG (`### Changed`), PATCH version bump (`VERSION` + `pyproject.toml`).
