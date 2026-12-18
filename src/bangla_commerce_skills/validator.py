# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

"""Parse and validate SKILL.md files against the Agent Skills rules.

Rules enforced as errors:
- file is named SKILL.md and starts with YAML frontmatter
- ``name`` is lowercase letters/digits/hyphens, at most 64 chars, and
  matches the containing folder name
- ``description`` is present and at most 1024 chars
- body has Workflow, Guardrails and Output Format sections

Lint adds warnings: missing trigger wording in the description, no
"never invent" price/data guardrail, a very short body, missing
Inputs/Examples sections, and unfinished-marker text.
"""

from __future__ import annotations

import re
from pathlib import Path

from .models import Issue, Skill

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
REQUIRED_SECTIONS = ("workflow", "guardrails", "output format")
_UNFINISHED = ("TO" + "DO", "FIX" + "ME", "place" + "holder", "lorem ipsum")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Split simple ``key: value`` YAML frontmatter from the body.

    Supports quoted values and indented continuation lines. Returns
    ``({}, text)`` when there is no frontmatter block.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    meta: dict[str, str] = {}
    last_key = ""
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return meta, "\n".join(lines[i + 1:])
        if line[:1].isspace() and last_key:
            meta[last_key] = (meta[last_key] + " " + line.strip()).strip()
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            last_key = key.strip().lower()
            meta[last_key] = value.strip().strip("\"'")
    return {}, text  # unterminated frontmatter


def headings(body: str) -> list[str]:
    """Lowercased markdown heading texts in *body*."""
    return [m.group(1).strip().lower()
            for m in re.finditer(r"^#{1,6}\s+(.+)$", body, re.MULTILINE)]


def load_skill(skill_md: Path) -> Skill:
    """Parse a SKILL.md file into a :class:`Skill` (no validation)."""
    text = skill_md.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)
    return Skill(
        name=meta.get("name", ""),
        description=meta.get("description", ""),
        path=skill_md,
        version=meta.get("version", ""),
        license=meta.get("license", ""),
        body=body,
        frontmatter=meta,
    )


def validate_skill_dir(directory: Path) -> list[Issue]:
    """Validate one skill directory; errors mean it must not ship."""
    directory = Path(directory)
    issues: list[Issue] = []
    skill_md = directory / "SKILL.md"
    label = str(skill_md)
    if not skill_md.is_file():
        return [Issue("error", "missing-skill-md",
                      "SKILL.md not found in skill directory", label)]
    text = skill_md.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)
    if not meta:
        issues.append(Issue("error", "missing-frontmatter",
                            "SKILL.md must start with YAML frontmatter", label))
    name = meta.get("name", "")
    if not name:
        issues.append(Issue("error", "missing-name",
                            "frontmatter 'name' is required", label))
    else:
        if len(name) > MAX_NAME:
            issues.append(Issue("error", "name-too-long",
                                f"name is {len(name)} chars, max {MAX_NAME}", label))
        if not NAME_RE.match(name):
            issues.append(Issue("error", "bad-name",
                                "name must be lowercase letters, digits and "
                                "single hyphens", label))
        if name != directory.name:
            issues.append(Issue("error", "name-folder-mismatch",
                                f"name {name!r} does not match folder "
                                f"{directory.name!r}", label))
    description = meta.get("description", "")
    if not description:
        issues.append(Issue("error", "missing-description",
                            "frontmatter 'description' is required", label))
    elif len(description) > MAX_DESCRIPTION:
        issues.append(Issue("error", "description-too-long",
                            f"description is {len(description)} chars, "
                            f"max {MAX_DESCRIPTION}", label))
    found = headings(body)
    for section in REQUIRED_SECTIONS:
        if not any(section in h for h in found):
            issues.append(Issue("error", "missing-section",
                                f"required section '## {section.title()}' "
                                "is missing", label))
    return issues


def lint_skill_dir(directory: Path) -> list[Issue]:
    """Validation plus quality warnings for one skill directory."""
    directory = Path(directory)
    issues = validate_skill_dir(directory)
    skill_md = directory / "SKILL.md"
    if not skill_md.is_file():
        return issues
    skill = load_skill(skill_md)
    label = str(skill_md)
    desc = skill.description.lower()
    if desc and "use when" not in desc and "when " not in desc:
        issues.append(Issue("warning", "missing-trigger",
                            "description should say when to use the skill "
                            "(trigger wording such as 'Use when ...')", label))
    if desc and len(desc) < 60:
        issues.append(Issue("warning", "short-description",
                            "description under 60 chars rarely triggers "
                            "reliably", label))
    body_lower = skill.body.lower()
    if "never invent" not in body_lower:
        issues.append(Issue("warning", "no-invented-price-guardrail",
                            "guardrails should forbid inventing prices/data "
                            "('Never invent ...')", label))
    found = headings(skill.body)
    for section in ("inputs", "examples"):
        if not any(section in h for h in found):
            issues.append(Issue("warning", f"missing-{section}",
                                f"recommended section '## {section.title()}' "
                                "is missing", label))
    if len(skill.body.strip()) < 400:
        issues.append(Issue("warning", "short-body",
                            "body under 400 chars is probably too thin "
                            "to guide an agent", label))
    for marker in _UNFINISHED:
        if marker.lower() in body_lower or marker.lower() in desc:
            issues.append(Issue("warning", "unfinished-marker",
                                f"unfinished marker {marker!r} found", label))
    return issues


def has_errors(issues: list[Issue]) -> bool:
    return any(i.level == "error" for i in issues)
