from __future__ import annotations

import math

import numpy as np

from vbb_study.equations import polygonal


def _grid(n: int = 96):
    x = np.linspace(-2.0, 2.0, n)
    X, Y = np.meshgrid(x, x, indexing="xy")
    return np.hypot(X, Y), np.arctan2(Y, X)


def test_regular_polygon_geometry_sanity():
    vertices = polygonal.regular_polygon_vertices(1.0, 6)

    assert vertices.shape == (6, 2)
    radii = np.hypot(vertices[:, 0], vertices[:, 1])
    assert np.allclose(radii, radii[0])
    assert math.isclose(radii[0], 1.0 / math.cos(math.pi / 6.0))


def test_hexagon_has_sixfold_symmetry():
    R, Phi = _grid()
    mask = polygonal.polygonal_target_mask(R, Phi, flat_radius_m=1.0, N=6)
    score = polygonal.symmetry_order_score(mask.astype(float), N=6, Phi_rad=Phi, R_m=R, r_outer_m=1.4)

    assert score > 0.05


def test_symmetry_score_is_higher_for_matching_order_than_mismatched_order():
    R, Phi = _grid()
    intensity = np.abs(polygonal.discrete_nfold_field(R, Phi, kr_m_inv=8.0, N=6)) ** 2
    score_6 = polygonal.symmetry_order_score(intensity, N=6, Phi_rad=Phi, R_m=R, r_inner_m=0.2, r_outer_m=2.0)
    score_5 = polygonal.symmetry_order_score(intensity, N=5, Phi_rad=Phi, R_m=R, r_inner_m=0.2, r_outer_m=2.0)

    assert score_6 > score_5


def test_outline_fidelity_is_one_for_identical_masks():
    R, Phi = _grid()
    mask = polygonal.polygonal_target_mask(R, Phi, flat_radius_m=1.0, N=6, hollow=True, line_width_m=0.1)

    assert polygonal.outline_fidelity_score(mask, mask) == 1.0


def test_edge_uniformity_is_finite():
    values = np.array([1.0, 0.9, 1.1, 1.0])

    assert np.isfinite(polygonal.edge_uniformity_score(values))


def test_core_suppression_score_behaves_sensibly():
    R, _Phi = _grid()
    dark_core = np.ones_like(R)
    dark_core[R < 0.25] = 0.0
    bright_core = np.ones_like(R)

    assert polygonal.core_suppression_score(dark_core, R, core_radius_m=0.25) > 0.9
    assert polygonal.core_suppression_score(bright_core, R, core_radius_m=0.25) < 0.1


def test_accepted_depth_is_non_negative():
    result = polygonal.accepted_depth_from_metric_stack(np.linspace(0.0, 10.0e-6, 6), [False, True, True, False, True, False])

    assert result["accepted_depth_um"] >= 0.0
    assert result["accepted_plane_count"] == 3
