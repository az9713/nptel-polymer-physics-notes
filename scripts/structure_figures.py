"""Compare computed continuum form factors with the same gyration radius."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

BASE=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(BASE/'labs'))
from structure_monte_carlo import debye,sphere

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
q=np.geomspace(.01,100,1500)
coil=debye(q*q)
ball=sphere(q*np.sqrt(5/3))
fig,axes=plt.subplots(1,2,figsize=(8.2,3.8),layout='constrained')
bg,fg='#1d272d','#e1e5e7'
fig.set_facecolor(bg)
for ax in axes:
    ax.set_facecolor(bg);ax.tick_params(colors=fg)
    for spine in ax.spines.values():spine.set_color('#7e8d96')
    ax.set_xlabel('q Rg (same Rg for both objects)',color=fg)
axes[0].loglog(q,coil,color='#91c9c1',label='Gaussian coil')
axes[0].loglog(q,ball,color='#dfa96e',label='Uniform sphere')
axes[0].set_ylabel('Normalized intensity P(q)',color=fg)
axes[0].set_ylim(1e-10,2)
axes[0].legend(facecolor=bg,edgecolor='#7e8d96',labelcolor=fg)
axes[1].semilogx(q,q*q*coil,color='#91c9c1')
axes[1].semilogx(q,q*q*ball,color='#dfa96e')
axes[1].axhline(2,color='#7e8d96',ls='--',lw=1)
axes[1].set_ylabel('(q Rg)² P(q): Kratky representation',color=fg)
fig.suptitle('Continuum models: equal low-q size, different intermediate/high-q structure',color=fg)
for ext in ['svg','png']:fig.savefig(BASE/'figures'/f'06-form-factors.{ext}',dpi=150)
plt.close(fig)
print('Saved analytic form-factor comparison.')
