#!/usr/bin/env python3
"""Guard the split between automatic alignment and explicit clarification."""

from __future__ import annotations

from pathlib import Path


SKILLS_DIR = Path(__file__).resolve().parents[2]
ALIGNMENT_DIR = SKILLS_DIR / "task-alignment"
CLARIFIER_DIR = SKILLS_DIR / "task-clarifier"


def main() -> int:
    alignment = (ALIGNMENT_DIR / "SKILL.md").read_text(encoding="utf-8")
    alignment_metadata = (
        ALIGNMENT_DIR / "agents" / "openai.yaml"
    ).read_text(encoding="utf-8")
    clarifier = (CLARIFIER_DIR / "SKILL.md").read_text(encoding="utf-8")
    clarifier_metadata = (
        CLARIFIER_DIR / "agents" / "openai.yaml"
    ).read_text(encoding="utf-8")

    assert "name: task-alignment" in alignment
    assert "allow_implicit_invocation: true" in alignment_metadata
    assert "name: task-clarifier" in clarifier
    assert "allow_implicit_invocation: false" in clarifier_metadata
    assert "When the user explicitly invokes `$task-clarifier`" in alignment
    assert "do not add a second" in alignment
    assert "Automatic trigger and message relevance" in alignment
    assert "Automatic trigger and message relevance" not in clarifier
    assert "Use only when the user explicitly invokes $task-clarifier" in clarifier
    assert "allow_implicit_invocation: true" not in clarifier_metadata

    print("ok=task-alignment and task-clarifier split contract")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
