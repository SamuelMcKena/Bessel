from __future__ import annotations

import pandas as pd

from vbb_study.publication import figure_registry as registry


def test_registry_loads_and_validates() -> None:
    items = registry.registry_items()

    assert items
    assert registry.validate_registry() == []
    assert {item.status for item in items} <= registry.STATUS_VALUES


def test_every_final_export_item_has_stage_and_caveat_decision() -> None:
    final_items = [item for item in registry.registry_items() if item.final_export_allowed]

    assert final_items
    for item in final_items:
        assert item.stage
        assert item.stage != "unknown"
        assert item.caption_gate_key
        assert isinstance(item.caveat_required, bool)
        if item.caveat_required:
            row = registry.registry_frame().set_index("output_path").loc[item.output_path]
            assert str(row["caveat_text"]).strip()


def test_legacy_quarantined_items_are_never_final_export_allowed() -> None:
    for item in registry.registry_items():
        if item.status == "legacy_quarantined":
            assert item.final_export_allowed is False


def test_path_classification_prefers_specific_allow_list_entries() -> None:
    allowed = registry.classify_path("Publication_Study/outputs/csv/advanced/discrete_nfold_beam_summary.csv")
    legacy = registry.classify_path("Publication_Study/outputs/figures/stage_h2/H2_01_knob_sweep.png")
    diagnostic = registry.classify_path("Publication_Study/outputs/figures/stage9_capsule/09_capsule_rz_threshold_ideal_vs_lab.png")

    assert allowed.status == "final_export_allowed"
    assert legacy.status == "legacy_quarantined"
    assert diagnostic.status == "diagnostic_allowed"


def test_visual_quality_audit_csv_has_required_columns() -> None:
    path = "Publication_Study/outputs/csv/publication_exports/figure_visual_quality_audit.csv"
    frame = pd.read_csv(path)

    required = {
        "stage",
        "notebook",
        "figure_or_output",
        "visualisation_type",
        "final_export_allowed",
        "diagnostic_allowed",
        "legacy_quarantined",
        "pixelation_status",
        "interpolation_used",
        "interpolation_label_present",
        "units_present",
        "colourbar_label_present",
        "qa_label_visible",
        "caveat_present",
        "source_run_id",
        "source_schema_version",
        "recommended_action",
    }
    assert required <= set(frame.columns)
    assert frame["final_export_allowed"].any()
    assert frame["legacy_quarantined"].any()
