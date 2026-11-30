"""Stokeslet, Gaussian preaverage and constant-mobility chain benchmarks.

Finite models use k=3kBT/b² so the spring ensemble matches the Gaussian
separations used in preaveraging. This is not a configuration-dependent
hydrodynamic Brownian simulation or an experimental fit.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

from rouse_modes import model as rouse_model

BASE = Path(__file__).resolve().parent.parent


def positive(*values):
    data = np.asarray(values, dtype=float)
    if np.any(~np.isfinite(data)) or np.any(data <= 0):
        raise ValueError("finite positive model scales required")


def oseen(vector, viscosity=1.):
    positive(viscosity)
    r = np.asarray(vector, dtype=float)
    if r.shape != (3,) or np.any(~np.isfinite(r)) or np.linalg.norm(r) <= 0:
        raise ValueError("finite nonzero three-vector required")
    radius = np.linalg.norm(r)
    direction = r/radius
    return (np.eye(3)+np.outer(direction, direction))/(8*np.pi*viscosity*radius)


def preaverage(beads, viscosity=1., segment=1., radius=.2, thermal_energy=1.):
    positive(viscosity, segment, radius, thermal_energy)
    spring = 3*thermal_energy/segment**2
    friction = 6*np.pi*viscosity*radius
    chain = rouse_model(beads, spring=spring, friction=friction,
                        thermal_energy=thermal_energy)
    distances = abs(np.arange(beads)[:, None]-np.arange(beads)[None, :])
    C = 1/(viscosity*segment*np.sqrt(6*np.pi**3))
    H = C/np.sqrt(np.maximum(distances, 1))
    np.fill_diagonal(H, 1/friction)
    values, vectors = np.linalg.eigh(H)
    if values[0] <= 0:
        raise ValueError("full preaveraged mobility is not positive")
    half = (vectors*np.sqrt(values))@vectors.T
    inverse_half = (vectors/np.sqrt(values))@vectors.T
    symmetric = spring*half@chain["L"]@half
    rates, modes = np.linalg.eigh(symmetric)
    assert abs(rates[0]) < 1e-12
    assert rates[1] > 0
    rates[0] = 0
    one = np.ones(beads)
    inverse_one = np.linalg.solve(H, one)
    D_short = thermal_energy*float(one@H@one)/beads**2
    D_long = thermal_energy/float(one@inverse_one)
    weights = inverse_one/float(one@inverse_one)
    cosine_mobility = chain["basis"].T@H@chain["basis"]
    return dict(chain=chain, H=H, C=C, half=half, inverse_half=inverse_half,
                H_eigenvalues=values, rates=rates, modes=modes,
                D_short=D_short, D_long=D_long, center_weights=weights,
                cosine_mobility=cosine_mobility)


def center_msd(system, lag):
    """Exact covariance of an arithmetic-center increment.

    Initial internal coordinates have canonical covariance and arithmetic
    center zero. Translation is unconfined. Spectral noise integration
    includes its zero mode explicitly.
    """
    if not np.isfinite(lag) or lag < 0:
        raise ValueError("finite nonnegative lag required")
    rates, modes = system["rates"], system["modes"]
    half, invhalf = system["half"], system["inverse_half"]
    difference = half@(modes*np.expm1(-rates*lag))@modes.T@invhalf
    integrated = np.full(len(rates), lag)
    integrated[1:] = -np.expm1(-2*rates[1:]*lag)/(2*rates[1:])
    noise = 2*system["chain"]["energy"]*half@(modes*integrated)@modes.T@half
    initial = system["chain"]["covariance"]
    covariance = difference@initial@difference.T+noise
    weights = np.ones(len(rates))/len(rates)
    return float(weights@covariance@weights)


def kernel_checks():
    point = np.array([.7, -1.1, .5])
    force = np.array([.3, .7, -.2])
    eta = 1.3
    step = 1e-5
    divergence = np.zeros(3)
    for a in range(3):
        shift = np.eye(3)[a]*step
        divergence += (oseen(point+shift, eta)[a]-oseen(point-shift, eta)[a])/(2*step)
    assert np.linalg.norm(divergence) < 2e-10
    def pressure(r):
        return float(force@r)/(4*np.pi*np.linalg.norm(r)**3)
    step = 1e-3
    laplace = np.zeros(3)
    gradient = np.zeros(3)
    for a in range(3):
        shift = np.eye(3)[a]*step
        laplace += ((oseen(point+shift, eta)+oseen(point-shift, eta)
                     -2*oseen(point, eta))@force)/step**2
        gradient[a] = (pressure(point+shift)-pressure(point-shift))/(2*step)
    residual = eta*laplace-gradient
    assert np.linalg.norm(residual) < 2e-7
    # Angular average of I+rhat rhat: Gauss-Legendre in cos(theta), uniform phi.
    nodes, weights = np.polynomial.legendre.leggauss(32)
    average = np.zeros((3, 3))
    for u, weight in zip(nodes, weights):
        for phi in np.arange(64)*2*np.pi/64:
            direction = np.array([np.sqrt(1-u*u)*np.cos(phi),
                                  np.sqrt(1-u*u)*np.sin(phi), u])
            average += weight*(np.eye(3)+np.outer(direction, direction))/(2*64)
    assert np.allclose(average, 4*np.eye(3)/3, atol=1e-14)
    radial = []
    for separation in (1., 4., 16.):
        b = 1.4
        alpha = 3/(2*b*b*separation)
        numerical = quad(lambda r: 4*np.pi*(alpha/np.pi)**1.5*r*np.exp(-alpha*r*r),
                         0, np.inf, epsabs=1e-12)[0]
        exact = math.sqrt(6/np.pi)/(b*math.sqrt(separation))
        assert np.isclose(numerical, exact, rtol=1e-11)
        radial.append({"contour_separation": separation, "inverse_r_mean": numerical,
                       "analytic_inverse_r_mean": exact})
    # Deliberately invalid overlap/far-field extrapolation, not a fluid prediction.
    self_mobility = np.eye(3)/(6*np.pi)
    coupling = oseen([1., 0, 0])
    invalid = np.block([[self_mobility, coupling], [coupling, self_mobility]])
    minimum = float(np.linalg.eigvalsh(invalid)[0])
    assert np.isclose(minimum, -1/(12*np.pi))
    return {"oseen_divergence_norm": float(np.linalg.norm(divergence)),
            "stokes_force_balance_residual": float(np.linalg.norm(residual)),
            "isotropic_matrix_average": average.tolist(),
            "radial_preaverages": radial,
            "invalid_overlap_minimum_mobility_eigenvalue": minimum}


def finite_checks(beads):
    system = preaverage(beads)
    chain, H = system["chain"], system["H"]
    L, energy, spring = chain["L"], chain["energy"], chain["spring"]
    c = system["center_weights"]
    assert np.isclose(np.sum(c), 1)
    assert np.allclose(c@H@L, 0, atol=1e-13)
    assert np.isclose(energy*c@H@c, system["D_long"])
    assert system["D_long"] <= system["D_short"]*(1+1e-13)
    # Verify stationary internal shape under a projected stochastic equation.
    P = np.eye(beads)-np.ones((beads, beads))/beads
    internal_drift = spring*P@H@L
    covariance = chain["covariance"]
    assert np.allclose(internal_drift@covariance+covariance@internal_drift.T,
                       2*energy*P@H@P, atol=3e-12)
    # Short-time slope and a late-time finite difference use full covariance.
    tiny = 1e-5/system["rates"][-1]
    assert np.isclose(center_msd(system, tiny)/(2*tiny),
                      system["D_short"], rtol=2e-5)
    tau = 1/system["rates"][1]
    delta = .01*tau
    slope = (center_msd(system, 30*tau+delta)-center_msd(system, 30*tau-delta))/(4*delta)
    assert np.isclose(slope, system["D_long"], rtol=2e-8)
    if beads == 8:
        # Independent direct matrix-exponential quadrature.
        lag = .3*tau
        A = spring*H@L
        propagator = expm(-A*lag)
        w = np.ones(beads)/beads
        start = float(w@(propagator-np.eye(beads))@covariance
                      @(propagator-np.eye(beads)).T@w)
        def integrand(t):
            left = expm(-A*t).T@w
            return float(2*energy*left@H@left)
        numerical = start+quad(integrand, 0, lag, epsabs=1e-12)[0]
        assert np.isclose(numerical, center_msd(system, lag), rtol=2e-11)
    M = system["cosine_mobility"]
    off = np.linalg.norm(M-np.diag(np.diag(M)))/np.linalg.norm(M)
    if beads > 3:
        assert off > .01
    return {"beads": beads, "minimum_H_eigenvalue": float(system["H_eigenvalues"][0]),
            "cosine_offdiagonal_norm_fraction": float(off),
            "D_short": system["D_short"], "D_long": system["D_long"],
            "fractional_long_time_correction": 1-system["D_long"]/system["D_short"],
            "slowest_internal_time": tau,
            "independent_late_MSD_slope": slope,
            "spring_consistent_with_Gaussian_b": spring}


def main():
    try:
        oseen([0, 0, 0])
    except ValueError:
        pass
    else:
        raise AssertionError("point self singularity accepted")
    kernels = kernel_checks()
    finite = [finite_checks(b) for b in (2, 8, 32, 64, 128)]
    bulk_integrals = []
    C = 1/np.sqrt(6*np.pi**3)
    for n in (4., 16., 64.):
        # s=u² removes the integrable endpoint singularity independently.
        numerical = quad(lambda u: 4*C*(n-u*u), 0, math.sqrt(n), epsabs=1e-12)[0]
        exact = 8*C*n**1.5/3
        assert np.isclose(numerical, exact, rtol=1e-12)
        bulk_integrals.append({"contour_length": n, "double_integral": numerical,
                               "projected_D": numerical/n**2})
    report = {"passed": True,
              "scope": "Declared constant preaveraged Gaussian model; no full fluctuating-hydrodynamic or empirical validation.",
              "model_scales": {"eta": 1, "b": 1, "kBT": 1, "bead_radius": .2, "spring": 3},
              "kernels": kernels, "finite_chains": finite, "bulk_integrals": bulk_integrals}
    (BASE/'qa/zimm-hydrodynamics-lab.json').write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"passed": True, "kernel_checks": kernels,
                      "finite_chains": finite}, indent=2))


if __name__ == "__main__":
    main()
