"""Unit tests for TRIZ 39x39, IFR, Metis, Embodiment MVE, and Atlas Linker."""

from __future__ import annotations

import pytest

from triz_contradiction_metis_crucible import (
    TRIZ_39_PARAMETERS,
    TRIZ_40_PRINCIPLES,
    SeparationAxis,
    compile_ifr,
    decode_contradiction,
    reduce_to_mve,
    run_metis_protocol,
    verify_atlas_links,
)


def test_triz_catalog_completeness_and_decode() -> None:
    assert len(TRIZ_39_PARAMETERS) == 39
    assert len(TRIZ_40_PRINCIPLES) == 40

    res = decode_contradiction(9, 27, separation_axis=SeparationAxis.SPACE)
    assert [p.id for p in res.principles] == [11, 35, 27, 28]
    assert res.separation_axis == SeparationAxis.SPACE


def test_ifr_and_metis_protocol() -> None:
    ifr = compile_ifr("Build cache", "instant test feedback", cost_units=2.0, benefit_units=12.0)
    assert ifr.ideality_score == 6.0
    assert "Build cache" in ifr.ifr_statement

    met = run_metis_protocol("Flaky integration tests", improving_param=27, worsening_param=36)
    assert len(met.stages) == 5
    assert [p.id for p in met.recommended_principles] == [13, 35, 1]


def test_embodiment_mve_and_atlas_linker() -> None:
    mve = reduce_to_mve(
        [
            {"name": "auth", "value": 10, "effort": 2},
            {"name": "export", "value": 6, "effort": 3},
            {"name": "themes", "value": 2, "effort": 5},
        ],
        effort_budget=5.0,
    )
    assert mve.selected_features == ["auth", "export"]
    assert mve.deferred_features == ["themes"]
    assert mve.total_effort == 5.0

    rep = verify_atlas_links([11, 35], ["engine.py", "cli.py"], {"engine.py": [11], "cli.py": [35]})
    assert rep.traceable is True
    assert rep.orphan_principles == []
    assert rep.uncovered_modules == []


@pytest.mark.parametrize("axis", list(SeparationAxis))
def test_physical_separation_axes(axis: SeparationAxis) -> None:
    res = decode_contradiction(9, 36, separation_axis=axis)
    assert res.separation_axis == axis
    assert len(res.separation_hint) > 10
    assert [p.id for p in res.principles] == [10, 28, 4, 34]
