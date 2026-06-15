from __future__ import annotations

from pathlib import Path


def test_vector_public_modules_import():
    import bessel_twin_core as bt
    from vbb_study import vbb_vector
    from vbb_study.equations import vector_jones
    from vbb_study.publication import vector as vector_schema

    assert bt.default_config("fast") is not None
    assert hasattr(vbb_vector, "build_actual_lab_vector_case")
    assert hasattr(vector_jones, "stokes_from_linear_components")
    assert vector_schema.VECTOR_OUTPUT_SCHEMA_VERSION == "1.0.0"


def test_vector_notebooks_exist():
    root = Path(__file__).parent.parent / "Publication_Study" / "notebooks" / "vector"

    assert (root / "01_vector_beam_theory_atlas.ipynb").exists()
    assert (root / "02_vector_ideal_vs_lab_case1.ipynb").exists()
    assert (root / "03_vector_hardware_routes.ipynb").exists()
