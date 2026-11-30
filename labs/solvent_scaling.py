"""Reproducible checks of virial, Flory, overlap, and shape calculations.

This minimizes a declared coarse-grained free energy. It does not simulate an
interacting molecular chain or measure a universal self-avoiding-walk exponent.
Lengths are in units of b; v and w are in b^3 and b^6, respectively.
"""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar


def square_well_v(beta_epsilon, diameter=1., reach=1.5):
    return 4 * np.pi * diameter**3 / 3 * (
        1 - (reach**3 - 1) * np.expm1(beta_epsilon))


def flory_free_energy(radius, segments, v, w):
    r, n = radius, segments
    return 1.5 * (r*r/n + n/(r*r)) + v*n*n/(2*r**3) + w*n**3/(6*r**6)


def flory_radius(segments, v, w=1.):
    # Optimize logarithmic radius; physical minimum cannot be negative.
    result = minimize_scalar(
        lambda log_r: flory_free_energy(np.exp(log_r), segments, v, w),
        bounds=(np.log(.01), np.log(segments*10)), method='bounded',
        options={'xatol':1e-11})
    assert result.success
    return float(np.exp(result.x))


def tensor(points):
    centered = np.asarray(points) - np.mean(points, axis=0)
    return centered.T @ centered / len(centered)


def anisotropy(eigenvalues):
    values = np.asarray(eigenvalues)
    total = np.sum(values, axis=-1)
    if np.any(total <= 0):
        raise ValueError('A zero-size conformation has undefined shape.')
    return 1.5 * np.sum(values*values, axis=-1) / total**2 - .5


def shape_sample(seed=15020, samples=20000, segments=100):
    rng = np.random.default_rng(seed)
    steps = rng.normal(size=(samples, segments, 3))
    steps /= np.linalg.norm(steps, axis=2, keepdims=True)
    nodes = np.concatenate((np.zeros((samples, 1, 3)), np.cumsum(steps, axis=1)), axis=1)
    nodes -= np.mean(nodes, axis=1, keepdims=True)
    tensors = np.einsum('sni,snj->sij', nodes, nodes)/(segments+1)
    eigenvalues = np.linalg.eigvalsh(tensors)
    traces = np.sum(eigenvalues, axis=1)
    kappa = anisotropy(eigenvalues)
    weighted = np.mean(kappa*traces**2)/np.mean(traces**2)
    return {'mean_tensor':np.mean(tensors,axis=0).tolist(),
            'mean_sorted_eigenvalues':np.mean(eigenvalues,axis=0).tolist(),
            'mean_kappa_squared':float(np.mean(kappa)),
            'kappa_standard_error':float(np.std(kappa,ddof=1)/np.sqrt(samples)),
            'ratio_of_averages':float(weighted),
            'mean_rg_squared':float(np.mean(traces)),
            'rg_standard_error':float(np.std(traces,ddof=1)/np.sqrt(samples)),
            'exact_finite_rg_squared':segments*(segments+2)/(6*(segments+1))}


def main():
    theta_depth = np.log1p(1/(1.5**3-1))
    assert abs(square_well_v(theta_depth)) < 1e-14
    theta_quad = quad(lambda r: 4*np.pi*r*r, 0, 1)[0]
    theta_quad += quad(lambda r: 4*np.pi*r*r*(-np.expm1(theta_depth)), 1, 1.5)[0]
    assert abs(theta_quad) < 1e-12
    assert square_well_v(0) > 0 and square_well_v(1) < 0
    depth = .3
    numeric = quad(lambda r: 4*np.pi*r*r, 0, 1)[0]
    numeric += quad(lambda r: 4*np.pi*r*r*(-np.expm1(depth)), 1, 1.5)[0]
    assert np.isclose(numeric, square_well_v(depth))
    # Pure ideal interpolation (w=0) is minimized at sqrt(N).
    assert np.isclose(flory_radius(1000,0,0), np.sqrt(1000), rtol=1e-6)
    ns = np.array([1e6,1e7,1e8])
    slopes = {}
    for label,v in [('good',.2),('theta',0),('poor',-.2)]:
        radii = np.array([flory_radius(n,v) for n in ns])
        slopes[label] = float(np.polyfit(np.log(ns),np.log(radii),1)[0])
        assert np.all(radii < ns)
    assert abs(slopes['good']-.6) < .003
    assert abs(slopes['theta']-.5) < .003
    assert abs(slopes['poor']-1/3) < .003
    assert np.isclose(anisotropy([1,1,1]),0)
    assert np.isclose(anisotropy([1,0,0]),1)
    assert np.isclose(anisotropy([1,1,0]),.25)
    points = np.array([[-2.,0,0],[1,1,0],[0,-1,1],[1,0,-1]])
    angle = .71
    q = np.array([[np.cos(angle),-np.sin(angle),0],
                  [np.sin(angle),np.cos(angle),0],[0,0,1]])
    original = np.linalg.eigvalsh(tensor(points))
    changed = np.linalg.eigvalsh(tensor(points@q.T+[7,-5,9]))
    assert np.allclose(original,changed)
    assert np.isclose(np.linalg.det(tensor(points)),np.prod(original))
    # Isotropically rotated rods: tensor average is spherical, every rod has kappa²=1.
    rng = np.random.default_rng(100)
    directions = rng.normal(size=(100000,3))
    directions /= np.linalg.norm(directions,axis=1,keepdims=True)
    rod_mean = directions.T@directions/len(directions)
    assert abs(anisotropy(np.linalg.eigvalsh(rod_mean))) < .0001
    sample = shape_sample()
    assert abs(sample['mean_rg_squared']-sample['exact_finite_rg_squared']) < 5*sample['rg_standard_error']
    assert .35 < sample['mean_kappa_squared'] < .45
    assert sample['ratio_of_averages'] > sample['mean_kappa_squared']+.05
    # c* in segment number / nm³; chain molar mass includes all N segments.
    n, b_nm, nu = 1000, 1., .6
    radius_nm = b_nm*n**nu
    c_star = n/radius_nm**3
    mass_g_per_litre = c_star*100/6.02214076e23*1e24
    report = {'model':'Declared Flory interpolation, not molecular simulation',
              'theta_beta_epsilon':float(theta_depth), 'large_n_slopes':slopes,
              'good_1000_radius_nm':radius_nm, 'overlap_segments_per_nm3':c_star,
              'overlap_mass_g_per_litre':mass_g_per_litre,
              'ideal_shape_sample':sample, 'checks_passed':True}
    target = Path(__file__).resolve().parent.parent/'qa'/'solvent-scaling-lab.json'
    target.write_text(json.dumps(report,indent=2),encoding='utf8')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
