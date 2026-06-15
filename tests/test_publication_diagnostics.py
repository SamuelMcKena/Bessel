from dataclasses import replace
from pathlib import Path

import numpy as np

import bessel_twin_core as bt
from Publication_Study import publication_diagnostics as pdiag


def _stage6_test_config(ell: int = 1) -> bt.TwinConfig:
    base = bt.default_config("fast")
    grid = bt.GridConfig(
        N=256,
        device_downsample=8,
        axial_range_m=60.0 * bt.um,
        axial_points=9,
        crop_pixels=128,
        coarse_scan_factor=2.0,
        coarse_scan_points=9,
        ideal_N=256,
        ideal_dx_m=0.35 * bt.um,
        label="stage6_vector_test",
    )
    return replace(base, grid=grid, target=replace(base.target, ell=ell))


def test_build_vector_case_bundle_lab_realistic_smoke() -> None:
    config = _stage6_test_config()
    z_values = np.linspace(0.0, 180.0 * bt.um, 9)

    bundle = pdiag.build_vector_case_bundle(
        config,
        preset="fast",
        case_id="test_vector_realistic",
        mode="achievable_sop",
        z_values_m=z_values,
        model="lab_realistic",
    )

    assert bundle["path"] == "vector_case1_lab"
    assert bundle["vector_model"] == "lab_realistic"
    assert bundle["vector_program"] == "case1_lab"
    assert bundle["vector_post_optics"] == "none"
    assert bundle["vector_encoder_hardware"] == "case1_same_axis_no_waveplates"
    assert np.allclose(np.asarray(bundle["result"]["volume"]["z"], dtype=float), z_values)
    assert bundle["vector_diagnostic"] is not None
    assert bundle["vector_diagnostic"]["lab_realizable"] is True
    assert bundle["vector_diagnostic"]["uses_waveplates"] is False
    assert bundle["result"]["metrics"]["first_order_selected_fraction"] > 0.0


def test_build_vector_case_bundle_refuses_radial_on_case1_lab() -> None:
    config = _stage6_test_config()
    z_values = np.linspace(0.0, 180.0 * bt.um, 9)

    bundle = pdiag.build_vector_case_bundle(
        config,
        preset="fast",
        case_id="test_vector_radial_refused",
        mode="radial",
        z_values_m=z_values,
        model="lab_realistic",
    )

    assert bundle["path"] == "vector_case1_lab"
    assert bundle["vector_diagnostic"]["refused"] is True
    assert bundle["vector_diagnostic"]["lab_realizable"] is False
    assert bundle["vector_diagnostic"]["comparison_included"] is False
    assert np.allclose(np.asarray(bundle["result"]["volume"]["z"], dtype=float), z_values)


def test_build_vector_case_bundle_method_b_smoke() -> None:
    config = _stage6_test_config()
    z_values = np.linspace(0.0, 180.0 * bt.um, 9)

    bundle = pdiag.build_vector_case_bundle(
        config,
        preset="fast",
        case_id="test_vector_method_b",
        mode="achievable_sop",
        z_values_m=z_values,
        model="slm_encoded",
    )

    assert bundle["path"] == "vector_case1_lab_method_b"
    assert bundle["vector_program"] == "case1_lab"
    assert bundle["vector_method"] == "B"
    assert bundle["vector_post_optics"] == "none"
    assert bundle["vector_diagnostic"] is not None
    assert 0.0 < bundle["vector_diagnostic"]["encoded_power_fraction"] < 1.0


def test_interface_depth_audit_reports_prediction_only_without_measured_columns() -> None:
    config = _stage6_test_config()

    audit = pdiag.interface_depth_audit_dataframe(
        config,
        preset="fast",
        write_depths_um=(50.0,),
        measured_csv=Path("Publication_Study/outputs/csv/publication_study/calibration_template.csv"),
    )

    assert audit["audit_status"].tolist() == ["prediction_only"]
    assert "no measured peak-depth columns" in audit.attrs["measured_depth_note"].lower()


def test_build_fidelity_ladder_can_include_lab_vector_branch() -> None:
    config = _stage6_test_config()

    bundles = pdiag.build_fidelity_ladder_bundles(
        config,
        preset="fast",
        vector_mode="radial",
        vector_model="ideal",
        include_lab_vector=True,
    )

    case_ids = [bundle["case_id"] for bundle in bundles]
    assert case_ids == [
        "analytic_sample_ideal",
        "lab_realistic",
        "vector_stage5_total",
        "vector_stage6_lab_realistic",
    ]
    assert bundles[-1]["vector_model"] == "lab_realistic"
    assert "case-1" in bundles[-1]["comparison_label"].lower()


def test_build_fidelity_ladder_can_include_slm_encoded_vector_branch() -> None:
    config = _stage6_test_config()

    bundles = pdiag.build_fidelity_ladder_bundles(
        config,
        preset="fast",
        vector_mode="radial",
        vector_model="ideal",
        include_slm_encoded_vector=True,
    )

    case_ids = [bundle["case_id"] for bundle in bundles]
    assert case_ids == [
        "analytic_sample_ideal",
        "lab_realistic",
        "vector_stage5_total",
        "vector_stage6_slm_encoded",
    ]
    assert bundles[-1]["vector_model"] == "slm_encoded"
    assert bundles[-1]["vector_post_optics"] == "none"
    assert bundles[-1]["vector_method"] == "B"
    assert "method b" in bundles[-1]["comparison_label"].lower()


def test_case_diagnostics_representative_plane_is_inside_canonical_zone() -> None:
    base = bt.default_config("fast")
    config = replace(base, target=replace(base.target, ell=3))
    bundle = pdiag.build_case_bundle(config, preset="fast", path="realistic", case_id="diagnostic_plane")
    result = bundle["result"]
    metrics = result["metrics"]
    z_um = np.asarray(result["volume"]["z"], dtype=float) / bt.um
    idx = pdiag._representative_plane_index(result)
    z_plane = float(z_um[idx])

    assert metrics["canonical_zone_start_um"] <= z_plane <= metrics["canonical_zone_end_um"]
    assert metrics["bessel_region_end_um"] >= metrics["bessel_region_start_um"]
