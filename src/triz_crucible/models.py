"""Data models for TRIZ 39x39, IFR, Metis Protocol, Embodiment MVE, and Atlas Linker."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any


class SeparationAxis(StrEnum):
    """TRIZ Physical Contradiction separation axes."""

    TIME = "TIME"
    SPACE = "SPACE"
    SCALE = "SCALE"
    CONDITION = "CONDITION"


@dataclass(slots=True)
class InventivePrinciple:
    """One of Altshuller's 40 TRIZ Inventive Principles."""

    id: int
    name: str
    summary: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class ContradictionResolution:
    """Resolved TRIZ Technical & Physical Contradiction output."""

    improving_param_id: int
    improving_param_name: str
    worsening_param_id: int
    worsening_param_name: str
    principles: list[InventivePrinciple]
    separation_axis: SeparationAxis
    separation_hint: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "improving_param_id": self.improving_param_id,
            "improving_param_name": self.improving_param_name,
            "worsening_param_id": self.worsening_param_id,
            "worsening_param_name": self.worsening_param_name,
            "principles": [p.to_dict() for p in self.principles],
            "separation_axis": self.separation_axis.value,
            "separation_hint": self.separation_hint,
        }


@dataclass(slots=True)
class IfrResult:
    """Ideal Final Result (IFR) compilation output."""

    system: str
    ifr_statement: str
    ideality_score: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class MetisProtocolResult:
    """5-stage Metis BWI protocol execution output."""

    problem: str
    stages: list[dict[str, str]]
    ifr: IfrResult
    recommended_principles: list[InventivePrinciple]

    def to_dict(self) -> dict[str, Any]:
        return {
            "problem": self.problem,
            "stages": self.stages,
            "ifr": self.ifr.to_dict(),
            "recommended_principles": [p.to_dict() for p in self.recommended_principles],
        }


@dataclass(slots=True)
class MveSliceResult:
    """Embodiment Partner vertical-slice MVE selection output."""

    budget: float
    total_effort: float
    total_value: float
    selected_features: list[str] = field(default_factory=list)
    deferred_features: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class AtlasLinkReport:
    """Atlas principle-to-module traceability report."""

    linked_count: int
    orphan_principles: list[int] = field(default_factory=list)
    uncovered_modules: list[str] = field(default_factory=list)
    traceable: bool = True

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_json(self, indent: int | None = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)
