# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

"""Install skills into an agent's skills directory."""

from __future__ import annotations

import shutil
from dataclasses import dataclass, field
from pathlib import Path

from .models import Skill

# Agent -> project-relative skills directory (open SKILL.md standard).
TARGETS: dict[str, Path] = {
    "claude": Path(".claude/skills"),
    "codex": Path(".codex/skills"),
    "copilot": Path(".github/skills"),
    "agents": Path(".agents/skills"),
}


@dataclass
class InstallResult:
    planned: list[Path] = field(default_factory=list)
    copied: list[Path] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)


def install_skills(
    skills: list[Skill],
    target: str,
    base: Path | None = None,
    dest: Path | None = None,
    dry_run: bool = False,
    force: bool = False,
) -> InstallResult:
    """Copy *skills* into the target agent directory.

    ``dest`` overrides the target directory entirely. Existing skill
    folders are skipped unless ``force``. Nothing is written on
    ``dry_run``.
    """
    if target not in TARGETS:
        raise KeyError(f"unknown target {target!r}; choose from "
                       f"{', '.join(sorted(TARGETS))}")
    root = Path(dest) if dest is not None else (Path(base or ".") / TARGETS[target])
    result = InstallResult()
    for skill in skills:
        target_dir = root / skill.name
        result.planned.append(target_dir)
        if dry_run:
            continue
        if target_dir.exists() and not force:
            result.skipped.append(target_dir)
            continue
        if target_dir.exists():
            shutil.rmtree(target_dir)
        shutil.copytree(skill.directory, target_dir)
        result.copied.append(target_dir)
    return result
