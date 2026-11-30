from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE/'labs'))
from rheology import moduli
plt.style.use('dark_background')
fig, ax = plt.subplots(1, 3, figsize=(15, 4.5), constrained_layout=True)
fig.patch.set_facecolor('#18252b')
for a in ax:
    a.set_facecolor('#18252b'); a.grid(alpha=.18)
x = np.linspace(0, 5, 300)
ax[0].plot(x, np.exp(-x), label='Step strain: σ/(Gγ0)')
ax[0].plot(x, 1-np.exp(-x), label='Startup rate: σ/(ηγ̇0)')
ax[0].set(xlabel='Time / λ', ylabel='Normalized stress', title='Different protocols, same Maxwell element')
ax[0].legend(fontsize=8)
w = np.logspace(-2, 2, 350)
gp, gpp = moduli(w, equilibrium=0, solvent=0)
ax[1].loglog(w*.7, gp/120, label="G′/G")
ax[1].loglog(w*.7, gpp/120, label="G″/G")
ax[1].set(xlabel='ωλ', ylabel='Normalized dynamic modulus', title='One mode: crossover at ωλ=1')
ax[1].legend(fontsize=9)
phase = np.linspace(0, 2*np.pi, 500)
gp0, gpp0 = moduli(2.)
strain = .01*np.cos(phase)
stress = .01*(gp0*np.cos(phase)-gpp0*np.sin(phase))
ax[2].plot(strain, stress)
ax[2].set(xlabel='Shear strain', ylabel='Shear stress / Pa', title='Loop area = π γ0² G″')
ax[2].xaxis.set_major_locator(MaxNLocator(5))
for ext in ['svg', 'png']:
    fig.savefig(BASE/f'figures/16-rheology-protocols.{ext}', dpi=150)
