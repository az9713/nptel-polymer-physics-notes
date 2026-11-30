"""Computed MD error and common-tangent/stability diagrams."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

BASE=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(BASE/'labs'))
from thermodynamics import oscillator,free_density,curvature,A,OFFSET,SLOPE

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
BG,FG='#1d272d','#e1e5e7'


def initialize():
    fig,axes=plt.subplots(1,2,figsize=(8.2,3.7),layout='constrained')
    fig.set_facecolor(BG)
    for ax in axes:
        ax.set_facecolor(BG);ax.tick_params(colors=FG)
        for spine in ax.spines.values():spine.set_color('#7e8d96')
    return fig,axes


def save(fig,stem):
    for ext in ['svg','png']:fig.savefig(BASE/'figures'/f'{stem}.{ext}',dpi=150)
    plt.close(fig)


fig,axes=initialize()
for label,euler,color in [('Velocity Verlet',False,'#91c9c1'),('Forward Euler',True,'#dfa96e')]:
    energy=oscillator(.1,500,euler=euler)[2]
    axes[0].semilogy(.1*np.arange(1,501),energy,color=color,label=label)
axes[0].set_xlabel('Time (m / k)½ units',color=FG)
axes[0].set_ylabel('Energy / initial energy',color=FG)
axes[0].legend(facecolor=BG,edgecolor='#7e8d96',labelcolor=FG)
for h,color in [(.1,'#91c9c1'),(.05,'#dfa96e')]:
    energy=oscillator(h,round(20/h))[2]
    axes[1].plot(h*np.arange(1,len(energy)+1),energy-1,color=color,label=f'h = {h}')
axes[1].set_xlabel('Time (m / k)½ units',color=FG)
axes[1].set_ylabel('Velocity-Verlet energy error',color=FG)
axes[1].legend(facecolor=BG,edgecolor='#7e8d96',labelcolor=FG)
fig.suptitle('A harmonic-oscillator integrator test; m = k = E₀ = 1',color=FG)
save(fig,'07-md-integration')

fig,axes=initialize()
phi=np.linspace(.1,.9,700)
reduced=free_density(phi)-OFFSET-SLOPE*phi
low,high=.5-np.sqrt(A/2),.5+np.sqrt(A/2)
slo,shi=.5-np.sqrt(A/6),.5+np.sqrt(A/6)
axes[0].plot(phi,reduced,color='#91c9c1',lw=2,label='Reduced density')
axes[0].axhline(-A*A/4,color='#dfa96e',ls='--',label='Common tangent')
axes[0].scatter([low,high],[-A*A/4]*2,color='#dfa96e',zorder=4)
axes[0].set_xlabel('Solute volume fraction φ',color=FG)
axes[0].set_ylabel('f(φ) − 0.07 − 0.2 φ',color=FG)
axes[0].legend(facecolor=BG,edgecolor='#7e8d96',labelcolor=FG)
axes[1].plot(phi,curvature(phi),color='#91c9c1',lw=2)
axes[1].axhline(0,color='#7e8d96',lw=1)
axes[1].axvspan(slo,shi,color='#ca9fc8',alpha=.25,label='Negative curvature')
axes[1].axvspan(low,slo,color='#dfa96e',alpha=.2,label='Metastable')
axes[1].axvspan(shi,high,color='#dfa96e',alpha=.2)
axes[1].set_xlabel('Solute volume fraction φ',color=FG)
axes[1].set_ylabel('f″(φ): local stability curvature',color=FG)
axes[1].legend(facecolor=BG,edgecolor='#7e8d96',labelcolor=FG)
fig.suptitle('Declared quartic teaching model: global coexistence and local curvature differ',color=FG)
save(fig,'07-common-tangent')
print('Saved two computed thermodynamics figures.')
