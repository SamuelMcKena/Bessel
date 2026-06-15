import numpy as np

import bessel_twin_core as bt
from vbb_study import vbb_polarized_train, vbb_vector


def _small_config(**kwargs):
    base = dict(N=160, dx_m=0.22 * bt.um, z_points=7, z_max_m=35.0 * bt.um)
    base.update(kwargs)
    return vbb_polarized_train.PolarizedTrainConfig(**base)


def test_uniform_hwp_qwp_do_not_create_sixfold_structure() -> None:
    cfg = _small_config(
        vector_element="none",
        uniform_hwp_angle_rad=0.15,
        uniform_qwp_angle_rad=0.30,
    )
    case = vbb_polarized_train.run_polarized_train(cfg)

    assert case["polarization_metadata"]["spatially_varying_element"] == "none"
    assert case["metrics"]["order_fidelity"] < 0.08
    assert case["metrics"]["sixfold_visible"] is False


def test_segmented_waveplate_needs_axicon_index_contrast_for_exit_hexagon() -> None:
    cfg = _small_config(vector_element="segmented_ra", segment_count=12, symmetry_order=6)
    gate = vbb_polarized_train.run_hexagon_mechanism_gate(cfg)
    contrast = gate["contrast"]["metrics"]
    matched = gate["matched"]["metrics"]

    assert gate["vectorial"] is True
    assert gate["verdict"] == "vectorial_fresnel_axicon"
    assert contrast["sixfold_visible"] is True
    assert matched["sixfold_visible"] is False
    assert gate["vanish_ratio"] < 0.35
    assert gate["order_ratio"] < 0.50


def test_vectorial_propagation_enforces_transversality_and_keeps_ez() -> None:
    cfg = _small_config(vector_element="segmented_ra")
    case = vbb_polarized_train.run_polarized_train(cfg)

    assert case["uses_full_vector_path"] is True
    assert case["metrics"]["k_dot_e_rms"] < 1.0e-10
    assert case["metrics"]["ez_power_fraction"] > 1.0e-3
    assert case["metrics"]["power_drift_rel"] < 1.0e-9


def test_ideal_and_lab_realistic_use_same_train_with_realism_toggled() -> None:
    cfg = _small_config(vector_element="qplate_radial")
    comparison = vbb_polarized_train.ideal_lab_comparison(cfg)
    summary = comparison["summary"]

    assert set(summary["path"]) == {"ideal", "lab_realistic"}
    assert comparison["ideal"]["config"] == comparison["lab_realistic"]["config"]
    assert comparison["ideal"]["realism"] == "ideal"
    assert comparison["lab_realistic"]["realism"] == "lab_realistic"
    assert np.isfinite(summary["total_power_au_m2"]).all()


def test_case1_slm_only_still_refuses_radial_without_future_element() -> None:
    grid = bt.make_xy_grid(96, 0.30 * bt.um)
    case = vbb_vector.build_actual_lab_vector_case(
        grid,
        ell=1,
        kr_m_inv=0.95 / bt.um,
        waist_m=35.0 * bt.um,
        target="radial",
        future_element="none",
    )

    assert case["refused"] is True
    assert case["lab_realizable"] is False
    assert case["field"] is None


def test_spatial_element_export_writes_loadable_maps(tmp_path) -> None:
    cfg = _small_config(vector_element="segmented_ra")
    paths = vbb_polarized_train.export_element_maps(cfg, tmp_path, label="segmented_ra_test")

    assert paths["fast_axis_map"].exists()
    assert paths["params_json"].exists()
    assert "spatially varying polarization optic" in paths["params_json"].read_text(encoding="utf-8")


def test_composable_linear_polarizer_ideal_and_lab_extinction() -> None:
    cfg = _small_config(vector_element="none")
    grid = vbb_polarized_train.make_grid(cfg)
    state = vbb_polarized_train.initial_train_state(grid, angle_rad=0.5 * np.pi)
    ideal = vbb_polarized_train.run_optical_pipeline(
        cfg,
        [vbb_polarized_train.LinearPolarizerElement(angle_rad=0.0)],
        initial_state=state,
    )
    lab = vbb_polarized_train.run_optical_pipeline(
        cfg,
        [vbb_polarized_train.LinearPolarizerElement(angle_rad=0.0)],
        realism="lab_realistic",
        initial_state=state,
    )

    assert np.max(np.abs(ideal.Ex)) < 1.0e-12
    assert np.max(np.abs(ideal.Ey)) < 1.0e-12
    assert np.max(np.abs(lab.Ey)) > 0.0
    assert np.max(np.abs(lab.Ey)) < 0.02


