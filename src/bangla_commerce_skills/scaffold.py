# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

"""Generate a new skill that passes validation and lint out of the box."""

from __future__ import annotations

from pathlib import Path

from .validator import NAME_RE

TEMPLATE = """---
name: {name}
description: {description}
version: 0.1.0
license: MIT
---

# {title}

## When to Use

Describe the exact moment this skill should trigger, in the user's words.

## Inputs

- Facts the user or seller supplied for this task
- Language and tone: Bangla, Banglish or English

## Workflow

1. Restate the supplied facts; ask for anything essential that is missing.
2. Draft the output in the customer's language and script.
3. End with one clear next step.

## Guardrails

- Never invent a price, discount, stock status, date or policy.
- Use only facts the seller supplied; flag gaps instead of guessing.
- Keep personal data minimal and never share it with third parties.

## Output Format

A ready-to-send message, plus a one-line seller note if data was missing.

## Examples

Fictional example: replace this with a short, invented-data example that
shows the expected tone and structure.
"""


def scaffold_skill(
    root: Path,
    name: str,
    description: str = "",
    force: bool = False,
) -> Path:
    """Create ``root/<name>/SKILL.md``; returns the file path."""
    if not NAME_RE.match(name) or len(name) > 64:
        raise ValueError("name must be lowercase letters, digits and single "
                         "hyphens, at most 64 chars")
    if not description:
        description = (f"Describe what {name.replace('-', ' ')} does. "
                       "Use when the user asks for this exact task.")
    if len(description) > 1024:
        raise ValueError("description must be at most 1024 chars")
    directory = Path(root) / name
    skill_md = directory / "SKILL.md"
    if skill_md.exists() and not force:
        raise FileExistsError(f"{skill_md} already exists; use --force")
    directory.mkdir(parents=True, exist_ok=True)
    title = name.replace("-", " ").title()
    skill_md.write_text(
        TEMPLATE.format(name=name, description=description, title=title),
        encoding="utf-8",
    )
    return skill_md
