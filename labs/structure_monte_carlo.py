"""Exact scattering, Markov balance, correlation, pair-energy and image checks."""
import json
from pathlib import Path

import numpy as np


def debye(x):
    x = np.asarray(x,dtype=float)
    result = np.empty_like(x)
    small = abs(x)<1e-4
    result[small] = 1-x[small]/3+x[small]**2/12-x[small]**3/60
    result[~small] = 2*(np.expm1(-x[~small])+x[~small])/x[~small]**2
    return result


def finite_gaussian(q,links=100,b=1.):
    n = links+1
    s = np.arange(1,n)
    return (n+2*np.sum((n-s)*np.exp(-q*q*b*b*s/6)))/n**2


def sphere(q_radius):
    y = np.asarray(q_radius,dtype=float)
    f = np.empty_like(y)
    small = abs(y)<1e-3
    f[small] = 1-y[small]**2/10+y[small]**4/280
    f[~small] = 3*(np.sin(y[~small])-y[~small]*np.cos(y[~small]))/y[~small]**3
    return f*f


def lj(r,cutoff=2.5):
    if r >= cutoff: return 0.
    if r <= 0: return float('inf')
    value = lambda x: 4*(x**-12-x**-6)
    return value(r)-value(cutoff)


def total_energy(points):
    # Zero-rest-length Gaussian connectors, K=3 in kBT=1 units;
    # adjacent pairs omitted from this explicitly chosen nonbonded model.
    bonds = 1.5*np.sum(np.diff(points,axis=0)**2)
    pairs = sum(lj(np.linalg.norm(points[i]-points[j]))
                for i in range(len(points)) for j in range(i+2,len(points)))
    return float(bonds+pairs)


def local_delta(points,index,new):
    difference = 0.
    old = points[index]
    for j in (index-1,index+1):
        if 0<=j<len(points):
            difference += 1.5*(np.sum((new-points[j])**2)-np.sum((old-points[j])**2))
    for j in range(len(points)):
        if abs(index-j)>1:
            difference += lj(np.linalg.norm(new-points[j]))-lj(np.linalg.norm(old-points[j]))
    return float(difference)


def mh_matrix(probabilities,proposal,correct=True):
    p = np.asarray(probabilities)
    transition = np.zeros_like(proposal)
    for i in range(len(p)):
        for j in range(len(p)):
            if i==j or proposal[i,j]==0: continue
            ratio = p[j]/p[i]
            if correct: ratio *= proposal[j,i]/proposal[i,j]
            transition[i,j] = proposal[i,j]*min(1,ratio)
        transition[i,i] = 1-transition[i].sum()
    return transition


