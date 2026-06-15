import numpy as np
from scipy import special as sp
from scipy.optimize import brentq

import bessel_twin_core as bt
from vbb_study import vbb_metrics


def _analytic_bg_intensity(grid, ell, kr, w0):
    U = sp.jv(int(ell), kr * grid["R"]) * np.exp(1j * int(ell) * grid["PHI"])
    U = U * np.exp(-(grid["R"] ** 2) / (w0**2))
    return np.abs(U) ** 2


def test_vortex_ring_radius_matches_first_jprime_zero():
    # Tolerance: 2% relative error. The grid pitch is 0.08 um and the analytic
    # ring is near 3.82 um, so this is mostly a sampling/binning tolerance.
    ell = 3
    kr = 1.1 / bt.um
    grid = bt.make_xy_grid(512, 0.08 * bt.um)
    intensity = _analytic_bg_intensity(grid, ell, kr, 80.0 * bt.um)

    metrics = vbb_metrics.peak_plane_radial_metrics(
        intensity,
        grid,
        ell,
        kr,
        center_mode="origin",
        smoothing_sigma=0.0,
    )
    expected = sp.jnp_zeros(ell, 1)[0] / kr

    assert abs(metrics["ring_radius_m"] - expected) / expected < 0.02


def test_ring_radius_is_stable_inside_zmax_and_degrades_outside():
    # Tolerances: within z_max the measured ring radius should stay within 3%
    # of the first J_l' radius; after 2.5 z_max this finite Bessel-Gauss field
    # should have drifted by at least 20%.
    ell = 3
    wavelength = 1.0 * bt.um
    kr = 0.8 / bt.um
    w0 = 24.0 * bt.um
    k = 2.0 * np.pi / wavelength
    zmax = k * w0 / kr
    grid = bt.make_xy_grid(384, 0.16 * bt.um)
    U0 = sp.jv(ell, kr * grid["R"]) * np.exp(1j * ell * grid["PHI"]) * np.exp(-(grid["R"] ** 2) / (w0**2))
    prop = bt.make_bl_asm_propagator(U0, grid, wavelength, n_medium=1.0, bandlimit=True)
    z = np.r_[np.linspace(0.0, 0.8 * zmax, 5), 2.5 * zmax]
    stack = np.asarray([np.abs(prop(float(zi))) ** 2 for zi in z])

    per_z = vbb_metrics.per_z_metrics_from_stack(
        stack,
        grid,
        ell=ell,
        kr_m_inv=kr,
        z_m=z,
        center_mode="origin",
        smoothing_sigma=0.0,
    )
    expected = sp.jnp_zeros(ell, 1)[0] / kr
    inside_rel = np.abs(per_z["ring_radius_m"][:-1] - expected) / expected
    outside_rel = abs(per_z["ring_radius_m"][-1] - expected) / expected

    assert np.max(inside_rel) < 0.03
    assert outside_rel > 0.20


def test_power_bookkeeping_closes_for_fixed_reference_buckets():
    ell = 3
    kr = 1.0 / bt.um
    grid = bt.make_xy_grid(384, 0.12 * bt.um)
    stack = np.stack(
        [
            _analytic_bg_intensity(grid, ell, kr, 40.0 * bt.um),
            0.8 * _analytic_bg_intensity(grid, ell, kr, 42.0 * bt.um),
        ]
    )

    per_z = vbb_metrics.per_z_metrics_from_stack(
        stack,
        grid,
        ell=ell,
        kr_m_inv=kr,
        center_mode="origin",
        smoothing_sigma=0.0,
    )
    closed = per_z["core_power"] + per_z["ring_power"] + per_z["side_lobe_power"]
    rel = np.abs(closed - per_z["total_power"]) / (per_z["total_power"] + 1.0e-30)

    assert np.max(rel) < 1.0e-12


def test_l0_core_hwhm_matches_j0_half_max_radius():
    # Tolerance: 2%. For l=0 Stage 2 intentionally switches core_radius_m from
    # the old first-null value to the glossary HWHM value.
    kr = 1.1 / bt.um
    grid = bt.make_xy_grid(512, 0.08 * bt.um)
    intensity = _analytic_bg_intensity(grid, 0, kr, 200.0 * bt.um)
    expected_rho = brentq(lambda rho: sp.jv(0, rho) ** 2 - 0.5, 0.0, 2.4048255577)
    expected = expected_rho / kr

    metrics = vbb_metrics.peak_plane_radial_metrics(
        intensity,
        grid,
        0,
        kr,
        center_mode="origin",
        smoothing_sigma=0.0,
    )

    assert abs(metrics["core_radius_m"] - expected) / expected < 0.02


def test_peak_plane_engine_matches_bt_extract_radial_metrics_reference_case():
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="metric_reference")
    volume = result["volume"]
    idx = int(volume["peak_index"])
    per_z = vbb_metrics.per_z_metrics_from_volume(
        volume,
        ell=result["design"].ell,
        kr_m_inv=result["design"].kr_sample_m_inv,
        center_mode="centroid",
    )
    legacy = bt.extract_radial_metrics(
        volume["planes"]["peak"],
        volume["crop_grid"],
        result["design"].ell,
        result["design"].kr_sample_m_inv,
    )

    assert np.isclose(per_z["ring_radius_m"][idx], legacy["ring_radius_m"])
    assert np.isclose(per_z["ring_width_m"][idx], legacy["ring_width_m"])
    assert np.isclose(per_z["core_radius_m"][idx], legacy["core_radius_m"])


def test_bessel_zone_and_strict_region_are_separate_metrics():
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="region_reference")
    metrics = result["metrics"]

    assert "bessel_region_um" in metrics
    assert metrics["bessel_region_definition"] == "strict_intersection_peak_power_radius"
    assert metrics["canonical_zone_um"].hex() == metrics["bessel_zone_um"].hex()
    assert metrics["strict_bessel_region_um"].hex() == metrics["bessel_region_um"].hex()
    assert metrics["strict_bessel_region_um"] <= metrics["canonical_zone_um"] + 1.0e-9
