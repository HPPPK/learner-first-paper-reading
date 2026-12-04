#!/usr/bin/env python3
"""Contracts for the Word-first paper-learning artifact route."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class WordMindMapContracts(unittest.TestCase):
    def test_default_artifact_route_is_word_plus_one_page_map(self) -> None:
        workflow = (ROOT / "references" / "artifact-guided-workflow.md").read_text(
            encoding="utf-8"
        )
        prose = " ".join(workflow.lower().split())
        self.assertIn(".docx", prose)
        self.assertIn("one-page mind map", prose)
        self.assertIn(".pdf", prose)
        self.assertNotIn("notemaker", prose)
        self.assertNotIn("workbook.html", prose)

    def test_artifact_route_prepares_the_full_reading_bridge_up_front(self) -> None:
        workflow = (ROOT / "references" / "artifact-guided-workflow.md").read_text(
            encoding="utf-8"
        )
        prose = " ".join(workflow.lower().split())
        self.assertIn("complete prerequisite bridge", prose)
        self.assertIn("before the learner starts the assigned reading", prose)
        self.assertIn("do not merely list or defer", prose)

    def test_default_word_contains_a_completed_review_not_a_placeholder(self) -> None:
        workflow = (ROOT / "references" / "artifact-guided-workflow.md").read_text(
            encoding="utf-8"
        )
        template = (ROOT / "assets" / "reading-note-template.md").read_text(
            encoding="utf-8"
        )
        combined = " ".join((workflow + "\n" + template).lower().split())
        self.assertIn("complete evidence review", combined)
        self.assertNotIn("stage 3 remains a placeholder", combined)
        self.assertNotIn("final review\n\nplaceholder", (workflow + template).lower())

    def test_internal_version_state_is_not_learner_facing_content(self) -> None:
        template = (ROOT / "assets" / "reading-note-template.md").read_text(
            encoding="utf-8"
        )
        for internal_field in (
            "canonical_path",
            "supersedes",
            "superseded_sha256",
            "pending candidate/conflict",
        ):
            self.assertNotIn(internal_field, template)

    def test_ui_prompt_and_bilingual_readmes_describe_the_same_artifacts(self) -> None:
        files = (
            ROOT / "agents" / "openai.yaml",
            ROOT / "README.md",
            ROOT / "README.zh-CN.md",
        )
        for path in files:
            prose = " ".join(path.read_text(encoding="utf-8").lower().split())
            self.assertIn("word", prose, path.name)
            self.assertTrue(
                "mind map" in prose or "思维导图" in prose,
                path.name,
            )
            self.assertNotIn("notemaker", prose, path.name)
            self.assertNotIn("editable html", prose, path.name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
