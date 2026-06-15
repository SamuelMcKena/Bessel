from __future__ import annotations

from pathlib import Path


def test_capsule_public_modules_import():
    import bessel_twin_core as bt
    from vbb_study import vbb_capsule
    from vbb_study.equations import capsule_geometry
    from vbb_study.publication import capsule as capsule_schema

    assert bt.default_config("fast") is not None
    assert hasattr(vbb_capsule, "capsule_summary_from_cases")
    assert hasattr(capsule_geometry, "capsule_mask_2d")
    assert capsule_schema.CAPSULE_OUTPUT_SCHEMA_VERSION == "1.0.0"


def test_capsule_notebook_exists():
    path = (
        Path(__file__).parent.parent
        / "Publication_Study"
        / "notebooks"
        / "advanced"
        / "01_capsule_weld_feature_design.ipynb"
    )

    assert path.exists()
