from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

import bessel_twin_core as bt
from vbb_study import vbb_planes


def test_length_and_objective_map_conversions_are_explicit():
    length = vbb_planes.Length(2.0, "mm", "slm")
    objective_map = vbb_planes.ObjectiveMap(demag=0.01, n_sample=2.44)

    assert length.to_m() == 2.0e-3
    sample = objective_map.convert_length(length, "sample", unit="um")
    assert abs(sample.value - 20.0) < 1.0e-12
    assert sample.unit == "um"
    assert sample.plane == "sample"
    assert objective_map.sample_to_pre_spatial_frequency_m_inv(1.5e6) == 1.5e4


def test_default_objective_map_is_optics_derived_with_waist_audit_separate():
    cfg = bt.default_config("fast")
    design = bt.compute_design_from_targets(cfg.laser, cfg.target, cfg.material)
    objective_map = bt.objective_map_from_config(cfg, design)

    assert objective_map.demag.hex() == design.magnification_to_sample.hex()
    assert objective_map.source == "objective_f_eff_over_effective_relay_f"

    from vbb_study import vbb_studies

    air_cfg = vbb_studies.beam_air_config(cfg)
    air_design = bt.compute_design_from_targets(air_cfg.laser, air_cfg.target, air_cfg.material)
    air_map = bt.objective_map_from_config(air_cfg, air_design)
    assert air_map.source == "objective_f_eff_over_effective_relay_f"
    assert air_map.demag.hex() != air_design.magnification_to_sample.hex()
    assert air_design.magnification_to_sample.hex() == (design.magnification_to_sample * cfg.material.refractive_index).hex()


def test_headline_lengths_tag_units_and_planes():
    cfg = bt.default_config("fast")
    tags = bt.headline_length_tags(cfg)

    assert tags["target_core_diameter"]["unit"] == "um"
    assert tags["target_core_diameter"]["plane"] == "surface"
    assert tags["target_bessel_length"]["unit"] == "um"
    assert tags["target_bessel_length"]["plane"] == "surface"
    assert tags["surface_z"]["unit"] == "um"
    assert tags["surface_z"]["plane"] == "surface"
    assert tags["beam_radius_on_slm"]["unit"] == "mm"
    assert tags["beam_radius_on_slm"]["plane"] == "slm"
    assert tags["objective_pupil_radius"]["unit"] == "mm"
    assert tags["objective_pupil_radius"]["plane"] == "pupil"
    assert tags["inter_slm_distance"]["unit"] == "mm"
    assert tags["inter_slm_distance"]["plane"] == "free_space"


def test_stage0_holographic_reference_metrics_are_unchanged_bit_for_bit():
    snapshot = json.loads(Path("outputs/baseline_reference_metrics.json").read_text())
    selected_keys = [
        "ring_radius_um",
        "core_radius_um",
        "bessel_zone_um",
        "peak_fluence_J_cm2",
        "side_to_core_peak_ratio",
    ]

    for case_id, reference in snapshot["reference_cases"].items():
        case_cfg = reference["config"]
        base = bt.default_config(case_cfg["preset"])
        cfg = replace(
            base,
            generation_method="holographic",
            study_kind=case_cfg.get("study_kind", "beam_to_surface"),
            regime=case_cfg.get("regime", "general"),
            surface_placement=case_cfg.get("surface_placement", "zone_center"),
            target=replace(
                base.target,
                ell=int(case_cfg["ell"]),
                target_core_diameter_m=float(case_cfg["target_core_diameter_um"]) * bt.um,
                target_bessel_length_m=float(case_cfg["target_bessel_length_um"]) * bt.um,
            ),
            energy=replace(base.energy, pulse_energy_in_J=float(case_cfg["input_energy_uJ"]) * bt.uJ),
        )

        metrics = bt.run_case(cfg, preset=case_cfg["preset"], path=case_cfg["path"], case_id=case_id)["metrics"]
        expected_hex = reference["selected_metric_float_hex"]
        for key in selected_keys:
            assert float(metrics[key]).hex() == expected_hex[key], f"{case_id}:{key}"
