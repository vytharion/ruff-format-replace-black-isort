.PHONY: format check test

format:
	uv run black src tests
	uv run isort src tests

check:
	uv run black --check src tests
	uv run isort --check-only src tests

test:
	uv run pytest -q
