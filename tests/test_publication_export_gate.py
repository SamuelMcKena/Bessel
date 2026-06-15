from __future__ import annotations

import pandas as pd
import pytest

from vbb_study.publication import figure_registry as registry


def test_future_publication_exports_cannot_read_legacy_outputs_silently() -> None:
    with pytest.raises(registry.PublicationExportGateError):
        registry.assert_export_allowed("Publication_Study/outputs/figures/stage_h2/H2_01_knob_sweep.png")

    with pytest.raises(registry.PublicationExportGateError):
        registry.assert_export_allowed("Publication_Study/outputs/figures/stage10_discrete/10_discrete_transverse_gallery.png")


def test_future_publication_exports_cannot_read_rejected_outputs_silently() -> None:
    with pytest.raises(registry.PublicationExportGateError):
        registry.assert_export_allowed("Publication_Study/outputs/csv/publication_study/03_validation_sas_vs_bl_asm.png")


def test_final_export_allowed_outputs_pass_gate() -> None:
    item = registry.assert_export_allowed("Publication_Study/outputs/csv/advanced/hexagonal_polygonal_beam_summary.csv")

    assert item.status == "final_export_allowed"
    assert item.final_export_allowed is True


def test_final_export_tables_include_caveat_or_limitation_columns() -> None:
    registry_frame = pd.read_csv("Publication_Study/outputs/csv/publication_exports/figure_output_registry.csv")
    visual_frame = pd.read_csv("Publication_Study/outputs/csv/publication_exports/figure_visual_quality_audit.csv")

    assert {"caveat_required", "caveat_text", "warning_level"} <= set(registry_frame.columns)
    assert {"caveat_present", "recommended_action"} <= set(visual_frame.columns)
    final_rows = registry_frame[registry_frame["final_export_allowed"] == True]  # noqa: E712
    assert not final_rows.empty
    assert final_rows["caveat_text"].fillna("").str.len().gt(0).all()


def test_no_legacy_quarantined_registry_item_is_final_export_allowed() -> None:
    frame = registry.registry_frame()
    legacy = frame[frame["status"] == "legacy_quarantined"]

    assert not legacy.empty
    assert not legacy["final_export_allowed"].any()
