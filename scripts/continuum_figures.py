"""Transform a material grid with declared deformation gradients."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

BASE=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(BASE/'labs'))
from continuum import rotation,green_strain

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})
bg,fg='#1d272d','#e1e5e7'
shear=np.eye(3);shear[0,1]=1.2
examples=[('Reference',np.eye(3)),('Simple shear γ = 1.2',shear),('Rigid rotation 60°',rotation(np.pi/3))]
fig,axes=plt.subplots(1,3,figsize=(9,3.2),layout='constrained')
fig.set_facecolor(bg)
for ax,(label,f) in zip(axes,examples):
    ax.set_facecolor(bg)
    for offset in np.linspace(-.5,.5,6):
        for transverse in [False,True]:
            grid=np.c_[np.linspace(-.5,.5,100),np.full(100,offset),np.zeros(100)]
            if transverse:grid[:,[0,1]]=grid[:,[1,0]]
            changed=grid@f.T
            ax.plot(changed[:,0],changed[:,1],color='#91c9c1',lw=1)
    ax.set_aspect('equal');ax.set_xlim(-1.2,1.2);ax.set_ylim(-.85,.85)
    ax.tick_params(colors=fg)
    for spine in ax.spines.values():spine.set_color('#7e8d96')
    ax.set_title(label,color=fg)
    ax.set_xlabel(f'J = {np.linalg.det(f):.1f}; ‖Green strain‖ = {np.linalg.norm(green_strain(f)):.3f}',color=fg,fontsize=8)
fig.suptitle('A changing position is not necessarily a deformation of shape',color=fg)
for extension in ['svg','png']:fig.savefig(BASE/'figures'/f'12-kinematics.{extension}',dpi=150)
plt.close(fig)
print('Saved computed reference/shear/rotation comparison.')
