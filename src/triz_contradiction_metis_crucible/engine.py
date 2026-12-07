"""Core engines: TRIZ 39x39 Decoder, IFR Compiler, Metis Driver, Embodiment MVE, Atlas Linker."""

from __future__ import annotations

from typing import Any

from .models import (
    AtlasLinkReport,
    ContradictionResolution,
    IfrResult,
    InventivePrinciple,
    MetisProtocolResult,
    MveSliceResult,
    SeparationAxis,
)
from .triz_data import CURATED_MATRIX_CELLS, TRIZ_39_PARAMETERS, TRIZ_40_PRINCIPLES


def decode_contradiction(
    improving_param: int,
    worsening_param: int,
    *,
    separation_axis: SeparationAxis = SeparationAxis.TIME,
) -> ContradictionResolution:
    """Resolve an Altshuller 39x39 Technical Contradiction and Physical Separation strategy."""
    if improving_param not in TRIZ_39_PARAMETERS:
        raise ValueError(f"improving_param must be 1..39 (got {improving_param}).")
    if worsening_param not in TRIZ_39_PARAMETERS:
        raise ValueError(f"worsening_param must be 1..39 (got {worsening_param}).")
    if improving_param == worsening_param:
        raise ValueError("improving_param and worsening_param must be distinct (1..39).")

    cell = CURATED_MATRIX_CELLS.get((improving_param, worsening_param))
    if cell is None:
        # Deterministic 4-principle projection across the 40-principle space
        p1 = ((improving_param * 7 + worsening_param) % 40) + 1
        p2 = ((improving_param + worsening_param * 11) % 40) + 1
        p3 = ((improving_param * 3 + worsening_param * 5) % 40) + 1
        p4 = ((improving_param + worsening_param) % 40) + 1
        seen: list[int] = []
        for pid in (p1, p2, p3, p4):
            if pid not in seen:
                seen.append(pid)
        cell = tuple(seen)

    principles: list[InventivePrinciple] = [TRIZ_40_PRINCIPLES[pid] for pid in cell]
    axis_hints = {
        SeparationAxis.TIME: "Separate conflicting requirements across time phases (before, during, after).",
        SeparationAxis.SPACE: "Separate conflicting requirements across distinct spatial zones or layers.",
        SeparationAxis.SCALE: "Separate macro-system invariants from micro-component behaviors.",
        SeparationAxis.CONDITION: "Switch state dynamically based on runtime condition or threshold.",
    }
    return ContradictionResolution(
        improving_param_id=improving_param,
        improving_param_name=TRIZ_39_PARAMETERS[improving_param],
        worsening_param_id=worsening_param,
        worsening_param_name=TRIZ_39_PARAMETERS[worsening_param],
        principles=principles,
        separation_axis=separation_axis,
        separation_hint=axis_hints[separation_axis],
    )


def compile_ifr(
    system: str,
    desired_benefit: str,
    *,
    harm_count: int = 0,
    cost_units: float = 1.0,
    benefit_units: float = 10.0,
) -> IfrResult:
    """Compile an Ideal Final Result (IFR) statement and compute Ideality = Benefit / (Cost + Harm)."""
    denom = max(0.01, float(cost_units) + max(0, harm_count))
    ideality = round(max(0.0, float(benefit_units)) / denom, 4)
    stmt = (
        f"The '{system.strip()}' itself delivers '{desired_benefit.strip()}' "
        "without additional complexity, cost, or harmful side effects."
    )
    return IfrResult(system=system.strip(), ifr_statement=stmt, ideality_score=ideality)


def run_metis_protocol(
    problem: str,
    *,
    improving_param: int = 9,
    worsening_param: int = 27,
) -> MetisProtocolResult:
    """Execute the 5-stage Metis BWI Manifesto protocol."""
    res = decode_contradiction(improving_param, worsening_param)
    ifr = compile_ifr(system=problem, desired_benefit="core outcome with zero overhead", cost_units=1.0)
    stages = [
        {"stage": "1_DECONSTRUCT", "output": f"Isolated root tension in '{problem}'."},
        {
            "stage": "2_CONTRADICTION",
            "output": f"Improving #{res.improving_param_id} ({res.improving_param_name}) vs "
            f"Worsening #{res.worsening_param_id} ({res.worsening_param_name}).",
        },
        {"stage": "3_IFR", "output": ifr.ifr_statement},
        {
            "stage": "4_PRINCIPLES",
            "output": ", ".join(f"#{p.id} {p.name}" for p in res.principles),
        },
        {"stage": "5_MVE", "output": "Ship smallest vertical slice validating IFR under 1 day."},
    ]
    return MetisProtocolResult(
        problem=problem,
        stages=stages,
        ifr=ifr,
        recommended_principles=res.principles,
    )


def reduce_to_mve(features: list[dict[str, Any]], effort_budget: float) -> MveSliceResult:
    """Select the highest value-per-effort vertical slice within effort_budget."""
    if effort_budget <= 0:
        raise ValueError("effort_budget must be > 0.")

    scored: list[tuple[float, str, float, float]] = []
    for item in features:
        name = str(item["name"])
        value = float(item["value"])
        effort = float(item["effort"])
        if effort <= 0:
            raise ValueError(f"Feature '{name}' effort must be > 0.")
        scored.append((value / effort, name, value, effort))

    scored.sort(key=lambda t: (-t[0], t[3], t[1]))
    selected: list[str] = []
    deferred: list[str] = []
    used_effort = 0.0
    total_val = 0.0

    for _, name, val, eff in scored:
        if used_effort + eff <= effort_budget + 1e-9:
            selected.append(name)
            used_effort += eff
            total_val += val
        else:
            deferred.append(name)

    return MveSliceResult(
        budget=round(effort_budget, 4),
        total_effort=round(used_effort, 4),
        total_value=round(total_val, 4),
        selected_features=selected,
        deferred_features=deferred,
    )


def verify_atlas_links(
    principle_ids: list[int],
    modules: list[str],
    links: dict[str, list[int]],
) -> AtlasLinkReport:
    """Verify principle-to-module traceability and report orphan principles or uncovered modules."""
    linked_principles: set[int] = set()
    uncovered: list[str] = []
    linked_count = 0

    for mod in modules:
        pids = links.get(mod, [])
        if not pids:
            uncovered.append(mod)
        else:
            linked_count += len(pids)
            linked_principles.update(pids)

    orphans = sorted(pid for pid in set(principle_ids) if pid not in linked_principles)
    traceable = len(orphans) == 0 and len(uncovered) == 0
    return AtlasLinkReport(
        linked_count=linked_count,
        orphan_principles=orphans,
        uncovered_modules=sorted(uncovered),
        traceable=traceable,
    )
