#!/usr/bin/env python3
"""Run static validation and exercise the cross-platform installer."""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
SUITE_ROOT = SKILL_DIR.parents[1]


def check(command: list[str], cwd: Path | None = None) -> None:
    print("+", " ".join(command))
    subprocess.run(command, cwd=cwd, check=True)


def main() -> int:
    check([sys.executable, str(SKILL_DIR / "scripts" / "validate_skill.py")])
    with tempfile.TemporaryDirectory() as temp:
        project = Path(temp) / "project"
        project.mkdir()
        installer = SUITE_ROOT / "scripts" / "install.py"
        install_cmd = [
            sys.executable, str(installer), "--target", "both", "--scope", "project",
            "--lang", "both", "--project", str(project), "--bootstrap",
        ]
        check(install_cmd)
        for skill in ("afuncle-rules", "afuncle-rules-zh"):
            for root in (".claude", ".agents"):
                target = project / root / "skills" / skill / "SKILL.md"
                if not target.exists():
                    raise AssertionError(f"installer did not create {target}")
        for target in (project / "CLAUDE.md", project / "AGENTS.md"):
            if not target.exists():
                raise AssertionError(f"installer did not create {target}")
        # Re-running without --force should recognize identical installs and remain safe.
        check(install_cmd)

    # Incremental bootstrap: installing en then zh must update the pointer to list both.
    with tempfile.TemporaryDirectory() as temp:
        project = Path(temp) / "project"
        project.mkdir()
        base_cmd = [
            sys.executable, str(installer), "--target", "codex", "--scope", "project",
            "--project", str(project), "--bootstrap", "--lang",
        ]
        check(base_cmd + ["en"])
        check(base_cmd + ["zh"])
        agents = (project / "AGENTS.md").read_text(encoding="utf-8")
        for token in ("`$afuncle-rules`", "`$afuncle-rules-zh`"):
            if token not in agents:
                raise AssertionError(f"bootstrap pointer missing {token} after incremental install")
    print("SELF TEST PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
