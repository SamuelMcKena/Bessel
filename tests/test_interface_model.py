from __future__ import annotations

import math
from dataclasses import replace

import bessel_twin_core as bt
from vbb_study import vbb_sample_study, vbb_studies
from vbb_study.equations import interface


def _small_sample_config() -> bt.TwinConfig:
    base = bt.default_config("fast")
    grid = replace(
        base.grid,
        N=96,
        ideal_N=96,
        crop_pixels=72,
        axial_points=5,
        coarse_scan_points=5,
        axial_range_m=60.0 * bt.um,
    )
    return replace(base, grid=grid, target=replace(base.target, ell=0))


def test_snell_cone_angle_reduces_in_higher_index_sample():
    theta_air_rad = 0.16
    n_sample = 2.44

    theta_sample_rad = interface.snell_cone_angle_rad(theta_air_rad, n_sample)

    assert 0.0 < theta_sample_rad < theta_air_rad
    assert math.isclose(math.sin(theta_air_rad), n_sample * math.sin(theta_sample_rad), rel_tol=1e-12)


def test_planar_interface_conserves_transverse_wavevector_by_convention():
    kr_air_m_inv = 2.2e5

    kr_sample_m_inv = interface.in_sample_transverse_wavevector_m_inv(kr_air_m_inv, n_sample=2.44)

    assert kr_sample_m_inv == kr_air_m_inv


def test_corrected_and_uncorrected_branches_are_labelled_differently():
    cfg = _small_sample_config()
    _volume, surface = vbb_studies.run_beam_to_surface(cfg)

    uncorrected = vbb_sample_study.run_through_sample(surface, cfg, correct_interface=False)
    corrected = vbb_sample_study.run_through_sample(surface, cfg, correct_interface=True)

    assert uncorrected.correction == "uncorrected_interface"
    assert corrected.correction == "ideal_numerical_correction"
    assert uncorrected.metrics["interface_correction_label"] == "uncorrected_interface"
    assert corrected.metrics["interface_correction_label"] == "ideal_numerical_correction"
    assert corrected.metrics["interface_correction_implementation"] == "diagnostic_only"
    assert corrected.correction_report["interface_correction_implementation"] == "diagnostic_only"
