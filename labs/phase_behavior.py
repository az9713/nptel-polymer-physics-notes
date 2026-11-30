"""Exact small-lattice and mean-field phase calculations with independent checks.

g is free energy per lattice site divided by kBT; phi is segment volume fraction.
N_A,N_B count reference-volume cells per molecule, not numbers of molecules.
"""
import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq,least_squares
from scipy.special import logsumexp,xlogy


def g(phi,chi,na=1.,nb=1.):
    p=np.asarray(phi)
    return xlogy(p,p)/na+xlogy(1-p,1-p)/nb+chi*p*(1-p)


def gp(phi,chi,na=1.,nb=1.):
    p=np.asarray(phi)
    return (np.log(p)+1)/na-(np.log1p(-p)+1)/nb+chi*(1-2*p)


def gpp(phi,chi,na=1.,nb=1.):
    return 1/(na*np.asarray(phi))+1/(nb*(1-np.asarray(phi)))-2*chi


def critical(na=1.,nb=1.):
    return np.sqrt(nb)/(np.sqrt(na)+np.sqrt(nb)),.5*(na**-.5+nb**-.5)**2


def spinodal(chi,na=1.,nb=1.):
    pc,xc=critical(na,nb)
    if chi<=xc:raise ValueError('Distinct spinodal endpoints require chi > chi_c.')
    return brentq(lambda p:gpp(p,chi,na,nb),1e-14,pc),brentq(lambda p:gpp(p,chi,na,nb),pc,1-1e-14)


def binodal(chi,na=1.,nb=1.):
    lo,hi=spinodal(chi,na,nb)
    def residual(variables):
        a=np.exp(variables[0]);b=variables[1]
        slope=(g(b,chi,na,nb)-g(a,chi,na,nb))/(b-a)
        return [gp(a,chi,na,nb)-gp(b,chi,na,nb),slope-gp(b,chi,na,nb)]
    result=least_squares(residual,[np.log(lo*.15),(hi+1)/2],
                         bounds=([-700,hi+1e-10],[np.log(lo)-1e-9,1-1e-12]),
                         xtol=1e-13,ftol=1e-13,gtol=1e-13,max_nfev=2000)
    assert result.success and np.linalg.norm(result.fun)<1e-8
    a,b=np.exp(result.x[0]),result.x[1]
    slope=gp(a,chi,na,nb)
    points=np.linspace(a,b,500)
    assert np.min(g(points,chi,na,nb)-(g(a,chi,na,nb)+slope*(points-a))) > -1e-8
    return float(a),float(b)


def osmotic(phi,chi,n=1.):
    # Pi * v0 / (kBT); pure solvent baseline g(0)=0.
    return -np.log1p(-np.asarray(phi))-(1-1/n)*np.asarray(phi)-chi*np.asarray(phi)**2


def square_lattice_contacts(side=4,solute=8):
    sites=side*side
    edges=[]
    for row in range(side):
        for col in range(side):
            i=row*side+col
            edges.extend([(i,row*side+(col+1)%side),(i,((row+1)%side)*side+col)])
    assert len({tuple(sorted(edge)) for edge in edges})==2*sites
    counts=[]
    for occupied in itertools.combinations(range(sites),solute):
        pattern=np.zeros(sites,dtype=int);pattern[list(occupied)]=1
        counts.append(sum(pattern[i]!=pattern[j] for i,j in edges))
    return np.array(counts)


def lattice_thermo(beta_j,counts):
    log_z=float(logsumexp(-beta_j*counts))
    weights=np.exp(-beta_j*counts-log_z)
    mean=float(weights@counts)
    variance=float(weights@(counts-mean)**2)
    upper=beta_j*float(np.mean(counts))-np.log(len(counts))
    assert -log_z<=upper+1e-12
    return log_z,mean,variance,float(upper)


def ternary_g(fractions,chis=(-10.,1.9,1.9)):
    a,b,c=fractions;ab,bc,ca=chis
    return float(np.sum(xlogy(fractions,fractions))+ab*a*b+bc*b*c+ca*c*a)


