"""One setup for Claude Code and Gemini in Antigravity (rules 13, 17): a throwaway copy, hooks called the way each agent calls them."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest

from scripts.checks import HARD_BYTES, HARD_LIMIT, ROOT, RULE_FILES

type Run = Callable[..., subprocess.CompletedProcess[str]]
RULE_HEADER = '---\npaths:\n  - "a/**"\ntrigger: model_decision\ndescription: "New"\n---\n# New\n'


@pytest.fixture
def copy(tmp_path: Path) -> Path:
    """The agents' files in a folder with a space and Armenian letters, like real paths."""
    root = tmp_path.resolve() / "Նոր copy"
    for name in ("rules", "skills", "agents"):
        shutil.copytree(ROOT / ".claude" / name, root / ".claude" / name)
    shutil.copytree(ROOT / ".agents", root / ".agents")
    (root / "scripts").mkdir()
    shutil.copy(ROOT / "scripts" / "checks.py", root / "scripts")
    for name in RULE_FILES:
        shutil.copy(ROOT / name, root)
    return root


@pytest.fixture
def run(copy: Path, tmp_path: Path) -> Run:
    def call(*args: str, event: dict | None = None) -> subprocess.CompletedProcess[str]:
        env = os.environ | {"USERPROFILE": str(tmp_path / "home"), "HOME": str(tmp_path / "home")}
        return subprocess.run([sys.executable, str(copy / "scripts" / "checks.py"), *args], env=env, capture_output=True,
                              input=json.dumps(event or {}, ensure_ascii=False), text=True, encoding="utf-8")
    return call


@pytest.fixture
def edited(copy: Path, run: Run) -> Callable[..., str]:
    """Write a file, call the post-edit hook of one agent, return the error text the agent gets ("" = none)."""
    def call(agent: str, path: str, text: str | None = None) -> str:
        target = copy / path
        if text is not None:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8", newline="\n")
        if agent == "agy":
            r = run("post-edit", "agy", event={"toolCall": {"name": "edit_file", "args": {"Path": str(target)}}, "cwd": str(copy)})
            assert r.returncode == 0, r.stderr
            return json.loads(r.stdout).get("overwriteResult", "")
        r = run("post-edit", event={"tool_name": "Edit", "tool_input": {"file_path": str(target)}})
        assert (r.returncode == 2) == bool(r.stderr), r.stderr
        return r.stderr
    return call


def test_the_repo_itself_is_in_sync(run: Run) -> None:
    r = run("all")
    assert (r.returncode, r.stdout.strip()) == (0, "[site-checks] all checks OK")


def test_a_clone_with_its_git_hooks_off_is_reported(copy: Path, run: Run) -> None:
    git = ("git", "-C", str(copy))
    subprocess.run([*git, "init", "-q"], check=True, capture_output=True)
    r = run("all")
    assert r.returncode == 1 and "git hooks are off" in r.stdout
    subprocess.run([*git, "config", "core.hooksPath", ".githooks"], check=True)
    assert run("all").returncode == 0


@pytest.mark.parametrize(("agent", "name"), [("claude", "CLAUDE.md"), ("agy", "GEMINI.md"), ("agy", "AGENTS.md")])
def test_an_edit_of_one_rules_file_reaches_the_other_two(copy: Path, edited: Callable[..., str], agent: str, name: str) -> None:
    text = f"# Կանոններ, правила from {name}\n"
    assert edited(agent, name, text) == ""
    assert {(copy / n).read_text(encoding="utf-8") for n in RULE_FILES} == {text}


@pytest.mark.parametrize("agent", ["claude", "agy"])
@pytest.mark.parametrize("text", ["line\n" * (HARD_LIMIT + 1), "x" * (HARD_BYTES + 1)], ids=["lines", "bytes"])
def test_a_long_rules_file_is_refused(edited: Callable[..., str], agent: str, text: str) -> None:
    assert "move details to .claude/rules/" in edited(agent, "CLAUDE.md", text)


def test_different_rules_files_fail_until_sync(copy: Path, run: Run) -> None:
    (copy / "GEMINI.md").write_text("# Only Gemini\n", encoding="utf-8")
    assert "differ" in run("all").stdout
    assert run("sync", "CLAUDE.md").returncode == 0
    assert run("all").returncode == 0


@pytest.mark.parametrize("lost", ["paths:", "trigger: model_decision", 'description: "New"'])
@pytest.mark.parametrize("agent", ["claude", "agy"])
def test_a_rule_needs_a_header_for_both_agents(edited: Callable[..., str], agent: str, lost: str) -> None:
    assert edited(agent, ".claude/rules/new.md", RULE_HEADER) == ""
    assert "new.md: the header needs" in edited(agent, ".claude/rules/new.md", RULE_HEADER.replace(lost, "x: y"))


def test_a_skill_needs_its_folder_name(edited: Callable[..., str]) -> None:
    assert "name: new" in edited("claude", ".claude/skills/new/SKILL.md", "---\nname: other\ndescription: x\n---\n")


def test_a_skill_in_agents_dir_is_sent_to_claude_dir(edited: Callable[..., str]) -> None:
    assert "move them to .claude/skills/" in edited("agy", ".agents/skills/new/SKILL.md", "---\nname: new\ndescription: x\n---\n")


def test_an_edited_subagent_gets_a_new_twin(copy: Path, run: Run, edited: Callable[..., str]) -> None:
    source = copy / ".claude/agents/translator.md"
    text = re.sub(r"^description:.*$", "description: Նոր, new", source.read_text(encoding="utf-8"), flags=re.M)
    source.write_text(text, encoding="utf-8", newline="\n")
    assert "out of date for translator.md" in run("all").stdout
    assert edited("agy", ".claude/agents/translator.md") == ""
    assert 'description: "Նոր, new"' in (copy / ".agents/agents/translator.md").read_text(encoding="utf-8")


def test_a_twin_without_a_source_is_reported_not_deleted(copy: Path, edited: Callable[..., str]) -> None:
    assert "lonely.md without a source" in edited("agy", ".agents/agents/lonely.md", "---\nname: lonely\n---\n")
    assert (copy / ".agents/agents/lonely.md").exists()


def test_a_read_only_subagent_gets_no_write_tools() -> None:
    twin = (ROOT / ".agents/agents/site-reviewer.md").read_text(encoding="utf-8")
    assert "write_file" not in twin and "edit_file" not in twin and "You only read" in twin


@pytest.mark.parametrize("notes", ["- [Հեռախոս](x.md) — note", None])
def test_only_antigravity_gets_the_memory(copy: Path, tmp_path: Path, run: Run, notes: str | None) -> None:
    folder = tmp_path / "home" / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(copy)) / "memory"
    if notes:
        folder.mkdir(parents=True)
        (folder / "MEMORY.md").write_text(notes, encoding="utf-8")
    text = json.loads(run("session-start", "agy").stdout)["injectSteps"][0]["systemMessage"]["systemMessage"]
    assert text.startswith("[site-checks] Python ")
    assert folder.as_posix() in text and (notes or "(no notes yet)") in text
    assert "Memory shared" not in run("session-start").stdout
