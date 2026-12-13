"""Scope exclusion: a document can say what it does not cover."""

from __future__ import annotations

from pathlib import Path

from rcia.inventory import load_inventory
from rcia.scope import ScopeDetector, system_in_scope

ROOT = Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "examples" / "regulations" / "model-risk-scope-exclusion.txt"
INVENTORY = load_inventory(ROOT / "examples" / "inventory.yaml")


def _reached(text: str) -> set[str]:
    scope = ScopeDetector().run(text)
    return {s.system_id for s in INVENTORY if system_in_scope(scope, s)}


def test_sample_binds_zero_generative_systems() -> None:
    generative = {s.system_id for s in INVENTORY if s.generative}
    assert generative, "the inventory should contain a generative system to exclude"
    assert not (_reached(SAMPLE.read_text()) & generative)


def test_without_the_exclusion_the_same_document_reaches_the_generative_system() -> None:
    text = SAMPLE.read_text()
    exclusion = next(line for line in text.splitlines() if "not within the scope" in line)
    assert "internal-doc-search" in _reached(text.replace(exclusion, ""))
    assert "internal-doc-search" not in _reached(text)


def test_exclusion_is_reported_and_non_ai_systems_stay_out() -> None:
    scope = ScopeDetector().run(SAMPLE.read_text())
    assert scope.excludes_generative
    assert "Excludes generative and agentic AI" in scope.describe()
    assert "payments-ledger" not in _reached(SAMPLE.read_text())


def test_exclusion_needs_a_generative_qualifier() -> None:
    scope = ScopeDetector().run("This guidance does not apply to payment systems.")
    assert not scope.excludes_generative
