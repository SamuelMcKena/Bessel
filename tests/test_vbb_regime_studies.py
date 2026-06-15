from __future__ import annotations

from dataclasses import replace

import numpy as np
import pytest

import bessel_twin_core as bt
from vbb_study import vbb_regime, vbb_studies


def test_regime_presets_are_orthogonal_to_generation_method():
    base = bt.default_config("fast")
    general_holo = vbb_regime.config_for_regime(replace(base, generation_method="holographic"), "general")
    general_phys = vbb_regime.config_for_regime(replace(base, generation_method="physical"), "general")

    assert general_holo.regime == "general"
    assert general_phys.regime == "general"
    assert general_holo.generation_method == "holographic"
    assert general_phys.generation_method == "physical"
    assert general_holo.target.target_core_diameter_m == general_phys.target.target_core_diameter_m
    assert general_holo.target.target_bessel_length_m == general_phys.target.target_bessel_length_m


def test_limits_validity_map_contains_real_valid_and_invalid_cells():
    cfg = bt.default_config("fast")
    table = vbb_regime.validity_map(cfg, "limits")

    assert not table.empty
    assert table["valid"].any()
    assert (~table["valid"]).any()
    invalid = table.loc[~table["valid"]]
    assert invalid["violations"].str.contains("transverse_feature_nyquist").any()


def test_validity_enforcement_flags_by_default_and_can_raise():
    cfg = vbb_regime.config_for_regime(bt.default_config("fast"), "limits", core_um=0.5, zone_um=25.0)
    report = vbb_regime.sampling_validity(cfg)

    flagged = vbb_regime.enforce_validity(dict(report), "flag")
    assert flagged["valid"] is False
    assert flagged["validity_action"] == "flag"
    with pytest.raises(ValueError):
        vbb_regime.enforce_validity(dict(report), "raise")


def test_beam_to_surface_is_air_only_and_returns_surface_field():
    cfg = replace(
        bt.default_config("fast"),
        study_kind="beam_to_surface",
        apply_interface=True,
        correct_interface=True,
    )
    result = bt.run_case(cfg, preset="fast", path="realistic", case_id="beam_air")
    surface = result["surface_field"]

    assert result["study_kind"] == "beam_to_surface"
    assert result["metrics"]["beam_medium_n"] == 1.0
    assert result["metrics"]["focused_plane"] == "surface_in_air"
    assert result["interface_zernike_fit"] == {}
    assert np.max(np.abs(result["pupil_phase_interface"])) == 0.0
    assert isinstance(surface, vbb_studies.SurfaceField)
    assert surface.medium_before == 1.0
    assert surface.Ex.shape == result["focal_grid"]["R"].shape
    assert result["validity_report"]["valid"] is True


def test_through_sample_entry_consumes_surface_field():
    cfg = bt.default_config("fast")
    _volume, surface = vbb_studies.run_beam_to_surface(cfg)

    sample = vbb_studies.run_through_sample(surface, cfg, correct_interface=True)

    assert sample.metrics["study_kind"] == "through_sample"
    assert sample.metrics["medium_n"] == cfg.material.refractive_index
    assert sample.metrics["interface_aberration"] == "ideal_numerical_correction"


def test_air_design_demag_is_surface_air_not_in_sample_demag():
    cfg = bt.default_config("fast")
    air_cfg = vbb_studies.beam_air_config(cfg)
    air_design = bt.compute_design_from_targets(air_cfg.laser, air_cfg.target, air_cfg.material)
    old_design = bt.compute_design_from_targets(cfg.laser, cfg.target, cfg.material)
    objective_map = bt.objective_map_from_config(air_cfg, air_design)

    assert air_design.sample_medium_n == 1.0
    assert objective_map.source == "objective_f_eff_over_effective_relay_f"
    assert objective_map.demag.hex() == old_design.magnification_to_sample.hex()
    assert objective_map.demag.hex() != air_design.magnification_to_sample.hex()
    assert air_design.magnification_to_sample > old_design.magnification_to_sample


