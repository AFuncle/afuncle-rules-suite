#!/usr/bin/env python3
"""Install AFUncle Rules for Claude Code, Codex, or both."""
from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

SUITE_ROOT = Path(__file__).resolve().parents[1]

# Each language is a self-contained skill package with its own `name`.
LANG_DIRS = {"en": "afuncle-rules", "zh": "afuncle-rules-zh"}

IGNORED_NAMES = {".DS_Store", "Thumbs.db"}
COPY_IGNORE = shutil.ignore_patterns(*IGNORED_NAMES, "__pycache__", "*.pyc")

MARK_START = "<!-- afuncle-rules:start -->"
MARK_END = "<!-- afuncle-rules:end -->"


def bootstrap_block(skill_names: list[str], trigger: str) -> str:
    lines = ", ".join(f"`{trigger}{name}`" for name in sorted(set(skill_names)))
    return (
        f"{MARK_START}\n"
        f"For non-trivial software work, use {lines}. "
        "Keep project-specific commands and conventions in this file; "
        "the reusable workflow lives in the skill.\n"
        f"{MARK_END}"
    )


def existing_skill_names(text: str) -> set[str]:
    pattern = re.compile(re.escape(MARK_START) + r".*?" + re.escape(MARK_END), re.DOTALL)
    match = pattern.search(text)
    if not match:
        return set()
    return set(re.findall(r"`[/$]([a-z0-9-]+)`", match.group(0)))


def iter_payload_files(path: Path):
    for file in sorted(p for p in path.rglob("*") if p.is_file()):
        if file.name in IGNORED_NAMES or "__pycache__" in file.parts:
            continue
        yield file


def tree_hash(path: Path) -> str:
    digest = hashlib.sha256()
    for file in iter_payload_files(path):
        digest.update(str(file.relative_to(path)).encode())
        digest.update(file.read_bytes())
    return digest.hexdigest()


def install_copy(source: Path, destination: Path, force: bool, dry_run: bool) -> None:
    if destination.exists():
        if tree_hash(source) == tree_hash(destination):
            print(f"up to date: {destination}")
            return
        if not force:
            raise SystemExit(
                f"Refusing to overwrite existing {destination}. Use --force to back it up and update."
            )
        backup = destination.with_name(
            destination.name + ".backup-" + datetime.now().strftime("%Y%m%d-%H%M%S")
        )
        print(f"backup: {destination} -> {backup}")
        if not dry_run:
            shutil.move(str(destination), str(backup))

    print(f"install: {source} -> {destination}")
    if dry_run:
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    temp = destination.with_name(destination.name + ".installing")
    if temp.exists():
        shutil.rmtree(temp)
    shutil.copytree(source, temp, ignore=COPY_IGNORE)
    temp.replace(destination)


def upsert_bootstrap(path: Path, skill_names: list[str], trigger: str, dry_run: bool) -> None:
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    # Merge with any names already listed so installing a second language keeps both.
    merged = existing_skill_names(existing) | set(skill_names)
    block = bootstrap_block(sorted(merged), trigger)
    # A well-formed block is start..end in order; broken/out-of-order markers (e.g.
    # hand-edited) won't match, so fall through and append a fresh block instead of
    # crashing on a None match.
    pattern = re.compile(re.escape(MARK_START) + r".*?" + re.escape(MARK_END), re.DOTALL)
    match = pattern.search(existing)
    if match:
        if match.group(0).strip() == block:
            print(f"bootstrap up to date: {path}")
            return
        print(f"update bootstrap: {path}")
        if dry_run:
            return
        path.write_text(pattern.sub(lambda _: block, existing, count=1), encoding="utf-8")
        return
    # No well-formed block. If stray marker lines remain (hand-edited or out of
    # order), drop them first so we end with exactly one clean block, not leftovers.
    has_stray = MARK_START in existing or MARK_END in existing
    print(f"{'repair' if has_stray else 'append'} bootstrap: {path}")
    if dry_run:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    body = existing
    if has_stray:
        body = "\n".join(
            line for line in existing.splitlines()
            if line.strip() not in (MARK_START, MARK_END)
        ).rstrip("\n")
        if body:
            body += "\n"
    prefix = "" if not body or body.endswith("\n") else "\n"
    path.write_text(body + prefix + block + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", choices=("claude", "codex", "both"), default="both")
    parser.add_argument("--scope", choices=("project", "user"), default="project")
    parser.add_argument("--lang", choices=("en", "zh", "both"), default="en")
    parser.add_argument("--project", default=".")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--bootstrap", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    langs = ("en", "zh") if args.lang == "both" else (args.lang,)
    skill_names: list[str] = []
    sources: list[tuple[str, Path]] = []
    for lang in langs:
        name = LANG_DIRS[lang]
        source = SUITE_ROOT / "skills" / name
        if not (source / "SKILL.md").exists():
            raise SystemExit(f"Skill source not found: {source}")
        skill_names.append(name)
        sources.append((name, source))

    base = Path(args.project).expanduser().resolve() if args.scope == "project" else Path.home()
    claude_root = base / ".claude" / "skills"
    codex_root = base / ".agents" / "skills"

    roots = []
    if args.target in ("claude", "both"):
        roots.append(claude_root)
    if args.target in ("codex", "both"):
        roots.append(codex_root)

    for name, source in sources:
        for root in roots:
            install_copy(source, root / name, args.force, args.dry_run)

    if args.bootstrap and args.scope == "project":
        if args.target in ("claude", "both"):
            upsert_bootstrap(base / "CLAUDE.md", skill_names, "/", args.dry_run)
        if args.target in ("codex", "both"):
            upsert_bootstrap(base / "AGENTS.md", skill_names, "$", args.dry_run)
    elif args.bootstrap:
        print("note: --bootstrap is only applied for project scope")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
