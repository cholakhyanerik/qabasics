"""Guard rails for qabasics (stdlib only; run with `uv run scripts/checks.py <mode>`).

Modes:
  session-start  versions vs CLAUDE.md (rule 1), open cards, then the same checks as `all` (warnings only)
  post-edit      run by the PostToolUse hook: errors -> exit 2 so Claude fixes them
  all            CLAUDE.md size (rule 17), rules frontmatter, personal data in app/ + site/ (rule 9), AM/RU/EN parity (rule 14)
  pre-commit     git hook: like `all`, but the personal-data scan covers every file in the repo (it is public)
  clean          delete junk (rule 10)
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
APP = ROOT / "app"
SKIP_DIRS = {".venv", "node_modules", ".wrangler", ".git"}
LANGS = ("hy", "ru", "en")
SOFT_LIMIT, HARD_LIMIT = 200, 400
TEXT_SUFFIXES = {".html", ".css", ".js", ".json", ".txt", ".xml", ".md", ".svg", ""}
JUNK_DIRS = {"__pycache__", ".pytest_cache"}
JUNK_SUFFIXES = {".pyc", ".tmp", ".bak"}

# Personal data and secrets that must never reach the public site (rule 9). Exception: the published contacts
# in app/content/contact.json (Erik, 2026-12-18) — allowed by exact value, see is_published().
PERSONAL = {
    "Armenian phone number": re.compile(r"(?:\+374|\b0)[\s()-]*\d{2}[\s()-]*\d{2}[\s-]*\d{2}[\s-]*\d{2}\b"),
    "email address": re.compile(r"\b[\w.+-]+@[\w-]+\.[a-z]{2,}\b", re.I),
    "passport-like number": re.compile(r"\b[A-Z]{2}\d{7}\b"),
    "bank account or card number": re.compile(r"\b\d{4}(?:[ -]?\d{4}){3}\b"),  # 16 digits (Armenian accounts, cards)
    "tax ID (ՀՎՀՀ / ИНН / TIN)": re.compile(r"(?:ՀՎՀՀ|ИНН|\bTIN\b|tax ID)\D{0,15}\d(?:[ -]?\d){7,11}\b", re.I),
    "SWIFT code of an Armenian bank": re.compile(r"\b[A-Z]{4}AM[A-Z0-9]{2}(?:[A-Z0-9]{3})?\b"),
    "bank name (bank details are given in person)": re.compile(
        r"\b(?:ameria\s?bank|ameria|ardshin\s?bank|ardshin|acba|ineco\s?bank|evoca\s?bank|converse\s?bank|unibank|id\s?bank"
        r"|ararat\s?bank|armeconombank|fast\s?bank|artsakhbank|armswissbank|amio\s?bank|byblos|hsbc|vtb|mellat"
        r"|Ամերիա\s?բանկ|Արդշին\s?բանկ|ԱԿԲԱ|Ինեկո\s?բանկ|Էվոկա\s?բանկ|Կոնվերս\s?բանկ|Յունի\s?բանկ|Արարատ\s?բանկ"
        r"|Հայէկոնոմ\s?բանկ|Ֆասթ\s?բանկ|Ամիո\s?բանկ|Америя?\s?банк|Ардшин\s?банк|АКБА|Инеко\s?банк|Эвока\s?банк"
        r"|Конверс\s?банк|Юни\s?банк|Арарат\s?банк|Армэконом\s?банк|Фаст\s?банк|Амио\s?банк|ВТБ)\b", re.I),
    "token-like string": re.compile(r"\b(?:ghp_|github_pat_|sk-[a-z0-9]|AKIA|xox[bp]-)[A-Za-z0-9_-]{10,}"),
}


def published_contacts() -> tuple[str, set[str]]:
    """Erik's public phone (national digits) and email from app/content/contact.json — the only ones allowed (rule 9)."""
    path = APP / "content" / "contact.json"
    if not path.exists():
        return "", set()
    data = json.loads(path.read_text(encoding="utf-8"))
    return re.sub(r"\D", "", data.get("phone", ""))[-8:], {data.get("email", "").lower()} - {""}


PHONE_OK, EMAILS_OK = published_contacts()


def is_published(what: str, found: str) -> bool:
    if what == "Armenian phone number":
        return bool(PHONE_OK) and re.sub(r"\D", "", found)[-8:] == PHONE_OK
    return what == "email address" and found.lower() in EMAILS_OK


def personal_hits(text: str) -> list[tuple[str, str]]:
    """(kind, match) for every phone, email, ID-like number or token that is not one of the published contacts."""
    return [(what, m.group(0)) for what, rx in PERSONAL.items() for m in rx.finditer(text) if not is_published(what, m.group(0))]


def claude_md() -> tuple[list[str], list[str]]:
    path = ROOT / "CLAUDE.md"
    if not path.exists():
        return ["CLAUDE.md is missing"], []
    n = len(path.read_text(encoding="utf-8").splitlines())
    if n > HARD_LIMIT:
        return [f"CLAUDE.md has {n} lines (limit {HARD_LIMIT}): move details to .claude/rules/"], []
    return [], [f"CLAUDE.md has {n} lines (target <= {SOFT_LIMIT})"] if n > SOFT_LIMIT else []


