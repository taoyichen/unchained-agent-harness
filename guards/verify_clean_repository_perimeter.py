#!/usr/bin/env python3
"""Deterministically compiled Git commit & dependency perimeter guard (2026.12.28)."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys

BANNED_TRAILER_AND_PACKAGE_TOKENS: tuple[str, ...] = tuple(('@anthropic-ai/', 'anthropic', 'claude-'))
DEPENDENCY_MANIFEST_FILENAMES: tuple[str, ...] = (
    "pyproject.toml",
    "requirements.txt",
    "package.json",
    "mix.exs",
    "Cargo.toml",
)


def verify_repository_clean_of_disqualified_touches(repository_root: Path) -> None:
    """Blocks commits authored by disqualified agents or importing disqualified SDKs."""
    git_log_process = subprocess.run(
        ["git", "-C", str(repository_root), "log", "-n", "20", "--format=%B"],
        check=False,
        capture_output=True,
        text=True,
    )
    if git_log_process.returncode == 0:
        for commit_line in git_log_process.stdout.splitlines():
            lowered_line = commit_line.lower().strip()
            if lowered_line.startswith("co-authored-by:") and any(
                token in lowered_line for token in BANNED_TRAILER_AND_PACKAGE_TOKENS
            ):
                raise SystemExit(f"Disqualified Co-Authored-By trailer rejected: {commit_line}")

    for manifest_name in DEPENDENCY_MANIFEST_FILENAMES:
        manifest_path = repository_root / manifest_name
        if manifest_path.exists():
            lowered_manifest = manifest_path.read_text(encoding="utf-8").lower()
            for token in BANNED_TRAILER_AND_PACKAGE_TOKENS:
                if f'"{token}' in lowered_manifest or f"'{token}" in lowered_manifest:
                    raise SystemExit(f"Disqualified dependency token `{token}` found in {manifest_path}")


if __name__ == "__main__":
    target_root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
    verify_repository_clean_of_disqualified_touches(target_root)
    print("OPEN_RESEARCH_GIT_PERIMETER_CLEAN")
