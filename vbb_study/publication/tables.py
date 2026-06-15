"""Compatibility shim — real source is Publication_Study/vbb_study/publication/tables.py."""

from __future__ import annotations

from Publication_Study.vbb_study.publication.tables import (  # noqa: F401
    SCALAR_COLUMN_DESCRIPTIONS,
    SCALAR_OUTPUT_SCHEMA_VERSION,
    SCALAR_SUMMARY_COLUMNS,
    annotate_scalar_row,
    ordered_row,
    propagation_power_label,
)

__all__ = [
    "SCALAR_COLUMN_DESCRIPTIONS",
    "SCALAR_OUTPUT_SCHEMA_VERSION",
    "SCALAR_SUMMARY_COLUMNS",
    "annotate_scalar_row",
    "ordered_row",
    "propagation_power_label",
]
