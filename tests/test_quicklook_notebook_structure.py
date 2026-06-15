from __future__ import annotations

from pathlib import Path

import nbformat


NOTEBOOK = Path("Publication_Study/notebooks/quicklook/00_quick_beam_to_sample_simulator.ipynb")
PROHIBITED = ["Richard", "richard", "richard_phase", "supervisor_facing", "supervisor_study"]


def _notebook_text() -> str:
    nb = nbformat.read(NOTEBOOK, as_version=4)
    return "\n".join("".join(cell.get("source", "")) for cell in nb.cells)


def test_quicklook_notebook_has_editable_config_section() -> None:
    text = _notebook_text()

    assert "Editable in-notebook config" in text
    assert "CONFIG = quicklook.default_quicklook_config(" in text
    assert "save_outputs=False" in text
    assert "known_good_visual_preset" in text
    assert "grid_size=384" in text
    assert "axial_points=41" in text
    assert "first_order_filter_radius_lpmm" in text
    assert "plot_interpolation" in text
    assert "xy_crop_um" in text
    assert "xz_crop_um" in text


def test_quicklook_notebook_exposes_live_preview_sections() -> None:
    text = _notebook_text()

    required = [
        "SLM phase-mask preview",
        "Ideal mathematical target preview",
        "Conical axicon propagated preview",
        "Lab-realistic beam preview",
        "Through-sample preview",
        "Material proxy preview",
        "Parameter comparison mode",
        "Four-condition axicon phase-state comparison",
        "Save outputs, optional",
        "QA and caveats",
    ]
    for title in required:
        assert title in text


def test_quicklook_notebook_is_not_only_black_box_runner() -> None:
    text = _notebook_text()

    assert "run_slm_phase_preview" in text
    assert "run_ideal_beam_preview" in text
    assert "run_conical_axicon_preview" in text
    assert "run_lab_realistic_preview" in text
    assert "run_through_sample_preview" in text
    assert "run_material_proxy_preview" in text
    assert "compare_configs" in text
    assert "run_parameter_sweep_preview" in text
    assert text.count("run_quicklook_pipeline") <= 1


def test_quicklook_notebook_has_required_caveats_and_professional_names() -> None:
    text = _notebook_text()

    assert "display interpolation only; metrics computed from raw grid" in text
    assert "diagnostic convention" in text
    assert "visual_sanity_label" in text
    assert "first_order_sanity_label" in text
    assert "lab_realistic_blocked_reason" in text
    for term in PROHIBITED:
        assert term not in text
