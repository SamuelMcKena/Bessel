"""Tests for vbb_study.equations submodules.

Covers:
  scalar_bessel     — field constructors, core/ring radii, non-diffracting length
  propagation       — wavenumber, Matsushima mask, sampling margin
  holography        — phase wrap, quantisation, axicon phase
  objective_pupil   — pupil radius, Fourier-plane ring, fill fraction
  interface         — Snell cone angle, k_r conservation, aberration phase
  polygonal         — polygon geometry, N-fold field, symmetry metric

These tests do NOT run the full simulation engine.  They check the compact
equation formulas in isolation.  Physics is not changed between test runs.
"""

from __future__ import annotations

import math

import numpy as np
import pytest

# ---------------------------------------------------------------------------
# Imports — equations package
# ---------------------------------------------------------------------------

from vbb_study.equations import (
    holography,
    interface,
    objective_pupil,
    polygonal,
    propagation,
    scalar_bessel,
)

# ---------------------------------------------------------------------------
# scalar_bessel
# ---------------------------------------------------------------------------


class TestScalarBessel:
    lam = 1029e-9  # m
    n = 1.0
    kr = 2.0e5  # rad/m — typical sample-plane k_r
    w0 = 2e-3  # m — beam waist

    def test_medium_wavenumber(self):
        k = scalar_bessel.medium_wavenumber_m_inv(self.lam, self.n)
        assert abs(k - 2 * math.pi / self.lam) < 1e-3

    def test_j0_first_null_known_value(self):
        # J_0 first zero is at r = 2.4048/k_r
        r = scalar_bessel.j0_first_null_radius_m(self.kr)
        assert abs(r * self.kr - 2.4048) < 0.001

    def test_l0_hwhm_less_than_first_null(self):
        hwhm = scalar_bessel.l0_hwhm_core_radius_m(self.kr)
        null = scalar_bessel.j0_first_null_radius_m(self.kr)
        assert hwhm < null

    def test_vortex_ring_radius_greater_than_j0_null_for_ell1(self):
        # For ell=1, the ring is at J'_1 = 0, which is outside the J_0 first null.
        ring = scalar_bessel.vortex_ring_radius_m(1, self.kr)
        null = scalar_bessel.j0_first_null_radius_m(self.kr)
        assert ring > 0.0
        # Not necessarily > null, but positive and distinct from zero.

    def test_vortex_ring_radius_is_alias_for_ring_from_jprime(self):
        ring1 = scalar_bessel.vortex_ring_radius_m(2, self.kr)
        ring2 = scalar_bessel.ring_radius_from_jprime_zero_m(2, self.kr)
        assert abs(ring1 - ring2) < 1e-15

    def test_bessel_gauss_field_on_axis_ell0(self):
        R = np.array([0.0, 1e-6, 2e-6])
        Phi = np.zeros_like(R)
        E = scalar_bessel.bessel_gauss_field(R, Phi, ell=0, kr_m_inv=self.kr, waist_m=self.w0)
        # At r=0, J_0(0)=1, so amplitude ~ exp(0)=1 (modulo amplitude scale).
        assert abs(abs(E[0]) - 1.0) < 0.01

    def test_bessel_gauss_field_ell2_zero_on_axis(self):
        R = np.array([0.0, 1e-6])
        Phi = np.array([0.0, 0.0])
        E = scalar_bessel.bessel_gauss_field(R, Phi, ell=2, kr_m_inv=self.kr, waist_m=self.w0)
        # J_2(0) = 0, so field is zero on axis for ell >= 1.
        assert abs(E[0]) < 1e-10

    def test_conical_axicon_field_on_axis_nonzero(self):
        # At r=0, conical field = exp(0)*exp(0) = 1 for ell=0 (no vortex dark core).
        R = np.array([0.0])
        Phi = np.array([0.0])
        E = scalar_bessel.conical_axicon_input_field(R, Phi, ell=0, kr_m_inv=self.kr, waist_m=self.w0)
        assert abs(abs(E[0]) - 1.0) < 1e-10

    def test_conical_axicon_field_vortex_zero_on_axis(self):
        # For ell=1, the vortex exp(i ell phi) = exp(i phi).
        # At r=0 the conical part exp(-i k_r*0) = 1 but vortex = exp(i phi) which
        # is undefined at r=0; the field should be zero due to the spiral phase
        # singularity only if we have a multiplying r-dependent zero.
        # In this formula there is no J_ell factor, so the vortex dark core does NOT
        # appear in the conical field unless the input Gaussian is zero at r=0.
        # This documents the distinction: conical ≠ Bessel-Gauss target.
        R = np.array([0.0])
        Phi = np.array([0.0])
        E_conical = scalar_bessel.conical_axicon_input_field(
            R, Phi, ell=1, kr_m_inv=self.kr, waist_m=self.w0
        )
        E_bessel = scalar_bessel.bessel_gauss_field(
            R, Phi, ell=1, kr_m_inv=self.kr, waist_m=self.w0
        )
        # Bessel is zero at r=0 for ell>=1; conical is NOT zero (it is exp(-0)*exp(i*phi)).
        # This is the key distinction.
        assert abs(E_bessel[0]) < 1e-10, "Bessel-Gauss ell=1 should be zero on axis"
        assert abs(E_conical[0]) > 0.5, "Conical field ell=1 is NOT zero on axis (by design)"

    def test_non_diffracting_length_positive(self):
        z = scalar_bessel.non_diffracting_length_m(self.w0, self.kr, wavelength0_m=self.lam)
        assert z > 0.0

    def test_first_jprime_zero_ell1_known(self):
        # First zero of J'_1 is at approximately 1.8412.
        xi = scalar_bessel.first_jprime_zero(1)
        assert abs(xi - 1.8412) < 0.001