def rules_frontmatter() -> list[str]:
    errors = []
    for path in sorted((ROOT / ".claude" / "rules").glob("*.md")):
        head = path.read_text(encoding="utf-8").split("---", 2)
        if len(head) < 3 or head[0].strip() or "paths:" not in head[1]:
            errors.append(f"{path.relative_to(ROOT)}: needs `paths:` frontmatter (rule 17)")
    return errors


def public_files() -> list[Path]:
    """Sources (app/) and build output (site/): everything that can end up on the public site."""
    return [p for base in (APP, SITE) if base.exists() for p in base.rglob("*")
            if p.is_file() and p.suffix.lower() in TEXT_SUFFIXES and not SKIP_DIRS & set(p.parts)]


def repo_files() -> list[Path]:
    """Every text file of the (public) repo except build output, venv and this script (it holds the patterns)."""
    skip = SKIP_DIRS | {"site"}
    return [p for p in ROOT.rglob("*") if p.is_file() and p.suffix.lower() in TEXT_SUFFIXES | {".toml", ".lock", ".py", ".yml", ".yaml"}
            and not skip & set(p.relative_to(ROOT).parts) and p != Path(__file__).resolve()]


def personal_data(whole_repo: bool = False) -> list[str]:
    errors = []
    for path in (repo_files() if whole_repo else public_files()):
        text = path.read_text(encoding="utf-8", errors="replace")
        for what, found in personal_hits(text)[:1]:
            errors.append(f"{path.relative_to(ROOT).as_posix()}: {what} «{found}» must not be on the public site (rule 9;"
                          " only the contacts in app/content/contact.json are allowed)")
    return errors


def lang_parity() -> list[str]:
    sets = {lang: {p.relative_to(SITE / lang).as_posix() for p in (SITE / lang).rglob("*") if p.is_file()}
            for lang in LANGS if (SITE / lang).exists()}
    if not sets:
        return []  # site not built yet (LND-3)
    errors = [f"site/{lang}/ is missing (rule 14)" for lang in LANGS if lang not in sets]
    every = set().union(*sets.values())
    for lang, files in sets.items():
        errors += [f"site/{lang}/{f} is missing (exists in another language, rule 14)" for f in sorted(every - files)]
        for f in files:
            if f.endswith(".html") and f'lang="{lang}"' not in (SITE / lang / f).read_text(encoding="utf-8", errors="replace"):
                errors.append(f"site/{lang}/{f}: <html lang=\"{lang}\"> expected")
    return errors


def version(cmd: str) -> str:
    try:
        out = subprocess.run([cmd, "--version"], capture_output=True, text=True, timeout=20, shell=(sys.platform == "win32"))
        words = out.stdout.split()
        return next((w.lstrip("v") for w in words if w.lstrip("v")[:1].isdigit()), "unknown")
    except (OSError, subprocess.SubprocessError):
        return "not found"


# CLAUDE.md rule 1 names the versions as «Python (now 3.15.3, …» and «Node\n   (now 26.15.1)»: a line break may sit
# between the name and «(now». Until 2026-12-19 the patterns matched neither, so a Node update went unnoticed.
VERSION_NOTES = (("Python", sys.executable, r"Python\s+\(now ([\d.]+)"), ("Node", "node", r"Node\s+\(now ([\d.]+)"))


def versions() -> list[str]:
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    warnings = []
    for name, cmd, rx in VERSION_NOTES:
        m = re.search(rx, text)
        if not m:
            warnings.append(f"{name}: CLAUDE.md rule 1 lost its «{name} (now X.Y.Z)» note → restore it (rule 1)")
            continue
        have = version(cmd)
        if have != m.group(1):
            warnings.append(f"{name}: system {have}, CLAUDE.md says {m.group(1)} → run skill deps-check (rule 1)")
    return warnings


def open_cards() -> int:
    tasks = ROOT / "Tasks.md"
    return sum(line.startswith("### LND-") for line in tasks.read_text(encoding="utf-8").splitlines()) if tasks.exists() else 0


def clean() -> int:
    removed = 0
    for path in sorted(ROOT.rglob("*"), reverse=True):
        if SKIP_DIRS & set(path.relative_to(ROOT).parts):
            continue
        if (path.is_dir() and path.name in JUNK_DIRS) or (path.is_file() and path.suffix in JUNK_SUFFIXES):
            shutil.rmtree(path) if path.is_dir() else path.unlink()
            removed += 1
    print(f"cleaned {removed} junk item(s)")
    return 0


def main(mode: str) -> int:
    if mode == "clean":
        return clean()
    md_err, md_warn = claude_md()
    errors = md_err + rules_frontmatter() + personal_data(whole_repo=(mode == "pre-commit")) + lang_parity()
    warnings = md_warn + (versions() if mode == "session-start" else [])
    tag = "[site-checks]"
    if mode == "session-start":
        print(f"{tag} Python {version(sys.executable)} | Node {version('node')} | uv {version('uv')} | open cards in Tasks.md: {open_cards()}")
    for w in warnings:
        print(f"{tag} warning: {w}")
    for e in errors:
        print(f"{tag} ERROR: {e}", file=sys.stderr if mode == "post-edit" else sys.stdout)
    if not errors and not warnings:
        print(f"{tag} all checks OK")
    return 2 if errors and mode == "post-edit" else (1 if errors and mode in ("all", "pre-commit") else 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "all"))
