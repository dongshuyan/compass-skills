#!/usr/bin/env python3
"""Guard task-alignment's implicit-selection contract."""

from __future__ import annotations

from pathlib import Path
import re


SKILL_DIR = Path(__file__).resolve().parents[1]


def main() -> int:
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    metadata = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")

    assert "$task-alignment" in skill
    assert "trigger phrases" not in skill
    assert "allow_implicit_invocation: true" in metadata
    assert "May be selected alongside other applicable" in skill
    assert "secondary selection" in skill
    assert "same turn" in skill
    assert "reasoned disagreements" in skill
    assert "clear-communication" in skill
    assert "visible" in skill and "agent" in skill and "messages" in skill
    assert "every later message that is related to the" in skill
    assert "Treat a message as unrelated" in skill
    assert "continue silently" in skill
    assert "Implicit and explicit paths" in skill
    assert "after it has asked a substantive question" in skill
    assert "Do not make an unconfirmed fact or decision sound settled" in skill
    assert "Use only when the user explicitly invokes" not in skill
    short_description = re.search(r'^  short_description: "(.*)"$', metadata, re.MULTILINE)
    assert short_description is not None
    assert 25 <= len(short_description.group(1)) <= 64

    print("ok=task-alignment implicit trigger contract")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
