"""Toy pipeline object with a handful of imports across std-lib and local modules."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from example_pkg.analytics import EventSummary, summarize_events


@dataclass
class Pipeline:
    name: str
    steps: list[Callable[[list[str]], list[str]]] = field(default_factory=list)

    def run(self, events: list[str]) -> EventSummary:
        buffer = list(events)
        for step in self.steps:
            buffer = step(buffer)
        return summarize_events(buffer)

    def dump(self, path: Path) -> None:
        payload: dict[str, Any] = {"name": self.name, "step_count": len(self.steps)}
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
