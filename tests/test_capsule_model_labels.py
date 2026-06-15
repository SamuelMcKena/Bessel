from __future__ import annotations

import pytest

from vbb_study.publication import capsule as capsule_schema


def test_uncalibrated_rows_are_not_experimentally_calibrated():
    with pytest.raises(ValueError):
        capsule_schema.annotate_capsule_row(
            {
                "case_id": "bad",
                "material_model_status": "experimentally_calibrated",
                "calibration_status": "uncalibrated",
            },
            run_id="test",
        )


def test_weld_feature_proxy_rows_are_planning_or_threshold_proxy():
    row = capsule_schema.annotate_capsule_row(
        {
            "case_id": "proxy",
            "feature_target_type": "weld_line_proxy",
            "feature_proxy_type": "capsule_overlap_proxy",
            "material_model_status": "planning_proxy",
            "calibration_status": "uncalibrated",
            "propagation_power_label": "pass",
            "capsule_fit_score": 0.7,
        },
        run_id="test",
    )

    assert row["material_model_status"] == "planning_proxy"
    assert row["geometry_model_status"] == "thresholded_fluence_proxy"
    assert row["capsule_acceptance_label"] == "planning_proxy_candidate"


def test_no_row_claims_actual_weld_success():
    row = capsule_schema.annotate_capsule_row({"case_id": "proxy"}, run_id="test")

    assert row["actual_weld_success_claimed"] is False
    assert "not actual weld" in row["overclaim_guardrail"]


def test_fail_propagation_power_label_is_not_design_ready():
    row = capsule_schema.annotate_capsule_row(
        {
            "case_id": "fail_power",
            "propagation_power_label": "fail",
            "capsule_fit_score": 0.95,
        },
        run_id="test",
    )

    assert row["capsule_acceptance_label"] == "not_design_ready"


def test_experimentally_measured_geometry_requires_evidence():
    with pytest.raises(ValueError):
        capsule_schema.annotate_capsule_row(
            {
                "case_id": "measured_without_evidence",
                "geometry_model_status": "experimentally_measured",
            },
            run_id="test",
        )