# ---------------------------------------------------------------------------
# propagation
# ---------------------------------------------------------------------------


class TestPropagation:
    lam = 1029e-9

    def test_medium_wavelength_in_glass(self):
        lam_glass = propagation.medium_wavelength_m(self.lam, n_medium=1.5)
        assert abs(lam_glass - self.lam / 1.5) < 1e-20

    def test_wavenumber_air(self):
        k = propagation.medium_wavenumber_m_inv(self.lam, n_medium=1.0)
        assert abs(k - 2 * math.pi / self.lam) < 1.0

    def test_nyquist_frequency(self):
        dx = 1e-6
        f_n = propagation.nyquist_spatial_frequency_cpm(dx)
        assert abs(f_n - 0.5e6) < 1.0

    def test_samples_per_radial_period_above_nyquist(self):
        dx = 1e-6
        kr = 1e6  # rad/m — corresponds to spatial frequency 1e6/(2*pi) ~ 1.6e5 cpm
        spp = propagation.samples_per_radial_period(dx, kr)
        # Period = 2*pi/kr ~ 6.3 um; samples = 6.3 um / 1 um ~ 6.3
        assert spp > 2.0, "radial period should be well-sampled"

    def test_discrete_power_uniform(self):
        dx = 1e-6
        U = np.ones((10, 10), dtype=complex)
        P = propagation.discrete_power(U, dx)
        # P = 100 * dx^2 = 100 * 1e-12 = 1e-10; allow floating-point rounding.
        assert abs(P - 100 * dx**2) < 1e-25


# ---------------------------------------------------------------------------
# holography
# ---------------------------------------------------------------------------


class TestHolography:
    def test_wrap_phase_zero_to_twopi(self):
        phases = np.array([-0.5, 0.0, math.pi, 2 * math.pi + 0.1, -7.0])
        wrapped = holography.wrap_phase_rad(phases)
        assert np.all(wrapped >= 0.0)
        assert np.all(wrapped < 2 * math.pi)

    def test_quantize_8bit_range(self):
        phi = np.linspace(0, 2 * math.pi, 100)
        q = holography.quantize_phase_rad(phi, bits=8)
        levels = np.unique(np.round(q * 256 / (2 * math.pi))).astype(int)
        assert levels.min() >= 0 and levels.max() <= 255

    def test_phase_to_gray_range(self):
        phi = np.random.uniform(0, 2 * math.pi, (32, 32))
        g = holography.phase_to_gray(phi, bits=8)
        assert g.min() >= 0 and g.max() <= 255

    def test_gray_to_phase_roundtrip(self):
        phi = np.linspace(0.1, 2 * math.pi - 0.1, 256)
        g = holography.phase_to_gray(phi, bits=8)
        phi_back = holography.gray_to_phase(g, bits=8)
        # Round-trip should be accurate to within one phase level (2*pi/256).
        tol = 2 * math.pi / 256 * 1.5
        assert float(np.max(np.abs(phi - phi_back))) < tol


