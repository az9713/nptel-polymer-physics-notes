"""Computed network stress curves; no material fitting."""
from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE/'labs'))
from rubber import nominal, true_stress
plt.style.use('dark_background')
x = np.linspace(1, 5, 400)
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), constrained_layout=True)
for a in ax:
    a.set_facecolor('#18252b'); a.grid(alpha=.18)
fig.patch.set_facecolor('#18252b')
ax[0].plot(x, nominal(x), label='Force / original area')
ax[0].plot(x, true_stress(x), label='Force / current area')
ax[0].plot(x, 3*(x-1), '--', label='Small-strain tangent')
ax[0].set(xlabel='Axial stretch λ', ylabel='Tensile stress / G', title='One energy, distinct stress measures')
ax[0].legend(fontsize=9)
jm = 20
factor = 1-(x*x+2/x-3)/jm
valid = factor > .02
ax[1].plot(x, true_stress(x), label='Gaussian network')
ax[1].plot(x[valid], true_stress(x[valid])/factor[valid], label='Declared Gent-type energy, Jm=20')
ax[1].set(xlabel='Axial stretch λ', ylabel='True tensile stress / G', ylim=(0, 100), title='Finite extensibility changes the constitutive law')
ax[1].legend(fontsize=9)
for ext in ['svg', 'png']:
    fig.savefig(BASE/f'figures/13-network-stress.{ext}', dpi=150)
