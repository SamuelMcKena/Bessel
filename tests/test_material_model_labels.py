from __future__ import annotations

import pytest

from vbb_study.publication import materials as material_schema


def test_threshold_proxy_rows_are_planning_proxy():
    row = material_schema.annotate_material_row(
        {
            "case_id": "proxy",
            "material_response_model": "incubation_threshold_proxy",
            "calibration_status": "uncalibrated",
            "threshold_fluence_J_cm2": 1.0,
            "peak_fluence_J_cm2": 2.0,
        },
        run_id="test",
    )

    assert row["material_model_status"] == "planning_proxy"
    assert row["fluence_to_threshold_ratio"] == 2.0


def test_uncalibrated_rows_cannot_claim_experimentally_calibrated():
    with pytest.raises(ValueError):
        material_schema.annotate_material_row(
            {
                "case_id": "bad",
                "material_response_model": "incubation_threshold_proxy",
                "calibration_status": "uncalibrated",
                "material_model_status": "experimentally_calibrated",
            },
            run_id="test",
        )


def test_line_fluence_proxy_rows_are_diagnostic_only():
    row = material_schema.annotate_material_row(
        {
            "case_id": "line",
            "material_response_model": "line_fluence_proxy",
            "calibration_status": "uncalibrated",
            "xz_proxy_definition": "line_fluence_proxy",
        },
        run_id="test",
    )

    assert row["material_model_status"] == "diagnostic_only"
    assert row["xz_energy_conservation_status"] == "non_energy_conserving_line_proxy"


def test_calibrated_labels_require_evidence_fields():
    with pytest.raises(ValueError):
        material_schema.annotate_material_row(
            {
                "case_id": "missing_evidence",
                "material_response_model": "calibrated_ablation_model",
                "calibration_status": "fully_calibrated",
            },
            run_id="test",
        )

    row = material_schema.annotate_material_row(
        {
            "case_id": "calibrated",
            "material_response_model": "calibrated_ablation_model",
            "calibration_status": "fully_calibrated",
            "calibration_dataset_id": "dataset-001",
        },
        run_id="test",
    )

    assert row["material_model_status"] == "experimentally_calibrated"