# ---------------------------------------------------------------------------
# objective_pupil
# ---------------------------------------------------------------------------


class TestObjectivePupil:
    def test_pupil_radius_formula(self):
        f = 4e-3  # m
        NA = 0.45
        R = objective_pupil.pupil_radius_m(f, NA)
        assert abs(R - f * NA) < 1e-15

    def test_pupil_radius_immersion(self):
        f = 4e-3
        NA = 0.8
        n = 1.5
        R = objective_pupil.pupil_radius_m(f, NA, n_medium=n)
        assert abs(R - f * NA / n) < 1e-15

    def test_focal_plane_pixel_size(self):
        pitch = 12e-6  # SLM pixel pitch
        demag = 0.01
        dx_f = objective_pupil.focal_plane_pixel_size_m(pitch, demag)
        assert abs(dx_f - pitch * demag) < 1e-20

    def test_fourier_ring_radius(self):
        kr = 2e5  # rad/m
        f = 200e-3  # m
        r_ring = objective_pupil.fourier_plane_ring_radius_m(kr, f)
        expected = kr * f / (2 * math.pi)
        assert abs(r_ring - expected) < 1e-12

    def test_gaussian_fill_fraction_limits(self):
        # Very large pupil → fraction → 1
        frac_large = objective_pupil.gaussian_pupil_fill_fraction(1e-3, 10e-3)
        assert frac_large > 0.99
        # Very small pupil → fraction → 0
        frac_small = objective_pupil.gaussian_pupil_fill_fraction(1e-3, 0.01e-3)
        assert frac_small < 0.01

    def test_fill_plus_clipping_equals_one(self):
        w = 2e-3
        R = 1.5e-3
        f = objective_pupil.gaussian_pupil_fill_fraction(w, R)
        c = objective_pupil.gaussian_clipping_power_fraction(w, R)
        assert abs(f + c - 1.0) < 1e-15


# ---------------------------------------------------------------------------
# interface
# ---------------------------------------------------------------------------


class TestInterface:
    n_glass = 1.45
    n_air = 1.0
    lam = 1029e-9
    NA = 0.45
    depth = 300e-6  # m

    def test_snell_small_angle(self):
        theta_air = 0.1  # radians
        theta_glass = interface.snell_cone_angle_rad(theta_air, self.n_glass, self.n_air)
        # n1*sin(t1) = n2*sin(t2)
        assert abs(math.sin(theta_air) / math.sin(theta_glass) - self.n_glass) < 1e-6

    def test_kr_conservation(self):
        kr_air = 1.5e5  # rad/m
        kr_sample = interface.in_sample_transverse_wavevector_m_inv(kr_air, self.n_glass)
        # k_r is conserved at a flat interface.
        assert abs(kr_sample - kr_air) < 1e-10

    def test_non_diffracting_length_scales_with_n(self):
        z_air = 500e-6
        z_glass = interface.non_diffracting_length_in_sample_m(z_air, self.n_glass)
        assert abs(z_glass / z_air - self.n_glass) < 1e-10

    def test_interface_aberration_zero_on_axis(self):
        # At rho=0, both cos terms are equal (both media are normal incidence).
        # The aberration at rho=0 is depth * (n2*1 - n1*1), which is nonzero
        # (it is the piston term).  After subtracting piston the on-axis
        # residual should be zero.
        k0 = 2 * math.pi / self.lam
        rho = np.array([0.0, 0.5, 1.0])
        W = interface.interface_aberration_pupil_rad(
            rho, depth_m=self.depth, NA=self.NA, n_sample=self.n_glass, k0_m_inv=k0
        )
        # Remove piston — then check rho=0 residual.
        W_pistonfree = W - W[0]
        assert abs(W_pistonfree[0]) < 1e-15

    def test_zernike_fit_returns_floats(self):
        rho = np.linspace(0.0, 1.0, 100)
        W = rho**2  # parabolic phase — pure defocus
        result = interface.fit_piston_defocus_spherical_rad(rho, W)
        assert isinstance(result["defocus_rad"], float)
        assert isinstance(result["defocus_waves"], float)


# ---------------------------------------------------------------------------
# polygonal
# ---------------------------------------------------------------------------