def main():
    assert math.comb(15,5)==3003
    counts=square_lattice_contacts()
    assert len(counts)==math.comb(16,8)==12870
    exact_uniform=4*8*8/15
    assert np.isclose(np.mean(counts),exact_uniform)
    beta_j=.3
    lz,mean,var,upper=lattice_thermo(beta_j,counts)
    delta=1e-4
    left=lattice_thermo(beta_j-delta,counts)[0];right=lattice_thermo(beta_j+delta,counts)[0]
    assert np.isclose(-(right-left)/(2*delta),mean,rtol=1e-7)
    assert np.isclose((right-2*lz+left)/delta**2,var,rtol=1e-6)
    sym=binodal(2.5)
    assert np.isclose(sym[0]+sym[1],1,atol=1e-8)
    assert np.allclose(gp(np.array(sym),2.5),0,atol=1e-8)
    polymer=binodal(.7,100,1)
    assert np.allclose(osmotic(np.array(polymer),.7,100),osmotic(polymer[0],.7,100),atol=1e-8)
    critical_table=[]
    for n in [1,100,200,300,1000,10000]:
        pc,xc=critical(n,1)
        assert abs(gpp(pc,xc,n,1))<1e-12
        assert abs(-1/(n*pc**2)+1/(1-pc)**2)<1e-11
        critical_table.append({'N':n,'phi_c':float(pc),'chi_c':float(xc)})
    assert np.allclose(critical(1000,1000),(.5,.002),rtol=1e-12)
    assert gpp(critical(1000,1)[0],.52,1000,1)>0
    assert .52>critical(10000,1)[1]
    p=.23;chi=.6;n=100
    eps=1e-5
    numeric=(osmotic(p+eps,chi,n)-osmotic(p-eps,chi,n))/(2*eps)
    assert np.isclose(numeric,p*gpp(p,chi,n),atol=1e-9)
    # Match the dilute osmotic series, including the chain rather than segment term.
    p=1e-3
    series=p/n+(.5-chi)*p*p+p**3/3+p**4/4
    assert abs(osmotic(p,chi,n)-series)<1e-14
    # Every isolated binary is convex, while this constrained ternary Hessian is not.
    h=np.array([[2.2,-10.8],[-10.8,2.2]])
    eigenvalues=np.linalg.eigvalsh(h)
    assert np.allclose(eigenvalues,[-8.6,13.])
    assert all(4-2*x>0 for x in [-10,1.9,1.9])
    center=np.ones(3)/3;direction=np.array([1.,1.,-2.])*1e-4
    change=.5*(ternary_g(center+direction)+ternary_g(center-direction))-ternary_g(center)
    assert change<0 and np.isclose(change/1e-8,-8.6,rtol=1e-6)
    report={'checks_passed':True,'square_lattice':{'side':4,'sites':16,'solute_sites':8,
            'configurations':len(counts),'uniform_mean_unlike_contacts':float(np.mean(counts)),
            'independent_site_estimate':16.,'beta_J':beta_j,'log_Z':lz,
            'mean_unlike_contacts':mean,'variance_unlike_contacts':var,
            'exact_F_over_kBT':-lz,'uniform_trial_F_bound_over_kBT':upper},
            'symmetric_chi_2p5_binodal':sym,'polymer_N100_chi_0p7_binodal':polymer,
            'critical_table':critical_table,
            'finite_chain_no_separation_example':{'N':1000,'chi':.52,'v_over_v0':1-2*.52,
            'minimum_curvature':float(gpp(critical(1000,1)[0],.52,1000,1))},
            'ternary_hessian_eigenvalues':eigenvalues.tolist(),
            'ternary_equal_volume_perturbation_free_energy_change':float(change)}
    target=Path(__file__).resolve().parent.parent/'qa'/'phase-behavior-lab.json'
    target.write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
