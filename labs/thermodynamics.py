"""Independent checks of MD integration and binary-solution thermodynamics.

The oscillator uses m=k=kBT=1. The solution example uses declared energy and
volume units; its quartic is a teaching model, not a fitted material model.
"""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

A=.12
OFFSET=.07
SLOPE=.2


def free_density(phi):
    x=np.asarray(phi)-.5
    return x**4-A*x*x+OFFSET+SLOPE*np.asarray(phi)


def derivative(phi):
    x=np.asarray(phi)-.5
    return 4*x**3-2*A*x+SLOPE


def curvature(phi):
    return 12*(np.asarray(phi)-.5)**2-2*A


def osmotic(phi):
    return phi*derivative(phi)-free_density(phi)+free_density(0)


def chemical(phi,pressure=.4,vp=2.,vs=1.):
    f=free_density(phi);d=derivative(phi)
    return vp*(pressure+f+(1-phi)*d),vs*(pressure+f-phi*d)


def gibbs(np_count,ns_count,pressure=.4,vp=2.,vs=1.):
    volume=np_count*vp+ns_count*vs
    return volume*(pressure+free_density(np_count*vp/volume))


def oscillator(h,steps=6000,euler=False):
    x,v=np.sqrt(2.),0.
    xs,vs,energies=[],[],[]
    for _ in range(steps):
        if euler:
            x,v=x+h*v,v-h*x
        else:
            half_v=v-.5*h*x
            x=x+h*half_v
            v=half_v-.5*h*x
        xs.append(x);vs.append(v);energies.append(.5*(x*x+v*v))
    return np.array(xs),np.array(vs),np.array(energies)


def main():
    # Central-difference force and thermodynamic derivatives.
    epsilon=1e-5
    for phi in [.1,.3,.5,.7,.9]:
        numeric=(free_density(phi+epsilon)-free_density(phi-epsilon))/(2*epsilon)
        assert np.isclose(numeric,derivative(phi),atol=1e-9)
        numeric=(osmotic(phi+epsilon)-osmotic(phi-epsilon))/(2*epsilon)
        assert np.isclose(numeric,phi*curvature(phi),atol=1e-9)
    np_count,ns_count=4.,11.
    phi=2*np_count/(2*np_count+ns_count)
    numeric_p=(gibbs(np_count+epsilon,ns_count)-gibbs(np_count-epsilon,ns_count))/(2*epsilon)
    numeric_s=(gibbs(np_count,ns_count+epsilon)-gibbs(np_count,ns_count-epsilon))/(2*epsilon)
    assert np.allclose([numeric_p,numeric_s],chemical(phi),atol=1e-9)
    # Gibbs-Duhem at fixed T,p: count-weighted chemical-potential changes cancel.
    dmu_p=(chemical(phi+epsilon)[0]-chemical(phi-epsilon)[0])/(2*epsilon)
    dmu_s=(chemical(phi+epsilon)[1]-chemical(phi-epsilon)[1])/(2*epsilon)
    assert abs(dmu_p)>1e-3 and np.isclose(np_count*dmu_p+ns_count*dmu_s,0,atol=1e-8)
    # Nontrivial common tangent; avoid the spurious equal-endpoint solution.
    left=brentq(lambda x:derivative(x)-SLOPE,.05,.35)
    right=1-left
    slope=(free_density(right)-free_density(left))/(right-left)
    assert np.allclose([derivative(left),derivative(right)],[slope,slope])
    assert np.allclose(chemical(left),chemical(right))
    assert np.isclose(osmotic(left),osmotic(right))
    spinodal=[.5-np.sqrt(A/6),.5+np.sqrt(A/6)]
    assert np.allclose(curvature(np.array(spinodal)),0,atol=1e-14)
    overall=.3
    rich_fraction=(overall-left)/(right-left)
    chord=(1-rich_fraction)*free_density(left)+rich_fraction*free_density(right)
    assert curvature(overall)>0 and free_density(overall)>chord
    # Affine changes of reference cannot change osmotic pressure.
    x=.37;constant,linear=3.,-7.
    transformed=x*(derivative(x)+linear)-(free_density(x)+constant+linear*x)+(free_density(0)+constant)
    assert np.isclose(transformed,osmotic(x))
    # Convex ideal dilute solute density phi(log phi-1) has Pi=phi in units kBT/vp.
    for x in [.001,.01,.1]:
        ideal_pi=x*np.log(x)-x*(np.log(x)-1)
        assert np.isclose(ideal_pi,x)
    _,_,energies=oscillator(.1)
    _,_,finer=oscillator(.05,12000)
    _,_,euler=oscillator(.1,500,euler=True)
    error=float(np.max(abs(energies-1)))
    fine_error=float(np.max(abs(finer-1)))
    assert error<.003 and 3.9<error/fine_error<4.1
    assert euler[-1]>100
    # Exact phase average on one oscillator energy shell versus canonical average.
    phases=np.linspace(0,2*np.pi,100000,endpoint=False)
    shell_x=np.sqrt(2)*np.cos(phases)
    assert np.isclose(np.mean(shell_x**2),1)
    assert np.isclose(np.mean(shell_x**4),1.5)
    h=2.1
    update=np.array([[1-h*h/2,h],[-h*(1-h*h/4),1-h*h/2]])
    assert np.max(abs(np.linalg.eigvals(update)))>1
    # Gradient-regularized conserved growth rate with M=1 and kappa=.01.
    kappa=.01;f2=float(curvature(.5))
    fastest=np.sqrt(-f2/(2*kappa))
    assert np.isclose(fastest,np.sqrt(12))
    # Maximize sigma(q)=-q^2(f''+kappa q^2) on a grid instead of reusing the formula.
    grid=np.linspace(0,np.sqrt(-f2/kappa),200001)
    assert abs(grid[np.argmax(-grid**2*(f2+kappa*grid**2))]-fastest)<1e-4
    report={'checks_passed':True,'units':'Declared dimensionless teaching model',
            'coexistence_compositions':[left,right],'spinodal_compositions':spinodal,
            'common_tangent_slope':float(slope),'metastable_overall_phi':overall,
            'metastable_curvature':float(curvature(overall)),
            'free_density_drop_on_separation':float(free_density(overall)-chord),
            'rich_phase_volume_fraction':float(rich_fraction),
            'velocity_verlet_max_energy_error_h_0p1':error,
            'velocity_verlet_max_energy_error_h_0p05':fine_error,
            'forward_euler_energy_after_500_steps_h_0p1':float(euler[-1]),
            'fixed_shell_x2':float(np.mean(shell_x**2)),
            'fixed_shell_x4':float(np.mean(shell_x**4)),
            'canonical_x2':1.,'canonical_x4':3.,
            'gradient_model_fastest_q':float(fastest)}
    path=Path(__file__).resolve().parent.parent/'qa'/'thermodynamics-lab.json'
    path.write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
