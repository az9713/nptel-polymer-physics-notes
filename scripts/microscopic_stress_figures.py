from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE/'labs'))
from microscopic_stress import covariance
plt.style.use('dark_background')
t = np.linspace(0, 12, 400)
a = np.array([covariance(s) for s in t])
fig, ax = plt.subplots(1, 2, figsize=(12, 4.5), constrained_layout=True)
fig.patch.set_facecolor('#18252b')
for x in ax:
    x.set_facecolor('#18252b'); x.grid(alpha=.2)
ax[0].plot(t/2, a[:, 0, 1], label='Shear stress / (n kBT)')
ax[0].plot(t/2, a[:, 0, 0]-a[:, 1, 1], label='N1 / (n kBT)')
ax[0].set(xlabel='Time / λ', ylabel='Dimensionless polymer stress', title='Startup from equilibrium, Wi=2.6')
ax[0].legend(fontsize=9)
ax[1].plot(t/2, np.exp(-t/4), label='Vector correlation, time 2λ')
ax[1].plot(t/2, np.exp(-t/2), label='Stress relaxation, time λ')
ax[1].set(xlabel='Time / λ', ylabel='Normalized correlation or stress', title='A quadratic observable relaxes twice as fast')
ax[1].legend(fontsize=9)
for ext in ['svg', 'png']:
    fig.savefig(BASE/f'figures/14-stress-dynamics.{ext}', dpi=150)
