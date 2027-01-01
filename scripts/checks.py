"""Guard rails for qabasics, for both agents: Claude Code and Gemini in Antigravity.

Stdlib only; run with `uv run scripts/checks.py <mode>`. Modes:
  session-start [agy]  versions vs CLAUDE.md (rule 1), open epics, then the same checks as `all` (warnings only)
  post-edit [agy]      PostToolUse hook, JSON on stdin: sync the edited rules file or subagent, then the checks; errors go back to the agent
  sync [CLAUDE.md]     copy the named (default: newest) rules file over the other two, rebuild the subagent twins
  all                  the agents' setup (rules 13, 17), git hooks switched on (rule 20), personal data in app/ + site/ (rule 9),
                       AM/RU/EN parity (rule 14)
  pre-commit           git hook: like `all`, but the personal-data scan covers every file in the repo (it is public)
  clean                delete junk (rule 10)

`agy` = called by Antigravity: it reads JSON from stdout and needs exit code 0. Everything the agents share lives once, in `.claude/`;
`.agents/` only points there (`.claude/rules/agents.md`).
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
RULE_FILES = ("CLAUDE.md", "AGENTS.md", "GEMINI.md")  # one text, byte for byte (rule 17)
SOFT_LIMIT, HARD_LIMIT = 200, 400
HARD_BYTES = 24_000  # Antigravity cuts a rules file off here
AGY = ROOT / ".agents"
# Claude Code tool -> Antigravity tools. An unknown name can hang a subagent, so a twin gets only names from here.
AGY_TOOLS = {
    "Read": ("read_file",), "Grep": ("read_file", "run_command"), "Glob": ("read_file", "run_command"),
    "Write": ("write_file",), "Edit": ("edit_file",),
    "Bash": ("run_command", "manage_task"), "PowerShell": ("run_command", "manage_task"),
    "WebSearch": ("search_web",), "WebFetch": ("search_web", "run_command"),
}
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


def rule_files() -> tuple[list[str], list[str]]:
    """CLAUDE.md = AGENTS.md = GEMINI.md, within the limits of both agents (rule 17)."""
    texts = {name: (ROOT / name).read_bytes() if (ROOT / name).exists() else None for name in RULE_FILES}
    if missing := [name for name, text in texts.items() if text is None]:
        return [f"{', '.join(missing)} missing: uv run scripts/checks.py sync"], []
    if len(set(texts.values())) > 1:
        return ["CLAUDE.md, AGENTS.md and GEMINI.md differ, but they are one text: compare them, then "
                "uv run scripts/checks.py sync <the right one>"], []
    text = texts["CLAUDE.md"]
    n, size = len(text.splitlines()), len(text)
    if n > HARD_LIMIT or size > HARD_BYTES:
        return [f"CLAUDE.md has {n} lines, {size} bytes (limits {HARD_LIMIT} and {HARD_BYTES}): move details to .claude/rules/"], []
    return [], [f"CLAUDE.md has {n} lines (target <= {SOFT_LIMIT})"] if n > SOFT_LIMIT else []


def staged_rule_files() -> list[str]:
    """The commit itself must hold three equal files, not only the working tree."""
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-s", "--", *RULE_FILES], capture_output=True, text=True).stdout
    blobs = [line.split()[1] for line in out.splitlines()]
    equal = len(blobs) == len(RULE_FILES) and len(set(blobs)) == 1
    return [] if equal else ["CLAUDE.md, AGENTS.md and GEMINI.md would be committed with different texts: stage all three (rule 17)"]


def mirror_rules(name: str) -> list[str]:
    """Copy rules file `name` over the other two; return the names that were different."""
    text, changed = (ROOT / name).read_bytes(), []
    for other in RULE_FILES:
        target = ROOT / other
        if not target.exists() or target.read_bytes() != text:
            target.write_bytes(text)
            changed.append(other)
    return changed


def frontmatter(path: Path) -> dict[str, str]:
    """Top-level keys of the YAML header; lines of a nested list are joined with newlines."""
    m = re.match(r"---\r?\n(.*?)\r?\n---", path.read_text(encoding="utf-8"), re.S)
    fields: dict[str, str] = {}
    key = ""
    for line in m[1].splitlines() if m else ():
        if top := re.match(r"([A-Za-z][\w-]*):\s*(.*)", line):
            key = top[1]
            fields[key] = top[2].strip()
        elif key:
            fields[key] += "\n" + line.strip()
    return {k: v.strip() for k, v in fields.items()}


def headers() -> list[str]:
    """Rules and skills need a header that both agents load; a wrong one is dropped without a word (rule 17)."""
    errors = []
    for path in sorted((ROOT / ".claude" / "rules").rglob("*.md")):
        head = frontmatter(path)
        if not head.get("paths") or head.get("trigger") != "model_decision" or not head.get("description"):
            errors.append(f"{path.relative_to(ROOT).as_posix()}: the header needs `paths:` (Claude Code), `trigger: model_decision` "
                          "and a `description` naming the files it covers (Antigravity) (rule 17)")
    for path in sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md")):
        head = frontmatter(path)
        if head.get("name") != path.parent.name or not head.get("description"):
            errors.append(f"{path.relative_to(ROOT).as_posix()}: the header needs `name: {path.parent.name}` and a `description`")
    return errors


def agent_twin(source: Path) -> str:
    """Antigravity version of a Claude Code subagent: its own header and a pointer to the same instructions (rule 13)."""
    head, rel = frontmatter(source), source.relative_to(ROOT).as_posix()
    granted = [name.strip() for name in head["tools"].split(",")] if head.get("tools") else list(AGY_TOOLS)
    tools = dict.fromkeys([name for tool in granted for name in AGY_TOOLS.get(tool, ())] + ["send_message"])
    description = head["description"]
    if not description.startswith('"'):
        description = json.dumps(description, ensure_ascii=False)
    body = [f"Read `{rel}` first, in full, and do exactly what it says below its header (the header belongs to Claude Code).",
            "Where it says Grep or Glob, use `git grep` and `git ls-files` through `run_command`."]
    if not {"Write", "Edit"} & set(granted):
        body.append("You only read: change no project file.")
    body.append("Do not commit, deploy or send anything.")
    return "\n".join([
        "---", f"name: {head['name']}", f"description: {description}", "tools:", *(f"  - {name}" for name in tools),
        "model: inherit", "mainAgent: false", "subagent: true", "---", "",
        f"<!-- Generated from {rel} by `uv run scripts/checks.py sync`: edit that file, not this one. -->", "", *body, ""])


def agent_sources() -> list[Path]:
    return sorted((ROOT / ".claude" / "agents").glob("*.md"))


def write_twins() -> list[str]:
    changed = []
    for source in agent_sources():
        target, text = AGY / "agents" / source.name, agent_twin(source).encode()
        if not target.exists() or target.read_bytes() != text:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(text)
            changed.append(target.relative_to(ROOT).as_posix())
    return changed


def agy_dir() -> list[str]:
    """`.agents/` only points to `.claude/`: a file written there would be invisible to Claude Code (rule 13)."""
    errors = []
    for name in ("rules.json", "skills.json", "hooks.json"):
        try:
            json.loads((AGY / name).read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            errors.append(f".agents/{name}: {e}")
    for name in ("rules", "skills"):
        if any((AGY / name).rglob("*.md")):
            errors.append(f".agents/{name}/ holds files Claude Code cannot see: move them to .claude/{name}/")
    sources = {path.name: path for path in agent_sources()}
    twins = {path.name: path for path in (AGY / "agents").glob("*.md")}
    if orphans := sorted(twins.keys() - sources.keys()):
        errors.append(f".agents/agents/ has {', '.join(orphans)} without a source: write the agent in .claude/agents/ or delete the twin")
    if stale := [n for n, path in sources.items() if n not in twins or twins[n].read_bytes() != agent_twin(path).encode()]:
        errors.append(f".agents/agents/ is out of date for {', '.join(stale)}: uv run scripts/checks.py sync")
    return errors


def sync(name: str | None = None) -> int:
    name = name or max((n for n in RULE_FILES if (ROOT / n).exists()), key=lambda n: (ROOT / n).stat().st_mtime_ns)
    if name not in RULE_FILES:
        print(f"not a rules file: {name} (one of {', '.join(RULE_FILES)})", file=sys.stderr)
        return 1
    changed = mirror_rules(name) + write_twins()
    print(f"updated from {name} and .claude/agents: {', '.join(changed)}" if changed else "already in sync")
    return 0


def sync_edited(agy: bool) -> list[str]:
    """PostToolUse: carry the file that was just written over to the other agent; return what changed."""
    try:
        event = json.load(sys.stdin)
        args = event["toolCall"]["args"] if agy else event["tool_input"]
        parts = Path(event.get("cwd") or ROOT, args["Path" if agy else "file_path"]).resolve().relative_to(ROOT).parts
    except (ValueError, KeyError, TypeError):  # not a file of this project
        return []
    match parts:
        case (name,) if name in RULE_FILES:
            return mirror_rules(name)
        case (".claude", "agents", _):
            return write_twins()
    return []


def shared_memory() -> str:
    """Where both agents keep their notes: Claude Code's folder for this project, outside the (public) repo."""
    folder = Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT)) / "memory"
    index = folder / "MEMORY.md"
    text = index.read_text(encoding="utf-8").strip() if index.exists() else "(no notes yet)"
    return (f"Memory shared with Claude Code: {folder.as_posix()}. Open the notes that fit the task and write new facts there too "
            "(format: CLAUDE.md, «Two agents, one setup»), never into this public repo. Notes were true when written: check a file "
            f"or flag they name before relying on it. Index, MEMORY.md:\n\n{text}")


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


