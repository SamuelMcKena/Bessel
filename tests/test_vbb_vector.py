import numpy as np

import bessel_twin_core as bt
from vbb_study import vbb_vector


def _build_case(ell: int, mode: str) -> dict[str, object]:
    grid = bt.make_xy_grid(512, 0.12 * bt.um)
    return vbb_vector.build_analytic_vector_mode(
        grid,
        ell=ell,
        kr_m_inv=0.95 / bt.um,
        waist_m=80.0 * bt.um,
        mode=mode,
    )


def _build_slm_components(ell: int) -> tuple[dict[str, object], np.ndarray, np.ndarray]:
    grid = bt.make_xy_grid(512, 0.12 * bt.um)
    beta = abs(int(ell)) * np.arctan2(grid["Y"], grid["X"])
    amplitude = vbb_vector.scalar_bg_envelope(
        grid,
        ell=ell,
        kr_m_inv=0.95 / bt.um,
        waist_m=80.0 * bt.um,
    )
    plus_charge, minus_charge = vbb_vector.signed_vortex_components(amplitude, beta)
    return grid, plus_charge, minus_charge


def _build_slm_encoded_case(
    ell: int,
    mode: str,
    *,
    hardware: str | None = "slm_only_symmetric",
    relative_phase_rad: float | None = None,
    post_optics: str | None = None,
) -> dict[str, object]:
    grid, plus_charge, minus_charge = _build_slm_components(ell)
    return vbb_vector.build_slm_encoded_vector_mode(
        grid,
        plus_charge,
        minus_charge,
        ell=ell,
        kr_m_inv=0.95 / bt.um,
        mode=mode,
        hardware=hardware,
        relative_phase_rad=relative_phase_rad,
        post_optics=post_optics,
    )


def _wrapped_orientation_difference(a: float, b: float, periodicity: float) -> float:
    raw = (float(a) - float(b)) % periodicity
    return min(raw, periodicity - raw)


def test_analyzer_petal_count_scales_as_twice_abs_ell() -> None:
    for ell in (1, 3):
        case = _build_case(ell, "radial")
        radius = vbb_vector.predicted_ring_radius(ell, case["kr_m_inv"])
        count = vbb_vector.petal_count_and_orientation(case["analyzer"][0], case["grid"], radius)
        assert int(round(count["petal_count"])) == 2 * abs(ell)


def test_radial_and_azimuthal_analyzers_rotate_relative_to_each_other() -> None:
    ell = 3
    radial = _build_case(ell, "radial")
    azimuthal = _build_case(ell, "azimuthal")
    radius = vbb_vector.predicted_ring_radius(ell, radial["kr_m_inv"])
    radial_info = vbb_vector.petal_count_and_orientation(radial["analyzer"][0], radial["grid"], radius)
    az_info = vbb_vector.petal_count_and_orientation(azimuthal["analyzer"][0], azimuthal["grid"], radius)

    harmonic = 2 * abs(ell)
    periodicity = 2.0 * np.pi / harmonic
    difference = _wrapped_orientation_difference(radial_info["orientation_rad"], az_info["orientation_rad"], periodicity)
    expected = np.pi / harmonic

    assert abs(difference - expected) < 0.25 * expected


def test_slm_encoded_radial_and_paper_benchmark_match_total_intensity() -> None:
    ell = 3
    benchmark = _build_case(ell, "radial")
    slm_encoded = _build_slm_encoded_case(ell, "radial")

    benchmark_total = np.asarray(benchmark["total_intensity"], dtype=float)
    slm_total = np.asarray(slm_encoded["total_intensity"], dtype=float)
    benchmark_total /= np.max(benchmark_total)
    slm_total /= np.max(slm_total)

    assert np.max(np.abs(benchmark_total - slm_total)) < 1.0e-6


def test_slm_encoded_radial_and_azimuthal_rotate_relative_to_each_other() -> None:
    ell = 3
    radial = _build_slm_encoded_case(ell, "radial")
    azimuthal = _build_slm_encoded_case(ell, "azimuthal")
    radius = vbb_vector.predicted_ring_radius(ell, float(radial["kr_m_inv"]))
    radial_info = vbb_vector.petal_count_and_orientation(radial["analyzer"][0], radial["grid"], radius)
    az_info = vbb_vector.petal_count_and_orientation(azimuthal["analyzer"][0], azimuthal["grid"], radius)

    harmonic = 2 * abs(ell)
    periodicity = 2.0 * np.pi / harmonic
    difference = _wrapped_orientation_difference(radial_info["orientation_rad"], az_info["orientation_rad"], periodicity)
    expected = np.pi / harmonic

    assert abs(difference - expected) < 0.25 * expected


def test_slm_only_hardware_records_explicit_phase_offsets() -> None:
    case = _build_slm_encoded_case(
        3,
        "45 deg local rotation",
        hardware="slm_only_symmetric",
        relative_phase_rad=0.25 * np.pi,
    )

    assert case["encoder_hardware"] == "slm_only_symmetric"
    assert np.isclose(float(case["plus_phase_offset_rad"]), -0.25 * np.pi)
    assert np.isclose(float(case["minus_phase_offset_rad"]), 0.25 * np.pi)
    assert case["post_optics"] == "none"


