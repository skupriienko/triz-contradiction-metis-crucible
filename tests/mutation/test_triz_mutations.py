"""Mutation tests verifying orphan principles, uncovered modules, and budget drops flip state."""

from __future__ import annotations

from triz_contradiction_metis_crucible import reduce_to_mve, verify_atlas_links


def test_mutation_atlas_orphan_and_uncovered_flip_traceable() -> None:
    ok = verify_atlas_links([1, 2], ["a.py", "b.py"], {"a.py": [1], "b.py": [2]})
    assert ok.traceable is True

    orphan = verify_atlas_links([1, 2, 99], ["a.py", "b.py"], {"a.py": [1], "b.py": [2]})
    assert orphan.traceable is False
    assert orphan.orphan_principles == [99]

    uncovered = verify_atlas_links([1, 2], ["a.py", "b.py", "c.py"], {"a.py": [1], "b.py": [2]})
    assert uncovered.traceable is False
    assert uncovered.uncovered_modules == ["c.py"]


def test_mutation_mve_budget_reduction_defers_feature() -> None:
    feats = [{"name": "a", "value": 10, "effort": 3}, {"name": "b", "value": 8, "effort": 3}]
    r1 = reduce_to_mve(feats, effort_budget=6.0)
    assert r1.selected_features == ["a", "b"]

    r2 = reduce_to_mve(feats, effort_budget=4.0)
    assert r2.selected_features == ["a"]
    assert r2.deferred_features == ["b"]
