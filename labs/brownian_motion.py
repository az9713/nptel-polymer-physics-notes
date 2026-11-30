"""Brownian-model checks, exact Gaussian endpoints, and explicit limitations.

All stochastic endpoints use stationary initial velocity; separate lags use
independent endpoint ensembles. No claim of independent increments within a
single inertial trajectory or a microscope-data fit is made.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

BASE = Path(__file__).resolve().parent.parent


def positive_parameters(mass, friction, thermal_energy):
    values = np.asarray([mass, friction, thermal_energy], dtype=float)
    if not np.all(np.isfinite(values)) or np.any(values <= 0):
        raise ValueError("finite positive mass, friction and thermal energy required")
    return mass / friction, thermal_energy / friction, thermal_energy / mass


def msd(lag, mass=1.0, friction=1.0, thermal_energy=1.0):
    tau, diffusion, _ = positive_parameters(mass, friction, thermal_energy)
    times = np.asarray(lag, dtype=float)
    if np.any(~np.isfinite(times)) or np.any(times < 0):
        raise ValueError("finite nonnegative lags required")
    z = times / tau
    # z + expm1(-z) loses relative accuracy in the ballistic limit.
    small = z*z/2 - z**3/6 + z**4/24 - z**5/120 + z**6/720
    return 2 * diffusion * tau * np.where(z < 1e-3, small, z + np.expm1(-z))


def innovation_covariance(lag, mass=1.0, friction=1.0, thermal_energy=1.0):
    """Covariance ordered as (displacement innovation, velocity innovation).

    This teaching sampler resolves h/tau >= 1e-5. Smaller steps are rejected
    explicitly rather than accepting an ill-conditioned Cholesky factor.
    """
    tau, diffusion, variance_v = positive_parameters(mass, friction, thermal_energy)
    if not np.isfinite(lag) or lag <= 0 or lag / tau < 1e-5:
        raise ValueError("positive resolved step h/tau >= 1e-5 required")
    z = lag / tau
    b = -np.expm1(-z)
    variance_noise_v = variance_v * (-np.expm1(-2*z))
    cross = diffusion * b*b
    if z <= 0.1:
        # Integral_0^z (1-exp(-u))^2 du: stable near the origin.
        shape = sum(((-2)**n - 2*(-1)**n) * z**(n+1) /
                    (math.factorial(n)*(n+1)) for n in range(2, 17))
    else:
        shape = z - 2*b + (-np.expm1(-2*z))/2
    variance_noise_x = 2 * diffusion * tau * shape
    matrix = np.array([[variance_noise_x, cross], [cross, variance_noise_v]])
    if np.linalg.det(matrix) <= 0:
        raise ValueError("unresolved innovation covariance")
    return matrix


def endpoint_ensemble(lag, rng, samples=120000):
    """Dimensionless m=zeta=kBT=1; independent Maxwell initial velocities."""
    matrix = innovation_covariance(lag)
    innovations = rng.standard_normal((samples, 2)) @ np.linalg.cholesky(matrix).T
    initial_velocity = rng.standard_normal(samples)
    a = math.exp(-lag)
    displacement = (-math.expm1(-lag))*initial_velocity + innovations[:, 0]
    velocity = a*initial_velocity + innovations[:, 1]
    estimated_msd = float(np.mean(displacement**2))
    expected_msd = float(msd(lag))
    msd_se = expected_msd * math.sqrt(2/samples)
    estimated_covariance = float(np.mean(initial_velocity*velocity))
    covariance_se = math.sqrt((1+a*a)/samples)
    assert abs(estimated_msd-expected_msd) < 6*msd_se
    assert abs(estimated_covariance-a) < 6*covariance_se
    assert abs(float(np.mean(velocity**2))-1) < 6*math.sqrt(2/samples)
    return {"lag_over_tau": lag, "samples": samples,
            "estimated_msd": estimated_msd, "exact_msd": expected_msd,
            "msd_standard_error": msd_se,
            "estimated_velocity_covariance": estimated_covariance,
            "exact_velocity_covariance": a}


def main():
    for bad in (-1, 0, math.nan):
        try:
            positive_parameters(bad, 1, 1)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid mass accepted")
    try:
        innovation_covariance(1e-8)
    except ValueError:
        pass
    else:
        raise AssertionError("unresolved time step accepted")
    deterministic = []
    for t in (1e-3, 0.02, 0.1, 0.5, 1, 10, 50):
        integrated_msd = 2*quad(lambda s: (t-s)*math.exp(-s), 0, t,
                               epsabs=1e-13, epsrel=1e-12)[0]
        assert np.isclose(integrated_msd, msd(t), rtol=1e-10, atol=1e-15)
        matrix = innovation_covariance(t)
        kernels = [
            lambda u: math.sqrt(2)*(-math.expm1(-u)),
            lambda u: math.sqrt(2)*math.exp(-u),
        ]
        independent = np.array([[quad(lambda u: kernels[i](u)*kernels[j](u),
                                     0, t, epsabs=1e-14, epsrel=1e-12)[0]
                                 for j in range(2)] for i in range(2)])
        assert np.allclose(matrix, independent, rtol=1e-9, atol=1e-15)
        deterministic.append({"lag": t, "msd": float(msd(t)),
                              "quadrature_msd": integrated_msd,
                              "innovation_covariance": matrix.tolist()})
    assert np.isclose(msd(1e-8)/1e-16, 1, rtol=1e-8)
    ratio_at_ten = float(msd(10)/20)
    assert np.isclose(ratio_at_ten, 0.9000045399929762)
    assert np.isclose(quad(lambda t: math.exp(-t), 0, np.inf)[0], 1)

    # Stationary canonical oscillator: x-even, v-odd, no decay required.
    oscillator = np.array([[0., 1.], [-4., 0.]])
    equilibrium = np.diag([.25, 1.])
    for t in np.linspace(-4, 4, 41):
        covariance = expm(oscillator*t) @ equilibrium
        assert np.isclose(covariance[0, 1], .5*math.sin(2*t))
        assert np.isclose(covariance[1, 0], -.5*math.sin(2*t))
        assert np.isclose(covariance[0, 0], .25*math.cos(2*t))

    # Stationary rotating OU process with time-even coordinates and circulation.
    damping, angular, bath_diffusion = 1., 2., .7
    rotation = np.array([[0., -1.], [1., 0.]])
    drift = -damping*np.eye(2) + angular*rotation
    stationary = bath_diffusion/damping*np.eye(2)
    assert np.allclose(drift@stationary+stationary@drift.T
                       +2*bath_diffusion*np.eye(2), 0)
    x = np.array([.5, -.2])
    current_over_density = drift@x + bath_diffusion*np.linalg.solve(stationary, x)
    assert np.allclose(current_over_density, angular*rotation@x)
    assert np.linalg.norm(current_over_density) > 0

    # Trap variance recurrences provide an exact discretization-bias test.
    spring, drag, energy, step = 2., 1., 1., .25
    rate, exact_variance = spring/drag, energy/spring
    euler_decay = 1-rate*step
    exact_decay = math.exp(-rate*step)
    euler_variance = exact_variance/(1-rate*step/2)
    s_euler = s_exact = 0.
    for _ in range(150):
        s_euler = euler_decay**2*s_euler + 2*energy/drag*step
        s_exact = exact_decay**2*s_exact + exact_variance*(1-exact_decay**2)
    assert np.isclose(s_euler, euler_variance, rtol=1e-13)
    assert np.isclose(s_exact, exact_variance, rtol=1e-13)
    assert np.isclose(s_euler/s_exact, 4/3)

    # Pair-spring translation invariance; no unperformed Rouse-mode analysis.
    n = 7
    edges = np.zeros((n-1, n))
    for i in range(n-1):
        edges[i, i] = -1
        edges[i, i+1] = 1
    hessian = edges.T@edges
    assert np.allclose(hessian@np.ones(n), 0)
    center_weights = np.ones(n)/n
    assert np.isclose(center_weights@(2*np.eye(n))@center_weights, 2/n)

    # SI values use explicit illustrative specimen inputs.
    kb, temperature, radius, density, viscosity = 1.380649e-23, 300., .5e-6, 1e3, 1e-3
    mass = 4*math.pi*radius**3*density/3
    friction = 6*math.pi*viscosity*radius
    tau, diffusion, velocity_variance = positive_parameters(mass, friction, kb*temperature)
    physical = {"mass_kg": mass, "friction_kg_per_s": friction, "tau_s": tau,
                "D_um2_per_s": diffusion*1e12,
                "thermal_speed_m_per_s": math.sqrt(velocity_variance),
                "one_second_rms_um": math.sqrt(float(msd(1, mass, friction, kb*temperature)))*1e6,
                "trap_tau_s_at_1e-6_N_per_m": friction/1e-6,
                "trap_position_rms_nm": math.sqrt(kb*temperature/1e-6)*1e9}
    localization = .03
    observation_lag = .01
    apparent = diffusion*1e12 + localization**2/observation_lag
    assert np.isclose(apparent-diffusion*1e12, .09)
    physical["naive_D_with_localization_um2_per_s"] = apparent
    rng = np.random.default_rng(20261130)
    ensembles = [endpoint_ensemble(t, rng) for t in (.02, .1, .5, 1, 2, 10, 50)]
    receipt = {"passed": True,
               "scope": "Analytic/quadrature and exact endpoint-ensemble checks of declared models; no experimental fit.",
               "seed": 20261130, "sampling_criterion": "Within six analytic standard errors; independent lag ensembles.",
               "deterministic": deterministic, "endpoint_ensembles": ensembles,
               "oscillator_cross_parity": "verified by independent matrix exponential",
               "stationary_rotating_current_over_density": current_over_density.tolist(),
               "euler_to_exact_trap_variance_ratio": s_euler/s_exact,
               "physical_example": physical}
    target = BASE/'qa/brownian-motion-lab.json'
    target.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps({"passed": True, "deterministic_lags": len(deterministic),
                      "independent_endpoint_ensembles": len(ensembles),
                      "physical_example": physical}, indent=2))


if __name__ == "__main__":
    main()
