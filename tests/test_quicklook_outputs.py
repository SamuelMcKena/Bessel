from __future__ import annotations

import json

import pandas as pd

from vbb_study.publication import figure_registry, quicklook


def test_quicklook_output_writer_creates_metadata_outputs(tmp_path) -> None:
    cfg = quicklook.QuicklookConfig(
        grid_size=128,
        axial_points=3,
        four_condition_phase_axial_points=3,
        run_four_condition_phase_comparison=False,
    )

    result = quicklook.write_quicklook_outputs(config=cfg, output_root=tmp_path)

    assert result["metric_summary_csv"].exists()
    assert result["config_json"].exists()
    assert result["figures"]
    assert result["figures"][0].exists()

    frame = pd.read_csv(result["metric_summary_csv"])
    required = {
        "run_id",
        "generated_at_utc",
        "source_schema_version",
        "computational_mode",
        "parameter_metadata_json",
        "caveats",
        "final_export_allowed",
        "registry_status",
    }
    assert required <= set(frame.columns)
    assert not frame["final_export_allowed"].any()
    assert frame["source_schema_version"].eq(quicklook.QUICKLOOK_SCHEMA_VERSION).all()

    payload = json.loads(result["config_json"].read_text(encoding="utf-8"))
    for key in ["run_id", "generated_at_utc", "source_schema_version", "computational_mode", "parameter_metadata", "caveats"]:
        assert key in payload


def test_quicklook_outputs_are_not_final_export_allowed_by_default() -> None:
    paths = [
        "Publication_Study/outputs/csv/quicklook/quicklook_metric_summary.csv",
        "Publication_Study/outputs/json/quicklook/quicklook_config.json",
        "Publication_Study/outputs/figures/quicklook/four_condition_phase_comparison_phase_masks.png",
    ]

    for path in paths:
        item = figure_registry.classify_path(path)
        assert item.status == "diagnostic_allowed"
        assert item.final_export_allowed is False
