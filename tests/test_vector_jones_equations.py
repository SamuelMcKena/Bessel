from __future__ import annotations

import numpy as np

from vbb_study.equations import vector_jones


def _xy_grid():
    axis = np.linspace(-1.0, 1.0, 9)
    return np.meshgrid(axis, axis, indexing="xy")


def test_radial_and_azimuthal_basis_are_pointwise_orthogonal():
    X, Y = _xy_grid()
    rx, ry = vector_jones.radial_basis_from_xy(X, Y)
    ax, ay = vector_jones.azimuthal_basis_from_xy(X, Y)
    R = np.hypot(X, Y)
    dot = rx * ax + ry * ay

    assert np.max(np.abs(dot[R > 0.0])) < 1.0e-12


def test_radial_azimuthal_centre_singularity_is_explicit_zero():
    X, Y = _xy_grid()
    centre = (X.shape[0] // 2, X.shape[1] // 2)

    rx, ry = vector_jones.radial_basis_from_xy(X, Y)
    ax, ay = vector_jones.azimuthal_basis_from_xy(X, Y)

    assert rx[centre] == 0.0
    assert ry[centre] == 0.0
    assert ax[centre] == 0.0
    assert ay[centre] == 0.0


def test_intensity_is_non_negative_and_s0_matches_vector_intensity():
    X, Y = _xy_grid()
    envelope = np.exp(-(X**2 + Y**2))
    Ex, Ey = vector_jones.cylindrical_vector_field(envelope, X, Y, mode="radial")
    stokes = vector_jones.stokes_from_linear_components(Ex, Ey)

    assert np.all(stokes["S0"] >= 0.0)
    assert np.allclose(stokes["S0"], vector_jones.vector_intensity(Ex, Ey))


def test_normalized_stokes_are_finite_where_s0_is_positive():
    X, Y = _xy_grid()
    envelope = np.exp(-(X**2 + Y**2))
    Ex, Ey = vector_jones.cylindrical_vector_field(envelope, X, Y, mode="azimuthal")
    stokes = vector_jones.stokes_from_linear_components(Ex, Ey)
    norm = vector_jones.normalized_stokes(stokes)
    mask = stokes["S0"] > 0.0

    for key in ("s1", "s2", "s3"):
        assert np.isfinite(norm[key][mask]).all()
        assert np.nanmax(np.abs(norm[key][mask])) <= 1.0 + 1.0e-12


def test_s3_sign_convention_is_documented_in_docstring():
    doc = vector_jones.stokes_from_linear_components.__doc__ or ""

    assert "S3" in doc
    assert "-2 Im" in doc
