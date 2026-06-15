from __future__ import annotations

from vbb_study.publication import captions


def test_material_caption_includes_proxy_and_uncalibrated_caveat() -> None:
    gate = captions.caption_gate("materials_proxy", material_model_status="planning_proxy")

    assert gate.export_allowed is True
    assert "Planning proxy only" in gate.caveat_text
    assert "not calibrated material damage/modification prediction" in gate.caveat_text


def test_capsule_caption_includes_proxy_not_weld_success_caveat() -> None:
    gate = captions.caption_gate("capsule_proxy")

    assert gate.export_allowed is True
    assert "Application-planning geometry proxy" in gate.caveat_text
    assert "not weld success prediction" in gate.caveat_text


def test_vector_current_lab_caption_limits_case1_claim() -> None:
    gate = captions.caption_gate("vector_current_lab")

    assert gate.export_allowed is True
    assert "limited SOP-encoded approximation" in gate.caveat_text
    assert "not true radial/azimuthal vector-beam generation" in gate.caveat_text


def test_interface_correction_caption_marks_ideal_numerical_correction() -> None:
    gate = captions.caption_gate("interface_correction", interface_correction_label="ideal_numerical_correction")

    assert gate.export_allowed is False
    assert "Ideal numerical correction" in gate.caveat_text


def test_advanced_focal_plane_caption_does_not_overclaim_stability() -> None:
    gate = captions.caption_gate("advanced_hex_polygonal_discrete", focal_plane_only=True)

    assert gate.export_allowed is True
    assert "not automatically propagation-stable" in gate.caveat_text
    assert "accepted-depth metrics" in gate.caveat_text


def test_scalar_fast_fail_is_not_publication_export_allowed() -> None:
    gate = captions.caption_gate("scalar_fast_preset", propagation_power_label="fail")

    assert gate.export_allowed is False
    assert gate.warning_level == "red"
    assert "Diagnostic fast preset" in gate.caveat_text
