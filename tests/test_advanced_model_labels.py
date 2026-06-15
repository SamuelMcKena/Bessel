from __future__ import annotations

import pytest

from vbb_study.publication import advanced as advanced_schema


def test_focal_plane_only_rows_are_not_propagation_tested():
    row = advanced_schema.annotate_advanced_beam_row(
        {
            "case_id": "focal_hex",
            "beam_family": "hexagonal_polygonal",
            "model_level": "focal_plane_target",
            "generation_method": "amplitude_phase_target",
            "focal_plane_only": True,
            "propagation_tested": False,
        },
        run_id="test",
    )

    assert row["propagation_stability_status"] == "focal_plane_only"
    assert not row["propagation_tested"]

    with pytest.raises(ValueError):
        advanced_schema.annotate_advanced_beam_row(
            {
                "case_id": "bad_focal",
                "beam_family": "hexagonal_polygonal",
                "model_level": "focal_plane_target",
                "generation_method": "amplitude_phase_target",
                "focal_plane_only": True,
                "propagation_tested": True,
            },
            run_id="test",
        )


def test_complex_amplitude_rows_are_not_phase_only_compatible_unless_encoded():
    row = advanced_schema.annotate_advanced_beam_row(
        {
            "case_id": "complex_target",
            "beam_family": "hollow_polygon",
            "model_level": "focal_plane_target",
            "generation_method": "amplitude_phase_target",
            "complex_amplitude_required": True,
            "phase_only_compatible": False,
            "focal_plane_only": True,
        },
        run_id="test",
    )

    assert row["hardware_status"] == "future_hardware_required"

    with pytest.raises(ValueError):
        advanced_schema.annotate_advanced_beam_row(
            {
                "case_id": "bad_complex",
                "beam_family": "hollow_polygon",
                "model_level": "focal_plane_target",
                "generation_method": "amplitude_phase_target",
                "complex_amplitude_required": True,
                "phase_only_compatible": True,
                "focal_plane_only": True,
            },
            run_id="test",
        )


def test_simulation_only_rows_are_not_current_lab_realizable():
    with pytest.raises(ValueError):
        advanced_schema.annotate_advanced_beam_row(
            {
                "case_id": "bad_lab",
                "beam_family": "discrete_nfold",
                "model_level": "numerical_propagation",
                "generation_method": "simulation_only",
                "hardware_status": "current_lab_realizable",
                "simulation_only": True,
                "propagation_tested": True,
                "accepted_depth_um": 0.0,
            },
            run_id="test",
        )


def test_no_row_claims_material_writing_success():
    row = advanced_schema.annotate_advanced_beam_row(
        {
            "case_id": "optical",
            "beam_family": "discrete_nfold",
            "model_level": "numerical_propagation",
            "generation_method": "phase_only_slm",
            "phase_only_compatible": True,
            "propagation_tested": True,
            "accepted_depth_fraction": 0.8,
        },
        run_id="test",
    )

    assert row["material_writing_success_claimed"] is False
    assert row["stable_written_channel_claimed"] is False
    assert "not a material-writing" in row["overclaim_guardrail"]
