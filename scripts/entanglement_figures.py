from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE/'labs'))
from entanglements import survival
plt.style.use('dark_background')
fig, ax = plt.subplots(1, 2, figsize=(12, 4.5), constrained_layout=True)
fig.patch.set_facecolor('#18252b')
for a in ax:
    a.set_facecolor('#18252b'); a.grid(alpha=.18)
t = np.logspace(-4, 1, 350)
ax[0].semilogx(t, survival(t), label='Absorbing-interval tube survival')
ax[0].semilogx(t, 8/np.pi**2*np.exp(-t), '--', label='Longest-time term only')
ax[0].set(xlabel='Time / τd', ylabel='Fraction of initial tube memory', ylim=(0, 1.04), title='Tube memory is a spectrum, not one exponential')
ax[0].legend(fontsize=9)
z = np.logspace(0, 2, 250)
ax[1].loglog(z, z, label='Free-draining viscosity ∝ N')
ax[1].loglog(z, z**3, label='Ideal tube viscosity ∝ N³')
ax[1].loglog(z, z**3.4, '--', label='Illustrative effective exponent 3.4')
ax[1].set(xlabel='Chain length / reference length', ylabel='Viscosity / arbitrary matched value', title='Model asymptote versus finite-range empirical slope')
ax[1].legend(fontsize=9)
for ext in ['svg', 'png']:
    fig.savefig(BASE/f'figures/15-tube-memory.{ext}', dpi=150)
