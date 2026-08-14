.PHONY: format check test

# One tool now — ruff format handles code shape, ruff check --select I handles import order.
format:
	uv run ruff format src tests
	uv run ruff check --select I --fix src tests

check:
	uv run ruff format --check src tests
	uv run ruff check --select I src tests

test:
	uv run pytest -q
