from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from vbb_study.publication import lab_realism

CSV_ROOT = Path(__file__).parent.parent / "Publication_Study" / "outputs" / "csv"

LAB_REALISM_CSVS = [
    CSV_ROOT / "stage_c" / "holographic_axicon_route_summary.csv",
    CSV_ROOT / "stage_c" / "holographic_first_order_filter_sweep.csv",
    CSV_ROOT / "stage_c" / "holographic_optimised_method_comparison.csv",
    CSV_ROOT / "stage_c" / "physical_axicon_design_summary.csv",
    CSV_ROOT / "stage_c" / "holographic_physical_method_comparison.csv",
    CSV_ROOT / "stage_c" / "objective_pupil_geometry_summary.csv",
    CSV_ROOT / "stage_c" / "first_order_filter_geometry_summary.csv",
    CSV_ROOT / "stage_c" / "pupil_clipping_summary.csv",
    CSV_ROOT / "stage_d" / "through_sample_summary.csv",
    CSV_ROOT / "stage_d" / "interface_correction_summary.csv",
    CSV_ROOT / "stage_d" / "corrected_vs_uncorrected_metrics.csv",
    CSV_ROOT / "stage_e" / "full_source_to_sample_journey_summary.csv",
]

REQUIRED_METADATA = {
    "run_id",
    "generated_at_utc",
    "source_schema_version",
    "generation_method",
    "model_level",
    "hardware_status",
    "qa_status",
}


@pytest.mark.skipif(
    not all(path.exists() for path in LAB_REALISM_CSVS),
    reason="all canonical lab-realism CSVs have not yet been generated",
)
def test_lab_realism_csvs_have_native_phase8_metadata():
    for path in LAB_REALISM_CSVS:
        df = pd.read_csv(path)
        missing = REQUIRED_METADATA.difference(df.columns)
        assert not missing, f"{path.name} missing metadata columns: {sorted(missing)}"
        assert df["run_id"].notna().all(), f"{path.name} has NaN run_id"
        assert df["generated_at_utc"].notna().all(), f"{path.name} has NaN generated_at_utc"
        assert (df["source_schema_version"] == lab_realism.LAB_REALISM_SCHEMA_VERSION).all()
        assert df["generation_method"].isin(lab_realism.GENERATION_METHODS).all()
        assert df["model_level"].isin(lab_realism.MODEL_LEVELS).all()
        assert df["hardware_status"].isin(lab_realism.HARDWARE_STATUS).all()
        assert "plane_label" in df.columns or "coordinate_frame" in df.columns
        if "plane_label" in df.columns:
            assert df["plane_label"].dropna().isin(lab_realism.PLANE_LABELS).all()


@pytest.mark.skipif(
    not (CSV_ROOT / "stage_d" / "interface_correction_summary.csv").exists(),
    reason="interface_correction_summary.csv has not yet been generated",
)
def test_interface_correction_csv_is_honest_about_diagnostic_correction():
    df = pd.read_csv(CSV_ROOT / "stage_d" / "interface_correction_summary.csv")

    assert set(df["interface_correction_label"]) == {
        "uncorrected_interface",
        "ideal_numerical_correction",
    }
    corrected = df[df["interface_correction_label"] == "ideal_numerical_correction"]
    assert not corrected.empty
    assert (corrected["hardware_status"] == "diagnostic_only").all()
    assert (corrected["generation_method"] == "interface_corrected_numerical").all()


@pytest.mark.skipif(
    not (CSV_ROOT / "stage_c" / "holographic_physical_method_comparison.csv").exists(),
    reason="holographic_physical_method_comparison.csv has not yet been generated",
)
def test_holographic_and_physical_routes_are_not_conflated():
    df = pd.read_csv(CSV_ROOT / "stage_c" / "holographic_physical_method_comparison.csv")

    methods = set(df["generation_method"])
    assert "holographic_axicon" in methods
    assert "physical_axicon" in methods
    assert df.groupby("generation_method")["path"].nunique().min() >= 1