def git_hooks() -> list[str]:
    """A clone comes with its hooks off, and then nothing scans a commit to this public repo (rules 9, 20)."""
    if not (ROOT / ".git").exists():
        return []
    path = subprocess.run(["git", "-C", str(ROOT), "config", "core.hooksPath"], capture_output=True, text=True).stdout.strip()
    return [] if path == ".githooks" else ["git hooks are off in this clone: git config core.hooksPath .githooks (rules 9, 20)"]


def open_epics() -> int:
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


def main(mode: str, arg: str | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if mode == "clean":
        return clean()
    if mode == "sync":
        return sync(arg)
    agy, tag, lines = arg == "agy", "[site-checks]", []
    synced = sync_edited(agy) if mode == "post-edit" else []
    md_err, md_warn = rule_files()
    errors = md_err + headers() + agy_dir() + personal_data(whole_repo=(mode == "pre-commit")) + lang_parity()
    errors += staged_rule_files() if mode == "pre-commit" else []
    errors += git_hooks() if mode in ("all", "session-start") else []
    warnings = md_warn + (versions() if mode == "session-start" else [])
    if mode == "session-start":
        lines.append(f"{tag} Python {version(sys.executable)} | Node {version('node')} | uv {version('uv')} | open epics in Tasks.md: {open_epics()}")
    lines += [f"{tag} synced: {name}" for name in synced]
    lines += [f"{tag} warning: {w}" for w in warnings]
    lines += [f"{tag} ERROR: {e}" for e in errors]
    if not errors and not warnings:
        lines.append(f"{tag} all checks OK")
    text = "\n".join(lines)
    if agy:
        if mode == "session-start":
            answer = {"injectSteps": [{"systemMessage": {"systemMessage": f"{text}\n\n{shared_memory()}"}}]}
        else:  # PostToolUse can only replace the tool result, so the errors go there
            answer = {"overwriteResult": f"The file is written, but fix this now:\n{text}"} if errors else {}
        print(json.dumps(answer))
        return 0
    print(text, file=sys.stderr if errors and mode == "post-edit" else sys.stdout)
    return 2 if errors and mode == "post-edit" else (1 if errors and mode in ("all", "pre-commit") else 0)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]) if len(sys.argv) > 1 else main("all"))
