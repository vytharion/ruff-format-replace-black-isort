# ruff-format-replace-black-isort

Companion repository for the article at <https://python.nicedx.com/ruff-format-replace-black-isort/>.

A five-step walkthrough of collapsing `black` + `isort` into a single `[tool.ruff]` block in `pyproject.toml`. Each commit leaves the tree in a runnable state so you can `git checkout <sha>` at any step and run the linter to reproduce what the article describes. The final state runs the full format-plus-import-sort pass roughly an order of magnitude faster than the two-tool setup, with byte-identical output on the sample sources.

## What this project demonstrates

1. A baseline `pyproject.toml` that uses `black` (formatter) and `isort` (import sorter) as two independent tools, wired through a `Makefile`.
2. Adding `ruff format` and `ruff check --select I` alongside the baseline, so both tool chains run on the same source and you can compare outputs byte-for-byte before removing anything.
3. Deleting `black` + `isort` from dependencies and config, leaving one `[tool.ruff]` block that covers both jobs.
4. Consolidating the two pre-commit hooks (and the two GitHub Actions steps) into one hook per surface.
5. A `time`-based benchmark script that reports the wall-clock difference between the two-tool run and the ruff-only run on the same tree.

## Tech stack

- Python 3.11 or newer
- `uv` for env + dependency management (falls back to `pip` if you prefer)
- `pytest` for the sample test module
- `ruff` >= 0.5 (format subcommand + `I` rule set)
- Optional: `pre-commit` >= 3.5, GitHub Actions for the CI hook lesson

## Prerequisites

- Python 3.11+ on PATH (`python3 --version`)
- `uv` installed — `curl -LsSf https://astral.sh/uv/install.sh | sh` (see [astral-sh/uv](https://github.com/astral-sh/uv))
- `git` 2.30+
- Optional: `hyperfine` for the lesson 5 benchmark comparison (`brew install hyperfine`)

## Quick start

```bash
git clone https://github.com/vytharion/ruff-format-replace-black-isort.git
cd ruff-format-replace-black-isort
uv sync
uv run pytest -q
```

Expected: `2 passed` on the sample test file. Every commit from lesson 1 onward keeps the tests green.

## Commit walkthrough

Step through the lessons chronologically. Each commit leaves the tree in a runnable state — `uv run pytest -q` works at every commit.

| Step | Commit | Description |
|---|---|---|
| 0 | [`7ef9367`](https://github.com/vytharion/ruff-format-replace-black-isort/commit/7ef9367) | Project scaffold (package + tests, no linter yet) |
| 1 | [`92b158e`](https://github.com/vytharion/ruff-format-replace-black-isort/commit/92b158e) | Baseline `black` + `isort` config + Makefile |
| 2 | [`e12afa3`](https://github.com/vytharion/ruff-format-replace-black-isort/commit/e12afa3) | Add `ruff` alongside; `make parity` proves byte-identical output |
| 3 | [`bc702c6`](https://github.com/vytharion/ruff-format-replace-black-isort/commit/bc702c6) | Delete `black` + `isort` from deps and config |
| 4 | [`5c5989a`](https://github.com/vytharion/ruff-format-replace-black-isort/commit/5c5989a) | Collapse pre-commit hooks + GitHub Actions step to a single `ruff` invocation |
| 5 | [`f491d7d`](https://github.com/vytharion/ruff-format-replace-black-isort/commit/f491d7d) | `bench/bench_format.py` — measured 10.8x speedup on 400 files / 50k LOC |

To replay a specific step:

```bash
git checkout 92b158e
make check   # runs black --check + isort --check-only
```

Or jump to the ruff-only state:

```bash
git checkout bc702c6
make check   # single ruff invocation, same result
```

## Repo layout

```
src/
  example_pkg/   — sample Python package with import-heavy modules
tests/           — pytest suite that guards behavior across the migration
bench/           — timing script (added in lesson 5)
.github/         — CI workflow (added in lesson 4)
```

## License

MIT.
