from __future__ import annotations

"""PHAROS + SLM Bessel/vortex-Bessel lab digital-twin helpers.

This module is intentionally practical rather than over-abstracted. It provides:

- PHAROS/SLM lab constants and target-design estimates.
- SLM hologram generation: axicon + vortex + blaze + Zernike terms.
- Device realism: pixel pitch, active aperture, quantisation, fill factor proxy.
- First-order Fourier-plane isolation for a blaze-separated SLM order.
- Two-scale modelling: SLM-plane preview and high-resolution sample-plane propagation.
- Absolute fluence scaling and threshold-style material modification proxies.
- Export helpers for SLM PNG phase masks and metadata JSON.

The material proxy is not a validated nonlinear fused-silica model. It is designed
for lab planning, parameter screening, and creating a clean bridge between optical
simulations and microscope observations.
"""

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple
import json
import math

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.special import jnp_zeros

try:
    from PIL import Image
except Exception:  # pragma: no cover
    Image = None

# Units
m = 1.0
cm = 1e-2
mm = 1e-3
um = 1e-6
nm = 1e-9
fs = 1e-15
ps = 1e-12
kHz = 1e3
uJ = 1e-6

TWOPI = 2.0 * np.pi


# -----------------------------------------------------------------------------
# Dataclasses
# -----------------------------------------------------------------------------

@dataclass
class LaserConfig:
    name: str = "PHAROS PH2"
    wavelength_m: float = 1029.0 * nm
    max_average_power_W: float = 10.0
    pulse_duration_s: float = 260.0 * fs
    max_pulse_energy_J: float = 400.0 * uJ
    rep_rate_Hz: float = 100.0 * kHz
    input_pulse_energy_J: float = 10.0 * uJ
    beam_diameter_m: float = 4.0 * mm  # assumed 1/e^2 diameter unless corrected by calibration
    beam_diameter_definition: str = "assumed 1/e^2 diameter"
    divergence_x_mrad: float = 0.35
    divergence_y_mrad: float = 0.33

    @property
    def k0(self) -> float:
        return TWOPI / self.wavelength_m

    @property
    def beam_radius_m(self) -> float:
        return 0.5 * self.beam_diameter_m

    @property
    def average_power_from_settings_W(self) -> float:
        return self.input_pulse_energy_J * self.rep_rate_Hz


@dataclass
class SLMConfig:
    name: str = "phase-only LCoS SLM"
    resolution_x: int = 1920
    resolution_y: int = 1080
    pixel_pitch_m: float = 8.0 * um
    phase_bits: int = 8
    fill_factor: float = 0.93
    active_width_m: float = 1920 * 8.0 * um
    active_height_m: float = 1080 * 8.0 * um
    blaze_period_px: int = 20
    first_order: int = +1
    phase_wrap: float = TWOPI
    flip_x: bool = False
    flip_y: bool = False
    rotate_180: bool = False
    invert_gray: bool = False

    @property
    def blaze_period_m(self) -> float:
        return self.blaze_period_px * self.pixel_pitch_m

    @property
    def carrier_cpm(self) -> float:
        return self.first_order / self.blaze_period_m

    @property
    def carrier_lpmm(self) -> float:
        return self.carrier_cpm / 1e3

    def first_order_angle_rad(self, wavelength_m: float) -> float:
        # Small-angle grating equation: sin(theta) ~= lambda / period.
        return math.asin(max(-1.0, min(1.0, wavelength_m / self.blaze_period_m)))

    def fourier_order_displacement_m(self, wavelength_m: float, focal_length_m: float) -> float:
        return focal_length_m * math.tan(self.first_order_angle_rad(wavelength_m))


@dataclass
class ZernikeConfig:
    # Coefficients are phase amplitudes in waves over the selected pupil radius.
    piston_waves: float = 0.0
    tip_x_waves: float = 0.0
    tilt_y_waves: float = 0.0
    defocus_waves: float = 0.0
    astig_0_waves: float = 0.0
    astig_45_waves: float = 0.0
    coma_x_waves: float = 0.0
    coma_y_waves: float = 0.0
    spherical_waves: float = 0.0


@dataclass
class BeamDesign:
    ell: int = 0
    target_core_diameter_m: float = 3.0 * um
    target_bessel_length_m: float = 150.0 * um
    n_axicon: float = 1.5
    n_medium: float = 1.0
    kr_sample_m_inv: float = 0.0
    kr_slm_m_inv: float = 0.0
    magnification_to_sample: float = 1.0
    gamma_slm_deg: float = 0.0
    w0_sample_m: float = 0.0
    equivalent_l0_first_zero_diameter_m: float = 0.0
    vortex_main_ring_radius_m: float = 0.0