def test_beam_air_scan_captures_plateau_and_surface_is_inside_zone():
    base = bt.default_config("fast")
    cfg = replace(base, target=replace(base.target, ell=0))
    result = bt.run_case(cfg, preset="fast", path="realistic", case_id="ell0_scan")
    metrics = result["metrics"]
    z_um = result["volume"]["z"] / bt.um
    surface_um = result["surface_field"].z_surface_m / bt.um

    assert metrics["bessel_zone_um"] > 25.0
    assert metrics["bessel_zone_um"] < 150.0
    assert metrics["zone_capped"] is False
    assert float(z_um[0]) < metrics["zone_start_um"]
    assert float(z_um[-1]) > metrics["zone_end_um"]
    assert metrics["zone_start_um"] <= surface_um <= metrics["zone_end_um"]
    assert not np.isclose(surface_um, z_um[0])
    assert not np.isclose(surface_um, z_um[-1])


def test_nominal_realistic_holographic_first_order_filter_contains_cone():
    base = bt.default_config("fast")
    cases = (
        {"ell": 0, "core_um": 3.0, "zone_um": 150.0},
        {"ell": 3, "core_um": 3.0, "zone_um": 150.0},
        {"ell": 5, "core_um": 4.0, "zone_um": 200.0},
    )
    for case in cases:
        cfg = replace(
            base,
            target=replace(
                base.target,
                ell=int(case["ell"]),
                target_core_diameter_m=float(case["core_um"]) * bt.um,
                target_bessel_length_m=float(case["zone_um"]) * bt.um,
            ),
        )
        result = bt.run_case(cfg, preset="fast", path="realistic", case_id=f"ell{case['ell']}_first_order")
        metrics = result["metrics"]

        assert 0.3 <= metrics["first_order_selected_fraction"] <= 0.9
        assert metrics["first_order_geometry_valid"] is True
        assert metrics["first_order_effective_filter_radius_lpmm"] > metrics["first_order_configured_filter_radius_lpmm"]
        assert metrics["first_order_peak_distance_to_carrier_lpmm"] <= metrics["first_order_effective_filter_radius_lpmm"]


def test_beam_metrics_report_optics_demag_not_waist_audit():
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="realistic", case_id="demag_check")
    air_cfg = vbb_studies.beam_air_config(cfg)
    design = bt.compute_design_from_targets(air_cfg.laser, air_cfg.target, air_cfg.material)
    objective_map = bt.objective_map_from_config(air_cfg, design)
    metrics = result["metrics"]

    assert metrics["objective_map_source"] == "objective_f_eff_over_effective_relay_f"
    assert metrics["magnification_to_sample"].hex() == objective_map.demag.hex()
    assert metrics["magnification_to_sample"].hex() == float(0.008071063517253126).hex()
    assert metrics["waist_matched_design_magnification_to_sample"].hex() == design.magnification_to_sample.hex()
    assert metrics["magnification_to_sample"].hex() != metrics["waist_matched_design_magnification_to_sample"].hex()


def test_bessel_region_does_not_collapse_when_fwhm_zone_exists():
    cfg = replace(bt.default_config("fast"), target=replace(bt.default_config("fast").target, ell=3))
    result = bt.run_case(cfg, preset="fast", path="realistic", case_id="ell3_region")
    metrics = result["metrics"]

    assert metrics["bessel_zone_um"] > 0.0
    assert metrics["canonical_zone_um"].hex() == metrics["bessel_zone_um"].hex()
    assert metrics["strict_bessel_region_um"].hex() == metrics["bessel_region_um"].hex()
    assert metrics["strict_bessel_region_um"] <= metrics["canonical_zone_um"] + 1.0e-9
    assert metrics["bessel_region_definition"] == "strict_intersection_peak_power_radius"
