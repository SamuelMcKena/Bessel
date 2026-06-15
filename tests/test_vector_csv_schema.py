from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from vbb_study.publication import vector as vector_schema

CSV_ROOT = Path(__file__).parent.parent / "Publication_Study" / "outputs" / "csv" / "vector"

VECTOR_CSVS = [
    CSV_ROOT / "vector_beam_theory_atlas.csv",
    CSV_ROOT / "vector_ideal_vs_lab_case1_summary.csv",
    CSV_ROOT / "vector_hardware_routes_summary.csv",
]

REQUIRED = {
    "run_id",
    "generated_at_utc",
    "source_schema_version",
    "beam_family",
    "model_level",
    "generation_method",
    "hardware_status",
    "qa_status",
    "vector_mode",
    "vector_model",
    "vector_method",
    "vector_encoder_hardware",
    "lab_realizable",
    "simulation_only",
    "requires_element",
    "uses_waveplates",
    "uses_two_slm",
    "uses_shared_director_axis",
}


@pytest.mark.skipif(not all(path.exists() for path in VECTOR_CSVS), reason="canonical vector CSVs not generated")
def test_vector_csvs_have_native_phase9_metadata():
    for path in VECTOR_CSVS:
        df = pd.read_csv(path)
        missing = REQUIRED.difference(df.columns)
        assert not missing, f"{path.name} missing columns: {sorted(missing)}"
        assert df["run_id"].notna().all()
        assert (df["source_schema_version"] == vector_schema.VECTOR_OUTPUT_SCHEMA_VERSION).all()
        assert df["generation_method"].isin(vector_schema.GENERATION_METHODS).all()
        assert df["hardware_status"].isin(vector_schema.HARDWARE_STATUS).all()
        assert df["vector_mode"].isin(vector_schema.VECTOR_MODES).all()
        assert df["vector_model"].isin(vector_schema.VECTOR_MODELS).all()


@pytest.mark.skipif(not all(path.exists() for path in VECTOR_CSVS), reason="canonical vector CSVs not generated")
def test_vector_lab_realizable_and_simulation_only_are_not_contradictory():
    for path in VECTOR_CSVS:
        df = pd.read_csv(path)
        lab = df["lab_realizable"].astype(bool)
        sim = df["simulation_only"].astype(bool)
        assert not (lab & sim).any(), f"{path.name} has lab_realizable and simulation_only both true"


@pytest.mark.skipif(not (CSV_ROOT / "vector_ideal_vs_lab_case1_summary.csv").exists(), reason="case1 summary not generated")
def test_current_lab_case1_csv_labels_are_honest():
    df = pd.read_csv(CSV_ROOT / "vector_ideal_vs_lab_case1_summary.csv")
    row = df[df["case_id"] == "current_lab_case1_sop_method_b"].iloc[0]

    assert row["hardware_status"] == "current_lab_realizable"
    assert bool(row["lab_realizable"]) is True
    assert bool(row["simulation_only"]) is False
    assert bool(row["uses_two_slm"]) is True
    assert bool(row["uses_shared_director_axis"]) is True
    assert bool(row["uses_waveplates"]) is False
    assert row["vector_model"] == "current_lab_case1_sop_encoded"
    assert 0.0 <= float(row["encoded_power_fraction"]) <= 1.0


@pytest.mark.skipif(not (CSV_ROOT / "vector_ideal_vs_lab_case1_summary.csv").exists(), reason="case1 summary not generated")
def test_ideal_and_paper_routes_are_not_overclaimed():
    df = pd.read_csv(CSV_ROOT / "vector_ideal_vs_lab_case1_summary.csv")
    ideal = df[df["case_id"].str.startswith("ideal_")]
    paper = df[df["case_id"].str.startswith("paper_replica")]

    assert not ideal.empty
    assert ideal["hardware_status"].isin({"future_hardware_required", "simulation_only"}).all()
    assert not ideal["lab_realizable"].astype(bool).any()
    assert not paper.empty
    assert (paper["hardware_status"] == "simulation_only").all()
    assert paper["simulation_only"].astype(bool).all()
