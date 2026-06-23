#!/usr/bin/env python3
"""Read-only repository baseline helper. Uses only the Python standard library."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path

SOURCE_SUFFIXES = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".go", ".rs", ".rb",
    ".php", ".cs", ".cpp", ".cc", ".c", ".h", ".hpp", ".vue", ".svelte"
}
SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv", "dist", "build", "coverage",
    ".next", ".turbo", "vendor", "target", "__pycache__"
}


def run(root: Path, *args: str) -> dict[str, object]:
    try:
        proc = subprocess.run(
            list(args), cwd=root, text=True, capture_output=True, timeout=20, check=False
        )
        return {
            "command": " ".join(args),
            "returncode": proc.returncode,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"command": " ".join(args), "error": str(exc)}


def is_git_repo(root: Path) -> bool:
    result = run(root, "git", "rev-parse", "--is-inside-work-tree")
    return result.get("stdout") == "true"


def detect_manifests(root: Path) -> list[str]:
    names = [
        "package.json", "pnpm-lock.yaml", "yarn.lock", "package-lock.json",
        "pyproject.toml", "uv.lock", "requirements.txt", "poetry.lock",
        "go.mod", "Cargo.toml", "pom.xml", "build.gradle", "Makefile",
        "docker-compose.yml", "compose.yml"
    ]
    return [name for name in names if (root / name).exists()]


def large_files(root: Path, threshold: int) -> list[dict[str, object]]:
    result: list[dict[str, object]] = []
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        current_path = Path(current)
        for filename in files:
            path = current_path / filename
            if path.suffix.lower() not in SOURCE_SUFFIXES:
                continue
            try:
                with path.open("r", encoding="utf-8", errors="ignore") as handle:
                    count = sum(1 for _ in handle)
            except OSError:
                continue
            if count > threshold:
                result.append({"path": str(path.relative_to(root)), "lines": count})
    return sorted(result, key=lambda item: int(item["lines"]), reverse=True)[:100]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--large-file-threshold", type=int, default=500)
    parser.add_argument("--output", choices=("json", "markdown"), default="markdown")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    git = is_git_repo(root)
    skipped = {"skipped": "not a git repository"}
    data = {
        "root": str(root),
        "is_git_repo": git,
        "manifests": detect_manifests(root),
        "git_status": run(root, "git", "status", "--short") if git else dict(skipped),
        "changed_files": run(root, "git", "diff", "--name-only") if git else dict(skipped),
        "recent_commits": run(root, "git", "log", "-5", "--oneline") if git else dict(skipped),
        "large_source_files": large_files(root, args.large_file_threshold),
    }

    if args.output == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    print(f"# Repository baseline\n\nRoot: `{root}`  ·  Git repo: {git}")
    print(f"\n## Manifests\n\n{', '.join(data['manifests']) or 'None detected'}")
    for key, title in (
        ("git_status", "Git status"),
        ("changed_files", "Changed files"),
        ("recent_commits", "Recent commits"),
    ):
        item = data[key]
        output = (
            item.get("skipped")
            or item.get("stdout")
            or item.get("stderr")
            or item.get("error")
            or "(empty)"
        )
        print(f"\n## {title}\n\n```text\n{output}\n```")
    print(f"\n## Source files over {args.large_file_threshold} lines")
    if data["large_source_files"]:
        for item in data["large_source_files"]:
            print(f"- `{item['path']}` — {item['lines']} lines")
    else:
        print("\nNone detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
