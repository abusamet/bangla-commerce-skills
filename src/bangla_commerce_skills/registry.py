# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

"""Discover, search, bundle and export skills from a skills root."""

from __future__ import annotations

import hashlib
import io
import json
import zipfile
from pathlib import Path

from . import __version__
from .models import Skill
from .validator import load_skill

BUNDLES: dict[str, tuple[str, ...]] = {
    "fcommerce": (
        "order-confirmation", "cod-risk-check", "courier-dispute",
        "caption-writer", "price-objection-handler",
        "return-reason-analyzer", "ad-copy-bangla", "review-reply",
        "stock-alert",
    ),
    "real-estate": (
        "lead-followup", "site-visit-booking", "installment-reminder",
        "price-objection-handler", "caption-writer", "ad-copy-bangla",
        "review-reply",
    ),
    "agency": (),  # empty means: every discovered skill
}


def find_skills_root(explicit: Path | None = None) -> Path:
    """Locate the skills directory: explicit, ./skills, or repo layout."""
    if explicit is not None:
        return Path(explicit)
    cwd_skills = Path.cwd() / "skills"
    if cwd_skills.is_dir():
        return cwd_skills
    # src/bangla_commerce_skills/registry.py -> repo root / skills
    repo_skills = Path(__file__).resolve().parents[2] / "skills"
    if repo_skills.is_dir():
        return repo_skills
    return cwd_skills


def discover_skills(root: Path) -> list[Skill]:
    """All skills under *root* (folders containing SKILL.md), by name."""
    root = Path(root)
    if not root.is_dir():
        return []
    skills = [load_skill(p) for p in sorted(root.glob("*/SKILL.md"))]
    return sorted(skills, key=lambda s: s.name or s.directory.name)


def get_skill(root: Path, name: str) -> Skill | None:
    for skill in discover_skills(root):
        if skill.name == name:
            return skill
    return None


def search_skills(root: Path, keyword: str) -> list[Skill]:
    """Skills whose name, description or body contains *keyword*."""
    needle = keyword.strip().lower()
    if not needle:
        return []
    return [s for s in discover_skills(root)
            if needle in s.name.lower()
            or needle in s.description.lower()
            or needle in s.body.lower()]


def bundle_skills(root: Path, bundle: str) -> list[Skill]:
    """Skills in a named bundle profile; KeyError for unknown bundle."""
    if bundle not in BUNDLES:
        raise KeyError(f"unknown bundle {bundle!r}; choose from "
                       f"{', '.join(sorted(BUNDLES))}")
    skills = discover_skills(root)
    wanted = BUNDLES[bundle]
    if not wanted:
        return skills
    by_name = {s.name: s for s in skills}
    missing = [n for n in wanted if n not in by_name]
    if missing:
        raise KeyError(f"bundle {bundle!r} references missing skills: "
                       f"{', '.join(missing)}")
    return [by_name[n] for n in wanted]


def skill_digest(skill: Skill) -> str:
    return hashlib.sha256(skill.path.read_bytes()).hexdigest()


def export_pack(skills: list[Skill]) -> dict:
    """JSON-serialisable pack manifest with per-skill digests."""
    return {
        "pack": "bangla-commerce-skills",
        "version": __version__,
        "skills": [
            {
                "name": s.name,
                "description": s.description,
                "version": s.version,
                "license": s.license,
                "sha256": skill_digest(s),
            }
            for s in skills
        ],
    }


def diff_pack(current: list[Skill], previous: dict) -> dict[str, list[str]]:
    """Compare current skills against a previously exported pack dict."""
    old = {s.get("name", ""): s.get("sha256", "")
           for s in previous.get("skills", [])}
    new = {s.name: skill_digest(s) for s in current}
    return {
        "added": sorted(set(new) - set(old)),
        "removed": sorted(set(old) - set(new)),
        "changed": sorted(n for n in set(new) & set(old)
                           if new[n] != old[n]),
        "unchanged": sorted(n for n in set(new) & set(old)
                             if new[n] == old[n]),
    }


def export_zip(skills: list[Skill], output: Path | None = None) -> bytes:
    """Zip bytes containing each SKILL.md plus a manifest.json."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("manifest.json",
                    json.dumps(export_pack(skills), indent=2) + "\n")
        for skill in skills:
            zf.write(skill.path, f"skills/{skill.name}/SKILL.md")
    data = buffer.getvalue()
    if output is not None:
        Path(output).write_bytes(data)
    return data
