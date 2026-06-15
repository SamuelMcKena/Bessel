from dataclasses import replace

import numpy as np

import bessel_twin_core as bt
from vbb_study import vbb_axicon


def _assert_metric_dict_bitwise_equal(actual, expected):
    assert set(actual) == set(expected)
    for key in sorted(expected):
        av = actual[key]
        ev = expected[key]
        if isinstance(ev, (float, np.floating)) or isinstance(av, (float, np.floating)):
            af = float(av)
            ef = float(ev)
            if np.isnan(af) and np.isnan(ef):
                continue
            assert af.hex() == ef.hex(), key
        else:
            assert av == ev, key


def _legacy_holographic_ideal_metrics(cfg, z_values_m, case_id):
    design = bt.compute_design_from_targets(cfg.laser, cfg.target, cfg.material)
    grid = bt.make_xy_grid(cfg.grid.ideal_N, cfg.grid.ideal_dx_m)
    U0 = bt.build_conical_axicon_field_ideal(grid, design, cfg.laser)
    volume = bt.propagate_volume(
        U0,
        grid,
        cfg.laser.wavelength_m,
        z_values_m,
        n_medium=cfg.material.refractive_index,
        crop_pixels=min(cfg.grid.crop_pixels, cfg.grid.ideal_N),
        bandlimit=True,
        method=cfg.propagation.method,
        propagation_config=cfg.propagation,
    )
    result = {
        "path": "ideal",
        "design": design,
        "focal_grid": grid,
        "volume": volume,
        "first_order_selected_fraction": 1.0,
        "z_zone_centre_m": 0.0,
        "interface_zernike_fit": {},
    }
    metrics = bt.extract_vortex_safe_metrics(result, cfg)
    qa = bt.sampling_report(cfg, design, result)
    metrics.update(
        {
            "study": "single_case",
            "case_id": case_id,
            "path": "ideal",
            "material": cfg.material.name,
            "write_depth_um": cfg.material.write_depth_m / bt.um,
            "NA": cfg.objective.NA,
            "phase_bits": cfg.slm.phase_bits,
            "fill_factor": cfg.slm.fill_factor,
            "blaze_period_px": cfg.slm.blaze_period_px,
            "beam_radius_on_slm_mm": cfg.laser.beam_radius_on_slm_m / bt.mm,
            "hardware_reachable": True,
            **qa,
        }
    )
    metrics["hardware_reachable"] = bt._hardware_reachable(cfg, design)
    return metrics


def test_holographic_axicon_field_is_legacy_field_bit_for_bit():
    cfg = bt.default_config("fast")
    design = bt.compute_design_from_targets(cfg.laser, cfg.target, cfg.material)
    grid = bt.make_xy_grid(96, 0.40 * bt.um)
    legacy = bt.build_conical_axicon_field_ideal(grid, design, cfg.laser)

    result = vbb_axicon.HolographicAxicon().generate({"design": design, "grid": grid}, cfg)

    assert result.metadata["method"] == "holographic"
    assert result.k_r == design.kr_sample_m_inv
    assert np.array_equal(result.Ex, legacy)
    assert result.Ey is None
    assert result.Ez is None


def test_holographic_run_case_metrics_match_stage0_snapshot_bit_for_bit():
    base = bt.default_config("fast")
    cfg = replace(
        base,
        grid=replace(
            base.grid,
            ideal_N=160,
            ideal_dx_m=0.35 * bt.um,
            crop_pixels=96,
            axial_points=5,
        ),
        generation_method="holographic",
        study_kind="full_source_to_sample",
    )
    z_values = np.linspace(0.0, 80.0 * bt.um, 5)
    case_id = "stage0_holographic_snapshot"

    expected = _legacy_holographic_ideal_metrics(cfg, z_values, case_id)
    actual = bt.run_case(cfg, preset="fast", path="ideal", case_id=case_id, z_values_m=z_values)["metrics"]

    _assert_metric_dict_bitwise_equal({key: actual[key] for key in expected}, expected)


def test_slm2_conjugate_modes_and_quantisation_report_residual_rms():
    grid = bt.make_xy_grid(96, 0.50 * bt.um)
    scale = np.max(grid["R"]) + bt.EPS
    phase = 0.45 * grid["X"] / scale + 0.35 * (grid["R"] / scale) ** 2 + 0.12 * np.cos(2.0 * grid["PHI"])
    amp = np.exp(-(grid["R"] ** 2) / (22.0 * bt.um) ** 2)
    field = amp * np.exp(1j * phase)

    for mode in ("full", "lowpass", "zernike"):
        corrected, report = vbb_axicon.slm2_conjugate(field, mode=mode, return_diagnostics=True)
        assert report["residual_phase_rms_after_rad"] < report["residual_phase_rms_before_rad"]
        assert np.allclose(np.abs(corrected), amp)

    ideal, ideal_report = vbb_axicon.slm2_conjugate(field, mode="full", return_diagnostics=True)
    quantized, quantized_report = vbb_axicon.slm2_conjugate(
        field,
        mode="full",
        stroke_levels=16,
        return_diagnostics=True,
    )
    assert ideal_report["residual_phase_rms_after_rad"] < 1.0e-12
    assert quantized_report["residual_phase_rms_after_rad"] < quantized_report["residual_phase_rms_before_rad"]
    assert quantized_report["residual_phase_rms_after_rad"] > ideal_report["residual_phase_rms_after_rad"]
    assert np.allclose(np.abs(ideal), np.abs(quantized))


def test_physical_axicon_runs_flattens_slm2_and_uses_shared_downstream_schema():
    base = bt.default_config("fast")
    grid_cfg = replace(
        base.grid,
        ideal_N=128,
        ideal_dx_m=0.35 * bt.um,
        crop_pixels=96,
        axial_points=5,
    )
    physical = replace(
        base.physical_axicon,
        inter_slm_z_m=35.0 * bt.um,
        slm2_conjugate_mode="full",
        slm2_stroke_levels=256,
        axicon_transmission=0.98,
    )
    common = replace(
        base,
        grid=grid_cfg,
        target=replace(base.target, ell=1, target_core_diameter_m=3.4 * bt.um),
        physical_axicon=physical,
    )
    z_values = np.linspace(0.0, 80.0 * bt.um, 5)
    holographic = bt.run_case(
        replace(common, generation_method="holographic"),
        preset="fast",
        path="ideal",
        case_id="holographic_schema",
        z_values_m=z_values,
    )
    physical_case = bt.run_case(
        replace(common, generation_method="physical"),
        preset="fast",
        path="ideal",
        case_id="physical_schema",
        z_values_m=z_values,
    )

    meta = physical_case["axicon_metadata"]
    before = float(meta["slm2_residual_phase_rms_before_rad"])
    after = float(meta["slm2_residual_phase_rms_after_rad"])

    assert physical_case["axicon_result"].k_r > 0.0
    assert np.isclose(physical_case["axicon_result"].k_r, physical_case["design"].kr_sample_m_inv)
    assert before > 0.1
    assert after < 0.05 * before
    assert after < 0.02
    assert physical_case["metrics"]["peak_in_plane"] > 0.0
    assert physical_case["metrics"]["bessel_zone_um"] > 0.0
    assert set(physical_case["metrics"]) == set(holographic["metrics"])
    assert set(physical_case["volume"]) == set(holographic["volume"])
    assert physical_case["volume"]["intensity_stack"].shape == holographic["volume"]["intensity_stack"].shape
