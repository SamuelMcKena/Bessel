"""Compatibility shim — real source is Publication_Study/vbb_study/equations/.

All imports of ``vbb_study.equations`` from the repository root are forwarded
to the authoritative package inside ``Publication_Study``.  This shim exists
because the root-level ``vbb_study/`` is itself a compatibility package; it
does not own a real ``equations/`` subpackage.
"""

from __future__ import annotations

from Publication_Study.vbb_study.equations import (  # noqa: F401
    capsule_geometry,
    holography,
    interface,
    materials,
    objective_pupil,
    polygonal,
    propagation,
    scalar_bessel,
    vector_jones,
)

__all__ = [
    "capsule_geometry",
    "holography",
    "interface",
    "materials",
    "objective_pupil",
    "polygonal",
    "propagation",
    "scalar_bessel",
    "vector_jones",
]
