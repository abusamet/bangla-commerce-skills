# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque
"""Demo: discover, search, bundle and validate the shipped skills.

Run from the repo root:  PYTHONPATH=src python examples/demo.py
"""

from bangla_commerce_skills.registry import (
    bundle_skills, discover_skills, find_skills_root, search_skills,
)
from bangla_commerce_skills.validator import lint_skill_dir


def main() -> None:
    root = find_skills_root()
    skills = discover_skills(root)
    print(f"{len(skills)} skills in {root}")
    for skill in skills:
        issues = lint_skill_dir(skill.directory)
        print(f"- {skill.name} v{skill.version} lint issues: {len(issues)}")
    print("search 'courier':",
          [s.name for s in search_skills(root, "courier")])
    print("real-estate bundle:",
          [s.name for s in bundle_skills(root, "real-estate")])


if __name__ == "__main__":
    main()
