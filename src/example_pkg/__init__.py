"""Small demo package used to compare black+isort vs ruff on a real tree."""

from example_pkg.analytics import summarize_events
from example_pkg.pipeline import Pipeline

__all__ = ["Pipeline", "summarize_events"]
