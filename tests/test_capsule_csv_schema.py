from __future__ import annotations

from pathlib import Path

import pandas as pd

from vbb_study.publication import capsule as capsule_schema
from vbb_study.publication import materials as material_schema

CSV_ROOT = Path(__file__).parent.parent / "Publication_Study" / "outputs" / "csv" / "capsule"

CAPSULE_CSVS = [
    CSV_ROOT / "capsule_weld_feature_design_summary.csv",
    CSV_ROOT / "capsule_candidate_ranking.csv",
    CSV_ROOT / "capsule_acceptance_summary.csv",
]

REQUIRED_METADATA = {
    "run_id",
    "generated_at_utc",
    "source_schema_version",
    "geometry_model_status",
    "material_model_status",
    "material_response_model",
    "calibration_status",
    "qa_status",
}


def test_capsule_csvs_have_native_schema_metadata():
    missing_files = [str(path) for path in CAPSULE_CSVS if not path.exists()]
    assert not missing_files, f"capsule CSVs have not been generated: {missing_files}"

    for path in CAPSULE_CSVS:
        df = pd.read_csv(path)
        missing = REQUIRED_METADATA.difference(df.columns)
        assert not missing, f"{path.name} missing columns: {sorted(missing)}"
        assert df["run_id"].notna().all(), f"{path.name} has NaN run_id"
        assert df["generated_at_utc"].notna().all(), f"{path.name} has NaN generated_at_utc"
        assert (df["source_schema_version"] == capsule_schema.CAPSULE_OUTPUT_SCHEMA_VERSION).all()


def test_capsule_csv_labels_are_allowed():
    for path in CAPSULE_CSVS:
        df = pd.read_csv(path)
        assert df["geometry_model_status"].isin(capsule_schema.GEOMETRY_MODEL_STATUS).all()
        assert df["material_model_status"].isin(material_schema.MATERIAL_MODEL_STATUS).all()
        assert df["calibration_status"].isin(material_schema.CALIBRATION_STATUS).all()
        assert df["feature_target_type"].isin(capsule_schema.FEATURE_TARGET_TYPES).all()
        assert df["feature_proxy_type"].isin(capsule_schema.FEATURE_PROXY_TYPES).all()


def test_uncalibrated_capsule_rows_are_not_experimentally_calibrated():
    for path in CAPSULE_CSVS:
        df = pd.read_csv(path)
        bad = df[
            (df["calibration_status"] == "uncalibrated")
            & (df["material_model_status"] == "experimentally_calibrated")
        ]
        assert bad.empty, f"{path.name} has uncalibrated rows labelled experimentally_calibrated"


def test_capsule_csvs_do_not_claim_actual_weld_success():
    for path in CAPSULE_CSVS:
        df = pd.read_csv(path)
        assert "actual_weld_success_claimed" in df.columns
        assert not df["actual_weld_success_claimed"].astype(bool).any()
