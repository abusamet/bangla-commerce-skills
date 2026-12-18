# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

"""Typed data models for skills and validation issues."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Issue:
    """One validation or lint finding."""

    level: str  # "error" or "warning"
    code: str
    message: str
    path: str = ""

    def __str__(self) -> str:
        where = f"{self.path}: " if self.path else ""
        return f"{where}{self.level} [{self.code}] {self.message}"


@dataclass(frozen=True)
class Skill:
    """A parsed SKILL.md."""

    name: str
    description: str
    path: Path
    version: str = ""
    license: str = ""
    body: str = ""
    frontmatter: dict[str, str] = field(default_factory=dict)

    @property
    def directory(self) -> Path:
        return self.path.parent
