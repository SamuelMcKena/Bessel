#!/usr/bin/env python
# coding: utf-8

# # 01 - Scalar Lab
# 
# This notebook is the thin scalar entry point for the new modular workflow. The idea is to keep the notebook small and editable while leaving the heavy lifting inside `research_lab_shared.py`.
# 
# Use this notebook for reference cases, parameter sweeps, and quick checks before moving into optical trains or material-response studies.

# In[1]:


from pathlib import Path

ip = get_ipython()
if ip is None:
    raise RuntimeError('This notebook must be run inside IPython/Jupyter.')

candidates = []
nb_path = globals().get('__vsc_ipynb_file__', None)
if nb_path:
    candidates.append(Path(nb_path).resolve().parent / 'research_lab_shared.py')
candidates.append(Path.cwd() / 'research_lab_shared.py')

shared_path = next((cand for cand in candidates if cand.exists()), None)
if shared_path is None:
    raise FileNotFoundError('Could not locate research_lab_shared.py in the same folder as this notebook.')

ip.run_line_magic('run', f'"{shared_path}"')
print(f'Loaded research helpers from {shared_path}')


# In[2]:


import matplotlib.pyplot as plt
import numpy as np
from dataclasses import replace

ctx = make_scalar_lab_context(
    quality='balanced',
    metric_quality='balanced',
    showcase_quality='paper',
    wavelength=1030 * nm,
    w0=2.0 * mm,
    ell=3,
    gamma_deg=1.0,
    attach_device_realism=True,
    device_grid=False,
)

RUN_REFERENCE = True
RUN_GAMMA_SWEEP = True
RUN_L_SWEEP = False

ctx['gamma_values_deg'] = np.linspace(0.6, 1.4, 5)
ctx['l_values'] = [0, 1, 3, 5, 8, 10]

print('Scalar context ready.')
print('Supported optics elements:', list_supported_optical_elements())
print('Base wavelength (nm):', ctx['beam_base'].wavelength / nm)
print('Base w0 on SLM (mm):', ctx['beam_base'].w0 / mm)
print('Base ell:', ctx['beam_base'].ell)
print('Base gamma (deg):', ctx['axicon_base'].gamma_deg)


# In[3]:


print_grid_vs_slm_report(grid_vs_slm_report(ctx))


# In[4]:


def plot_metric_bundle(x, rows, xlabel, title):
    items = [
        ('ring_diameter_mm', 'First-ring diameter', 'Diameter [mm]'),
        ('ring_width_mm', 'First-ring width', 'Width [mm]'),
        ('ring_spacing_mm', 'Ring spacing', 'Spacing [mm]'),
        ('bessel_length_mm', 'Usable Bessel length', 'Length [mm]'),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 8.0), constrained_layout=True)
    for ax, (key, ttl, ylab) in zip(axes.ravel(), items):
        y = np.asarray([row.get(key, np.nan) for row in rows], dtype=float)
        ax.plot(x, y, marker='o', linewidth=2)
        ax.set_title(ttl)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylab)
        ax.grid(alpha=0.25)
    fig.suptitle(title)
    plt.show()

if RUN_REFERENCE:
    row = run_case(ctx)
    axial, stability = enrich_with_axial_observables(row, ctx)
    print('Reference case summary')
    print('  ring diameter (mm):', row['ring_diameter_mm'])
    print('  ring width (mm):', row['ring_width_mm'])
    print('  ring spacing (mm):', row['ring_spacing_mm'])
    print('  usable Bessel length (mm):', row['bessel_length_mm'])
    print('  epsilon_E:', stability['epsilon_E'])
    print('  epsilon_Ipeak:', stability['epsilon_Ipeak'])
    plot_metric_diagnostic(row, title='Scalar reference diagnostic')
    plot_axial_observables(row, axial, title='Scalar reference axial observables')
else:
    print('Reference case skipped.')


# In[5]:


if RUN_GAMMA_SWEEP:
    gamma_rows = []
    for gamma_deg in ctx['gamma_values_deg']:
        axicon = replace(ctx['axicon_base'], gamma_deg=float(gamma_deg))
        gamma_rows.append(run_case(ctx, axicon=axicon))

    montage_xy(
        [row['I_eval'] for row in gamma_rows],
        gamma_rows[0]['x'] / mm,
        [f'gamma = {value:.2f} deg' for value in ctx['gamma_values_deg']],
        lim_mm=metric_limit_mm_from_results(gamma_rows),
        title='Scalar gamma sweep - XY morphology at z_eval',
        show_axes=False,
    )
    plot_metric_bundle(ctx['gamma_values_deg'], gamma_rows, 'gamma [deg]', 'Scalar gamma sweep')
else:
    print('Gamma sweep skipped.')

if RUN_L_SWEEP:
    l_rows = []
    for ell in ctx['l_values']:
        beam = replace(ctx['beam_base'], ell=int(ell))
        l_rows.append(run_case(ctx, beam=beam))

    montage_xy(
        [row['I_eval'] for row in l_rows],
        l_rows[0]['x'] / mm,
        [f'l = {int(value)}' for value in ctx['l_values']],
        lim_mm=metric_limit_mm_from_results(l_rows),
        title='Scalar l sweep - XY morphology at z_eval',
        show_axes=False,
    )
    plot_metric_bundle(np.asarray(ctx['l_values'], dtype=float), l_rows, 'topological charge l', 'Scalar l sweep')
else:
    print('l sweep skipped.')

