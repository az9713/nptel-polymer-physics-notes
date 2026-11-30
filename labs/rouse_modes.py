"""Finite Rouse-mode benchmarks with exact spectral Gaussian dynamics.

The default dimensionless scales are k=zeta=kBT=1. The chain has B beads and
B-1 springs. Internal equilibrium is sampled in the zero-center frame;
center diffusion is tested separately. No physical timestep integration or
experimental data fit is hidden in the spectral propagator.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

BASE = Path(__file__).resolve().parent.parent


def model(beads, spring=1., friction=1., thermal_energy=1.):
    if isinstance(beads, bool) or not isinstance(beads, (int, np.integer)) or beads < 2:
        raise ValueError("integer bead count >=2 required")
    scales = np.array([spring, friction, thermal_energy], dtype=float)
    if not np.all(np.isfinite(scales)) or np.any(scales <= 0):
        raise ValueError("finite positive spring, friction and thermal energy required")
    edges = np.zeros((beads-1, beads))
    for i in range(beads-1):
        edges[i, i:i+2] = [-1, 1]
    laplacian = edges.T @ edges
    p = np.arange(beads)
    cosine = np.cos(np.pi*(np.arange(beads)[:, None]+.5)*p[None, :]/beads)
    basis = cosine * np.sqrt(2/beads)
    basis[:, 0] = 1/math.sqrt(beads)
    eigenvalues = 4*np.sin(np.pi*p/(2*beads))**2
    variances = np.zeros(beads)
    variances[1:] = thermal_energy/(spring*eigenvalues[1:])
    covariance = (basis*variances) @ basis.T
    endpoints = basis[-1]-basis[0]
    end_weights = 3*variances*endpoints**2
    tau_one = friction/(spring*eigenvalues[1])
    rg_squared = 3*np.trace(covariance)/beads
    diffusion = thermal_energy/(beads*friction)
    return dict(beads=beads, spring=spring, friction=friction, energy=thermal_energy,
                L=laplacian, cosine=cosine, basis=basis, eigenvalues=eigenvalues,
                variances=variances, covariance=covariance, endpoint_projection=endpoints,
                end_weights=end_weights, tau_one=tau_one, rg_squared=rg_squared,
                diffusion=diffusion)


def end_correlation(chain, times):
    lags = np.asarray(times, dtype=float)
    if np.any(~np.isfinite(lags)) or np.any(lags < 0):
        raise ValueError("finite nonnegative lags required")
    rates = chain["spring"]/chain["friction"] * chain["eigenvalues"]
    return np.sum(chain["end_weights"]*np.exp(-lags[..., None]*rates), axis=-1)


def finite_checks(beads, rng):
    c = model(beads)
    L, U, lam = c["L"], c["basis"], c["eigenvalues"]
    assert np.allclose(U.T@U, np.eye(beads), atol=2e-14)
    assert np.allclose(L@U, U*lam, atol=2e-14)
    numerical = np.linalg.eigvalsh(L)
    assert np.allclose(numerical, lam, atol=2e-14)
    position = rng.standard_normal((beads, 3))
    velocity = rng.standard_normal((beads, 3))
    X = c["cosine"].T@position/beads
    reconstructed = X[0]+2*c["cosine"][:, 1:]@X[1:]
    assert np.allclose(reconstructed, position, atol=3e-13)
    Q = U.T@position
    energy_bonds = .5*np.sum(np.diff(position, axis=0)**2)
    energy_modes = .5*np.sum(lam[:, None]*Q**2)
    assert np.isclose(energy_bonds, energy_modes, rtol=1e-13)
    direct_force = np.zeros_like(position)
    for i in range(beads-1):
        force = position[i+1]-position[i]
        direct_force[i] += force
        direct_force[i+1] -= force
    assert np.allclose(direct_force, -L@position)
    assert np.allclose(np.sum(direct_force, axis=0), 0, atol=2e-14)
    friction_modes = np.full(beads, 2*beads, dtype=float)
    friction_modes[0] = beads
    Xdot = c["cosine"].T@velocity/beads
    assert np.isclose(np.sum(velocity**2), np.sum(friction_modes[:, None]*Xdot**2))
    force_projection = 2*c["cosine"].T.copy()
    force_projection[0] = 1
    assert np.allclose(2*force_projection@force_projection.T,
                       2*np.diag(friction_modes), atol=1e-10)
    mean_end_squared = float(np.sum(c["end_weights"]))
    assert np.isclose(mean_end_squared, 3*(beads-1), rtol=2e-13)
    expected_rg = (beads*beads-1)/(2*beads)
    assert np.isclose(c["rg_squared"], expected_rg, rtol=2e-13)
    ratio = c["diffusion"]*c["tau_one"]/c["rg_squared"]
    independent_ratio = 1/(2*(beads*beads-1)*math.sin(math.pi/(2*beads))**2)
    assert np.isclose(ratio, independent_ratio, rtol=2e-13)
    w = np.zeros(beads)
    w[-1], w[0] = 1, -1
    for scaled_time in (0, .1, 1., 3.):
        t = scaled_time*c["tau_one"]
        propagated = expm(-L*t)@c["covariance"]
        direct = float(3*w@propagated@w)
        assert np.isclose(direct, end_correlation(c, t), rtol=5e-11, atol=2e-10)
    return {"beads": beads, "springs": beads-1, "end_squared": mean_end_squared,
            "Rg_squared": c["rg_squared"], "tau_one": c["tau_one"],
            "D_cm": c["diffusion"], "consistency_ratio": ratio,
            "first_mode_variance_fraction": float(c["end_weights"][1]/mean_end_squared)}


def continuum_checks():
    length = 32.
    coefficients = np.array([.2, -.5, .7, 0, .1])
    indices = np.arange(1, len(coefficients))
    def curve(n):
        return coefficients[0]+2*np.sum(coefficients[1:]*np.cos(indices*np.pi*n/length))
    def second(n):
        return -2*np.sum(coefficients[1:]*(indices*np.pi/length)**2
                         *np.cos(indices*np.pi*n/length))
    for p, expected in enumerate(coefficients):
        projection = quad(lambda n: curve(n)*math.cos(p*math.pi*n/length)/length,
                          0, length, epsabs=1e-12)[0]
        stiffness_projection = quad(lambda n: second(n)*math.cos(p*math.pi*n/length)/length,
                                    0, length, epsabs=1e-12)[0]
        assert np.isclose(projection, expected, atol=1e-13)
        assert np.isclose(stiffness_projection, -(p*math.pi/length)**2*expected, atol=1e-13)
    odd = np.arange(1, 100000, 2)
    equal_sum = float(8/np.pi**2*np.sum(1/odd**2))
    assert abs(equal_sum-1) < 5e-6  # explicit finite tail, not an exact infinite sum
    assert np.isclose(math.exp(-8)/9, 3.727362532250132e-5)
    return {"checked_projection_modes": len(coefficients),
            "truncated_odd_sum": equal_sum, "cutoff": 99999,
            "continuum_ratio": 2/np.pi**2,
            "first_mode_fraction": 8/np.pi**2,
            "third_to_first_at_tau_one": math.exp(-8)/9}


def ensemble_checks(rng, samples=80000):
    chain = model(33)
    std = np.sqrt(chain["variances"][1:])
    projection = chain["endpoint_projection"][1:]
    endpoint_variance = float(np.sum(chain["variances"][1:]*projection**2))
    results = []
    for scaled in (.1, 1., 3.):
        lag = scaled*chain["tau_one"]
        a = np.exp(-chain["eigenvalues"][1:]*lag)
        initial = rng.standard_normal((samples, 32))*std
        final = initial*a + rng.standard_normal((samples, 32))*std*np.sqrt(1-a*a)
        end_initial, end_final = initial@projection, final@projection
        estimate = float(np.mean(end_initial*end_final))
        expected = float(end_correlation(chain, lag)/3)
        standard_error = math.sqrt((endpoint_variance**2+expected**2)/samples)
        assert abs(estimate-expected) < 6*standard_error
        assert abs(float(np.mean(end_initial**2))-endpoint_variance) < (
            6*endpoint_variance*math.sqrt(2/samples))
        com_increment = math.sqrt(2*chain["diffusion"]*lag)*rng.standard_normal(samples)
        expected_com = 2*chain["diffusion"]*lag
        estimated_com = float(np.mean(com_increment**2))
        assert abs(estimated_com-expected_com) < 6*expected_com*math.sqrt(2/samples)
        results.append({"scaled_lag": scaled, "samples": samples,
                        "one_coordinate_end_covariance_estimate": estimate,
                        "one_coordinate_end_covariance_exact": expected,
                        "covariance_standard_error": standard_error,
                        "one_coordinate_COM_MSD": estimated_com,
                        "one_coordinate_COM_MSD_exact": expected_com})
    return results


def main():
    for invalid in (1, 3.5, True):
        try:
            model(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid bead count accepted")
    rng = np.random.default_rng(20261130)
    finite = [finite_checks(n, rng) for n in (2, 3, 8, 33, 64)]
    base, rescaled = model(33), model(33, spring=.7, friction=2.2, thermal_energy=3.1)
    assert np.isclose(rescaled["rg_squared"]/base["rg_squared"], 3.1/.7)
    assert np.isclose(rescaled["tau_one"]/base["tau_one"], 2.2/.7)
    assert np.isclose(rescaled["diffusion"]/base["diffusion"], 3.1/2.2)
    rescaled_ratio = rescaled["diffusion"]*rescaled["tau_one"]/rescaled["rg_squared"]
    assert np.isclose(rescaled_ratio, base["diffusion"]*base["tau_one"]/base["rg_squared"])
    continuum = continuum_checks()
    ensembles = ensemble_checks(rng)
    report = {"passed": True, "model_scales": {"spring": 1, "friction": 1, "kBT": 1},
              "scope": "Exact finite Gaussian/free-draining model benchmarks, not empirical validation.",
              "seed": 20261130, "finite_chains": finite, "continuum": continuum,
              "independent_parameter_rescaling_ratio": rescaled_ratio,
              "endpoint_ensembles": ensembles,
              "sampling_rule": "Independent lag ensembles within six analytic standard errors."}
    (BASE/'qa/rouse-modes-lab.json').write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"passed": True, "finite_chains": finite,
                      "continuum": continuum, "endpoint_ensembles": len(ensembles)}, indent=2))


if __name__ == "__main__":
    main()