@dataclass
class SimGridConfig:
    N: int = 1024
    dx_m: float = 0.5 * um
    label: str = "sample-fast"

    @property
    def window_m(self) -> float:
        return self.N * self.dx_m

    @property
    def half_width_m(self) -> float:
        return 0.5 * self.window_m


@dataclass
class EnergyBudget:
    pulse_energy_in_J: float = 10.0 * uJ
    pre_slm_transmission: float = 1.0
    slm_reflectivity: float = 0.75
    first_order_efficiency: float = 0.45
    relay_transmission: float = 0.90
    focusing_transmission: float = 0.90
    sample_surface_transmission: float = 0.96
    user_extra_transmission: float = 1.0

    @property
    def total_transmission_without_first_order(self) -> float:
        return float(
            self.pre_slm_transmission
            * self.slm_reflectivity
            * self.relay_transmission
            * self.focusing_transmission
            * self.sample_surface_transmission
            * self.user_extra_transmission
        )

    @property
    def total_transmission(self) -> float:
        return self.total_transmission_without_first_order * self.first_order_efficiency

    @property
    def pulse_energy_at_sample_J(self) -> float:
        return self.pulse_energy_in_J * self.total_transmission


@dataclass
class MaterialConfig:
    name: str = "fused silica / glass proxy"
    single_pulse_threshold_J_cm2: float = 2.0
    incubation_exponent: float = 0.84
    threshold_fraction_for_plot: float = 1.0
    side_lobe_exclusion_radius_factor: float = 1.6
    static_or_scan: str = "static"  # static | scan
    n_static_pulses: int = 1
    scan_speed_m_s: float = 10.0 * mm
    feature_width_m: float = 3.0 * um

    def effective_pulses(self, rep_rate_Hz: float) -> float:
        if self.static_or_scan.lower().strip() == "scan":
            return max(1.0, rep_rate_Hz * self.feature_width_m / max(self.scan_speed_m_s, 1e-30))
        return max(1.0, float(self.n_static_pulses))

    def incubated_threshold_J_cm2(self, n_pulses: float) -> float:
        # Standard planning proxy: F_th(N) = F_th(1) * N^(S - 1), S < 1 lowers threshold.
        return self.single_pulse_threshold_J_cm2 * (max(n_pulses, 1.0) ** (self.incubation_exponent - 1.0))


@dataclass
class LabConfig:
    laser: LaserConfig = field(default_factory=LaserConfig)
    slm: SLMConfig = field(default_factory=SLMConfig)
    zernike: ZernikeConfig = field(default_factory=ZernikeConfig)
    energy: EnergyBudget = field(default_factory=EnergyBudget)
    material: MaterialConfig = field(default_factory=MaterialConfig)
    fourier_lens_f_m: float = 200.0 * mm
    first_order_filter_radius_lpmm: float = 8.0
    recenter_first_order: bool = True


# -----------------------------------------------------------------------------
# Grid, phase, and propagation utilities
# -----------------------------------------------------------------------------

