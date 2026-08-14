.PHONY: format check test format-ruff check-ruff parity

# ---- legacy black + isort ----
format:
	uv run black src tests
	uv run isort src tests

check:
	uv run black --check src tests
	uv run isort --check-only src tests

# ---- ruff (parallel with legacy for now) ----
format-ruff:
	uv run ruff format src tests
	uv run ruff check --select I --fix src tests

check-ruff:
	uv run ruff format --check src tests
	uv run ruff check --select I src tests

# Run both toolchains against a clean tree; the diff should be empty.
parity:
	@cp -R src /tmp/parity-src
	@cp -R tests /tmp/parity-tests
	@echo "==> legacy (black + isort)"
	@uv run black /tmp/parity-src /tmp/parity-tests >/dev/null
	@uv run isort /tmp/parity-src /tmp/parity-tests >/dev/null
	@echo "==> ruff (format + check --select I)"
	@uv run ruff format src tests >/dev/null
	@uv run ruff check --select I --fix src tests >/dev/null
	@diff -r /tmp/parity-src src && diff -r /tmp/parity-tests tests \
		&& echo "PARITY OK — legacy and ruff produced identical trees"
	@rm -rf /tmp/parity-src /tmp/parity-tests

test:
	uv run pytest -q