def test_hwp_qwp_segmented_and_qplate_lab_variants_change_power_or_core() -> None:
    cfg = _small_config(vector_element="none")
    grid = vbb_polarized_train.make_grid(cfg)
    base = vbb_polarized_train.initial_train_state(grid, angle_rad=0.0)

    hwp = vbb_polarized_train.run_optical_pipeline(
        cfg,
        [vbb_polarized_train.HWPElement(theta_rad=0.25 * np.pi)],
        initial_state=base,
    )
    assert np.mean(np.abs(hwp.Ey)) > 0.99
    assert np.mean(np.abs(hwp.Ex)) < 1.0e-12

    segmented_ideal = vbb_polarized_train.run_optical_pipeline(
        cfg,
        [vbb_polarized_train.SegmentedWaveplateElement(sector_count=12)],
        initial_state=base,
    )
    segmented_lab = vbb_polarized_train.run_optical_pipeline(
        cfg,
        [vbb_polarized_train.SegmentedWaveplateElement(sector_count=12)],
        realism="lab_realistic",
        initial_state=base,
    )
    p_ideal = np.sum(np.abs(segmented_ideal.Ex) ** 2 + np.abs(segmented_ideal.Ey) ** 2)
    p_lab = np.sum(np.abs(segmented_lab.Ex) ** 2 + np.abs(segmented_lab.Ey) ** 2)
    assert p_lab < p_ideal

    q_lab = vbb_polarized_train.run_optical_pipeline(
        cfg,
        [vbb_polarized_train.QPlateElement(q=0.5)],
        realism="lab_realistic",
        initial_state=base,
    )
    center = cfg.N // 2
    assert abs(q_lab.Ex[center, center]) > 0.5


def test_two_slm_prefix_conjugates_phase_and_records_vectorial_propagation() -> None:
    cfg = _small_config(vector_element="none")
    phase = 0.3 * np.sin(np.asarray(vbb_polarized_train.make_grid(cfg)["X"]) / (5.0 * bt.um))
    conjugated = vbb_polarized_train.run_optical_pipeline(
        cfg,
        (
            vbb_polarized_train.SLMPhaseElement(label="slm1", phase_rad=phase, modulated_axis="H"),
            vbb_polarized_train.SLMConjugateElement(source_label="slm1", modulated_axis="H"),
        ),
    )
    assert np.max(np.abs(conjugated.Ex - 1.0)) < 1.0e-12

    elements = (
        vbb_polarized_train.SLMPhaseElement(label="slm1", phase_rad=phase, modulated_axis="H"),
        vbb_polarized_train.FreeSpacePropagationElement(0.0, label="inter_slm_zero"),
        vbb_polarized_train.SLMConjugateElement(source_label="slm1", modulated_axis="H"),
    )
    out = vbb_polarized_train.run_optical_pipeline(cfg, elements)

    assert len(out.metadata["propagation"]) == 1
    assert out.metadata["propagation"][0]["k_dot_e_rms"] < 1.0e-10
    assert out.metadata["history"][1]["kind"] == "vectorial_asm"


def test_physical_axicon_and_4f_filter_order_is_configurable() -> None:
    cfg = _small_config(vector_element="none")
    axicon = vbb_polarized_train.PhysicalAxiconElement(
        n_axicon=1.46,
        base_angle_deg=20.0,
        aperture_radius_m=12.0 * bt.um,
    )
    relay = vbb_polarized_train.FourierRelayFilterElement(radius_m_inv=2.5e6)
    first = vbb_polarized_train.run_optical_pipeline(cfg, [axicon, relay])
    swapped = vbb_polarized_train.run_optical_pipeline(cfg, [relay, axicon])

    assert [h["kind"] for h in first.metadata["history"]] == ["physical_axicon", "fourier_relay_filter"]
    assert [h["kind"] for h in swapped.metadata["history"]] == ["fourier_relay_filter", "physical_axicon"]
    assert np.isfinite(np.sum(np.abs(first.Ex) ** 2 + np.abs(first.Ey) ** 2))
    assert np.isfinite(np.sum(np.abs(swapped.Ex) ** 2 + np.abs(swapped.Ey) ** 2))


def test_named_preset_segmented_vector_hexagon_has_expected_order_and_knobs() -> None:
    preset = vbb_polarized_train.preset_train_config(
        "segmented_vector_hexagon",
        sector_pairs=3,
        sector_orientation_rad=0.17,
        n_axicon=1.52,
        filter_radius_m_inv=3.1e6,
    )
    elements = vbb_polarized_train.build_preset_train_elements(preset)

    assert [type(e).__name__ for e in elements] == [
        "LinearPolarizerElement",
        "SegmentedWaveplateElement",
        "PhysicalAxiconElement",
        "FourierRelayFilterElement",
    ]
    assert elements[1].sector_count == 6
    assert np.isclose(elements[1].orientation_rad, 0.17)
    assert np.isclose(elements[2].n_axicon, 1.52)
    assert np.isclose(elements[3].radius_m_inv, 3.1e6)


