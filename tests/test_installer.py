# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

import tempfile
import unittest
from pathlib import Path

from bangla_commerce_skills.installer import TARGETS, install_skills
from bangla_commerce_skills.registry import (
    bundle_skills, discover_skills, find_skills_root, search_skills,
)
from bangla_commerce_skills.scaffold import scaffold_skill
from bangla_commerce_skills.validator import lint_skill_dir

ROOT = find_skills_root()


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.skills = discover_skills(ROOT)

    def tearDown(self):
        self.tmp.cleanup()

    def test_targets_cover_four_agents(self):
        self.assertEqual(set(TARGETS),
                         {"claude", "codex", "copilot", "agents"})
        self.assertEqual(TARGETS["claude"], Path(".claude/skills"))
        self.assertEqual(TARGETS["agents"], Path(".agents/skills"))

    def test_install_dry_run_writes_nothing(self):
        result = install_skills(self.skills, "claude", base=self.base,
                                dry_run=True)
        self.assertEqual(len(result.planned), 12)
        self.assertEqual(result.copied, [])
        self.assertFalse((self.base / ".claude").exists())

    def test_install_copies_skill_files(self):
        result = install_skills(self.skills[:2], "codex", base=self.base)
        self.assertEqual(len(result.copied), 2)
        for path in result.copied:
            self.assertTrue((path / "SKILL.md").is_file())

    def test_install_skips_existing_without_force(self):
        install_skills(self.skills[:1], "agents", base=self.base)
        again = install_skills(self.skills[:1], "agents", base=self.base)
        self.assertEqual(len(again.skipped), 1)
        self.assertEqual(again.copied, [])

    def test_install_force_overwrites(self):
        install_skills(self.skills[:1], "copilot", base=self.base)
        again = install_skills(self.skills[:1], "copilot", base=self.base,
                               force=True)
        self.assertEqual(len(again.copied), 1)

    def test_install_unknown_target(self):
        with self.assertRaises(KeyError):
            install_skills(self.skills, "unknown-agent", base=self.base)

    def test_install_dest_override(self):
        dest = self.base / "custom"
        result = install_skills(self.skills[:1], "claude", dest=dest)
        self.assertTrue(str(result.copied[0]).startswith(str(dest)))

    def test_bundle_agency_is_everything(self):
        self.assertEqual(len(bundle_skills(ROOT, "agency")), 12)

    def test_bundle_unknown_raises(self):
        with self.assertRaises(KeyError):
            bundle_skills(ROOT, "nope")

    def test_search_by_body_keyword(self):
        hits = {s.name for s in search_skills(ROOT, "HOT/WARM/COLD")}
        self.assertIn("lead-followup", hits)

    def test_search_empty_keyword(self):
        self.assertEqual(search_skills(ROOT, "  "), [])

    def test_scaffold_creates_lint_clean_skill(self):
        path = scaffold_skill(self.base, "my-new-skill",
                              "Helps a seller complete a repeatable task well. Use when the user asks for this exact task.")
        self.assertTrue(path.is_file())
        self.assertEqual(lint_skill_dir(path.parent), [])

    def test_scaffold_rejects_bad_name(self):
        with self.assertRaises(ValueError):
            scaffold_skill(self.base, "Bad Name")

    def test_scaffold_refuses_overwrite(self):
        scaffold_skill(self.base, "dup-skill")
        with self.assertRaises(FileExistsError):
            scaffold_skill(self.base, "dup-skill")

    def test_scaffold_force_overwrites(self):
        scaffold_skill(self.base, "dup-skill")
        path = scaffold_skill(self.base, "dup-skill", force=True)
        self.assertTrue(path.is_file())


if __name__ == "__main__":
    unittest.main()
