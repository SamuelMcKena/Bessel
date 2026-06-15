from __future__ import annotations

import json
from pathlib import Path

import bessel_twin_core as bt
from vbb_study import vbb_train_viz


def test_stage_c_baseline_is_corrected_air_beam_snapshot():
    snapshot = json.loads(Path("outputs/baseline_reference_metrics.json").read_text())

    assert snapshot["schema"] == "baseline_reference_metrics.v5.stage_c5_beam_closeout"
    ell0 = snapshot["reference_cases"]["ell0_core3_L150"]
    assert ell0["objective_map"]["source"] == "objective_f_eff_over_effective_relay_f"
    assert ell0["selected_metrics"]["bessel_zone_um"] > 25.0
    assert ell0["selected_metrics"]["first_order_selected_fraction"] > 0.3
    assert ell0["air_scan_plan"]["z_start_m"] < ell0["air_scan_plan"]["surface_z_m"] < ell0["air_scan_plan"]["z_end_m"]


def test_train_visualiser_frames_include_physical_slm2_flattening_report():
    cfg = bt.default_config("fast")
    frames, masks = vbb_train_viz.build_train_frames(cfg, method="physical", lab=True)

    labels = [frame.label for frame in frames]
    assert "SLM1 vortex only" in labels
    assert "before SLM2" in labels
    assert "SLM2 correction mask" in labels
    assert "after SLM2 flattening" in labels
    assert "physical axicon phase (continuous)" in labels
    assert "after physical axicon" in labels
    assert masks["slm1_phase_components"] == ("vortex",)
    assert masks["slm2_phase_components"] == ("conjugate_flattening", "optional_amplitude_correction")
    assert masks["slm1_contains_axicon"] is False
    assert masks["slm2_contains_axicon"] is False
    assert masks["axicon_phase_is_pixelated"] is False
    assert masks["axicon_phase_components"] == ("continuous_conical", "fresnel_sp")
    assert masks["slm2_residual_after_rad"] < 0.01
    assert masks["slm2_residual_after_rad"] < 0.01 * masks["slm2_residual_before_rad"]


def test_method_comparison_table_has_required_columns():
    table = vbb_train_viz.method_comparison_table(bt.default_config("fast"), regimes=("general",), methods=("holographic", "physical"))

    assert set(table["method"]) == {"holographic", "physical"}
    for column in ["bessel_zone_um", "feature_diameter_um", "peak_fluence_J_cm2", "realised_k_r_m_inv"]:
        assert column in table.columns
        assert table[column].notna().all()