def test_named_qplate_presets_and_scalar_baseline_run_in_ideal_and_lab() -> None:
    cfg = _small_config(vector_element="none")
    for name in ("qplate_radial", "qplate_azimuthal", "scalar_vortex_bessel"):
        ideal = vbb_polarized_train.run_preset_train(cfg, name, realism="ideal")
        lab = vbb_polarized_train.run_preset_train(cfg, name, realism="lab_realistic")

        assert ideal["preset"].name == name
        assert lab["preset"].name == name
        assert np.isfinite(ideal["metrics"]["total_power_au_m2"])
        assert np.isfinite(lab["metrics"]["total_power_au_m2"])
        assert lab["metrics"]["element_count"] == ideal["metrics"]["element_count"]

    scalar_elements = vbb_polarized_train.build_preset_train_elements(
        vbb_polarized_train.preset_train_config("scalar_vortex_bessel", scalar_vortex_charge=3)
    )
    assert [type(e).__name__ for e in scalar_elements] == ["SLMPhaseElement", "FourierRelayFilterElement"]
    assert scalar_elements[0].vortex_charge == 3


def test_preset_two_slm_prefix_and_axicon_4f_swap_are_exposed() -> None:
    preset = vbb_polarized_train.preset_train_config(
        "qplate_radial",
        include_two_slm_conjugate=True,
        inter_slm_z_m=0.0,
        axicon_before_4f=False,
        scalar_vortex_charge=2,
    )
    elements = vbb_polarized_train.build_preset_train_elements(preset)

    kinds = [type(e).__name__ for e in elements]
    assert kinds[:3] == ["SLMPhaseElement", "FreeSpacePropagationElement", "SLMConjugateElement"]
    assert kinds[-2:] == ["FourierRelayFilterElement", "PhysicalAxiconElement"]
    assert elements[0].vortex_charge == 2


def test_fair_comparison_uses_same_elements_and_grid_and_flags_s3() -> None:
    cfg = _small_config(vector_element="none", z_points=5)
    comparison = vbb_polarized_train.run_fair_preset_comparison(cfg, "qplate_radial")
    row = comparison["row"]

    assert row["fair_same_train_assertion"] is True
    assert row["vector_case"] is True
    assert row["psi_lab_observable"] is True
    assert row["S3_lab_observable"] is False
    assert "field-only" in row["S3_note"]
    assert np.isfinite(row["ideal_zone_um"])
    assert np.isfinite(row["lab_throughput"])
    assert "QPlateElement" in row["element_order"]


def test_fair_comparison_assertion_fails_for_mismatched_train_or_grid() -> None:
    cfg = _small_config(vector_element="none")
    elements = vbb_polarized_train.build_preset_train_elements(
        vbb_polarized_train.preset_train_config("segmented_vector_hexagon")
    )
    grid_a = vbb_polarized_train.make_grid(cfg)
    grid_b = vbb_polarized_train.make_grid(_small_config(N=128, vector_element="none"))

    try:
        vbb_polarized_train.assert_same_train_and_grid(elements, elements[:-1], grid_a, grid_a)
    except AssertionError as exc:
        assert "element lists differ" in str(exc)
    else:
        raise AssertionError("mismatched element list should fail")

    try:
        vbb_polarized_train.assert_same_train_and_grid(elements, elements, grid_a, grid_b)
    except AssertionError as exc:
        assert "grids differ" in str(exc)
    else:
        raise AssertionError("mismatched grids should fail")


def test_fair_suite_writes_delta_table_and_audit(tmp_path) -> None:
    cfg = _small_config(vector_element="none", z_points=5)
    suite = vbb_polarized_train.run_fair_comparison_suite(
        cfg,
        presets=("segmented_vector_hexagon", "scalar_vortex_bessel"),
    )
    table = suite["delta_table"]
    doc = vbb_polarized_train.write_fair_comparison_audit(suite, tmp_path / "FAIR_COMPARISON_AUDIT.md")

    assert set(table["preset"]) == {"segmented_vector_hexagon", "scalar_vortex_bessel"}
    assert "delta_zone_um" in table.columns
    assert "analyzer_0_corr" in table.columns
    assert doc.exists()
    text = doc.read_text(encoding="utf-8")
    assert "same ordered element list" in text
    assert "S3" in text and "field-only" in text