def make_xy_grid(N: int, dx_m: float) -> Dict[str, np.ndarray]:
    x = (np.arange(N) - N // 2) * dx_m
    X, Y = np.meshgrid(x, x, indexing="xy")
    R = np.hypot(X, Y)
    PHI = np.arctan2(Y, X)
    fx = np.fft.fftshift(np.fft.fftfreq(N, d=dx_m))
    FX, FY = np.meshgrid(fx, fx, indexing="xy")
    return {"N": N, "dx": dx_m, "x": x, "X": X, "Y": Y, "R": R, "PHI": PHI, "FX": FX, "FY": FY}


def gaussian_amplitude(R: np.ndarray, w0_m: float) -> np.ndarray:
    return np.exp(-(R ** 2) / (w0_m ** 2))


def phase_wrap(phi: np.ndarray) -> np.ndarray:
    return np.mod(phi, TWOPI)


def quantize_phase(phi: np.ndarray, bits: int) -> np.ndarray:
    levels = 2 ** int(bits)
    wrapped = phase_wrap(phi)
    index = np.floor(wrapped / TWOPI * levels + 0.5).astype(np.int64) % levels
    return index.astype(float) * TWOPI / float(levels)


def zernike_phase(X: np.ndarray, Y: np.ndarray, pupil_radius_m: float, coeffs: ZernikeConfig) -> np.ndarray:
    if pupil_radius_m <= 0:
        return np.zeros_like(X, dtype=float)
    rho = np.hypot(X, Y) / pupil_radius_m
    theta = np.arctan2(Y, X)
    mask = rho <= 1.0
    r = np.where(mask, rho, 0.0)

    # Noll-like low-order shapes, normalized for practical control rather than orthonormal fitting.
    Z = np.zeros_like(X, dtype=float)
    Z += coeffs.piston_waves
    Z += coeffs.tip_x_waves * (2.0 * r * np.cos(theta))
    Z += coeffs.tilt_y_waves * (2.0 * r * np.sin(theta))
    Z += coeffs.defocus_waves * (2.0 * r**2 - 1.0)
    Z += coeffs.astig_0_waves * (r**2 * np.cos(2.0 * theta))
    Z += coeffs.astig_45_waves * (r**2 * np.sin(2.0 * theta))
    Z += coeffs.coma_x_waves * ((3.0 * r**3 - 2.0 * r) * np.cos(theta))
    Z += coeffs.coma_y_waves * ((3.0 * r**3 - 2.0 * r) * np.sin(theta))
    Z += coeffs.spherical_waves * (6.0 * r**4 - 6.0 * r**2 + 1.0)
    return TWOPI * np.where(mask, Z, 0.0)


def compute_design_from_targets(
    laser: LaserConfig,
    ell: int = 0,
    target_core_diameter_m: float = 3.0 * um,
    target_bessel_length_m: float = 150.0 * um,
    n_axicon: float = 1.5,
    n_medium: float = 1.0,
    beam_radius_on_slm_m: Optional[float] = None,
) -> BeamDesign:
    """Estimate the SLM cone strength and relay magnification from target sample features.

    The target_core_diameter_m is interpreted as the first-zero diameter of an
    equivalent l=0 Bessel core: D_0 ~= 2 * 2.405 / kr_sample.

    For vortex beams (ell != 0), the same kr is used and the main-ring radius is
    reported from the first zero of J'_ell. The physical structure will be annular,
    so do not interpret `target_core_diameter_m` as a bright central spot for ell>0.
    """
    k = laser.k0 * n_medium
    w_slm = laser.beam_radius_m if beam_radius_on_slm_m is None else float(beam_radius_on_slm_m)
    D = float(target_core_diameter_m)
    L = float(target_bessel_length_m)

    kr_sample = 2.0 * 2.405 / max(D, 1e-30)
    M = L * kr_sample / max(w_slm * k, 1e-30)
    M = float(M)
    kr_slm = M * kr_sample
    gamma = math.atan(kr_slm / max(laser.k0 * (n_axicon - n_medium), 1e-30))
    w0_sample = M * w_slm

    if abs(int(ell)) == 0:
        ring_r = 0.0
    else:
        ring_r = float(jnp_zeros(abs(int(ell)), 1)[0] / kr_sample)

    return BeamDesign(
        ell=int(ell),
        target_core_diameter_m=D,
        target_bessel_length_m=L,
        n_axicon=float(n_axicon),
        n_medium=float(n_medium),
        kr_sample_m_inv=float(kr_sample),
        kr_slm_m_inv=float(kr_slm),
        magnification_to_sample=M,
        gamma_slm_deg=math.degrees(gamma),
        w0_sample_m=float(w0_sample),
        equivalent_l0_first_zero_diameter_m=float(D),
        vortex_main_ring_radius_m=float(ring_r),
    )


def sampling_zmax_m(N: int, dx_m: float, wavelength_m: float) -> float:
    """Meeting-note style ASM propagation-distance estimate z_max ~= N dx^2 / lambda."""
    return int(N) * float(dx_m) ** 2 / float(wavelength_m)


def sampling_table(wavelengths_m: Sequence[float], pitches_m: Sequence[float], N: int = 1024) -> pd.DataFrame:
    rows = []
    for lam in wavelengths_m:
        row = {"wavelength_nm": lam / nm}
        for dx in pitches_m:
            row[f"dx_{dx / um:g}_um"] = sampling_zmax_m(N, dx, lam) / mm
        rows.append(row)
    return pd.DataFrame(rows)


def build_phase_map(
    grid: Dict[str, np.ndarray],
    design: BeamDesign,
    slm: SLMConfig,
    zernike: Optional[ZernikeConfig] = None,
    pupil_radius_m: Optional[float] = None,
    include_blaze: bool = True,
    include_zernike: bool = True,
    quantize: bool = True,
) -> Dict[str, np.ndarray]:
    X, Y, R, PHI = grid["X"], grid["Y"], grid["R"], grid["PHI"]
    phase_axicon = -design.kr_slm_m_inv * R
    phase_vortex = design.ell * PHI
    phase_blaze = TWOPI * slm.carrier_cpm * X if include_blaze else 0.0
    if zernike is None:
        zernike = ZernikeConfig()
    if pupil_radius_m is None:
        pupil_radius_m = max(1e-30, 0.5 * np.nanmax([np.ptp(X), np.ptp(Y)]))
    phase_zern = zernike_phase(X, Y, pupil_radius_m, zernike) if include_zernike else 0.0
    phase = phase_axicon + phase_vortex + phase_blaze + phase_zern
    wrapped = phase_wrap(phase)
    if quantize and slm.phase_bits is not None:
        wrapped = quantize_phase(wrapped, slm.phase_bits)
    return {
        "phase": wrapped,
        "phase_axicon": phase_wrap(phase_axicon),
        "phase_vortex": phase_wrap(phase_vortex),
        "phase_blaze": phase_wrap(phase_blaze) if include_blaze else np.zeros_like(X),
        "phase_zernike": phase_wrap(phase_zern) if include_zernike else np.zeros_like(X),
    }


def active_aperture(grid: Dict[str, np.ndarray], slm: SLMConfig) -> np.ndarray:
    return ((np.abs(grid["X"]) <= 0.5 * slm.active_width_m) & (np.abs(grid["Y"]) <= 0.5 * slm.active_height_m)).astype(float)


def fill_factor_proxy(grid: Dict[str, np.ndarray], slm: SLMConfig) -> np.ndarray:
    # For lab-planning grids that do not resolve sub-micron dead zones, use amplitude sqrt(fill_factor).
    return np.sqrt(max(0.0, min(1.0, slm.fill_factor))) * np.ones((grid["N"], grid["N"]), dtype=float)


def build_slm_field(
    grid: Dict[str, np.ndarray],
    laser: LaserConfig,
    slm: SLMConfig,
    design: BeamDesign,
    zernike: Optional[ZernikeConfig] = None,
    include_blaze: bool = True,
) -> Dict[str, np.ndarray]:
    amp = gaussian_amplitude(grid["R"], laser.beam_radius_m)
    phase_parts = build_phase_map(grid, design, slm, zernike=zernike, pupil_radius_m=laser.beam_radius_m, include_blaze=include_blaze)
    A = active_aperture(grid, slm)
    F = fill_factor_proxy(grid, slm)
    U = amp * A * F * np.exp(1j * phase_parts["phase"])
    return {"U": U, "amplitude": amp, "aperture": A, "fill": F, **phase_parts}


def fft2c(U: np.ndarray) -> np.ndarray:
    return np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(U)))


