"""Computed Flory crossover and tensor-shape figures for module 5."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(BASE/'labs'))
from solvent_scaling import flory_radius

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
BG, FG = '#1d272d', '#e1e5e7'


def style(ax):
    ax.set_facecolor(BG)
    ax.tick_params(colors=FG)
    for spine in ax.spines.values(): spine.set_color('#7e8d96')


def save(fig,name):
    for extension in ['svg','png']:
        fig.savefig(BASE/'figures'/f'{name}.{extension}',dpi=150)
    plt.close(fig)


ns = np.geomspace(10,1e8,130)
fig, ax = plt.subplots(figsize=(7.8,4),layout='constrained')
fig.set_facecolor(BG)
style(ax)
for label,v,color in [('Good: v / b³ = 0.2',.2,'#91c9c1'),
                      ('Theta: v = 0',0,'#dfa96e'),
                      ('Poor: v / b³ = −0.2',-.2,'#ca9fc8')]:
    radii = np.array([flory_radius(n,v) for n in ns])
    ax.loglog(ns,radii/np.sqrt(ns),color=color,lw=2,label=label)
ax.set_xlabel('Number of segments N',color=FG)
ax.set_ylabel('Minimized size / (b √N)',color=FG)
ax.set_title('Declared mean-field interpolation; w / b⁶ = 1',color=FG)
ax.legend(facecolor=BG,edgecolor='#7e8d96',labelcolor=FG)
save(fig,'05-flory-crossover')

report = json.loads((BASE/'qa'/'solvent-scaling-lab.json').read_text())['ideal_shape_sample']
fig, axes = plt.subplots(1,2,figsize=(7.8,3.7),layout='constrained')
fig.set_facecolor(BG)
for ax in axes: style(ax)
axes[0].bar(['Fixed x','Fixed y','Fixed z'],np.diag(report['mean_tensor']),color='#91c9c1')
axes[0].set_title('Average tensor, then diagonalize',color=FG)
axes[1].bar(['Smallest','Middle','Largest'],report['mean_sorted_eigenvalues'],color='#dfa96e')
axes[1].set_title('Diagonalize each chain, then average',color=FG)
for ax in axes:
    ax.set_ylim(0,14)
    ax.set_ylabel('Mean eigenvalue / b²',color=FG)
fig.suptitle('20,000 independent ideal chains; 100 unit segments each',color=FG)
save(fig,'05-shape-averaging')
print('Saved two computed figures in SVG and PNG.')
