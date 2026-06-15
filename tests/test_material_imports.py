from __future__ import annotations

from pathlib import Path


def test_material_public_modules_import():
    import bessel_twin_core as bt
    from vbb_study import vbb_materials, vbb_materials_study
    from vbb_study.equations import materials as material_eq
    from vbb_study.publication import materials as material_schema

    assert bt.default_config("fast") is not None
    assert hasattr(vbb_materials, "build_shortlist_design_table")
    assert hasattr(vbb_materials_study, "above_threshold_mask_rz")
    assert hasattr(material_eq, "fluence_from_intensity_J_cm2")
    assert material_schema.MATERIAL_OUTPUT_SCHEMA_VERSION == "1.0.0"


def test_material_notebooks_exist():
    root = Path(__file__).parent.parent / "Publication_Study" / "notebooks" / "materials"

    assert (root / "01_material_proxy_fluence_and_thresholds.ipynb").exists()
    assert (root / "02_material_calibration_template.ipynb").exists()
    assert (root / "03_application_design_tables.ipynb").exists()
