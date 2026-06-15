from __future__ import annotations

from pathlib import Path

import pandas as pd

from vbb_study.publication import advanced as advanced_schema
from vbb_study.publication import materials as material_schema

CSV_ROOT = Path(__file__).parent.parent / "Publication_Study" / "outputs" / "csv"

CANONICAL_ADVANCED_CSVS = [
    CSV_ROOT / "advanced" / "hexagonal_polygonal_beam_summary.csv",
    CSV_ROOT / "advanced" / "hexagonal_polygonal_acceptance_summary.csv",
    CSV_ROOT / "advanced" / "discrete_nfold_beam_summary.csv",
    CSV_ROOT / "advanced" / "discrete_nfold_acceptance_summary.csv",
]

COMPAT_ADVANCED_DIRS = [
    CSV_ROOT / "stage_h2",
    CSV_ROOT / "polygonal_hex_ring",
    CSV_ROOT / "hex_outline",
    CSV_ROOT / "stage10_discrete",
]

REQUIRED_METADATA = {
    "run_id",
    "generated_at_utc",
    "source_schema_version",
    "beam_family",
    "model_level",
    "generation_method",
    "hardware_status",
    "qa_status",
    "propagation_stability_status",
    "focal_plane_only",
    "propagation_tested",
    "phase_only_compatible",
    "complex_amplitude_required",
    "simulation_only",
}


def _all_advanced_csvs() -> list[Path]:
    paths = list(CANONICAL_ADVANCED_CSVS)
    for folder in COMPAT_ADVANCED_DIRS:
        if folder.exists():
            paths.extend(sorted(folder.glob("*.csv")))
    return paths


def _bool_series(series: pd.Series) -> pd.Series:
    return series.astype(str).str.strip().str.lower().isin({"1", "true", "yes"})


def test_advanced_csvs_have_canonical_metadata():
    missing_files = [str(path) for path in CANONICAL_ADVANCED_CSVS if not path.exists()]
    assert not missing_files, f"advanced CSVs have not been generated: {missing_files}"

    for path in _all_advanced_csvs():
        df = pd.read_csv(path)
        missing = REQUIRED_METADATA.difference(df.columns)
        assert not missing, f"{path} missing columns: {sorted(missing)}"
        assert df["run_id"].notna().all(), f"{path.name} has NaN run_id"
        assert df["generated_at_utc"].notna().all(), f"{path.name} has NaN generated_at_utc"
        assert (df["source_schema_version"] == advanced_schema.ADVANCED_BEAM_OUTPUT_SCHEMA_VERSION).all()


def test_advanced_csv_labels_are_allowed():
    for path in _all_advanced_csvs():
        df = pd.read_csv(path)
        assert df["beam_family"].isin(advanced_schema.BEAM_FAMILIES).all(), path
        assert df["model_level"].isin(advanced_schema.MODEL_LEVELS).all(), path
        assert df["generation_method"].isin(advanced_schema.GENERATION_METHODS).all(), path
        assert df["hardware_status"].isin(advanced_schema.HARDWARE_STATUS).all(), path
        assert df["propagation_stability_status"].isin(advanced_schema.PROPAGATION_STABILITY_STATUS).all(), path
        assert df["optical_model_status"].isin(advanced_schema.OPTICAL_MODEL_STATUS).all(), path
        assert df["material_model_status"].isin(material_schema.MATERIAL_MODEL_STATUS).all(), path
        assert df["calibration_status"].isin(material_schema.CALIBRATION_STATUS).all(), path


def test_focal_plane_only_and_propagation_tested_are_logically_consistent():
    for path in _all_advanced_csvs():
        df = pd.read_csv(path)
        focal = _bool_series(df["focal_plane_only"])
        propagated = _bool_series(df["propagation_tested"])
        assert not (focal & propagated).any(), path
        assert (df.loc[focal, "propagation_stability_status"] == "focal_plane_only").all(), path
        tested_label = df["propagation_stability_status"].astype(str).str.startswith("propagation_tested")
        assert propagated[tested_label].all(), path


def test_phase_only_and_complex_amplitude_flags_are_logically_consistent():
    for path in _all_advanced_csvs():
        df = pd.read_csv(path)
        phase_only = _bool_series(df["phase_only_compatible"])
        complex_required = _bool_series(df["complex_amplitude_required"])
        current_lab = _bool_series(df["current_lab_realizable"])
        simulation_only = _bool_series(df["simulation_only"])
        assert not (phase_only & complex_required).any(), path
        assert not (simulation_only & current_lab).any(), path
        assert (df.loc[current_lab, "hardware_status"] == "current_lab_realizable").all(), path


def test_advanced_csvs_do_not_claim_material_writing_or_stable_written_channels():
    for path in _all_advanced_csvs():
        df = pd.read_csv(path)
        assert "material_writing_success_claimed" in df.columns
        assert "stable_written_channel_claimed" in df.columns
        assert not _bool_series(df["material_writing_success_claimed"]).any(), path
        assert not _bool_series(df["stable_written_channel_claimed"]).any(), path
