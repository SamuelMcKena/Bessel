def robust_image(I, mode="linear", q_low=0.1, q_high=99.8, log_floor=1e-6):
    A = np.asarray(I, float)
    if mode == "log":
        A = np.log10(np.clip(A / (A.max() + 1e-15), log_floor, 1.0))
    vmin = np.percentile(A, q_low)
    vmax = np.percentile(A, q_high)
    if (not np.isfinite(vmin)) or (not np.isfinite(vmax)) or (vmax <= vmin):
        vmin, vmax = float(A.min()), float(A.max())
    return A, vmin, vmax


def plot_xy(I, extent_s, title, xlim_mm=(-1, 1), ylim_mm=(-1, 1), cmap="hot", mode="linear"):
    A, vmin, vmax = robust_image(I, mode=mode)
    plt.figure(figsize=(7.2, 6.0))
    plt.imshow(
        A,
        interpolation="nearest",
        aspect=1.0,
        extent=extent_s,
        cmap=cmap,
        origin="lower",
        vmin=vmin,
        vmax=vmax,
    )
    plt.title(title)
    plt.xlabel("x (mm)")
    plt.ylabel("y (mm)")
    plt.xlim(*xlim_mm)
    plt.ylim(*ylim_mm)
    plt.colorbar(label="log10(I/Imax)" if mode == "log" else "I (a.u.)")
    plt.tight_layout()
    plt.show()


def montage_xy(images, extent_s, titles, xlim_mm=(-1, 1), ylim_mm=(-1, 1), cmap="hot", mode="linear", normalize_each=True):
    raw = [im / (im.max() + 1e-15) if normalize_each else im for im in images]
    view = [robust_image(im, mode=mode)[0] for im in raw]
    vmin = min(np.percentile(v, 0.2) for v in view)
    vmax = max(np.percentile(v, 99.8) for v in view)

    plt.figure(figsize=(3.0 * len(images), 3.2))
    for i, (im, t) in enumerate(zip(view, titles), start=1):
        ax = plt.subplot(1, len(images), i)
        ax.imshow(
            im,
            interpolation="nearest",
            aspect=1.0,
            extent=extent_s,
            cmap=cmap,
            origin="lower",
            vmin=vmin,
            vmax=vmax,
        )
        ax.set_title(t)
        ax.set_xlim(*xlim_mm)
        ax.set_ylim(*ylim_mm)
        ax.set_xticks([])
        ax.set_yticks([])
    plt.tight_layout()
    plt.show()


def plot_xs(I_xs, x, s, x_crop_mm=1.0, title="x-s heatmap", mode="log", cmap="turbo", marks=None):
    x_mm = x / mm
    s_mm = s / mm

    i0 = int(np.searchsorted(x_mm, -x_crop_mm, side="left"))
    i1 = int(np.searchsorted(x_mm, x_crop_mm, side="right"))
    A = I_xs[i0:i1, :]
    V, vmin, vmax = robust_image(A, mode=mode)

    plt.figure(figsize=(9.0, 6.0))
    plt.imshow(
        V,
        interpolation="nearest",
        aspect="auto",
        origin="lower",
        extent=[s_mm[0], s_mm[-1], x_mm[i0], x_mm[i1 - 1]],
        cmap=cmap,
        vmin=vmin,
        vmax=vmax,
    )

    if marks is not None:
        for name, s0, kind in marks:
            if s_mm[0] <= s0 / mm <= s_mm[-1]:
                col = "cyan" if kind == "probe" else "w"
                plt.axvline(s0 / mm, color=col, linestyle=":", linewidth=1)
                plt.text(s0 / mm, x_mm[i1 - 1] * 0.95, name, rotation=90, ha="right", va="top", fontsize=8, color=col)

    plt.xlabel("Propagation distance from SLM, s (mm)")
    plt.ylabel("x (mm)")
    plt.title(title)
    plt.colorbar(label="log10(I/Imax)" if mode == "log" else "I (a.u.)")
    plt.tight_layout()
    plt.show()


def path_map(geom: BenchGeom, s_vals):
    # Map propagation distance s (from SLM) onto top-down bent path: SLM -> BS -> Camera
    slm = np.array(geom.slm, float)
    bs = np.array(geom.bs, float)
    cam = np.array(geom.cam, float)

    d1_mm = np.linalg.norm(bs - slm)
    d2_mm = np.linalg.norm(cam - bs)

    pts = []
    for s in np.atleast_1d(s_vals):
        smm = float(s / mm)
        if smm <= d1_mm:
            t = smm / d1_mm if d1_mm > 0 else 0.0
            p = slm + t * (bs - slm)
        else:
            t = (smm - d1_mm) / d2_mm if d2_mm > 0 else 0.0
            t = np.clip(t, 0.0, 1.0)
            p = bs + t * (cam - bs)
        pts.append(p)

    return np.asarray(pts), d1_mm * mm, (d1_mm + d2_mm) * mm


def draw_bench_layout(geom: BenchGeom, probes=None, s_region=None, title="Optical bench top-down (x-z)"):
    fig, ax = plt.subplots(figsize=(9.0, 5.4))

    laser = np.array(geom.laser, float)
    be = np.array(geom.be, float)
    hwp = np.array(geom.hwp, float)
    bs = np.array(geom.bs, float)
    slm = np.array(geom.slm, float)
    cam = np.array(geom.cam, float)

    route = np.vstack([laser, be, hwp, bs, slm, bs, cam])
    ax.plot(route[:, 0], route[:, 1], color="#54c96f", linewidth=4, alpha=0.9)

    ax.scatter([laser[0]], [laser[1]], s=520, marker="s", color="#a2a2a2", edgecolor="k", zorder=4)
    ax.scatter([be[0]], [be[1]], s=320, marker="o", color="#77c8ff", edgecolor="k", zorder=4)
    ax.scatter([hwp[0]], [hwp[1]], s=320, marker="o", color="#a8dcff", edgecolor="k", zorder=4)
    ax.scatter([bs[0]], [bs[1]], s=620, marker="D", color="#67d0c7", edgecolor="k", zorder=4)
    ax.scatter([slm[0]], [slm[1]], s=620, marker="s", color="#f1d76f", edgecolor="k", zorder=4)
    ax.scatter([cam[0]], [cam[1]], s=420, marker="o", color="#ddb66f", edgecolor="k", zorder=4)

    for name, p in [("LASER", laser), ("BE", be), ("HWP", hwp), ("BS", bs), ("SLM", slm), ("CMOS", cam)]:
        ax.text(p[0], p[1] + 9, name, ha="center", va="bottom", fontsize=9, fontweight="bold")

    if s_region is not None:
        s = np.linspace(s_region[0], s_region[1], 240)
        pts, _, _ = path_map(geom, s)
        ax.plot(pts[:, 0], pts[:, 1], color="magenta", linewidth=3, alpha=0.9, label="Simulated BG region")

    if probes is not None and len(probes) > 0:
        ps = np.array([p.s for p in probes])
        pts, _, _ = path_map(geom, ps)
        ax.scatter(pts[:, 0], pts[:, 1], s=65, color="white", edgecolor="k", zorder=5)
        for pr, pt in zip(probes, pts):
            ax.text(pt[0] + 4, pt[1] - 4, pr.name, fontsize=8)

    ax.set_xlabel("x (mm)")
    ax.set_ylabel("z (mm)")
    ax.set_title(title)
    ax.set_aspect("equal", adjustable="box")
    ax.grid(alpha=0.2)
    ax.legend(loc="upper left")
    plt.tight_layout()
    plt.show()
