#!/usr/bin/env python3
"""Static validation for the AFUncle Rules skill."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
SKILL_FILE = SKILL_DIR / "SKILL.md"


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    try:
        block = text.split("---\n", 2)[1]
    except IndexError:
        return {}
    data: dict[str, str] = {}
    for line in block.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    if not SKILL_FILE.exists():
        print(f"ERROR: missing {SKILL_FILE}")
        return 1

    text = SKILL_FILE.read_text(encoding="utf-8").replace("\r\n", "\n")
    meta = parse_frontmatter(text)

    name = meta.get("name", "")
    description = meta.get("description", "")
    if not re.fullmatch(r"[a-z0-9-]+", name):
        fail("frontmatter name must use lowercase letters, digits, and hyphens", errors)
    if not description:
        fail("frontmatter description is required", errors)
    # The Agent Skills standard caps the description at 1024 chars. Codex also
    # applies a shared initial-list budget and may shorten long descriptions, so
    # warn past ~700 chars while still allowing a "pushy" trigger description.
    if "\n" in description:
        fail("description must be a single line (no newlines)", errors)
    if len(description) > 1024:
        fail(f"description is {len(description)} characters; keep it <= 1024", errors)
    elif len(description) > 700:
        warnings.append(
            f"description is {len(description)} characters; consider <= 700 so it survives shortening"
        )

    line_count = len(text.splitlines())
    if line_count > 500:
        fail(f"SKILL.md has {line_count} lines; keep it <= 500", errors)

    required_refs = set(re.findall(r"`(references/[a-z0-9-]+\.md)`", text))
    for ref in sorted(required_refs):
        if not (SKILL_DIR / ref).exists():
            fail(f"missing referenced file: {ref}", errors)

    for placeholder in ("TBD", "implement later", "fill in later"):
        if placeholder.lower() in text.lower():
            warnings.append(f"placeholder-like text found: {placeholder}")

    eval_file = SKILL_DIR / "evals" / "evals.json"
    try:
        payload = json.loads(eval_file.read_text(encoding="utf-8"))
        if payload.get("skill_name") != name:
            fail("evals skill_name does not match frontmatter name", errors)
        evals = payload.get("evals", [])
        if len(evals) < 5:
            fail("at least 5 behavioral evals are required", errors)
        ids = [item.get("id") for item in evals]
        if len(ids) != len(set(ids)):
            fail("eval IDs must be unique", errors)
        for item in evals:
            if not item.get("prompt") or not item.get("assertions"):
                fail(f"eval {item.get('id')} needs prompt and assertions", errors)
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"invalid evals/evals.json: {exc}", errors)

    openai_yaml = SKILL_DIR / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        fail("missing agents/openai.yaml", errors)

    print(f"Skill: {name}")
    print(f"Description chars: {len(description)}")
    print(f"SKILL.md lines: {line_count}")
    print(f"References: {len(required_refs)}")
    print(f"Behavioral evals: {len(json.loads(eval_file.read_text(encoding='utf-8')).get('evals', [])) if eval_file.exists() else 0}")

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"FAILED with {len(errors)} error(s)")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
