# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Abu Samet Ibna Haque

"""Command-line interface: list/show/search/validate/lint/new/install/
bundles/export/version-check/serve."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .catalog import serve
from .installer import TARGETS, install_skills
from .models import Skill
from .registry import (
    BUNDLES, bundle_skills, diff_pack, discover_skills, export_pack,
    export_zip, find_skills_root, get_skill, search_skills,
)
from .scaffold import scaffold_skill
from .validator import has_errors, lint_skill_dir, validate_skill_dir


def _select(root: Path, bundle: str | None, names: str | None) -> list[Skill]:
    if names:
        selected = []
        for name in [n.strip() for n in names.split(",") if n.strip()]:
            skill = get_skill(root, name)
            if skill is None:
                raise KeyError(f"unknown skill {name!r}")
            selected.append(skill)
        return selected
    if bundle:
        return bundle_skills(root, bundle)
    return discover_skills(root)


def _dirs(root: Path, paths: list[str]) -> list[Path]:
    if paths:
        return [Path(p) for p in paths]
    return [s.directory for s in discover_skills(root)]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bangla-commerce-skills",
        description="Agent Skills pack for Bangladesh F-commerce and "
                    "real-estate workflows.")
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    parser.add_argument("--root", type=Path, default=None,
                        help="skills directory (default: ./skills or repo)")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("list", help="list skills")
    p.add_argument("--bundle", choices=sorted(BUNDLES))
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("show", help="show one skill")
    p.add_argument("name")

    p = sub.add_parser("search", help="search skills by keyword")
    p.add_argument("keyword")

    for cmd, helptext in (("validate", "validate skill directories"),
                          ("lint", "validate plus quality warnings")):
        p = sub.add_parser(cmd, help=helptext)
        p.add_argument("paths", nargs="*", help="skill dirs (default: all)")
        p.add_argument("--strict", action="store_true",
                       help="warnings also fail")

    p = sub.add_parser("new", help="scaffold a new skill")
    p.add_argument("name")
    p.add_argument("--description", default="")
    p.add_argument("--force", action="store_true")

    p = sub.add_parser("install", help="install skills for an agent")
    p.add_argument("--target", required=True, choices=sorted(TARGETS))
    p.add_argument("--bundle", choices=sorted(BUNDLES))
    p.add_argument("--skill", default=None, help="comma-separated names")
    p.add_argument("--base", type=Path, default=Path("."),
                   help="project directory to install into")
    p.add_argument("--dest", type=Path, default=None,
                   help="override destination skills directory")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--force", action="store_true")

    sub.add_parser("bundles", help="show bundle profiles")

    p = sub.add_parser("export", help="export pack manifest or zip")
    p.add_argument("--format", choices=("json", "zip"), default="json")
    p.add_argument("--bundle", choices=sorted(BUNDLES))
    p.add_argument("--output", type=Path, default=None)

    p = sub.add_parser("version-check",
                       help="show versions or diff against an exported pack")
    p.add_argument("--against", type=Path, default=None,
                   help="previously exported pack JSON to diff against")
    p.add_argument("--strict", action="store_true",
                   help="exit 1 when the diff is non-empty")

    p = sub.add_parser("serve", help="local web catalog UI")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8765)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = find_skills_root(args.root)
    try:
        if args.command == "list":
            skills = _select(root, args.bundle, None)
            if args.json:
                print(json.dumps(export_pack(skills), indent=2))
            else:
                for s in skills:
                    print(f"{s.name}  v{s.version or '-'}  {s.description}")
                print(f"{len(skills)} skill(s)")
            return 0
        if args.command == "show":
            skill = get_skill(root, args.name)
            if skill is None:
                print(f"unknown skill: {args.name}", file=sys.stderr)
                return 1
            print(skill.path.read_text(encoding="utf-8"))
            return 0
        if args.command == "search":
            hits = search_skills(root, args.keyword)
            for s in hits:
                print(f"{s.name}  {s.description}")
            print(f"{len(hits)} match(es) for {args.keyword!r}")
            return 0 if hits else 1
        if args.command in ("validate", "lint"):
            check = validate_skill_dir if args.command == "validate" else lint_skill_dir
            issues = [i for d in _dirs(root, args.paths) for i in check(d)]
            for issue in issues:
                print(issue)
            errors = sum(1 for i in issues if i.level == "error")
            warnings = len(issues) - errors
            print(f"{errors} error(s), {warnings} warning(s)")
            if errors or (args.strict and warnings):
                return 1
            return 0
        if args.command == "new":
            path = scaffold_skill(root, args.name, args.description,
                                  force=args.force)
            print(f"created {path}")
            return 0
        if args.command == "install":
            skills = _select(root, args.bundle, args.skill)
            result = install_skills(skills, args.target, base=args.base,
                                    dest=args.dest, dry_run=args.dry_run,
                                    force=args.force)
            verb = "would install" if args.dry_run else "installed"
            for path in result.planned:
                state = ("skipped (exists)" if path in result.skipped
                         else verb)
                print(f"{state}: {path}")
            print(f"{len(result.planned)} skill(s) for {args.target}")
            return 0
        if args.command == "bundles":
            for name in sorted(BUNDLES):
                members = bundle_skills(root, name)
                print(f"{name}: {len(members)} skill(s): "
                      f"{', '.join(s.name for s in members)}")
            return 0
        if args.command == "export":
            skills = _select(root, args.bundle, None)
            if args.format == "zip":
                output = args.output or Path("bangla-commerce-skills.zip")
                data = export_zip(skills, output)
                print(f"wrote {output} ({len(data)} bytes, "
                      f"{len(skills)} skill(s))")
            else:
                text = json.dumps(export_pack(skills), indent=2)
                if args.output:
                    args.output.write_text(text + "\n", encoding="utf-8")
                    print(f"wrote {args.output} ({len(skills)} skill(s))")
                else:
                    print(text)
            return 0
        if args.command == "version-check":
            skills = discover_skills(root)
            print(f"pack version {__version__}")
            if args.against is None:
                for s in skills:
                    print(f"{s.name}  v{s.version or '-'}")
                return 0
            previous = json.loads(args.against.read_text(encoding="utf-8"))
            diff = diff_pack(skills, previous)
            for key in ("added", "removed", "changed", "unchanged"):
                print(f"{key}: {', '.join(diff[key]) or '-'}")
            changed = diff["added"] or diff["removed"] or diff["changed"]
            return 1 if (args.strict and changed) else 0
        if args.command == "serve":
            serve(root, host=args.host, port=args.port)
            return 0
    except (KeyError, ValueError, FileExistsError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
