from dataclasses import replace

import numpy as np

import bessel_twin_core as bt
from vbb_study import vbb_capsule, vbb_discrete


def _capsule_test_config() -> bt.TwinConfig:
    base = bt.default_config("fast")
    return replace(
        base,
        grid=replace(
            base.grid,
            N=256,
            ideal_N=160,
            ideal_dx_m=0.30 * bt.um,
            crop_pixels=112,
            axial_points=9,
            axial_range_m=120.0 * bt.um,
            device_downsample=8,
            label="fast",
        ),
        target=replace(
            base.target,
            ell=0,
            target_core_diameter_m=4.2 * bt.um,
            target_bessel_length_m=200.0 * bt.um,
        ),
        energy=replace(base.energy, pulse_energy_in_J=20.0 * bt.uJ),
    )


def test_capsule_design_solver_returns_reachable_ideal_candidate() -> None:
    cfg = bt.default_config("fast")
    frame = vbb_capsule.design_solver(
        cfg,
        ell_values=(0, 1),
        spot_samples_um=(3.0, 4.2),
        energy_samples_uJ=(20.0,),
    )

    assert len(frame) > 0
    assert bool(frame["candidate_pass"].any())
    assert frame.loc[frame["candidate_pass"], "predicted_feature_diameter_um"].between(2.0, 5.0).all()
    assert np.max(np.abs(frame.loc[frame["candidate_pass"], "predicted_zmax_um"] - 200.0)) <= 50.0


def test_capsule_apodization_improves_capsule_index_for_ideal_and_lab() -> None:
    # This is a model invariant for the Stage 9 proxy: stronger axial
    # flattening should not make the reported capsule index worse.
    cfg = _capsule_test_config()
    z_values = np.linspace(0.0, 250.0 * bt.um, 9)
    frame, _cases = vbb_capsule.sweep_capsule_apodization(
        cfg,
        strengths=(0.0, 0.35, 0.70),
        z_values_m=z_values,
    )

    for _path, group in frame.groupby("path"):
        ordered = group.sort_values("apodization_strength")
        assert np.all(np.diff(ordered["capsule_index"].to_numpy(dtype=float)) >= -1.0e-9)
    ideal = frame[frame["path"] == "ideal"].sort_values("apodization_strength").iloc[-1]
    assert bool(ideal["spot_pass_2_5_um"])
    assert bool(ideal["zone_pass_200_um"])


def test_discrete_patterns_report_clean_expected_order() -> None:
    grid = bt.make_xy_grid(192, 0.30 * bt.um)
    kr = 1.8 / bt.um
    for name in ("triangular", "square", "hexagonal", "kagome", "honeycomb", "hexagonal_vortex"):
        pattern = vbb_discrete.pattern_preset(name)
        field = vbb_discrete.n_wave_complex_field(grid, kr, pattern, waist_m=35.0 * bt.um)
        metrics = vbb_discrete.best_symmetry_metrics(
            np.abs(field) ** 2,
            grid,
            expected_N=pattern.N,
            kr_m_inv=kr,
        )
        assert int(round(metrics["azimuthal_fft_peak_order"])) == int(pattern.N)
        assert metrics["order_N_fidelity"] > 0.55


def test_discrete_hexagonal_axicon_agrees_on_symmetry_order() -> None:
    grid = bt.make_xy_grid(192, 0.30 * bt.um)
    kr = 1.8 / bt.um
    pattern = vbb_discrete.pattern_preset("hexagonal")
    wave = vbb_discrete.n_wave_complex_field(grid, kr, pattern, waist_m=35.0 * bt.um)
    axicon = vbb_discrete.hexagonal_axicon_field(grid, kr, pattern, waist_m=35.0 * bt.um)
    axicon_fourier_intensity = np.abs(np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(axicon)))) ** 2

    wave_metrics = vbb_discrete.best_symmetry_metrics(np.abs(wave) ** 2, grid, expected_N=6, kr_m_inv=kr)
    axicon_metrics = vbb_discrete.best_symmetry_metrics(axicon_fourier_intensity, grid, expected_N=6, kr_m_inv=kr)

    assert int(round(wave_metrics["azimuthal_fft_peak_order"])) == 6
    assert int(round(axicon_metrics["azimuthal_fft_peak_order"])) == 6
    assert axicon_metrics["order_N_fidelity"] > 0.50


def test_discrete_cgh_export_and_continuous_limit(tmp_path) -> None:
    grid = bt.make_xy_grid(128, 0.35 * bt.um)
    kr = 1.6 / bt.um
    pattern = vbb_discrete.pattern_preset("hexagonal")
    z_values = np.linspace(0.0, 60.0 * bt.um, 3)
    case = vbb_discrete.propagate_discrete_case(
        grid,
        pattern,
        kr_m_inv=kr,
        waist_m=30.0 * bt.um,
        wavelength_m=1030.0 * bt.nm,
        n_medium=1.0,
        z_values_m=z_values,
        path="lab",
        crop_pixels=80,
        encoding_method="complex_amplitude",
    )
    paths = vbb_discrete.export_cgh(case, tmp_path)
    errors = vbb_discrete.continuous_limit_error(grid, kr_m_inv=kr, waist_m=30.0 * bt.um, N_values=(6, 12))

    assert paths["phase_png"].exists()
    assert paths["params_json"].exists()
    assert float(case["encoding"]["encoded_power_fraction"]) < 1.0
    assert errors.iloc[-1]["continuous_N_bessel_l2_error"] < errors.iloc[0]["continuous_N_bessel_l2_error"]