def ifft2c(A: np.ndarray) -> np.ndarray:
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(A)))


def isolate_first_order(
    U: np.ndarray,
    grid: Dict[str, np.ndarray],
    slm: SLMConfig,
    filter_radius_lpmm: float = 8.0,
    recenter: bool = True,
) -> Dict[str, np.ndarray]:
    A = fft2c(U)
    FX, FY = grid["FX"], grid["FY"]
    fc = slm.carrier_cpm
    radius_cpm = float(filter_radius_lpmm) * 1e3
    order_mask = ((FX - fc) ** 2 + FY ** 2) <= radius_cpm ** 2
    A_selected = A * order_mask

    total_power_spec = float(np.sum(np.abs(A) ** 2)) + 1e-30
    selected_power_spec = float(np.sum(np.abs(A_selected) ** 2))
    selected_fraction = selected_power_spec / total_power_spec

    if recenter:
        fx = np.fft.fftshift(np.fft.fftfreq(int(grid["N"]), d=float(grid["dx"])))
        order_ix = int(np.argmin(np.abs(fx - fc)))
        center_ix = int(np.argmin(np.abs(fx)))
        shift_x = center_ix - order_ix
        A_for_ifft = np.roll(A_selected, shift=shift_x, axis=1)
    else:
        A_for_ifft = A_selected

    U_selected = ifft2c(A_for_ifft)
    return {
        "U_selected": U_selected,
        "A": A,
        "A_selected": A_selected,
        "order_mask": order_mask,
        "selected_fraction": selected_fraction,
        "carrier_cpm": fc,
        "filter_radius_cpm": radius_cpm,
    }


def angular_spectrum_propagate(
    U0: np.ndarray,
    grid: Dict[str, np.ndarray],
    wavelength_m: float,
    z_m: float,
    n_medium: float = 1.0,
    bandlimit: bool = True,
) -> np.ndarray:
    FX, FY = grid["FX"], grid["FY"]
    k = TWOPI * n_medium / wavelength_m
    kx = TWOPI * FX
    ky = TWOPI * FY
    kt2 = kx**2 + ky**2
    kz = np.sqrt(np.maximum(k**2 - kt2, 0.0)) + 1j * np.sqrt(np.maximum(kt2 - k**2, 0.0))
    H = np.exp(1j * kz * z_m)
    if bandlimit:
        # Simple transfer-function clipping based on meeting-note zmax logic.
        # This is intentionally conservative and complements the zmax warning table.
        zmax = sampling_zmax_m(int(grid["N"]), float(grid["dx"]), wavelength_m / n_medium)
        if abs(z_m) > zmax:
            scale = max(zmax / abs(z_m), 0.05)
            f_nyq = 0.5 / float(grid["dx"])
            H = H * ((np.abs(FX) <= f_nyq * scale) & (np.abs(FY) <= f_nyq * scale))
    return ifft2c(fft2c(U0) * H)


