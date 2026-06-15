from __future__ import annotations

import math

from vbb_study.equations import objective_pupil


def test_objective_pupil_radius_formula():
    f_eff_m = 4.0e-3
    na = 0.55

    assert objective_pupil.pupil_radius_m(f_eff_m, na) == f_eff_m * na


def test_fourier_ring_position_uses_radial_spatial_frequency():
    kr_m_inv = 2.5e5
    f_lens_m = 0.200

    radius = objective_pupil.fourier_plane_ring_radius_m(kr_m_inv, f_lens_m)

    assert math.isclose(radius, kr_m_inv * f_lens_m / (2.0 * math.pi), rel_tol=0.0, abs_tol=1e-15)


def test_gaussian_clipping_fraction_sanity():
    pupil_radius_m = 1.5e-3
    underfilled = objective_pupil.gaussian_clipping_power_fraction(0.5e-3, pupil_radius_m)
    overfilled = objective_pupil.gaussian_clipping_power_fraction(3.0e-3, pupil_radius_m)

    assert 0.0 <= underfilled < overfilled <= 1.0
    assert objective_pupil.pupil_fill_ratio(3.0e-3, pupil_radius_m) > 1.0


def test_first_order_filter_inner_outer_radius_sanity():
    carrier_cpm = 8.0e4
    f_lens_m = 0.200
    kr_m_inv = 1.5e5

    ring = objective_pupil.fourier_plane_ring_radius_m(kr_m_inv, f_lens_m)
    carrier = objective_pupil.fourier_plane_carrier_separation_m(carrier_cpm, f_lens_m)
    inner = objective_pupil.first_order_filter_inner_radius_m(carrier_cpm, f_lens_m, kr_m_inv)
    outer = objective_pupil.first_order_filter_outer_radius_m(carrier_cpm, f_lens_m, kr_m_inv)

    assert carrier > ring
    assert 0.0 <= inner < carrier < outer < 2.0 * carrier
    assert outer > inner
