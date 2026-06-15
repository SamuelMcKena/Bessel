from __future__ import annotations

import math

import numpy as np
import pytest

from vbb_study.equations import materials as material_eq


def test_plane_fluence_scales_linearly_with_pulse_energy():
    intensity = np.ones((4, 4), dtype=float)
    f1 = material_eq.fluence_from_intensity_J_cm2(intensity, dx_m=1e-6, pulse_energy_J=1e-6)
    f2 = material_eq.fluence_from_intensity_J_cm2(intensity, dx_m=1e-6, pulse_energy_J=2e-6)

    assert np.allclose(f2, 2.0 * f1)


def test_uniform_fluence_scales_inversely_with_area():
    f_small = material_eq.pulse_fluence_from_energy_area_J_cm2(pulse_energy_J=1e-6, area_m2=1e-10)
    f_large = material_eq.pulse_fluence_from_energy_area_J_cm2(pulse_energy_J=1e-6, area_m2=2e-10)

    assert math.isclose(f_large, 0.5 * f_small)


def test_equivalent_diameter_from_area_is_circle_diameter():
    radius_m = 3.0e-6
    area_m2 = math.pi * radius_m**2

    assert math.isclose(material_eq.equivalent_diameter_from_area_m(area_m2), 2.0 * radius_m)


def test_fluence_to_threshold_ratio():
    assert math.isclose(
        material_eq.fluence_to_threshold_ratio(fluence_J_cm2=4.0, threshold_J_cm2=2.0),
        2.0,
    )


def test_incubation_convention_is_documented_by_behavior():
    lower = material_eq.incubated_threshold_J_cm2(
        single_pulse_threshold_J_cm2=2.0,
        effective_pulses=100.0,
        incubation_exponent=0.84,
    )
    higher = material_eq.incubated_threshold_J_cm2(
        single_pulse_threshold_J_cm2=2.0,
        effective_pulses=100.0,
        incubation_exponent=1.10,
    )

    assert lower < 2.0
    assert higher > 2.0


def test_transmission_fraction_is_bounded():
    assert math.isclose(material_eq.transmission_fraction(0.5, 0.8, 1.0), 0.4)

    with pytest.raises(ValueError):
        material_eq.transmission_fraction(1.1)


def test_line_fluence_proxy_is_labelled_non_energy_conserving():
    assert material_eq.line_fluence_proxy_energy_conservation_status() == "non_energy_conserving_line_proxy"