def build_sample_field(
    grid: Dict[str, np.ndarray],
    design: BeamDesign,
    laser: LaserConfig,
    include_vortex: bool = True,
) -> np.ndarray:
    amp = gaussian_amplitude(grid["R"], max(design.w0_sample_m, 1e-30))
    phase = -design.kr_sample_m_inv * grid["R"]
    if include_vortex:
        phase = phase + design.ell * grid["PHI"]
    return amp * np.exp(1j * phase)


def propagate_volume(
    U0: np.ndarray,
    grid: Dict[str, np.ndarray],
    wavelength_m: float,
    z_values_m: np.ndarray,
    n_medium: float = 1.0,
    bandlimit: bool = True,
) -> Dict[str, np.ndarray]:
    z_values_m = np.asarray(z_values_m, dtype=float)
    N = int(grid["N"])
    xz = np.zeros((N, len(z_values_m)), dtype=np.float32)
    onaxis = np.zeros(len(z_values_m), dtype=float)
    total_power = np.zeros(len(z_values_m), dtype=float)
    y0 = N // 2
    x0 = N // 2
    selected_planes: Dict[str, np.ndarray] = {}
    picks = {0: "start", len(z_values_m) // 2: "middle", len(z_values_m) - 1: "end"}
    for i, z in enumerate(z_values_m):
        U = angular_spectrum_propagate(U0, grid, wavelength_m, float(z), n_medium=n_medium, bandlimit=bandlimit)
        I = np.abs(U) ** 2
        xz[:, i] = I[y0, :].astype(np.float32)
        onaxis[i] = float(I[y0, x0])
        total_power[i] = float(np.sum(I) * grid["dx"] ** 2)
        if i in picks:
            selected_planes[picks[i]] = I.astype(np.float32)
    return {"z": z_values_m, "xz": xz, "onaxis": onaxis, "total_power": total_power, "planes": selected_planes}


# -----------------------------------------------------------------------------
# Fluence and material metrics
# -----------------------------------------------------------------------------

def fluence_from_intensity(I: np.ndarray, dx_m: float, pulse_energy_J: float) -> np.ndarray:
    denom = float(np.sum(np.maximum(I, 0.0)) * dx_m * dx_m) + 1e-30
    F_J_m2 = pulse_energy_J * np.maximum(I, 0.0) / denom
    return F_J_m2 / 1e4  # J/m^2 -> J/cm^2


def volume_fluence_from_xz(xz: np.ndarray, dx_m: float, pulse_energy_J: float) -> np.ndarray:
    # Scale each z-slice by its transverse x-line integral proxy. For the main XY metrics use full 2D planes.
    denom = np.sum(np.maximum(xz, 0.0), axis=0, keepdims=True) * dx_m + 1e-30
    # This line fluence is for comparing axial trends, not a full energy-conserving 3D map.
    return pulse_energy_J * np.maximum(xz, 0.0) / denom / 1e4


def modification_metrics(
    grid: Dict[str, np.ndarray],
    volume: Dict[str, np.ndarray],
    design: BeamDesign,
    laser: LaserConfig,
    energy: EnergyBudget,
    material: MaterialConfig,
) -> Dict[str, float]:
    x = grid["x"]
    z = volume["z"]
    dx = grid["dx"]
    pulse_E = energy.pulse_energy_at_sample_J
    n_pulses = material.effective_pulses(laser.rep_rate_Hz)
    threshold = material.incubated_threshold_J_cm2(n_pulses) * material.threshold_fraction_for_plot

    # Use line-scaled axial map for length/width proxies.
    F_xz = volume_fluence_from_xz(volume["xz"], dx, pulse_E)
    mask = F_xz >= threshold

    if np.any(mask):
        inds = np.argwhere(mask)
        ix_min, iz_min = inds.min(axis=0)
        ix_max, iz_max = inds.max(axis=0)
        length_um = (z[iz_max] - z[iz_min]) / um
        width_um = (x[ix_max] - x[ix_min]) / um
        area_um2 = float(np.count_nonzero(mask) * dx * (z[1] - z[0] if len(z) > 1 else 0.0) / (um**2))
    else:
        length_um = 0.0
        width_um = 0.0
        area_um2 = 0.0

    # Calculate full XY fluence at the middle plane for better peak/side-lobe metrics.
    midI = volume["planes"].get("middle")
    if midI is None:
        peak_F = float(np.nan)
        side_F = float(np.nan)
        core_F = float(np.nan)
    else:
        F_xy = fluence_from_intensity(midI, dx, pulse_E)
        peak_F = float(np.max(F_xy))
        if abs(design.ell) == 0:
            core_radius = 0.5 * design.equivalent_l0_first_zero_diameter_m
        else:
            core_radius = max(design.vortex_main_ring_radius_m, 0.5 * design.equivalent_l0_first_zero_diameter_m)
        core_mask = grid["R"] <= max(core_radius, dx)
        side_mask = grid["R"] >= material.side_lobe_exclusion_radius_factor * max(core_radius, dx)
        core_F = float(np.max(F_xy[core_mask])) if np.any(core_mask) else float(np.nan)
        side_F = float(np.max(F_xy[side_mask])) if np.any(side_mask) else float(np.nan)

    return {
        "pulse_energy_at_sample_uJ": pulse_E / uJ,
        "total_transmission": energy.total_transmission,
        "effective_pulses": float(n_pulses),
        "incubated_threshold_J_cm2": float(threshold),
        "peak_fluence_midplane_J_cm2": peak_F,
        "core_peak_fluence_midplane_J_cm2": core_F,
        "side_lobe_peak_fluence_midplane_J_cm2": side_F,
        "side_to_core_peak_ratio": side_F / (core_F + 1e-30),
        "predicted_threshold_length_um": float(length_um),
        "predicted_threshold_width_um": float(width_um),
        "thresholded_xz_area_um2": float(area_um2),
    }


# -----------------------------------------------------------------------------
# Plotting and export helpers
# -----------------------------------------------------------------------------

def extent_um(grid: Dict[str, np.ndarray]) -> List[float]:
    x = grid["x"] / um
    return [float(x[0]), float(x[-1]), float(x[0]), float(x[-1])]


def plot_phase_and_intensity(phase: np.ndarray, I: np.ndarray, grid: Dict[str, np.ndarray], lim_um: Optional[float] = None, title: str = "") -> None:
    if lim_um is None:
        lim_um = 0.5 * grid["N"] * grid["dx"] / um
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.6), constrained_layout=True)
    im0 = ax[0].imshow(phase, origin="lower", extent=extent_um(grid), cmap="twilight", vmin=0, vmax=TWOPI)
    ax[0].set_title("Wrapped phase [rad]")
    ax[0].set_xlim(-lim_um, lim_um); ax[0].set_ylim(-lim_um, lim_um)
    ax[0].set_xlabel("x [µm]"); ax[0].set_ylabel("y [µm]")
    fig.colorbar(im0, ax=ax[0], fraction=0.046)
    In = I / (np.max(I) + 1e-30)
    im1 = ax[1].imshow(In, origin="lower", extent=extent_um(grid), cmap="inferno", vmin=0, vmax=1)
    ax[1].set_title("Intensity / max")
    ax[1].set_xlim(-lim_um, lim_um); ax[1].set_ylim(-lim_um, lim_um)
    ax[1].set_xlabel("x [µm]"); ax[1].set_ylabel("y [µm]")
    fig.colorbar(im1, ax=ax[1], fraction=0.046)
    if title:
        fig.suptitle(title)
    plt.show()


