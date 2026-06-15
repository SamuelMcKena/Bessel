from __future__ import annotations

from dataclasses import replace

import numpy as np

import bessel_twin_core as bt
from vbb_study import vbb_sample_study, vbb_studies


def _small_sample_config() -> bt.TwinConfig:
    base = bt.default_config("fast")
    grid = replace(
        base.grid,
        N=128,
        ideal_N=128,
        crop_pixels=96,
        axial_points=9,
        coarse_scan_points=9,
        axial_range_m=80.0 * bt.um,
    )
    return replace(base, grid=grid, target=replace(base.target, ell=0))


def test_refract_surface_field_preserves_air_contract_and_sets_medium():
    cfg = _small_sample_config()
    _volume, surface = vbb_studies.run_beam_to_surface(cfg)

    refracted = vbb_sample_study.refract_surface_field(surface, n_medium=cfg.material.refractive_index)

    assert refracted.metadata["transverse_k_preserved"] is True
    assert refracted.metadata["medium_before"] == 1.0
    assert refracted.n_medium == cfg.material.refractive_index
    assert refracted.Ex.shape == surface.Ex.shape
    assert 0.0 < refracted.metadata["propagating_spectral_fraction"] <= 1.0


def test_run_through_sample_checks_phase_only_correction_and_recovery():
    cfg = _small_sample_config()
    _volume, surface = vbb_studies.run_beam_to_surface(cfg)

    uncorrected = vbb_sample_study.run_through_sample(surface, cfg, correct_interface=False)
    corrected = vbb_sample_study.run_through_sample(surface, cfg, correct_interface=True)

    assert uncorrected.correction == "uncorrected_interface"
    assert corrected.correction == "ideal_numerical_correction"
    assert corrected.metrics["study_kind"] == "through_sample"
    assert corrected.metrics["z_axis_origin"] == "sample_surface"
    assert corrected.metrics["interface_correction_label"] == "ideal_numerical_correction"
    assert corrected.metrics["interface_correction_implementation"] == "diagnostic_only"
    assert corrected.correction_report["interface_correction_label"] == "ideal_numerical_correction"
    assert corrected.correction_report["interface_correction_implementation"] == "diagnostic_only"
    assert corrected.z_axis_m[0] == 0.0
    assert corrected.metrics["medium_n"] == cfg.material.refractive_index
    assert corrected.energy_report["power_check_pass"] is True
    assert corrected.energy_report["phase_only_power_relative_error"] < 1e-6
    assert corrected.correction_report["reference_uses_corrected_array"] is False
    assert corrected.correction_report["correction_mask"]["model"] == "8bit_phase_mask"
    assert abs(corrected.correction_report["zernike_after"]["spherical_waves"]) < 1e-3
    assert 1e-4 < corrected.correction_report["corrected_rel_l2_to_no_interface"] < 3e-2
    assert corrected.correction_report["uncorrected_rel_l2_to_no_interface"] > corrected.correction_report["corrected_rel_l2_to_no_interface"]
    assert corrected.energy_report["medium_input_power"] < corrected.energy_report["surface_power_air"]
    assert np.isfinite(corrected.metrics["bessel_zone_um"])
    assert corrected.metrics["target_write_depth_um"] == cfg.material.write_depth_m / bt.um
    assert corrected.metrics["peak_z_um"] > 0.3 * corrected.metrics["target_write_depth_um"]


def test_sample_stage_does_not_mutate_air_beam_result():
    cfg = _small_sample_config()
    beam_before, surface = vbb_studies.run_beam_to_surface(cfg)
    peak_hex_before = [float(v).hex() for v in np.asarray(beam_before["peak"], dtype=float)]

    _sample = vbb_sample_study.run_through_sample(surface, cfg, correct_interface=True)
    beam_after, _surface_after = vbb_studies.run_beam_to_surface(cfg)
    peak_hex_after = [float(v).hex() for v in np.asarray(beam_after["peak"], dtype=float)]

    assert peak_hex_after == peak_hex_before


def test_full_journey_stitches_air_and_sample_with_surface_continuity():
    cfg = _small_sample_config()
    target_depth = 250.0 * bt.um

    journey = vbb_studies.run_full_source_to_sample(cfg, correct_interface=True, write_depth_m=target_depth)
    standalone_sample = vbb_sample_study.run_through_sample(
        journey.surface,
        cfg,
        correct_interface=True,
        write_depth_m=target_depth,
    )
    standalone_air = vbb_studies.build_beam_to_surface_result(cfg, path="ideal")

    assert journey.continuity["pass"] is True
    assert journey.continuity["relative_power_error"] < 1e-9
    assert journey.metrics["target_write_depth_um"] == target_depth / bt.um
    assert abs(journey.metrics["sample_zone_center_error_um"]) < max(journey.metrics["sample_bessel_zone_um"], 90.0)
    assert np.any(journey.volume["z"] < 0.0)
    assert np.any(journey.volume["z"] >= 0.0)
    assert journey.volume["xz"].shape[1] == len(journey.volume["z"])
    assert [float(v).hex() for v in journey.air_result["volume"]["peak"]] == [
        float(v).hex() for v in standalone_air["volume"]["peak"]
    ]
    assert [float(v).hex() for v in journey.sample_result.volume_result["peak"]] == [
        float(v).hex() for v in standalone_sample.volume_result["peak"]
    ]
