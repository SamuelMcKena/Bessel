from __future__ import annotations

from pathlib import Path

import pandas as pd

from vbb_study.publication import materials as material_schema

CSV_ROOT = Path(__file__).parent.parent / "Publication_Study" / "outputs" / "csv" / "materials"

MATERIAL_CSVS = [
    CSV_ROOT / "material_proxy_fluence_threshold_summary.csv",
    CSV_ROOT / "material_calibration_template.csv",
    CSV_ROOT / "material_application_design_table.csv",
]

REQUIRED_METADATA = {
    "run_id",
    "generated_at_utc",
    "source_schema_version",
    "material_model_status",
    "material_response_model",
    "calibration_status",
    "threshold_source",
    "qa_status",
}


def test_material_csvs_have_native_schema_metadata():
    missing_files = [str(path) for path in MATERIAL_CSVS if not path.exists()]
    assert not missing_files, f"material CSVs have not been generated: {missing_files}"

    for path in MATERIAL_CSVS:
        df = pd.read_csv(path)
        missing = REQUIRED_METADATA.difference(df.columns)
        assert not missing, f"{path.name} missing columns: {sorted(missing)}"
        assert df["run_id"].notna().all(), f"{path.name} has NaN run_id"
        assert df["generated_at_utc"].notna().all(), f"{path.name} has NaN generated_at_utc"
        assert (df["source_schema_version"] == material_schema.MATERIAL_OUTPUT_SCHEMA_VERSION).all()


def test_material_csv_labels_are_allowed():
    for path in MATERIAL_CSVS:
        df = pd.read_csv(path)
        assert df["material_model_status"].isin(material_schema.MATERIAL_MODEL_STATUS).all()
        assert df["material_response_model"].isin(material_schema.MATERIAL_RESPONSE_MODELS).all()
        assert df["calibration_status"].isin(material_schema.CALIBRATION_STATUS).all()
        assert df["xz_energy_conservation_status"].isin(material_schema.XZ_ENERGY_CONSERVATION_STATUS).all()


def test_uncalibrated_material_rows_are_not_experimentally_calibrated():
    for path in MATERIAL_CSVS:
        df = pd.read_csv(path)
        bad = df[
            (df["calibration_status"] == "uncalibrated")
            & (df["material_model_status"] == "experimentally_calibrated")
        ]
        assert bad.empty, f"{path.name} has uncalibrated rows labelled experimentally_calibrated"


def test_line_proxy_rows_are_labelled_non_energy_conserving_or_visual():
    for path in MATERIAL_CSVS:
        df = pd.read_csv(path)
        if "material_response_model" not in df:
            continue
        line = df[df["material_response_model"] == "line_fluence_proxy"]
        if line.empty:
            continue
        assert line["xz_energy_conservation_status"].isin(
            {"non_energy_conserving_line_proxy", "normalised_visualisation"}
        ).all()
