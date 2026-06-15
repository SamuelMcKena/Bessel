from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from vbb_study.publication import visuals


def _grid(n: int = 40) -> dict[str, np.ndarray | float | int]:
    x = np.linspace(-8e-6, 8e-6, n)
    X, Y = np.meshgrid(x, x, indexing="xy")
    fx = np.linspace(-20e3, 20e3, n)
    FX, FY = np.meshgrid(fx, fx, indexing="xy")
    return {
        "N": n,
        "x": x,
        "X": X,
        "Y": Y,
        "R": np.hypot(X, Y),
        "PHI": np.arctan2(Y, X),
        "dx": float(x[1] - x[0]),
        "FX": FX,
        "FY": FY,
    }


def _intensity(grid: dict[str, np.ndarray | float | int]) -> np.ndarray:
    R = np.asarray(grid["R"], dtype=float)
    PHI = np.asarray(grid["PHI"], dtype=float)
    return np.exp(-(R / 4e-6) ** 2) * (1.0 + 0.25 * np.cos(3.0 * PHI)) ** 2


def test_xy_intensity_log_scale_records_display_interpolation_label() -> None:
    grid = _grid(36)
    result = visuals.plot_xy_intensity(
        _intensity(grid),
        grid,
        log_scale=True,
        display_interpolation=True,
        interpolation="bilinear",
    )

    assert result["metadata"]["interpolation_label_present"] == "yes"
    assert "display interpolation only" in result["metadata"]["interpolation_label"]
    assert result["metadata"]["colourbar_label_present"] == "yes"
    plt.close(result["fig"])


def test_all_visualisation_helpers_run_on_synthetic_data() -> None:
    grid = _grid(40)
    xy = _intensity(grid)
    z_um = np.linspace(0.0, 120.0, 18)
    xz = np.repeat(xy[xy.shape[0] // 2, :, None], len(z_um), axis=1)
    phase = 3.0 * np.asarray(grid["PHI"], dtype=float) - 0.4 * np.asarray(grid["R"], dtype=float) / 1e-6

    outputs = [
        visuals.plot_xz_intensity(xz, z_um, grid=grid, display_interpolation=True),
        visuals.plot_xy_xz_pair(xy, xz, grid=grid, z_um=z_um, metrics={"case_id": "synthetic", "canonical_zone_um": 50.0}),
        visuals.plot_slm_phase_mask(phase, grid, display_interpolation=True),
        visuals.plot_fourier_filter_plane(np.fft.fftshift(np.fft.fft2(xy)), grid, carrier_lpmm=8.0, filter_radius_lpmm=2.5),
        visuals.plot_pupil_plane((np.asarray(grid["R"]) < 5e-6).astype(float), grid),
        visuals.plot_metric_summary_box({"case_id": "synthetic", "propagation_power_label": "marginal"}),
        visuals.plot_case_comparison_grid(
            [
                {"label": "before", "xy": xy, "xz": xz, "z_um": z_um, "grid": grid, "phase": phase, "slm_grid": grid, "metrics": {"case_id": "before"}},
                {"label": "after", "xy": xy * 0.8, "xz": xz * 0.8, "z_um": z_um, "grid": grid, "phase": phase * 0.5, "slm_grid": grid, "metrics": {"case_id": "after"}},
            ],
            display_interpolation=True,
        ),
        visuals.plot_parameter_delta_comparison(
            {"label": "before", "xy": xy, "xz": xz, "z_um": z_um, "grid": grid, "metrics": {"canonical_zone_um": 40.0}},
            {"label": "after", "xy": xy * 1.1, "xz": xz * 1.1, "z_um": z_um, "grid": grid, "metrics": {"canonical_zone_um": 44.0}},
        ),
    ]

    for output in outputs:
        assert output["fig"] is not None
        assert output["metadata"]
        plt.close(output["fig"])


def test_fourier_filter_plane_marks_orders_and_rejected_fraction() -> None:
    grid = _grid(48)
    xy = _intensity(grid)
    result = visuals.plot_fourier_filter_plane(
        np.fft.fftshift(np.fft.fft2(xy)),
        grid,
        carrier_lpmm=8.0,
        filter_radius_lpmm=2.5,
        selected_fraction=0.25,
    )

    assert result["metadata"]["zero_order_marker_visible"] == "yes"
    assert result["metadata"]["plus_one_order_marker_visible"] == "yes"
    assert result["metadata"]["selected_fraction"] == 0.25
    assert result["metadata"]["rejected_fraction"] == 0.75
    plt.close(result["fig"])
