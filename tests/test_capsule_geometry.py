from __future__ import annotations

import math

import numpy as np

from vbb_study.equations import capsule_geometry


def test_capsule_area_is_positive():
    assert capsule_geometry.capsule_area_um2(width_um=4.0, length_um=20.0) > 0.0


def test_capsule_aspect_ratio_increases_with_length():
    short = capsule_geometry.capsule_aspect_ratio(width_um=4.0, length_um=10.0)
    long = capsule_geometry.capsule_aspect_ratio(width_um=4.0, length_um=20.0)

    assert long > short


def test_overlap_score_is_one_for_identical_masks():
    mask = np.array([[True, False], [True, True]])

    assert capsule_geometry.overlap_score(mask, mask) == 1.0


def test_overlap_score_is_bounded():
    a = np.array([[True, False], [False, True]])
    b = np.array([[True, True], [False, False]])
    score = capsule_geometry.overlap_score(a, b)

    assert 0.0 <= score <= 1.0


def test_equivalent_dimensions_are_finite_for_non_empty_mask():
    x = np.linspace(-3.0, 3.0, 7)
    z = np.linspace(0.0, 10.0, 11)
    mask = capsule_geometry.capsule_mask_2d(x, z, width_um=4.0, length_um=8.0, center_z_um=5.0)
    dims = capsule_geometry.width_length_from_mask(mask, x, z)

    assert dims["width_um"] > 0.0
    assert dims["length_um"] > 0.0
    assert math.isfinite(dims["area_um2"])


def test_empty_masks_are_handled_explicitly():
    x = np.linspace(-1.0, 1.0, 3)
    z = np.linspace(0.0, 2.0, 3)
    mask = np.zeros((3, 3), dtype=bool)

    assert capsule_geometry.width_length_from_mask(mask, x, z) == {
        "width_um": 0.0,
        "length_um": 0.0,
        "area_um2": 0.0,
    }
    assert capsule_geometry.edge_uniformity_score(mask, x, z) == 0.0
    assert capsule_geometry.accepted_depth_from_xz_proxy(mask, z) == 0.0


def test_accepted_depth_is_non_negative():
    x = np.linspace(-2.0, 2.0, 5)
    z = np.linspace(0.0, 10.0, 6)
    mask = np.zeros((len(x), len(z)), dtype=bool)
    mask[2, 1:4] = True

    assert capsule_geometry.accepted_depth_from_xz_proxy(mask, z) >= 0.0
