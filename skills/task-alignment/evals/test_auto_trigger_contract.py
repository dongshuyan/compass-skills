#!/usr/bin/env python3
"""Guard the automatic alignment-check contract.

These checks verify that the portable instructions state the boundary
explicitly. Runtime selection and model behavior are tested separately in the
Codex acceptance matrix.
"""

from __future__ import annotations

from pathlib import Path
import unittest


SKILL_DIR = Path(__file__).resolve().parents[1]


class AutomaticTriggerContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        cls.metadata = (SKILL_DIR / "agents" / "openai.yaml").read_text(
            encoding="utf-8"
        )

    def test_implicit_selection_is_enabled(self) -> None:
        self.assertIn("allow_implicit_invocation: true", self.metadata)
        self.assertIn("May be selected alongside other applicable", self.skill)
        self.assertIn("secondary selection", self.skill)
        self.assertIn("same turn", self.skill)
        self.assertIn("task-related user", self.skill)
        self.assertNotIn("for every task-related", self.skill)

    def test_relevance_and_silence_boundaries_are_explicit(self) -> None:
        for phrase in (
            "visible in the",
            "current conversation",
            "every later message that is related to the",
            "Treat a message as unrelated",
            "Ask when a relevant message leaves any concrete doubt",
            "continue silently",
            "pause only the work that depends on it",
            "selected together with",
            "passes through silently",
            "explicitly invokes",
            "complete related update with no missing link",
            "four-choice question that names this mismatch",
            "Do not make an unconfirmed fact or decision sound settled",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill)

    def test_any_concrete_doubt_is_actionable(self) -> None:
        self.assertIn("any concrete doubt", self.skill)
        self.assertIn("Do not suppress a doubt merely", self.skill)
        self.assertNotIn("At least two reasonable readings", self.skill)

    def test_implicit_and_explicit_confirmation_boundaries_are_distinct(self) -> None:
        normalized = " ".join(self.skill.split())
        self.assertIn("Do not display a summary or ask for confirmation solely", normalized)
        self.assertIn("show the complete settled requirements", normalized)
        self.assertIn("confirmation rules in the next bullets apply", normalized)
        self.assertIn("after it has asked a substantive question", normalized)

    def test_old_explicit_only_contract_is_removed(self) -> None:
        self.assertNotIn("Use only when the user explicitly invokes", self.skill)
        self.assertNotIn("allow_implicit_invocation: false", self.metadata)


if __name__ == "__main__":
    unittest.main()
