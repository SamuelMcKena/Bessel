from __future__ import annotations


def test_lab_realism_public_modules_import():
    import bessel_twin_core as bt
    from vbb_study import vbb_axicon, vbb_sample_study, vbb_studies
    from vbb_study.equations import interface, objective_pupil
    from vbb_study.publication import lab_realism

    assert bt.default_config("fast") is not None
    assert vbb_axicon.axicon_stage("holographic").__class__.__name__ == "HolographicAxicon"
    assert vbb_axicon.axicon_stage("physical").__class__.__name__ == "PhysicalAxicon"
    assert hasattr(vbb_sample_study, "run_through_sample")
    assert hasattr(vbb_studies, "run_full_source_to_sample")
    assert hasattr(interface, "snell_cone_angle_rad")
    assert hasattr(objective_pupil, "first_order_filter_inner_radius_m")
    assert lab_realism.LAB_REALISM_SCHEMA_VERSION


def test_lab_realism_schema_accepts_required_phase8_terms():
    from vbb_study.publication import lab_realism

    row = lab_realism.annotate_lab_realism_row(
        {"case_id": "schema_smoke", "propagation_power_drift_fraction": 0.01},
        generation_method="holographic_axicon",
        model_level="hardware_route",
        hardware_status="current_lab_realizable",
        plane_label="slm_plane",
        coordinate_frame="slm_device_xy_mm",
        run_id="phase8_test",
    )

    assert row["run_id"] == "phase8_test"
    assert row["source_schema_version"] == lab_realism.LAB_REALISM_SCHEMA_VERSION
    assert row["generation_method"] == "holographic_axicon"
    assert row["model_level"] == "hardware_route"
    assert row["hardware_status"] == "current_lab_realizable"
    assert row["plane_label"] == "slm_plane"
    assert row["coordinate_frame"] == "slm_device_xy_mm"
    assert row["propagation_power_label"] == "pass"
