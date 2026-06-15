"""Compatibility shim — real source is Publication_Study/vbb_study/publication/.

All imports of ``vbb_study.publication`` from the repository root are forwarded
to the authoritative subpackage inside ``Publication_Study``.
"""

from __future__ import annotations

from Publication_Study.vbb_study.publication import (  # noqa: F401
    advanced,
    capsule,
    captions,
    figure_registry,
    lab_realism,
    materials,
    tables,
    vector,
    visuals,
    quicklook,
)
from Publication_Study.vbb_study.publication.tables import (  # noqa: F401
    SCALAR_COLUMN_DESCRIPTIONS,
    SCALAR_OUTPUT_SCHEMA_VERSION,
    SCALAR_SUMMARY_COLUMNS,
    annotate_scalar_row,
    ordered_row,
    propagation_power_label,
)

__all__ = [
    "capsule",
    "captions",
    "advanced",
    "figure_registry",
    "lab_realism",
    "materials",
    "quicklook",
    "tables",
    "vector",
    "visuals",
    "SCALAR_COLUMN_DESCRIPTIONS",
    "SCALAR_OUTPUT_SCHEMA_VERSION",
    "SCALAR_SUMMARY_COLUMNS",
    "annotate_scalar_row",
    "ordered_row",
    "propagation_power_label",
]
