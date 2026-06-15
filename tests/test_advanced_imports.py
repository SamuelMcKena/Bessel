from __future__ import annotations

from pathlib import Path


def test_advanced_public_modules_import():
    from vbb_study.equations import polygonal
    from vbb_study.publication import advanced
    from vbb_study.studies import discrete_nfold_cases, polygonal_cases

    assert advanced.ADVANCED_BEAM_OUTPUT_SCHEMA_VERSION == "1.0.0"
    assert hasattr(polygonal, "polygonal_target_mask")
    assert polygonal_cases.polygonal_stage8_cases()
    assert discrete_nfold_cases.discrete_nfold_stage8_cases()


def test_advanced_notebooks_exist():
    root = Path(__file__).parent.parent / "Publication_Study" / "notebooks" / "advanced"

    assert (root / "02_hexagonal_polygonal_beams.ipynb").exists()
    assert (root / "03_discrete_nfold_beams.ipynb").exists()
