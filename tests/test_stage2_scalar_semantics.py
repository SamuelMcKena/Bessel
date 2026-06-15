"""Scalar field and metric-name semantic tests.

These tests verify:
  - True Bessel-Gauss target and conical axicon input are distinct field types.
  - Canonical zone and strict Bessel region are NEVER confused.
  - ``bessel_region_um`` is the strict region, never silently overwritten with
    the canonical (FWHM) zone.
  - ``build_sample_field_ideal`` is deprecated and raises a DeprecationWarning.
  - Propagation power drift fraction is present and correctly labelled.
  - Vortex ring diameter and target core diameter are separate named outputs.
"""

from __future__ import annotations

import math
import warnings

import numpy as np
import pytest

import bessel_twin_core as bt


# ---------------------------------------------------------------------------
# Field type distinctions
# ---------------------------------------------------------------------------


def test_true_bessel_gauss_ell0_centre_is_bright() -> None:
    """J_0 Bessel-Gauss is brightest on axis (not a vortex)."""
    cfg = bt.default_config("fast")
    # Force ell=0 by using a target without topological charge.
    target = bt.replace(cfg.target, ell=0)
    design = bt.compute_design_from_targets(cfg.laser, target, cfg.material)
    grid = bt.make_xy_grid(129, 0.20 * bt.um)
    c = grid["N"] // 2
    E = bt.build_bessel_gauss_field_ideal(grid, design, cfg.laser)
    # J_0(0) = 1, so the on-axis amplitude should be near maximum.
    assert abs(E[c, c]) > 0.8


def test_true_bessel_gauss_ell3_centre_is_dark() -> None:
    """J_3 Bessel-Gauss has a vortex dark core — J_3(0) = 0."""
    cfg = bt.default_config("fast")
    target_ell3 = bt.replace(cfg.target, ell=3)
    design = bt.compute_design_from_targets(cfg.laser, target_ell3, cfg.material)
    grid = bt.make_xy_grid(129, 0.20 * bt.um)
    c = grid["N"] // 2
    E = bt.build_bessel_gauss_field_ideal(grid, design, cfg.laser)
    # J_3(0) = 0, so on-axis amplitude must be near zero.
    assert abs(E[c, c]) < 1.0e-8


def test_true_bessel_gauss_vortex_center_is_dark_but_conical_input_is_not() -> None:
    """Conical axicon input has a bright centre even for ell=3 (no J_ell factor)."""
    cfg = bt.default_config("fast")
    design = bt.compute_design_from_targets(cfg.laser, cfg.target, cfg.material)
    grid = bt.make_xy_grid(129, 0.20 * bt.um)
    c = grid["N"] // 2

    true_bg = bt.build_bessel_gauss_field_ideal(grid, design, cfg.laser)
    conical = bt.build_conical_axicon_field_ideal(grid, design, cfg.laser)

    assert abs(true_bg[c, c]) < 1.0e-8
    assert abs(conical[c, c]) > 0.9
    assert "conical_axicon" in bt.build_conical_axicon_field_ideal.__name__


def test_build_sample_field_ideal_is_deprecated() -> None:
    """build_sample_field_ideal must raise DeprecationWarning."""
    cfg = bt.default_config("fast")
    design = bt.compute_design_from_targets(cfg.laser, cfg.target, cfg.material)
    grid = bt.make_xy_grid(65, 0.20 * bt.um)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        bt.build_sample_field_ideal(grid, design, cfg.laser)
    dep = [w for w in caught if issubclass(w.category, DeprecationWarning)]
    assert len(dep) >= 1, "build_sample_field_ideal must raise DeprecationWarning"
    msg = str(dep[0].message)
    assert "conical_axicon_field_ideal" in msg or "build_sample_field_ideal" in msg


# ---------------------------------------------------------------------------
# Zone / region separation
# ---------------------------------------------------------------------------


def test_canonical_zone_and_strict_region_are_separate_metric_names() -> None:
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="stage2_metric_semantics")
    metrics = result["metrics"]

    assert metrics["bessel_zone_um"] == metrics["canonical_zone_um"]
    assert metrics["bessel_region_um"] == metrics["strict_bessel_region_um"]
    assert metrics["bessel_region_definition"] == "strict_intersection_peak_power_radius"


