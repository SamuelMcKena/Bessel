"""Compatibility shim for Publication_Study.vbb_study.publication.lab_realism."""

from __future__ import annotations

from Publication_Study.vbb_study.publication.lab_realism import (  # noqa: F401
    GENERATION_METHODS,
    HARDWARE_STATUS,
    LAB_REALISM_COLUMNS,
    LAB_REALISM_SCHEMA_VERSION,
    MODEL_LEVELS,
    PLANE_LABELS,
    annotate_lab_realism_row,
    ordered_lab_realism_frame,
    with_lab_realism_metadata,
)

__all__ = [
    "GENERATION_METHODS",
    "HARDWARE_STATUS",
    "LAB_REALISM_COLUMNS",
    "LAB_REALISM_SCHEMA_VERSION",
    "MODEL_LEVELS",
    "PLANE_LABELS",
    "annotate_lab_realism_row",
    "ordered_lab_realism_frame",
    "with_lab_realism_metadata",
]
