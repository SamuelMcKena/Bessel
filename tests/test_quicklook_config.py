from __future__ import annotations

from vbb_study.publication import quicklook


def test_quicklook_config_file_exists_and_modes_are_valid() -> None:
    path = quicklook.default_config_path()
    cfg = quicklook.load_config(path)

    assert path.exists()
    assert path.as_posix().endswith("Publication_Study/config/quicklook_config.json")
    assert "Publication_Study/Publication_Study" not in path.as_posix()
    assert cfg.computational_mode in quicklook.ALLOWED_COMPUTATIONAL_MODES
    cfg.validate()


def test_nested_duplicate_quicklook_config_path_is_not_used() -> None:
    nested = quicklook.default_config_path().parents[1] / "Publication_Study" / "config" / "quicklook_config.json"

    assert not nested.exists()


def test_quicklook_toggles_exist() -> None:
    cfg = quicklook.default_config()

    toggles = [
        "vortex_phase_on",
        "include_blaze",
        "include_quantization",
        "include_fill_factor",
        "include_active_aperture",
        "include_first_order_isolation",
        "correct_interface",
        "display_interpolation",
        "run_four_condition_phase_comparison",
        "enable_parameter_delta_comparison",
        "save_outputs",
        "display_interpolation_only",
        "crop_to_feature",
        "auto_center_crop",
        "run_four_condition_lab_realistic_if_sane",
    ]
    for name in toggles:
        assert isinstance(getattr(cfg, name), bool)


def test_quicklook_default_visual_preset_is_not_old_coarse_failure_mode() -> None:
    cfg = quicklook.default_quicklook_config()

    assert cfg.computational_mode == "balanced"
    assert cfg.grid_size >= 384
    assert cfg.axial_points >= 41
    assert cfg.four_condition_phase_axial_points >= 31
    assert cfg.blaze_period_px <= 20
    assert cfg.plot_interpolation == "nearest"
    assert cfg.first_order_filter_radius_lpmm == 2.5


def test_four_condition_phase_presets_define_no_vortex_and_vortex_cases() -> None:
    presets = quicklook.FOUR_CONDITION_PHASE_COMPARISON_PRESETS
    case_ids = {preset["case_id"] for preset in presets}

    assert len(presets) == 4
    assert "no_vortex_standard_axicon" in case_ids
    assert "no_vortex_flattened_pre_axicon" in case_ids
    assert "vortex_standard_axicon" in case_ids
    assert "vortex_flattened_pre_axicon" in case_ids
    assert any(not preset["vortex_phase_on"] for preset in presets)
    assert any(preset["vortex_phase_on"] for preset in presets)
    assert any(preset["flatten_pre_axicon_phase"] for preset in presets)
    assert quicklook.FLATTENED_PHASE_CONVENTION