def test_strict_region_never_exceeds_canonical_zone() -> None:
    """Strict region is always <= canonical zone (more restrictive criterion)."""
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="stage2_zone_ordering")
    metrics = result["metrics"]

    canon = float(metrics["canonical_zone_um"])
    strict = float(metrics["strict_bessel_region_um"])
    # Both should be non-negative; strict ≤ canonical.
    assert strict >= 0.0
    assert canon >= 0.0
    assert strict <= canon + 1e-9, (
        f"Strict region ({strict:.2f} um) must not exceed canonical zone ({canon:.2f} um)"
    )


def test_bessel_region_definition_key_present() -> None:
    """bessel_region_definition must be present and correctly labelled."""
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="stage2_region_def")
    metrics = result["metrics"]
    assert "bessel_region_definition" in metrics
    assert metrics["bessel_region_definition"] == "strict_intersection_peak_power_radius"
    # Canonical zone definition must also be present and different.
    assert "canonical_zone_definition" in metrics
    assert metrics["canonical_zone_definition"] == "axial_peak_fwhm"
    assert metrics["bessel_region_definition"] != metrics["canonical_zone_definition"]


# ---------------------------------------------------------------------------
# Propagation power QA
# ---------------------------------------------------------------------------


def test_propagation_power_drift_fraction_present() -> None:
    """Propagation power drift fraction must be present in metrics."""
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="stage2_power_qa")
    metrics = result["metrics"]
    assert "propagation_power_drift_fraction" in metrics
    drift = float(metrics["propagation_power_drift_fraction"])
    assert 0.0 <= drift <= 1.0


def test_propagation_power_label_present_and_valid() -> None:
    """propagation_power_label must be pass/marginal/fail."""
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="stage2_power_label")
    metrics = result["metrics"]
    assert "propagation_power_label" in metrics
    label = metrics["propagation_power_label"]
    assert label in {"pass", "marginal", "fail"}


def test_propagation_power_label_consistent_with_drift() -> None:
    """Label must agree with the drift fraction thresholds."""
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="stage2_power_consistency")
    metrics = result["metrics"]
    drift = float(metrics["propagation_power_drift_fraction"])
    label = metrics["propagation_power_label"]
    if drift <= 0.05:
        assert label == "pass", f"drift={drift:.4f} should be 'pass', got {label!r}"
    elif drift <= 0.20:
        assert label == "marginal", f"drift={drift:.4f} should be 'marginal', got {label!r}"
    else:
        assert label == "fail", f"drift={drift:.4f} should be 'fail', got {label!r}"


# ---------------------------------------------------------------------------
# Vortex ring vs. target core diameter separation
# ---------------------------------------------------------------------------


def test_vortex_ring_diameter_in_design() -> None:
    """BeamDesign must have vortex_main_ring_diameter_m as a separate field."""
    cfg = bt.default_config("fast")
    design = bt.compute_design_from_targets(cfg.laser, cfg.target, cfg.material)
    assert hasattr(design, "vortex_main_ring_diameter_m")
    assert hasattr(design, "vortex_main_ring_radius_m")
    assert hasattr(design, "target_equivalent_l0_core_diameter_m")
    # For ell=0, vortex ring is by convention equal to target core diameter.
    # For ell>0, ring is distinct.
    if int(cfg.target.ell) == 0:
        # ell=0: ring radius = first null of J_0 = 2.4048/k_r.
        # Target core diameter is defined the same way, so ring ~ target.
        assert math.isfinite(design.vortex_main_ring_diameter_m)
    else:
        # ell>0: vortex ring (J'_ell zero) > equivalent J_0 null.
        assert design.vortex_main_ring_diameter_m > design.target_equivalent_l0_core_diameter_m


def test_vortex_ring_in_metrics_dict() -> None:
    """extract_vortex_safe_metrics must include both ring and target core fields."""
    cfg = bt.default_config("fast")
    result = bt.run_case(cfg, preset="fast", path="ideal", case_id="stage2_ring_vs_target")
    metrics = result["metrics"]
    assert "vortex_main_ring_diameter_um" in metrics
    assert "vortex_main_ring_radius_um" in metrics
    assert "target_equivalent_l0_core_diameter_um" in metrics
    assert "target_scale_definition" in metrics
