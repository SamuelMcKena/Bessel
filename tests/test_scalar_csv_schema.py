"""Tests for the canonical scalar CSV schema — run_id, power QA, naming.

These tests verify that:
1. regenerated scalar CSVs contain no NaN run_id values;
2. run_id exists in all canonical scalar CSV rows;
3. propagation_power_label agrees with propagation_power_drift_fraction;
4. fast-preset fail labels are preserved and not hidden;
5. publication-preset outputs are separate from fast-preset outputs;
6. annotate_scalar_row uses env var STRUCTURED_BEAM_RUN_ID;
7. annotate_scalar_row falls back to timestamp when env var is absent.
"""

from __future__ import annotations

import json
import math
import os
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

import pandas as pd
import pytest

from vbb_study.publication.tables import (
    SCALAR_OUTPUT_SCHEMA_VERSION,
    SCALAR_SUMMARY_COLUMNS,
    annotate_scalar_row,
    propagation_power_label,
)

PUB_CSV = Path(__file__).parent.parent / "Publication_Study" / "outputs" / "csv"
STUDY_CSV = PUB_CSV / "publication_study"
MANIFEST_DIR = Path(__file__).parent.parent / "Publication_Study" / "outputs" / "manifests"

ATLAS_CSVS = [
    "03_sweep_tradeoff_atlas.csv",
    "03_sweep_sampling_atlas.csv",
    "03_sweep_device_realism_atlas.csv",
    "03_sweep_ell_family_atlas.csv",
    "03_sweep_oat_sensitivity_atlas.csv",
    "03_sweep_interface_depth_atlas.csv",
]


# ---------------------------------------------------------------------------
# annotate_scalar_row unit tests
# ---------------------------------------------------------------------------


class TestAnnotateScalarRow:
    def test_explicit_run_id_wins(self):
        row: dict = {}
        annotate_scalar_row(row, run_id="explicit_run_123")
        assert row["run_id"] == "explicit_run_123"

    def test_env_var_used_when_no_explicit(self):
        row: dict = {}
        with mock.patch.dict(os.environ, {"STRUCTURED_BEAM_RUN_ID": "env_run_abc"}):
            annotate_scalar_row(row)
        assert row["run_id"] == "env_run_abc"

    def test_timestamp_fallback_when_no_env_var(self):
        row: dict = {}
        with mock.patch.dict(os.environ, {}, clear=False):
            # Remove the env var if it exists.
            env_copy = {k: v for k, v in os.environ.items() if k != "STRUCTURED_BEAM_RUN_ID"}
            with mock.patch.dict(os.environ, env_copy, clear=True):
                annotate_scalar_row(row)
        # Fallback must be a non-empty timestamp string, not NaN and not empty.
        assert isinstance(row["run_id"], str)
        assert len(row["run_id"]) > 0

    def test_run_id_never_empty_string(self):
        """Empty string would become NaN when round-tripped through CSV."""
        row: dict = {}
        with mock.patch.dict(os.environ, {}, clear=True):
            annotate_scalar_row(row, run_id=None)
        assert row["run_id"] != ""
        assert row["run_id"] is not None

    def test_schema_version_stamped(self):
        row: dict = {}
        annotate_scalar_row(row, run_id="test")
        assert row["source_schema_version"] == SCALAR_OUTPUT_SCHEMA_VERSION

    def test_qa_status_default_exploratory(self):
        row: dict = {}
        annotate_scalar_row(row, run_id="test")
        assert row["qa_status"] == "exploratory"

    def test_qa_status_custom(self):
        row: dict = {}
        annotate_scalar_row(row, run_id="test", qa_status="validation_pipeline_checked")
        assert row["qa_status"] == "validation_pipeline_checked"

    def test_power_label_derived_from_drift(self):
        for drift, expected_label in [
            (0.01, "pass"),
            (0.05, "pass"),
            (0.10, "marginal"),
            (0.20, "marginal"),
            (0.21, "fail"),
            (0.99, "fail"),
        ]:
            row = {"propagation_power_drift_fraction": drift}
            annotate_scalar_row(row, run_id="test")
            assert row["propagation_power_label"] == expected_label, (
                f"drift={drift}: expected {expected_label!r}, got {row['propagation_power_label']!r}"
            )

    def test_existing_power_label_not_overwritten(self):
        """If the engine already set the label, don't overwrite it."""
        row = {
            "propagation_power_drift_fraction": 0.01,
            "propagation_power_label": "fail",  # engine-set (maybe from different source)
        }
        annotate_scalar_row(row, run_id="test")
        # annotate_scalar_row only sets if NOT already present
        assert row["propagation_power_label"] == "fail"


# ---------------------------------------------------------------------------
# propagation_power_label unit tests
# ---------------------------------------------------------------------------