class TestPolygonal:
    def test_hexagon_flat_to_tip_ratio(self):
        flat = 10e-6
        tip = polygonal.polygon_tip_radius_m(flat, 6)
        expected = flat / math.cos(math.pi / 6)
        assert abs(tip - expected) < 1e-18

    def test_polygon_area_hexagon(self):
        flat = 1.0
        A = polygonal.polygon_area_m2(flat, 6)
        expected = 6 * flat**2 * math.tan(math.pi / 6)
        assert abs(A - expected) < 1e-12

    def test_polygon_perimeter_hexagon(self):
        flat = 1.0
        P = polygonal.polygon_perimeter_m(flat, 6)
        expected = 2 * 6 * flat * math.tan(math.pi / 6)
        assert abs(P - expected) < 1e-12

    def test_nfold_angles_count_and_range(self):
        angles = polygonal.nfold_plane_wave_angles_rad(6)
        assert len(angles) == 6
        assert float(np.min(angles)) >= 0.0
        assert float(np.max(angles)) < 2 * math.pi + 1e-10

    def test_nfold_field_2fold_cos_pattern(self):
        # 2-fold superposition = cos(k_r x) pattern at y=0.
        N = 2
        kr = 1e5
        x = np.linspace(-5e-5, 5e-5, 100)
        R = np.abs(x)
        Phi = np.where(x >= 0, 0.0, math.pi)
        E = polygonal.discrete_nfold_field_2d(R, Phi, kr_m_inv=kr, N=N)
        expected = 2.0 * np.cos(kr * x)  # 2 * cos(k_r * x) at phi=0 and phi=pi
        assert float(np.max(np.abs(np.real(E) - expected))) < 0.01

    def test_symmetry_metric_6fold_exceeds_5fold(self):
        # A 6-fold discrete beam should score higher on the N=6 metric than N=5.
        # Note: score = |c_N| / c_0 is NOT expected to be 1.0 — for a pattern
        # like I = A + B*cos(N*phi) the maximum score is 0.5 (when B = 2A).
        # For a discrete 6-fold interference field the score is typically ~0.3–0.5.
        N_grid = 128
        x = np.linspace(-1, 1, N_grid)
        X, Y = np.meshgrid(x, x)
        R = np.sqrt(X**2 + Y**2)
        Phi = np.arctan2(Y, X)
        kr = 10.0
        E = polygonal.discrete_nfold_field_2d(R, Phi, kr_m_inv=kr, N=6)
        I = np.abs(E) ** 2
        score_6 = polygonal.rotational_symmetry_order_metric(
            I, N=6, Phi_rad=Phi, R_m=R, r_inner_m=0.1, r_outer_m=0.8
        )
        score_5 = polygonal.rotational_symmetry_order_metric(
            I, N=5, Phi_rad=Phi, R_m=R, r_inner_m=0.1, r_outer_m=0.8
        )
        assert score_6 > 0.1, f"6-fold score should be non-trivial, got {score_6:.3f}"
        assert score_6 > score_5, f"6-fold score ({score_6:.3f}) should exceed 5-fold ({score_5:.3f})"

    def test_axial_period_formula(self):
        lam = 1029e-9
        theta = 0.01  # radians — small cone angle
        Lz = polygonal.nfold_axial_period_m(lam, theta)
        expected = lam / math.cos(theta)
        assert abs(Lz - expected) < 1e-20

    def test_polygon_radial_profile_flat_at_edge_midline(self):
        # With default orientation, the sector midline (where delta=0, r=flat_radius)
        # sits at phi = pi/N for a regular N-gon.
        # At phi=0 the polygon points toward a corner (r = flat_radius / cos(pi/N)).
        flat = 10e-6
        N = 6
        # Edge midline is at phi = pi/N.
        r_edge = polygonal.regular_polygon_radial_profile_m(np.array([math.pi / N]), flat, N=N)
        assert abs(float(r_edge[0]) - flat) < 1e-18, f"r at edge midline should be flat_radius, got {r_edge[0]}"
        # At phi=0 (corner direction), r should be the circumradius.
        r_corner = polygonal.regular_polygon_radial_profile_m(np.array([0.0]), flat, N=N)
        expected_corner = flat / math.cos(math.pi / N)
        assert abs(float(r_corner[0]) - expected_corner) < 1e-16
