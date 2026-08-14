"""Micro-benchmark comparing legacy (black+isort) vs ruff on a synthetic tree.

Usage:
    uv run --extra dev --with black --with isort python bench/bench_format.py

The script generates ~50k lines of throwaway Python under a tmp directory,
then times three passes: black+isort, ruff format + ruff check --select I,
and the ruff pair together in a single invocation.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
from pathlib import Path

FILE_COUNT = 400
LINES_PER_FILE = 125  # ~50k LOC total


def build_tree(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    body = textwrap.dedent(
        """\
        import os
        import sys
        from pathlib import Path
        from typing import Any, Dict, List

        VALUES: List[Dict[str, Any]] = [{"i": i, "name": f"row-{i}"} for i in range(20)]

        def transform(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
            return [{**r, "path": str(Path(os.getcwd()) / r["name"])} for r in rows]
        """
    )
    filler = "\n".join(f"# filler line {i}" for i in range(LINES_PER_FILE))
    for idx in range(FILE_COUNT):
        (root / f"mod_{idx:04d}.py").write_text(body + "\n" + filler + "\n")


def time_cmd(label: str, cmd: list[str], cwd: Path) -> float:
    start = time.perf_counter()
    result = subprocess.run(cmd, cwd=cwd, capture_output=True)
    elapsed = time.perf_counter() - start
    if result.returncode != 0:
        sys.stderr.write(result.stderr.decode(errors="replace"))
        raise SystemExit(f"{label} failed with exit code {result.returncode}")
    print(f"{label:<32} {elapsed * 1000:>8.1f} ms")
    return elapsed


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "src"
        build_tree(root)
        # Warm caches so the first tool doesn't pay for filesystem walk alone.
        subprocess.run(["find", str(root), "-type", "f"], capture_output=True)

        legacy_dir = Path(tmp) / "legacy"
        shutil.copytree(root, legacy_dir)
        black = time_cmd("black (legacy)", ["black", "--quiet", str(legacy_dir)], Path.cwd())
        isort = time_cmd("isort (legacy)", ["isort", "--quiet", str(legacy_dir)], Path.cwd())
        legacy_total = black + isort
        print(f"{'legacy total':<32} {legacy_total * 1000:>8.1f} ms")

        ruff_dir = Path(tmp) / "ruff"
        shutil.copytree(root, ruff_dir)
        rformat = time_cmd("ruff format", ["ruff", "format", "--quiet", str(ruff_dir)], Path.cwd())
        rcheck = time_cmd(
            "ruff check --select I --fix",
            ["ruff", "check", "--select", "I", "--fix", "--quiet", str(ruff_dir)],
            Path.cwd(),
        )
        ruff_total = rformat + rcheck
        print(f"{'ruff total':<32} {ruff_total * 1000:>8.1f} ms")

        ratio = legacy_total / ruff_total if ruff_total else 0.0
        print(f"\nSpeedup: {ratio:.1f}x  ({FILE_COUNT} files, ~{FILE_COUNT * LINES_PER_FILE} LOC)")


if __name__ == "__main__":
    main()
