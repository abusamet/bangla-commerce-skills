# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

import io
import json
import tempfile
import unittest
import zipfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from bangla_commerce_skills.cli import main
from bangla_commerce_skills.registry import find_skills_root

ROOT = str(find_skills_root())


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = main(["--root", ROOT, *argv])
    return code, out.getvalue(), err.getvalue()


class CliTests(unittest.TestCase):
    def test_list_shows_twelve(self):
        code, out, _ = run("list")
        self.assertEqual(code, 0)
        self.assertIn("12 skill(s)", out)
        self.assertIn("order-confirmation", out)

    def test_list_json(self):
        code, out, _ = run("list", "--json")
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(len(data["skills"]), 12)
        self.assertTrue(all(s["sha256"] for s in data["skills"]))

    def test_list_bundle_fcommerce(self):
        code, out, _ = run("list", "--bundle", "fcommerce")
        self.assertEqual(code, 0)
        self.assertIn("9 skill(s)", out)
        self.assertNotIn("lead-followup", out)

    def test_list_bundle_real_estate(self):
        code, out, _ = run("list", "--bundle", "real-estate")
        self.assertIn("7 skill(s)", out)
        self.assertIn("lead-followup", out)

    def test_show_skill(self):
        code, out, _ = run("show", "cod-risk-check")
        self.assertEqual(code, 0)
        self.assertIn("## Guardrails", out)

    def test_show_unknown_fails(self):
        code, _, err = run("show", "nope")
        self.assertEqual(code, 1)
        self.assertIn("unknown skill", err)

    def test_search_hit(self):
        code, out, _ = run("search", "courier")
        self.assertEqual(code, 0)
        self.assertIn("courier-dispute", out)

    def test_search_kisti(self):
        code, out, _ = run("search", "kisti")
        self.assertEqual(code, 0)
        self.assertIn("installment-reminder", out)

    def test_search_miss_exit_1(self):
        code, out, _ = run("search", "zzzznotathing")
        self.assertEqual(code, 1)
        self.assertIn("0 match(es)", out)

    def test_validate_all_passes(self):
        code, out, _ = run("validate")
        self.assertEqual(code, 0)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_lint_all_passes_strict(self):
        code, out, _ = run("lint", "--strict")
        self.assertEqual(code, 0)

    def test_bundles_command(self):
        code, out, _ = run("bundles")
        self.assertEqual(code, 0)
        for name in ("fcommerce", "real-estate", "agency"):
            self.assertIn(name, out)

    def test_export_json_stdout(self):
        code, out, _ = run("export")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["pack"], "bangla-commerce-skills")

    def test_export_zip_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "pack.zip"
            code, out, _ = run("export", "--format", "zip",
                               "--output", str(target))
            self.assertEqual(code, 0)
            with zipfile.ZipFile(target) as zf:
                names = zf.namelist()
            self.assertIn("manifest.json", names)
            self.assertIn("skills/order-confirmation/SKILL.md", names)
            self.assertEqual(len(names), 13)

    def test_version_check_plain(self):
        code, out, _ = run("version-check")
        self.assertEqual(code, 0)
        self.assertIn("pack version 0.1.0", out)

    def test_version_check_diff_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = Path(tmp) / "pack.json"
            code, _, _ = run("export", "--output", str(pack))
            self.assertEqual(code, 0)
            code, out, _ = run("version-check", "--against", str(pack),
                               "--strict")
            self.assertEqual(code, 0)
            self.assertIn("changed: -", out)

    def test_version_check_diff_detects_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = Path(tmp) / "pack.json"
            run("export", "--output", str(pack))
            data = json.loads(pack.read_text())
            data["skills"][0]["sha256"] = "0" * 64
            data["skills"].append({"name": "ghost-skill", "sha256": "x"})
            pack.write_text(json.dumps(data))
            code, out, _ = run("version-check", "--against", str(pack),
                               "--strict")
            self.assertEqual(code, 1)
            self.assertIn("removed: ghost-skill", out)
            self.assertIn("changed:", out)


if __name__ == "__main__":
    unittest.main()
