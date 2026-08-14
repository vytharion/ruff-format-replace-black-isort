"""Trivial aggregation helpers used to demonstrate formatting churn."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class EventSummary:
    total: int
    by_kind: dict[str, int]


def summarize_events(events: Iterable[str]) -> EventSummary:
    counter: Counter[str] = Counter(events)
    return EventSummary(total=sum(counter.values()), by_kind=dict(counter))
