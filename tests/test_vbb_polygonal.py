import numpy as np

import bessel_twin_core as bt
from vbb_study import vbb_discrete, vbb_polygonal


def _test_config() -> vbb_polygonal.PolygonalVortexConfig:
    return vbb_polygonal.PolygonalVortexConfig(
        N=6,
        flat_radius_m=7.0 * bt.um,
        ring_width_m=1.0 * bt.um,
        kr_m_inv=1.2 / bt.um,
        charge=2,
        k_ring_width_fraction=0.08,
        refinement_iterations=20,
        angular_samples=1024,
    )


def test_polygonal_hex_ring_is_localized_single_contour_not_lattice() -> None:
    grid = bt.make_xy_grid(256, 0.25 * bt.um)
    cfg = _test_config()
    case = vbb_polygonal.build_ideal_case(
        grid,
        cfg,
        wavelength_m=1030.0 * bt.nm,
        n_medium=1.0,
        z_values_m=(0.0,),
        crop_pixels=200,
    )
    metrics = case["metrics"]

    assert metrics["single_closed_contour_pass"]
    assert metrics["localization_fraction"] > 0.90
    assert metrics["lattice_autocorr_side_peak"] < 0.15
    assert metrics["sixfold_ring_pass"]


def test_discrete_hexagonal_vortex_is_rejected_as_lattice_reference() -> None:
    grid = bt.make_xy_grid(256, 0.25 * bt.um)
    cfg = _test_config()
    pattern = vbb_discrete.pattern_preset("hexagonal_vortex", vortex_charge=cfg.charge)
    lattice = vbb_discrete.n_wave_complex_field(grid, cfg.kr_m_inv, pattern, waist_m=35.0 * bt.um)
    metrics = vbb_polygonal.polygonal_ring_metrics(lattice, grid, cfg)

    assert metrics["component_count"] > 10
    assert not metrics["single_closed_contour_pass"]
    assert metrics["localization_fraction"] < 0.60
    assert metrics["lattice_autocorr_side_peak"] > 0.55


def test_polygonal_hex_ring_has_dark_core_and_requested_oam() -> None:
    grid = bt.make_xy_grid(256, 0.25 * bt.um)
    cfg = _test_config()
    refined = vbb_polygonal.refined_polygonal_field(grid, cfg)
    metrics = vbb_polygonal.polygonal_ring_metrics(refined["field"], grid, cfg)

    assert metrics["core_null_depth"] < 1.0e-4
    assert abs(metrics["phase_winding"] - cfg.charge) < 0.05
    assert metrics["oam_pass"]


def test_lab_realistic_hex_ring_preserves_core_and_localization() -> None:
    from dataclasses import replace

    base = bt.default_config("fast")
    base = replace(
        base,
        grid=replace(base.grid, N=512, crop_pixels=192, device_downsample=4),
        apply_interface=True,
        correct_interface=True,
    )
    cfg = _test_config()
    grid = bt.make_xy_grid(256, 0.25 * bt.um)
    ideal = vbb_polygonal.build_ideal_case(
        grid,
        cfg,
        wavelength_m=base.laser.wavelength_m,
        n_medium=base.material.refractive_index,
        z_values_m=(0.0, 20.0 * bt.um),
        crop_pixels=200,
    )
    lab = vbb_polygonal.build_lab_realistic_case(
        base,
        cfg,
        ideal["analytic_phase_table"],
        z_values_m=(0.0, 20.0 * bt.um),
        crop_pixels=192,
    )

    assert lab["metrics"]["single_closed_contour_pass"]
    assert lab["metrics"]["localization_fraction"] > 0.90
    assert lab["metrics"]["dark_core_pass"]
    assert lab["metrics"]["oam_pass"]
    assert lab["encoded_power_fraction"] > 0.8
