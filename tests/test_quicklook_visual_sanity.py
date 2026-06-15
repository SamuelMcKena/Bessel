from __future__ import annotations

from functools import lru_cache

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from vbb_study.publication import quicklook


PROHIBITED = [
    "R" + "ichard",
    "rich" + "ard",
    "rich" + "ard_phase",
    "super" + "visor_facing",
    "super" + "visor_study",
]


@lru_cache(maxsize=1)
def _reference_cases() -> dict[str, quicklook.QuicklookPreview]:
    return quicklook.run_visual_sanity_reference_cases(quicklook.known_good_visual_config())


def test_ideal_ell0_case_has_centre_maximum() -> None:
    case = _reference_cases()["scalar_bessel_no_vortex_ideal"]

    assert case.metrics["visual_sanity_pass"] is True
    assert case.metrics["centre_intensity_fraction"] > 0.5


def test_ideal_vortex_case_has_centre_suppression() -> None:
    case = _reference_cases()["vortex_bessel_ideal_ell3"]

    assert case.metrics["visual_sanity_pass"] is True
    assert case.metrics["centre_intensity_fraction"] < 0.1


def test_ideal_vortex_case_has_nonzero_ringness() -> None:
    case = _reference_cases()["vortex_bessel_ideal_ell1"]

    assert case.metrics["visual_sanity_pass"] is True
    assert case.metrics["ringness_score"] > 0.05


def test_measured_ring_radius_is_finite_and_positive() -> None:
    case = _reference_cases()["vortex_bessel_ideal_ell3"]

    assert np.isfinite(case.metrics["measured_ring_radius_um"])
    assert case.metrics["measured_ring_radius_um"] > 0.0


def test_xz_map_has_multiple_active_slices_and_structure() -> None:
    case = _reference_cases()["conical_axicon_propagated_vortex"]

    assert case.metrics["xz_active_slices"] > 1
    assert case.metrics["xz_structure_score"] > 0.02


def test_default_known_good_quicklook_config_passes_visual_sanity() -> None:
    cases = _reference_cases()

    assert cases["vortex_bessel_ideal_ell3"].metrics["visual_sanity_pass"] is True
    assert cases["conical_axicon_propagated_vortex"].metrics["visual_sanity_pass"] is True
    assert cases["lab_realistic_holographic_route_known_good"].metrics["visual_sanity_pass"] is True


def test_first_order_selection_sanity_fails_near_zero_fraction() -> None:
    report = quicklook.first_order_selection_sanity(
        {
            "first_order_selected_fraction": 0.000608,
            "first_order_geometry_valid": False,
            "first_order_carrier_lpmm": 3.906,
            "first_order_effective_filter_radius_lpmm": 3.711,
            "first_order_axicon_cone_radius_lpmm": 5.025,
        }
    )

    assert report["first_order_sanity_pass"] is False
    assert report["first_order_sanity_label"] == "fail"
    assert "first-order/filter sanity failed" in report["first_order_sanity_warning"]


def test_failed_first_order_lab_preview_is_labelled_failed_and_diagnostic() -> None:
    cfg = quicklook.with_updates(quicklook.quick_preview_config(), blaze_period_px=32)
    preview = quicklook.run_lab_realistic_preview(cfg)
    through = quicklook.run_through_sample_preview(cfg, preview)
    material = quicklook.run_material_proxy_preview(cfg, through)

    assert preview.metrics["first_order_sanity_label"] == "fail"
    assert preview.metrics["visual_sanity_label"] == "fail"
    assert "visual sanity failed" in " ".join(preview.caveats)
    assert through.metrics["visual_sanity_label"] == "blocked"
    assert material.metrics["visual_sanity_label"] == "blocked"


def test_four_condition_comparison_returns_all_neutral_case_ids() -> None:
    comparison = quicklook.run_four_condition_phase_comparison(quicklook.known_good_visual_config())
    case_ids = {case["case_id"] for case in comparison["ideal_plot_cases"]}

    assert case_ids == {
        "no_vortex_standard_axicon",
        "no_vortex_flattened_pre_axicon",
        "vortex_standard_axicon",
        "vortex_flattened_pre_axicon",
    }
    assert {row["comparison_route"] for row in comparison["metric_rows"]} >= {"ideal_conical", "lab_realistic"}


def test_failed_visual_sanity_plot_displays_warning_text() -> None:
    cfg = quicklook.with_updates(quicklook.quick_preview_config(), blaze_period_px=32)
    preview = quicklook.run_lab_realistic_preview(cfg)
    fig = quicklook.plot_lab_preview(preview)

    text = "\n".join(item.get_text() for ax in fig.axes for item in ax.texts)
    assert "visual sanity failed" in text
    plt.close(fig)


def test_display_interpolation_does_not_change_metric_arrays() -> None:
    cfg_raw = quicklook.known_good_visual_config(plot_interpolation="nearest", display_interpolation=False)
    cfg_interp = quicklook.known_good_visual_config(plot_interpolation="bilinear", display_interpolation=True)

    raw = quicklook.run_ideal_beam_preview(cfg_raw)
    interp = quicklook.run_ideal_beam_preview(cfg_interp)

    assert raw.ideal_xy_intensity.shape == interp.ideal_xy_intensity.shape
    assert np.allclose(raw.ideal_xy_intensity, interp.ideal_xy_intensity)
    assert raw.metrics["centre_intensity_fraction"] == interp.metrics["centre_intensity_fraction"]
    assert raw.metrics["ringness_score"] == interp.metrics["ringness_score"]


def test_no_person_specific_names_in_quicklook_visual_sanity_api() -> None:
    public_names = "\n".join(quicklook.__all__)

    for term in PROHIBITED:
        assert term not in public_names