class TestPropagationPowerLabel:
    def test_pass_threshold(self):
        assert propagation_power_label(0.0) == "pass"
        assert propagation_power_label(0.049) == "pass"
        assert propagation_power_label(0.05) == "pass"

    def test_marginal_threshold(self):
        assert propagation_power_label(0.051) == "marginal"
        assert propagation_power_label(0.10) == "marginal"
        assert propagation_power_label(0.20) == "marginal"

    def test_fail_threshold(self):
        assert propagation_power_label(0.201) == "fail"
        assert propagation_power_label(0.99) == "fail"

    def test_nan_returns_unknown(self):
        assert propagation_power_label(float("nan")) == "unknown"
        assert propagation_power_label(float("inf")) == "unknown"


# ---------------------------------------------------------------------------
# CSV file schema tests (skip gracefully if files not generated yet)
# ---------------------------------------------------------------------------


def _load_if_exists(name: str) -> pd.DataFrame | None:
    path = STUDY_CSV / name
    if path.exists():
        return pd.read_csv(path)
    return None


@pytest.mark.skipif(
    not (STUDY_CSV / "scalar_shortlist_realistic_summary.csv").exists(),
    reason="scalar_shortlist_realistic_summary.csv not yet generated",
)
class TestScalarShortlistCSV:
    """Tests on the regenerated scalar shortlist CSV."""

    @pytest.fixture(scope="class")
    def df(self):
        return pd.read_csv(STUDY_CSV / "scalar_shortlist_realistic_summary.csv")

    def test_no_nan_run_id(self, df):
        """run_id must never be NaN in a regenerated CSV."""
        assert "run_id" in df.columns, "run_id column missing"
        assert df["run_id"].notna().all(), (
            f"NaN run_id found in rows: {df[df['run_id'].isna()]['case_id'].tolist()}"
        )

    def test_source_schema_version_present(self, df):
        assert "source_schema_version" in df.columns
        assert (df["source_schema_version"] == SCALAR_OUTPUT_SCHEMA_VERSION).all()

    def test_canonical_zone_present(self, df):
        assert "canonical_zone_um" in df.columns
        assert df["canonical_zone_um"].notna().all()

    def test_strict_region_present(self, df):
        assert "strict_bessel_region_um" in df.columns
        assert df["strict_bessel_region_um"].notna().all()

    def test_strict_region_never_exceeds_canonical_zone(self, df):
        assert (df["strict_bessel_region_um"] <= df["canonical_zone_um"] + 1e-6).all()

    def test_bessel_region_definition_present(self, df):
        assert "bessel_region_definition" in df.columns
        assert (df["bessel_region_definition"] == "strict_intersection_peak_power_radius").all()

    def test_propagation_power_columns_present(self, df):
        assert "propagation_power_drift_fraction" in df.columns
        assert "propagation_power_label" in df.columns

    def test_power_label_consistent_with_drift(self, df):
        for _, row in df.iterrows():
            drift = float(row["propagation_power_drift_fraction"])
            label = str(row["propagation_power_label"])
            expected = propagation_power_label(drift)
            assert label == expected, (
                f"case_id={row.get('case_id')}: drift={drift:.4f} → expected {expected!r}, got {label!r}"
            )

    def test_fast_preset_fail_labels_preserved(self, df):
        """Fast preset with high drift must NOT have its fail label hidden."""
        fail_rows = df[df["propagation_power_label"] == "fail"]
        for _, row in fail_rows.iterrows():
            drift = float(row["propagation_power_drift_fraction"])
            assert drift > 0.20, (
                f"Row labelled 'fail' but drift={drift:.4f} ≤ 0.20 — label is wrong"
            )

    def test_vortex_ring_and_target_core_separate(self, df):
        assert "vortex_main_ring_diameter_um" in df.columns
        assert "target_equivalent_l0_core_diameter_um" in df.columns


@pytest.mark.skipif(
    not (STUDY_CSV / "scalar_shortlist_realistic_summary_publication.csv").exists(),
    reason="publication-preset CSV not yet generated",
)
class TestPublicationPresetCSV:
    """Publication-preset CSV must be separate and schema-stamped."""

    @pytest.fixture(scope="class")
    def df(self):
        return pd.read_csv(STUDY_CSV / "scalar_shortlist_realistic_summary_publication.csv")

    def test_separate_file_from_fast(self):
        fast = STUDY_CSV / "scalar_shortlist_realistic_summary.csv"
        pub = STUDY_CSV / "scalar_shortlist_realistic_summary_publication.csv"
        fast_df = pd.read_csv(fast)
        pub_df = pd.read_csv(pub)
        # Presets should be recorded in source_schema_version or preset column
        # (at minimum the files differ).
        assert not fast_df.equals(pub_df), "publication and fast preset CSVs must differ"

    def test_no_nan_run_id(self, df):
        assert "run_id" in df.columns
        assert df["run_id"].notna().all()

    def test_schema_version_present(self, df):
        assert (df["source_schema_version"] == SCALAR_OUTPUT_SCHEMA_VERSION).all()

    def test_power_labels_present(self, df):
        assert "propagation_power_label" in df.columns
        valid = {"pass", "marginal", "fail", "unknown"}
        assert df["propagation_power_label"].isin(valid).all()


