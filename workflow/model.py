from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class ConditionalRun:
    condition: str
    run: List[str]


@dataclass(frozen=True)
class Workflow:
    name: str
    steps: Dict[str, "Step"]
    variables: Dict[str, str]

    def step(self, name: str) -> Step:
        try:
            return self.steps[name]
        except KeyError as exc:
            raise KeyError(f"Step '{name}' não está definido no workflow '{self.name}'") from exc


@dataclass(frozen=True)
class Step:
    name: str
    run: List[str]
    depends_on: List[str] = field(default_factory=list)
    conditional_runs: List[ConditionalRun] = field(default_factory=list)
