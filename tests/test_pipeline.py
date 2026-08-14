"""Behavior guards — must pass on every commit of the migration."""

from example_pkg import Pipeline, summarize_events


def test_summarize_events_counts_kinds() -> None:
    result = summarize_events(["click", "view", "click"])
    assert result.total == 3
    assert result.by_kind == {"click": 2, "view": 1}


def test_pipeline_runs_all_steps() -> None:
    pipeline = Pipeline(name="demo", steps=[lambda events: [e.upper() for e in events]])
    result = pipeline.run(["click", "view"])
    assert result.total == 2
    assert result.by_kind == {"CLICK": 1, "VIEW": 1}
