# -----------------------
# Runtime configuration
# -----------------------
quality = "balanced"  # "fast" | "balanced" | "paper"

if quality == "fast":
    N_use = 1024
    ns_use = 60
elif quality == "balanced":
    N_use = 2048
    ns_use = 90
elif quality == "paper":
    N_use = 3072
    ns_use = 120
else:
    raise ValueError("quality must be 'fast', 'balanced', or 'paper'")

gs = GridSpec(N=N_use, L=5 * mm)
beam = BeamSpec(wavelength=532 * nm, n_medium=1.0, w0=2.0 * mm, ell=3)
ax = AxiconSpec(n_axicon=1.5, gamma_deg=1.0)
mask = MaskSpec(mode="eq6", use_signum_pi_flip=False)

# Start ideal first
slm = SLMRealism(
    quantize_bits=None,
    pixel_pitch=None,
    carrier_lpmm=0.0,
    tilt_mrad=(0.0, 0.0),
    active_size=None,
)

# Optional realism (uncomment to match hardware effects)
# slm = SLMRealism(
#     quantize_bits=8,
#     pixel_pitch=8 * um,
#     carrier_lpmm=0.0,
#     tilt_mrad=(0.0, 0.0),
#     active_size=(15.36 * mm, 8.64 * mm),
# )

sim = SimSpec(include_evanescent=False)
geom = BenchGeom()

# Geometric path distances for top-down map
_, d_bs, d_cam = path_map(geom, np.array([0.0]))

# Bessel region scan AFTER final optic (SLM)
zmax_est = zmax_eq5(beam, ax)
scan = PathScanSpec(
    s_i=0.0,
    s_f=min(220 * mm, d_cam),
    ns=ns_use,
    x_crop_mm=1.0,
)

probes = [
    Probe("After SLM", 10 * mm),
    Probe("Before BS", 0.9 * d_bs),
    Probe("After BS", d_bs + 10 * mm),
    Probe("Camera", min(d_cam, 0.95 * zmax_est)),
]

out = run_scalar_after_final_optic(gs, beam, ax, mask, slm, sim, scan, probes, show_debug=True)

# 1) Top-down schematic with optics and simulated BG region
draw_bench_layout(
    geom,
    probes=probes,
    s_region=(scan.s_i, scan.s_f),
    title="Bench map with optics and simulated BG path",
)

# 2) x-s maps (after final optic)
marks = [
    ("BS", d_bs, "optic"),
    ("Camera", probes[-1].s, "probe"),
    ("zmax Eq.(5)", out["zmax"], "optic"),
]

plot_xs(
    out["xs"], out["x"], out["s"],
    x_crop_mm=gs.L / mm,
    title="Full path heatmap (x-s)",
    mode="log",
    marks=marks,
)

plot_xs(
    out["xs"], out["x"], out["s"],
    x_crop_mm=0.8,
    title="Bessel region after final optic (x-s zoom)",
    mode="log",
    marks=marks,
)

# 3) Transverse profiles at relevant optical positions
montage_xy(
    out["probe_images"],
    out["extent_s"],
    out["probe_titles"],
    xlim_mm=(-0.8, 0.8),
    ylim_mm=(-0.8, 0.8),
    cmap="hot",
    mode="linear",
    normalize_each=True,  # paper-like panel contrast
)

# 4) Baliyan Fig.6-style scalar l sweep at a fixed propagation distance
ells = [1, 3, 5, 10, 20, 30]
s_view = 0.65 * out["zmax"]

imgs, titles, extent_s = scalar_l_sweep(gs, beam, ax, mask, slm, sim, ells, s_view)

montage_xy(
    imgs,
    extent_s,
    titles,
    xlim_mm=(-0.8, 0.8),
    ylim_mm=(-0.8, 0.8),
    cmap="hot",
    mode="linear",
    normalize_each=True,
)

# Optional: high-res ring render only (slow)
# gs_hr = GridSpec(N=4096, L=5 * mm)
# imgs_hr, titles_hr, extent_hr = scalar_l_sweep(gs_hr, beam, ax, mask, slm, sim, ells, s_view)
# montage_xy(
#     imgs_hr, extent_hr, titles_hr,
#     xlim_mm=(-0.8, 0.8), ylim_mm=(-0.8, 0.8),
#     cmap="hot", mode="linear", normalize_each=True
# )