def test_fixed_qwp_hardware_matches_explicit_post_optics() -> None:
    ell = 3
    fixed_qwp = _build_slm_encoded_case(
        ell,
        "radial",
        hardware="slm_symmetric_fixed_qwp",
    )
    explicit_qwp = _build_slm_encoded_case(
        ell,
        "radial",
        hardware="slm_only_symmetric",
        post_optics="paper_qwp",
    )

    assert fixed_qwp["encoder_hardware"] == "slm_symmetric_fixed_qwp"
    assert fixed_qwp["post_optics"] == "paper_qwp"
    assert np.max(
        np.abs(
            np.asarray(fixed_qwp["total_intensity"], dtype=float)
            - np.asarray(explicit_qwp["total_intensity"], dtype=float)
        )
    ) < 1.0e-10


def test_actual_case1_refuses_radial_without_future_element() -> None:
    grid = bt.make_xy_grid(192, 0.20 * bt.um)
    case = vbb_vector.build_actual_lab_vector_case(
        grid,
        ell=1,
        kr_m_inv=0.95 / bt.um,
        waist_m=40.0 * bt.um,
        target="radial",
        future_element="none",
    )

    assert case["refused"] is True
    assert case["lab_realizable"] is False
    assert case["comparison_included"] is False
    assert case["field"] is None
    assert "same director axis" in case["hardware_note"]


def test_actual_case1_achievable_sop_has_one_shaped_component_no_waveplates_and_no_measured_s3() -> None:
    grid = bt.make_xy_grid(192, 0.20 * bt.um)
    case = vbb_vector.build_actual_lab_vector_case(
        grid,
        ell=2,
        kr_m_inv=0.95 / bt.um,
        waist_m=40.0 * bt.um,
        target="achievable_sop",
        method="A",
    )

    assert case["lab_realizable"] is True
    assert case["simulation_only"] is False
    assert case["shaped_components"] == ["H"]
    assert case["reference_components"] == ["V"]
    assert case["uses_waveplates"] is False
    assert case["post_optics"] == "none"
    assert case["s1_balance_rms"] < 1.0e-12
    assert float(np.std(np.abs(case["field"].Ey))) < 1.0e-12
    assert set(case["lab_observable"]) == {"S0", "S1", "S2", "psi"}

    blank_harness = vbb_vector.compare_lab_measured_to_predicted(case)
    assert blank_harness["comparison_included"] is True
    assert blank_harness["observables"] == ["S0", "S1", "S2", "psi"]
    assert "S3" not in blank_harness["observables"]
    assert "chi" not in blank_harness["observables"]


def test_actual_case1_method_b_reports_efficiency_and_exports_cgh(tmp_path) -> None:
    grid = bt.make_xy_grid(160, 0.25 * bt.um)
    case = vbb_vector.build_actual_lab_vector_case(
        grid,
        ell=3,
        kr_m_inv=0.95 / bt.um,
        waist_m=35.0 * bt.um,
        target="achievable_sop",
        method="B",
        carrier_lpmm=2.5,
        export_dir=tmp_path,
        label="case1_method_b_test",
    )

    assert case["method"] == "B"
    assert 0.0 < case["encoded_power_fraction"] < 1.0
    assert case["export_paths"]["phase_png"].exists()
    assert case["export_paths"]["params_json"].exists()
    assert case["cgh"]["gray"].dtype == np.uint8
    assert case["cgh"]["gray"].shape == (160, 160)


def test_future_qplate_radial_is_simulation_only_and_matches_phi() -> None:
    grid = bt.make_xy_grid(256, 0.18 * bt.um)
    case = vbb_vector.build_actual_lab_vector_case(
        grid,
        ell=1,
        kr_m_inv=0.95 / bt.um,
        waist_m=45.0 * bt.um,
        target="radial",
        future_element="qplate",
        method="B",
    )
    radius = vbb_vector.predicted_ring_radius(1, 0.95 / bt.um)
    roi = vbb_vector.ring_roi(grid, radius, rel_width=0.30)
    err = vbb_vector.mode_orientation_error(case["ellipse"]["psi"], grid, roi, target="radial", order=1)
    harness = vbb_vector.compare_lab_measured_to_predicted(case)

    assert case["simulation_only"] is True
    assert case["lab_realizable"] is False
    assert case["requires_element"] == "qplate"
    assert case["comparison_included"] is False
    assert harness["comparison_included"] is False
    assert err < 0.08


def test_case1_harness_synthetic_measured_frames_correlate_to_one() -> None:
    grid = bt.make_xy_grid(128, 0.25 * bt.um)
    case = vbb_vector.build_actual_lab_vector_case(
        grid,
        ell=1,
        kr_m_inv=0.95 / bt.um,
        waist_m=35.0 * bt.um,
        target="achievable_sop",
    )
    measured = {angle: np.array(frame, copy=True) for angle, frame in case["analyzer"].items()}
    report = vbb_vector.compare_lab_measured_to_predicted(case, measured)

    assert report["status"] == "compared"
    assert min(report["per_angle_correlation"].values()) > 0.999999
    assert report["structural_match"] > 0.999999
    assert report["psi_rms_error_rad"] < 1.0e-12


def test_vortex_winding_and_conjugate_match_invariants() -> None:
    grid, plus_charge, minus_charge = _build_slm_components(3)
    radius = vbb_vector.predicted_ring_radius(3, 0.95 / bt.um)
    roi = vbb_vector.ring_roi(grid, radius)
    vf = vbb_vector.VectorField(Ex=plus_charge, Ey=minus_charge)

    w_plus = vbb_vector.phase_winding_estimate(plus_charge, grid, radius)
    w_minus = vbb_vector.phase_winding_estimate(minus_charge, grid, radius)
    _, err = vbb_vector.conj_match_report(vf, roi)

    assert abs(w_plus - 3.0) < 0.05
    assert abs(w_minus + 3.0) < 0.05
    assert err < 1.0e-12
