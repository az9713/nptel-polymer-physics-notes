"""Computed finite-lattice benchmark and mean-field coexistence diagrams."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

BASE=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(BASE/'labs'))
from phase_behavior import binodal,critical,spinodal,square_lattice_contacts,lattice_thermo

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
BG,FG='#1d272d','#e1e5e7'


def initialize():
    fig,axes=plt.subplots(1,2,figsize=(8.4,3.9),layout='constrained')
    fig.set_facecolor(BG)
    for ax in axes:
        ax.set_facecolor(BG);ax.tick_params(colors=FG)
        for spine in ax.spines.values():spine.set_color('#7e8d96')
    return fig,axes


def save(fig,name):
    for extension in ['svg','png']:fig.savefig(BASE/'figures'/f'{name}.{extension}',dpi=150)
    plt.close(fig)


fig,axes=initialize()
counts=square_lattice_contacts()
couplings=np.linspace(0,1.2,120)
results=np.array([lattice_thermo(float(c),counts) for c in couplings])
axes[0].plot(couplings,-results[:,0],color='#91c9c1',label='Exact finite lattice')
axes[0].plot(couplings,results[:,3],color='#dfa96e',ls='--',label='Uniform-trial upper bound')
axes[0].set_ylabel('Free energy / (kB T)',color=FG)
axes[1].plot(couplings,results[:,1],color='#91c9c1',label='Boltzmann-weighted mean')
axes[1].axhline(np.mean(counts),color='#dfa96e',ls='--',label='Uniform configuration mean')
axes[1].set_ylabel('Mean number of unlike contacts',color=FG)
for ax in axes:
    ax.set_xlabel('J / (kB T), unlike-contact penalty',color=FG)
    ax.legend(facecolor=BG,edgecolor='#7e8d96',labelcolor=FG,fontsize=8)
fig.suptitle('Exact enumeration: 16 periodic square-lattice sites, 8 + 8 species',color=FG)
save(fig,'08-exact-lattice')

fig,axes=initialize()
for ax,n,upper in [(axes[0],1,3.5),(axes[1],100,1.)]:
    pc,xc=critical(n,1)
    chis=np.linspace(xc+.003,upper,65)
    bins=np.array([binodal(float(chi),n,1) for chi in chis])
    spins=np.array([spinodal(float(chi),n,1) for chi in chis])
    for column in [0,1]:
        ax.plot(bins[:,column],chis,color='#91c9c1',lw=2,label='Binodal' if column==0 else None)
        ax.plot(spins[:,column],chis,color='#dfa96e',ls='--',label='Spinodal' if column==0 else None)
    ax.fill_betweenx(chis,spins[:,0],spins[:,1],color='#ca9fc8',alpha=.2)
    ax.fill_betweenx(chis,bins[:,0],spins[:,0],color='#dfa96e',alpha=.14)
    ax.fill_betweenx(chis,spins[:,1],bins[:,1],color='#dfa96e',alpha=.14)
    ax.scatter([pc],[xc],color=FG,zorder=5)
    ax.set_xlabel('Segment volume fraction φ',color=FG)
    ax.set_ylabel('Dimensionless interaction parameter χ',color=FG)
    ax.set_title(f'N = {n}; critical χ = {xc:.3f}',color=FG)
    ax.legend(facecolor=BG,edgecolor='#7e8d96',labelcolor=FG,fontsize=8)
    ax.set_xlim(0,1)
    ax.set_ylim((1.8 if n==1 else .48),upper)
    if n>1:
        ax.axhline(.5,color='#7e8d96',ls=':',lw=1)
        ax.text(.43,.512,'Theta reference χ = 0.5',color=FG,fontsize=8)
fig.suptitle('Same reference-cell model: symmetry breaks when molecules are connected',color=FG)
save(fig,'08-phase-diagrams')
print('Saved exact-lattice benchmark and two mean-field phase diagrams.')