def integrated_correlation(values):
    centered = values-np.mean(values)
    n = len(centered)
    transform = np.fft.rfft(centered,n=2*n)
    cov = np.fft.irfft(transform*transform.conj(),n=2*n)[:n]/np.arange(n,0,-1)
    rho = cov/cov[0]
    # Initial positive pair sum; an estimate with finite-run uncertainty.
    pair_sum = 0.
    for lag in range(1,min(n//10,20000)-1,2):
        pair = rho[lag]+rho[lag+1]
        if pair<=0: break
        pair_sum += pair
    return float(.5+pair_sum)


def harmonic_run(delta,seed,steps=240000,burn=15000):
    rng = np.random.default_rng(seed)
    draws = rng.random((steps+burn,2))
    x, accepted = 0., 0
    values = np.empty(steps)
    for k,(proposal,uniform) in enumerate(draws):
        trial = x+delta*(proposal-.5)
        du = .5*(trial*trial-x*x)
        moved = np.log(max(uniform,np.finfo(float).tiny)) < min(0.,-du)
        if moved: x=trial
        if k>=burn:
            accepted += moved
            values[k-burn]=x*x  # Include retained old states on rejections.
    tau = integrated_correlation(values)
    blocks = values.reshape(80,-1).mean(axis=1)
    se = float(np.std(blocks,ddof=1)/np.sqrt(len(blocks)))
    mean = float(np.mean(values))
    assert abs(mean-1) < max(6*se,.04)
    return {'delta':delta,'acceptance':accepted/steps,'mean_x_squared':mean,
            'batch_standard_error':se,'tau_integrated_estimate':tau,
            'effective_samples_estimate':steps/(2*tau),'samples':steps,'burn':burn}


def main():
    # Homometric point sets: identical pair distances, different arrangements.
    first=np.array([0,1,4,10,12,17])
    second=np.array([0,1,8,11,13,17])
    distances=lambda a:sorted(abs(a[j]-a[i]) for i in range(len(a)) for j in range(i+1,len(a)))
    assert distances(first)==distances(second)
    assert not np.array_equal(first,second)
    assert not np.array_equal(np.sort(17-first),second)
    q_values=np.linspace(0,9,401)
    intensity=lambda a:abs(np.exp(1j*q_values[:,None]*a).sum(axis=1))**2
    assert np.allclose(intensity(first),intensity(second),atol=1e-11)
    assert np.isclose(debye(0),1)
    assert np.isclose(float(debye(1e6))*1e6,2,rtol=2e-6)
    links=100
    exact_rg2 = links*(links+2)/(6*(links+1))
    small_q=1e-4
    inferred = 3*(1-finite_gaussian(small_q,links))/small_q**2
    assert np.isclose(inferred,exact_rg2,rtol=1e-6)
    assert np.isclose(finite_gaussian(100,links),1/(links+1))
    assert np.isclose(sphere(0),1)
    assert np.isclose(3*(1-float(sphere(small_q)))/small_q**2,.6,rtol=1e-6)
    p=np.array([.5,.3,.2])
    proposal=np.array([[0.,.8,.2],[.3,0,.7],[.6,.4,0]])
    transition=mh_matrix(p,proposal)
    assert np.allclose(p@transition,p)
    flux=p[:,None]*transition
    assert np.allclose(flux,flux.T)
    wrong=mh_matrix(p,proposal,correct=False)
    wrong_residual=float(np.max(abs(p@wrong-p)))
    assert wrong_residual>.02
    two=mh_matrix(np.array([.8,.2]),np.array([[0.,1.],[1.,0.]]))
    assert np.allclose(np.array([.8,.2])@two,[.8,.2])
    # Counting accepted states only is the jump chain; its stationary law differs.
    jump=two-np.diag(np.diag(two));jump/=jump.sum(1,keepdims=True)
    values,vectors=np.linalg.eig(jump.T)
    accepted_only=np.real(vectors[:,np.argmin(abs(values-1))]);accepted_only/=accepted_only.sum()
    assert np.allclose(accepted_only,[.5,.5])
    points=np.array([[0.,0,0],[1.1,.1,0],[1.6,1.1,.2],[.4,1.6,.5],[.1,.8,1.6]])
    target=points[2]+[.1,-.04,.03]
    shifted=points.copy();shifted[2]=target
    assert np.isclose(local_delta(points,2,target),total_energy(shifted)-total_energy(points),atol=1e-11)
    assert abs(lj(2.5-1e-8))<1e-8 and lj(2.5)==0
    # Chain across x-boundary: reconstruct relative image positions before gyration.
    wrapped=np.array([9.8,.1,.4]);box=10.
    connectors=np.diff(wrapped);connectors-=box*np.rint(connectors/box)
    unwrapped=np.r_[wrapped[0],wrapped[0]+np.cumsum(connectors)]
    assert np.allclose(unwrapped,[9.8,10.1,10.4])
    assert np.isclose(np.var(unwrapped),.06)
    runs=[harmonic_run(delta,seed) for delta,seed in [(.15,21025),(2.,21026),(15.,21027)]]
    report={'checks_passed':True,'finite_gaussian_rg2':exact_rg2,
            'homometric_pair_distances':[int(x) for x in distances(first)],
            'homometric_gyration_variance':float(np.var(first)),
            'asymmetric_proposal_wrong_stationarity_residual':wrong_residual,
            'correct_transition_matrix':transition.tolist(),
            'rejection_example_stationary_probabilities':[.8,.2],
            'rejection_example_accepted_only_probabilities':accepted_only.tolist(),
            'wrapped_rg_squared':float(np.var(wrapped)), 'unwrapped_rg_squared':float(np.var(unwrapped)),
            'lj_at_2p5_sigma_unshifted':float(4*(2.5**-12-2.5**-6)),
            'harmonic_runs':runs}
    path=Path(__file__).resolve().parent.parent/'qa'/'structure-monte-carlo-lab.json'
    path.write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))


if __name__=='__main__': main()