def plot_order_selection(order: Dict[str, np.ndarray], grid: Dict[str, np.ndarray], lim_lpmm: float = 12.0) -> None:
    fx_lpmm = np.fft.fftshift(np.fft.fftfreq(int(grid["N"]), d=float(grid["dx"]))) / 1e3
    extent = [float(fx_lpmm[0]), float(fx_lpmm[-1]), float(fx_lpmm[0]), float(fx_lpmm[-1])]
    A = np.log10(np.abs(order["A"]) ** 2 + 1e-18)
    mask = order["order_mask"]
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.7), constrained_layout=True)
    im0 = ax[0].imshow(A, origin="lower", extent=extent, cmap="magma")
    ax[0].set_title("Fourier plane log intensity")
    ax[0].set_xlim(-lim_lpmm, lim_lpmm); ax[0].set_ylim(-lim_lpmm, lim_lpmm)
    ax[0].set_xlabel("fx [lines/mm]"); ax[0].set_ylabel("fy [lines/mm]")
    fig.colorbar(im0, ax=ax[0], fraction=0.046)
    ax[1].imshow(mask.astype(float), origin="lower", extent=extent, cmap="gray", vmin=0, vmax=1)
    ax[1].set_title(f"+1 order aperture\nselected power fraction ≈ {order['selected_fraction']:.3f}")
    ax[1].set_xlim(-lim_lpmm, lim_lpmm); ax[1].set_ylim(-lim_lpmm, lim_lpmm)
    ax[1].set_xlabel("fx [lines/mm]"); ax[1].set_ylabel("fy [lines/mm]")
    plt.show()


def plot_xz_volume(grid: Dict[str, np.ndarray], volume: Dict[str, np.ndarray], title: str = "Sample-plane propagation", lim_um: Optional[float] = None) -> None:
    x_um = grid["x"] / um
    z_um = volume["z"] / um
    XZ = volume["xz"]
    XZn = XZ / (np.max(XZ) + 1e-30)
    if lim_um is None:
        lim_um = min(80.0, float(np.max(np.abs(x_um))))
    i0 = int(np.searchsorted(x_um, -lim_um))
    i1 = int(np.searchsorted(x_um, lim_um))
    fig, ax = plt.subplots(figsize=(9.5, 5.5), constrained_layout=True)
    im = ax.imshow(XZn[i0:i1, :], origin="lower", aspect="auto", extent=[z_um[0], z_um[-1], x_um[i0], x_um[i1-1]], cmap="turbo", vmin=0, vmax=1)
    ax.set_xlabel("z [µm]"); ax.set_ylabel("x [µm]")
    ax.set_title(title)
    fig.colorbar(im, ax=ax, label="I/Imax")
    plt.show()