@pytest.mark.skipif(
    not (STUDY_CSV / "scalar_preset_comparison_fast_vs_publication.csv").exists(),
    reason="preset comparison CSV not yet generated",
)
class TestPresetComparisonCSV:
    """Preset comparison CSV must document both presets."""

    @pytest.fixture(scope="class")
    def df(self):
        return pd.read_csv(STUDY_CSV / "scalar_preset_comparison_fast_vs_publication.csv")

    def test_has_both_presets(self, df):
        assert "preset" in df.columns
        presets = set(df["preset"].unique())
        assert "fast" in presets, "fast preset must be in comparison"
        assert "publication" in presets, "publication preset must be in comparison"

    def test_comparison_columns_present(self, df):
        required = [
            "case_id",
            "preset",
            "canonical_zone_um",
            "strict_bessel_region_um",
            "propagation_power_drift_fraction",
            "propagation_power_label",
        ]
        for col in required:
            assert col in df.columns, f"Missing column: {col}"


def test_notebook_04_does_not_use_old_ambiguous_zone_shift_name():
    """Notebook 04 and active scalar helpers must use explicit zone names."""

    old_name = "bessel_zone_um_shift_vs_ideal_pct"
    active_paths = [
        Path(__file__).parent.parent
        / "Publication_Study"
        / "notebooks"
        / "scalar"
        / "04_scalar_parameter_sweeps.ipynb",
        Path(__file__).parent.parent / "Publication_Study" / "bessel_twin_core.py",
        Path(__file__).parent.parent / "Publication_Study" / "tools" / "update_scalar_notebooks.py",
        Path(__file__).parent.parent / "Publication_Study" / "vbb_study" / "studies" / "scalar_cases.py",
    ]
    offenders = [str(path) for path in active_paths if old_name in path.read_text(encoding="utf-8")]
    assert offenders == [], f"Old ambiguous bessel-zone shift column reappeared: {offenders}"


@pytest.mark.skipif(
    not all((STUDY_CSV / name).exists() for name in ATLAS_CSVS),
    reason="all six atlas CSVs have not yet been generated",
)
def test_all_atlas_csvs_have_native_metadata_columns():
    required = {"run_id", "generated_at_utc", "source_schema_version"}
    for name in ATLAS_CSVS:
        df = pd.read_csv(STUDY_CSV / name)
        missing = required.difference(df.columns)
        assert not missing, f"{name} missing metadata columns: {sorted(missing)}"
        assert df["run_id"].notna().all(), f"{name} has NaN run_id"
        assert (df["source_schema_version"] == SCALAR_OUTPUT_SCHEMA_VERSION).all(), (
            f"{name} has unexpected source_schema_version"
        )


@pytest.mark.skipif(
    not MANIFEST_DIR.exists() or not list(MANIFEST_DIR.glob("*_finish.json")),
    reason="no run finish manifests have been generated",
)
def test_latest_scalar_finish_manifest_completed_all_requested_notebooks():
    scalar_finishes = []
    for path in MANIFEST_DIR.glob("*_finish.json"):
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("stage") == "scalar":
            scalar_finishes.append((path.stat().st_mtime, path, payload))
    if not scalar_finishes:
        pytest.skip("no scalar finish manifest has been generated")

    _, path, manifest = max(scalar_finishes, key=lambda item: item[0])
    requested = manifest.get("requested_notebooks", [])
    completed = manifest.get("completed_notebooks", [])
    assert manifest.get("failed_notebook") is None, f"{path.name} records a failed notebook"
    assert len(completed) == len(requested), (
        f"{path.name}: completed_notebooks={len(completed)} requested_notebooks={len(requested)}"
    )
    assert completed == requested, f"{path.name}: completed notebook list differs from requested list"


@pytest.mark.skipif(not STUDY_CSV.exists(), reason="publication_study CSV directory not generated")
def test_power_labels_consistent_with_power_drift_in_scalar_csvs():
    csv_names = [
        "scalar_shortlist_realistic_summary.csv",
        "scalar_shortlist_realistic_summary_publication.csv",
        "scalar_preset_comparison_fast_vs_publication.csv",
        *ATLAS_CSVS,
    ]
    for name in csv_names:
        path = STUDY_CSV / name
        if not path.exists():
            continue
        df = pd.read_csv(path)
        if "propagation_power_drift_fraction" not in df.columns or "propagation_power_label" not in df.columns:
            continue
        for idx, row in df.iterrows():
            drift = row["propagation_power_drift_fraction"]
            label = str(row["propagation_power_label"])
            if pd.isna(drift):
                assert label in {"unknown", "not_evaluated", "nan", ""}, (
                    f"{name} row {idx}: NaN drift has unexpected label {label!r}"
                )
                continue
            expected = propagation_power_label(float(drift))
            assert label == expected, (
                f"{name} row {idx}: drift={float(drift):.6g} expected {expected!r}, got {label!r}"
            )
