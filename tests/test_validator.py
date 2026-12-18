# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

import tempfile
import unittest
from pathlib import Path

from bangla_commerce_skills.registry import discover_skills, find_skills_root
from bangla_commerce_skills.validator import (
    has_errors, lint_skill_dir, parse_frontmatter, validate_skill_dir,
)

GOOD = """---
name: {name}
description: Does a useful thing for sellers. Use when the user asks for it.
version: 0.1.0
license: MIT
---

# Title

## Inputs

- Supplied facts

## Workflow

1. Do the thing carefully with the supplied facts, restate the key details
   back to the customer in their own language and script, ask them to
   confirm or correct anything that looks wrong, and only finish the task
   once they have replied or the seller has approved the draft message.

## Guardrails

- Never invent a price, discount, date or policy.

## Output Format

A ready-to-send message.

## Examples

Fictional example with invented data only, showing tone and structure.
"""


def make_skill(root: Path, folder: str, text: str) -> Path:
    d = root / folder
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text(text, encoding="utf-8")
    return d


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def codes(self, issues):
        return {i.code for i in issues}

    def test_good_skill_passes(self):
        d = make_skill(self.root, "good-skill", GOOD.format(name="good-skill"))
        self.assertEqual(validate_skill_dir(d), [])

    def test_good_skill_lint_clean(self):
        d = make_skill(self.root, "good-skill", GOOD.format(name="good-skill"))
        self.assertEqual(lint_skill_dir(d), [])

    def test_bad_name_uppercase(self):
        d = make_skill(self.root, "Bad_Name", GOOD.format(name="Bad_Name"))
        self.assertIn("bad-name", self.codes(validate_skill_dir(d)))

    def test_bad_name_double_hyphen(self):
        d = make_skill(self.root, "bad--name", GOOD.format(name="bad--name"))
        self.assertIn("bad-name", self.codes(validate_skill_dir(d)))

    def test_name_too_long(self):
        name = "a" * 65
        d = make_skill(self.root, name, GOOD.format(name=name))
        self.assertIn("name-too-long", self.codes(validate_skill_dir(d)))

    def test_name_folder_mismatch(self):
        d = make_skill(self.root, "other-folder", GOOD.format(name="good-skill"))
        self.assertIn("name-folder-mismatch",
                      self.codes(validate_skill_dir(d)))

    def test_missing_name(self):
        text = GOOD.format(name="x").replace("name: x\n", "")
        d = make_skill(self.root, "x", text)
        self.assertIn("missing-name", self.codes(validate_skill_dir(d)))

    def test_missing_description(self):
        text = "\n".join(l for l in GOOD.format(name="x").splitlines()
                         if not l.startswith("description:"))
        d = make_skill(self.root, "x", text)
        self.assertIn("missing-description",
                      self.codes(validate_skill_dir(d)))

    def test_description_too_long(self):
        text = GOOD.format(name="x").replace(
            "Does a useful thing for sellers. Use when the user asks for it.",
            "Use when " + "x" * 1100)
        d = make_skill(self.root, "x", text)
        self.assertIn("description-too-long",
                      self.codes(validate_skill_dir(d)))

    def test_missing_guardrails_section(self):
        text = GOOD.format(name="x").replace("## Guardrails", "## Notes")
        d = make_skill(self.root, "x", text)
        self.assertIn("missing-section", self.codes(validate_skill_dir(d)))

    def test_missing_workflow_section(self):
        text = GOOD.format(name="x").replace("## Workflow", "## Steps")
        d = make_skill(self.root, "x", text)
        self.assertIn("missing-section", self.codes(validate_skill_dir(d)))

    def test_missing_output_format_section(self):
        text = GOOD.format(name="x").replace("## Output Format", "## Result")
        d = make_skill(self.root, "x", text)
        self.assertIn("missing-section", self.codes(validate_skill_dir(d)))

    def test_missing_frontmatter(self):
        d = make_skill(self.root, "x", "# No frontmatter\n\n## Workflow\n")
        self.assertIn("missing-frontmatter",
                      self.codes(validate_skill_dir(d)))

    def test_missing_skill_md(self):
        d = self.root / "empty"
        d.mkdir()
        self.assertIn("missing-skill-md", self.codes(validate_skill_dir(d)))

    def test_lint_warns_without_price_guardrail(self):
        text = GOOD.format(name="x").replace(
            "Never invent a price, discount, date or policy.",
            "Be helpful and friendly at all times.")
        d = make_skill(self.root, "x", text)
        issues = lint_skill_dir(d)
        self.assertIn("no-invented-price-guardrail", self.codes(issues))
        self.assertFalse(has_errors(issues))

    def test_lint_warns_without_trigger(self):
        text = GOOD.format(name="x").replace(
            "Does a useful thing for sellers. Use when the user asks for it.",
            "A very useful skill for sellers everywhere in Bangladesh today.")
        d = make_skill(self.root, "x", text)
        self.assertIn("missing-trigger", self.codes(lint_skill_dir(d)))

    def test_lint_warns_unfinished_marker(self):
        marker = "TO" + "DO"
        d = make_skill(self.root, "x",
                       GOOD.format(name="x") + f"\n{marker}: finish\n")
        self.assertIn("unfinished-marker", self.codes(lint_skill_dir(d)))

    def test_parse_frontmatter_quoted_and_continuation(self):
        meta, body = parse_frontmatter(
            "---\nname: 'quoted-skill'\ndescription: first line\n"
            "  second line\n---\nBody text\n")
        self.assertEqual(meta["name"], "quoted-skill")
        self.assertEqual(meta["description"], "first line second line")
        self.assertIn("Body text", body)

    def test_parse_frontmatter_absent(self):
        meta, body = parse_frontmatter("# Heading\n")
        self.assertEqual(meta, {})

    def test_shipped_skills_all_valid_and_lint_clean(self):
        root = find_skills_root()
        skills = discover_skills(root)
        self.assertEqual(len(skills), 12)
        for skill in skills:
            self.assertEqual(validate_skill_dir(skill.directory), [],
                             skill.name)
            self.assertEqual(lint_skill_dir(skill.directory), [], skill.name)


if __name__ == "__main__":
    unittest.main()