def plot_threshold_xz(grid: Dict[str, np.ndarray], volume: Dict[str, np.ndarray], energy: EnergyBudget, material: MaterialConfig, laser: LaserConfig, lim_um: Optional[float] = None) -> None:
    x_um = grid["x"] / um
    z_um = volume["z"] / um
    F_xz = volume_fluence_from_xz(volume["xz"], grid["dx"], energy.pulse_energy_at_sample_J)
    n = material.effective_pulses(laser.rep_rate_Hz)
    threshold = material.incubated_threshold_J_cm2(n)
    if lim_um is None:
        lim_um = min(80.0, float(np.max(np.abs(x_um))))
    i0 = int(np.searchsorted(x_um, -lim_um))
    i1 = int(np.searchsorted(x_um, lim_um))
    fig, ax = plt.subplots(figsize=(9.5, 5.5), constrained_layout=True)
    im = ax.imshow(F_xz[i0:i1, :], origin="lower", aspect="auto", extent=[z_um[0], z_um[-1], x_um[i0], x_um[i1-1]], cmap="inferno")
    ax.contour(z_um, x_um[i0:i1], F_xz[i0:i1, :], levels=[threshold], colors="cyan", linewidths=1.6)
    ax.set_xlabel("z [µm]"); ax.set_ylabel("x [µm]")
    ax.set_title(f"Fluence proxy and threshold contour: F_th ≈ {threshold:.2f} J/cm²")
    fig.colorbar(im, ax=ax, label="line-scaled fluence proxy [J/cm²]")
    plt.show()


def phase_to_uint8(phase: np.ndarray, invert: bool = False) -> np.ndarray:
    gray = np.floor(phase_wrap(phase) / TWOPI * 256.0).astype(np.uint8)
    if invert:
        gray = np.uint8(255) - gray
    return gray


def apply_orientation(gray: np.ndarray, slm: SLMConfig) -> np.ndarray:
    out = gray.copy()
    if slm.flip_x:
        out = np.fliplr(out)
    if slm.flip_y:
        out = np.flipud(out)
    if slm.rotate_180:
        out = np.rot90(out, 2)
    return out


def build_full_slm_phase(laser: LaserConfig, slm: SLMConfig, design: BeamDesign, zernike: Optional[ZernikeConfig] = None) -> Dict[str, np.ndarray]:
    # Use actual rectangular SLM pixel centres.
    x = (np.arange(slm.resolution_x) - slm.resolution_x / 2 + 0.5) * slm.pixel_pitch_m
    y = (np.arange(slm.resolution_y) - slm.resolution_y / 2 + 0.5) * slm.pixel_pitch_m
    X, Y = np.meshgrid(x, y, indexing="xy")
    R = np.hypot(X, Y)
    PHI = np.arctan2(Y, X)
    grid = {"N": min(slm.resolution_x, slm.resolution_y), "dx": slm.pixel_pitch_m, "x": x, "X": X, "Y": Y, "R": R, "PHI": PHI}
    # build_phase_map only needs X/Y/R/PHI.
    parts = build_phase_map(grid, design, slm, zernike=zernike, pupil_radius_m=laser.beam_radius_m, include_blaze=True, quantize=True)
    return parts


def export_phase_png(
    laser: LaserConfig,
    slm: SLMConfig,
    design: BeamDesign,
    zernike: Optional[ZernikeConfig],
    out_dir: str | Path,
    basename: str = "slm_phase_mask",
) -> Dict[str, Path]:
    if Image is None:
        raise RuntimeError("Pillow is required to export PNG files.")
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    phase = build_full_slm_phase(laser, slm, design, zernike=zernike)["phase"]
    gray = apply_orientation(phase_to_uint8(phase, invert=slm.invert_gray), slm)
    png_path = out_dir / f"{basename}.png"
    Image.fromarray(gray, mode="L").save(png_path)
    meta = {
        "laser": asdict(laser),
        "slm": asdict(slm),
        "design": asdict(design),
        "zernike": asdict(zernike or ZernikeConfig()),
        "notes": "8-bit wrapped phase mask: axicon + vortex + blaze + optional Zernike. Check orientation with a low-power alignment test before exposing samples.",
    }
    json_path = out_dir / f"{basename}.json"
    json_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return {"png": png_path, "json": json_path}


