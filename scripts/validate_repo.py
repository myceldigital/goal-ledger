#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "skill/SKILL.md",
    "skill/agents/openai.yaml",
    "examples/codex/goals.md",
    "examples/cursor/goal-ledger.mdc",
    "examples/sessions/onboarding.md",
    "docs/protocol.md",
    "scripts/install.sh",
]

README_MARKERS = [
    "## Quick Start",
    "## Command Reference",
    "## Design Principles",
    "## Validation",
]

COMMANDS = [
    "/goals",
    "/goal <text>",
    "/goal focus <id>",
    "/goal block <id> <reason>",
    "/goal done <id>",
]


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def read(path: str) -> str:
    file_path = ROOT / path
    if not file_path.exists():
      fail(f"missing required file: {path}")
    return file_path.read_text(encoding="utf-8")


def validate_required_files() -> None:
    for path in REQUIRED_FILES:
        if not (ROOT / path).exists():
            fail(f"missing required file: {path}")


def validate_skill() -> None:
    skill = read("skill/SKILL.md")
    if not skill.startswith("---\n"):
        fail("skill/SKILL.md must start with YAML frontmatter")
    match = re.match(r"---\n(.*?)\n---\n", skill, re.DOTALL)
    if not match:
        fail("skill/SKILL.md frontmatter is malformed")
    frontmatter = match.group(1)
    if "name: goal-ledger" not in frontmatter:
        fail("skill frontmatter must include name: goal-ledger")
    if "description:" not in frontmatter:
        fail("skill frontmatter must include description")
    for command in COMMANDS:
        if command not in skill:
            fail(f"skill missing command documentation: {command}")


def validate_readme() -> None:
    readme = read("README.md")
    for marker in README_MARKERS:
        if marker not in readme:
            fail(f"README missing section: {marker}")
    for command in COMMANDS:
        if command not in readme:
            fail(f"README missing command: {command}")


def validate_examples() -> None:
    goals = read("examples/codex/goals.md")
    for marker in ["## Active", "## Blocked", "## Completed", "## Decisions"]:
        if marker not in goals:
            fail(f"example ledger missing {marker}")
    cursor = read("examples/cursor/goal-ledger.mdc")
    for marker in ["alwaysApply: true", "/goal next", ".cursor/goals.md"]:
        if marker not in cursor:
            fail(f"Cursor rule missing marker: {marker}")
    session = read("examples/sessions/onboarding.md")
    for marker in ["/goal ship", "/goal decision", "/goal done G1"]:
        if marker not in session:
            fail(f"example session missing marker: {marker}")


def validate_protocol() -> None:
    protocol = read("docs/protocol.md")
    for marker in ["## Invariants", "## Completion Evidence", "## Command Semantics"]:
        if marker not in protocol:
            fail(f"protocol missing section: {marker}")


def validate_metadata() -> None:
    metadata = read("skill/agents/openai.yaml")
    for marker in ["display_name:", "short_description:", "default_prompt:"]:
        if marker not in metadata:
            fail(f"openai.yaml missing {marker}")


def main() -> None:
    validate_required_files()
    validate_skill()
    validate_readme()
    validate_examples()
    validate_protocol()
    validate_metadata()
    print("Goal Ledger repository is valid.")


if __name__ == "__main__":
    main()
