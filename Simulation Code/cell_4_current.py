def run_scalar_after_final_optic(
    gs: GridSpec,
    beam: BeamSpec,
    ax: AxiconSpec,
    mask: MaskSpec,
    slm: SLMRealism,
    sim: SimSpec,
    scan: PathScanSpec,
    probes: List[Probe],
    show_debug=True,
):
    dx, x, X, Y, R, theta, FX, FY, extent_s = make_grid(gs)

    Uin = gaussian_input(R, beam.w0)
    phi = build_phase_mask(beam, ax, mask, slm, R, theta, X, Y)
    U0, phi_eff = apply_slm(Uin, phi, slm, dx, X, Y)

    prop = build_propagator(U0, beam.wavelength, FX, FY, include_evanescent=sim.include_evanescent)

    s = np.linspace(scan.s_i, scan.s_f, scan.ns)
    xs = np.zeros((gs.N, scan.ns), dtype=float)
    y0 = gs.N // 2

    for i, si in enumerate(s):
        Iz = np.abs(prop(float(si))) ** 2
        xs[:, i] = Iz[y0, :]

    probe_images = []
    probe_titles = []
    for pr in probes:
        Iz = np.abs(prop(pr.s)) ** 2
        probe_images.append(Iz)
        probe_titles.append(f"{pr.name} ({pr.s / mm:.1f} mm)")

    kr = compute_kr(beam, ax)
    zmax = zmax_eq5(beam, ax)
    r0_pred = 2.4048255577 / kr

    if show_debug:
        print("=== Scalar BG debug ===")
        print(f"lambda = {beam.wavelength / nm:.1f} nm, n_axicon = {ax.n_axicon:.4f}, gamma = {ax.gamma_deg:.4f} deg")
        print(f"kr = {kr:.3e} 1/m, zmax Eq.(5) = {zmax / mm:.2f} mm, r0 = {r0_pred / um:.2f} um")
        print(f"grid: N={gs.N}, L={gs.L / mm:.2f} mm, dx={dx / um:.2f} um")
        if dx > r0_pred / 3:
            print("resolution warning: increase N or reduce L for cleaner rings")

    return {
        "x": x,
        "s": s,
        "xs": xs,
        "extent_s": extent_s,
        "U0": U0,
        "phase": phi_eff,
        "probe_images": probe_images,
        "probe_titles": probe_titles,
        "zmax": zmax,
    }


def scalar_l_sweep(gs, beam_base, ax, mask, slm, sim, ells, s_view):
    imgs = []
    titles = []
    extent_s = None
    for ell in ells:
        b = BeamSpec(
            wavelength=beam_base.wavelength,
            n_medium=beam_base.n_medium,
            w0=beam_base.w0,
            ell=int(ell),
        )
        out = run_scalar_after_final_optic(
            gs, b, ax, mask, slm, sim,
            PathScanSpec(s_view, s_view, 1, 1.0),
            [Probe("view", s_view)],
            show_debug=False,
        )
        imgs.append(out["probe_images"][0])
        titles.append(f"l={ell}")
        extent_s = out["extent_s"]
    return imgs, titles, extent_s