def config_summary(lab: LabConfig, design: BeamDesign) -> pd.DataFrame:
    rows = [
        ("laser", "wavelength", f"{lab.laser.wavelength_m/nm:.1f} nm"),
        ("laser", "pulse energy in", f"{lab.energy.pulse_energy_in_J/uJ:.3g} µJ"),
        ("laser", "rep rate", f"{lab.laser.rep_rate_Hz/kHz:.3g} kHz"),
        ("laser", "beam diameter", f"{lab.laser.beam_diameter_m/mm:.3g} mm ({lab.laser.beam_diameter_definition})"),
        ("slm", "pixel pitch", f"{lab.slm.pixel_pitch_m/um:.3g} µm"),
        ("slm", "blaze period", f"{lab.slm.blaze_period_px} px = {lab.slm.blaze_period_m/um:.3g} µm"),
        ("slm", "carrier", f"{lab.slm.carrier_lpmm:.3g} lines/mm"),
        ("4F", "+1 order angle", f"{lab.slm.first_order_angle_rad(lab.laser.wavelength_m)*1e3:.3g} mrad"),
        ("4F", f"order shift at f={lab.fourier_lens_f_m/mm:.0f} mm", f"{lab.slm.fourier_order_displacement_m(lab.laser.wavelength_m, lab.fourier_lens_f_m)/mm:.3g} mm"),
        ("target", "ell", str(design.ell)),
        ("target", "equiv l=0 first-zero diameter", f"{design.equivalent_l0_first_zero_diameter_m/um:.3g} µm"),
        ("target", "Bessel length", f"{design.target_bessel_length_m/um:.3g} µm"),
        ("design", "sample kr", f"{design.kr_sample_m_inv:.3e} 1/m"),
        ("design", "SLM kr", f"{design.kr_slm_m_inv:.3e} 1/m"),
        ("design", "SLM axicon gamma", f"{design.gamma_slm_deg:.4f} deg"),
        ("design", "relay magnification to sample", f"{design.magnification_to_sample:.4f}"),
        ("design", "w0 at sample", f"{design.w0_sample_m/um:.3g} µm"),
        ("energy", "total transmission", f"{lab.energy.total_transmission:.3f}"),
        ("energy", "sample pulse energy", f"{lab.energy.pulse_energy_at_sample_J/uJ:.3g} µJ"),
    ]
    if abs(design.ell) > 0:
        rows.append(("target", "vortex main-ring radius", f"{design.vortex_main_ring_radius_m/um:.3g} µm"))
    return pd.DataFrame(rows, columns=["section", "quantity", "value"])


def run_default_case(
    lab: LabConfig,
    design: BeamDesign,
    sample_grid: SimGridConfig = SimGridConfig(),
    z_points: int = 121,
    z_factor: float = 1.35,
) -> Dict[str, object]:
    grid = make_xy_grid(sample_grid.N, sample_grid.dx_m)
    U0 = build_sample_field(grid, design, lab.laser)
    z_values = np.linspace(0.0, z_factor * design.target_bessel_length_m, int(z_points))
    volume = propagate_volume(U0, grid, lab.laser.wavelength_m, z_values, n_medium=design.n_medium)
    metrics = modification_metrics(grid, volume, design, lab.laser, lab.energy, lab.material)
    return {"grid": grid, "U0": U0, "volume": volume, "metrics": metrics}


def sweep_designs(
    lab: LabConfig,
    ells: Sequence[int],
    target_core_diameters_um: Sequence[float],
    target_lengths_um: Sequence[float],
    pulse_energies_uJ: Sequence[float],
    sample_grid: Optional[SimGridConfig] = None,
    z_points: int = 81,
) -> pd.DataFrame:
    if sample_grid is None:
        sample_grid = SimGridConfig(N=512, dx_m=0.75 * um, label="sweep-fast")
    rows = []
    original_E = lab.energy.pulse_energy_in_J
    for ell in ells:
        for D_um in target_core_diameters_um:
            for L_um in target_lengths_um:
                design = compute_design_from_targets(lab.laser, ell=int(ell), target_core_diameter_m=float(D_um)*um, target_bessel_length_m=float(L_um)*um)
                for E_uJ in pulse_energies_uJ:
                    lab.energy.pulse_energy_in_J = float(E_uJ) * uJ
                    case = run_default_case(lab, design, sample_grid=sample_grid, z_points=z_points, z_factor=1.15)
                    row = {
                        "ell": int(ell),
                        "target_core_diameter_um": float(D_um),
                        "target_length_um": float(L_um),
                        "pulse_energy_in_uJ": float(E_uJ),
                        "gamma_slm_deg": design.gamma_slm_deg,
                        "magnification": design.magnification_to_sample,
                        **case["metrics"],
                    }
                    rows.append(row)
    lab.energy.pulse_energy_in_J = original_E
    return pd.DataFrame(rows)


