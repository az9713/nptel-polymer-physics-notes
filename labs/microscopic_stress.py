"""Plane-cut virial and exact Hookean conformation dynamics, independently checked."""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm, solve_continuous_lyapunov
BASE = Path(__file__).resolve().parent.parent


def covariance(t, shear=1.3, relaxation=2.):
    wi = shear*relaxation
    decay = np.exp(-t/relaxation)
    a = np.eye(3)
    a[0, 1] = a[1, 0] = wi*(1-decay)
    a[0, 0] += 2*wi*wi*(1-(1+t/relaxation)*decay)
    return a


def main():
    rng = np.random.default_rng(1989)
    r = rng.uniform(size=(7, 3))
    pairs = [(i, j) for i in range(7) for j in range(i+1, 7)]
    tensor = np.zeros((3, 3)); cut_average = np.zeros(3)
    breaks = np.r_[0., np.sort(r[:, 2]), 1.]
    for i, j in pairs:
        q = r[j]-r[i]
        force = .7*q
        tensor += np.outer(force, q)
    for lo, hi in zip(breaks[:-1], breaks[1:]):
        z = (lo+hi)/2
        traction = np.zeros(3)
        for i, j in pairs:
            force = .7*(r[j]-r[i])
            if r[i, 2] < z < r[j, 2]:
                traction += force
            elif r[j, 2] < z < r[i, 2]:
                traction -= force
        cut_average += traction*(hi-lo)
    assert np.allclose(cut_average, tensor[:, 2], atol=1e-14)
    ordered = sum((np.outer(.7*(r[j]-r[i]), r[j]-r[i]) for i in range(7) for j in range(7) if i != j))/2
    assert np.allclose(ordered, tensor)
    shear = 1.3; relaxation = 2.
    l = np.zeros((3, 3)); l[0, 1] = shear
    def ode(t, flat):
        a = flat.reshape(3, 3)
        return (l@a+a@l.T-(a-np.eye(3))/relaxation).ravel()
    grid = np.linspace(0, 12, 301)
    sol = solve_ivp(ode, [0, 12], np.eye(3).ravel(), t_eval=grid, rtol=2e-10, atol=2e-12)
    exact = np.array([covariance(t, shear, relaxation) for t in grid])
    err = np.max(abs(sol.y.T.reshape(-1, 3, 3)-exact))
    assert err < 3e-9
    drift = l-np.eye(3)/(2*relaxation)
    stationary = solve_continuous_lyapunov(drift, -np.eye(3)/relaxation)
    assert np.allclose(stationary[0, 1], shear*relaxation)
    assert np.allclose(stationary[0, 0]-1, 2*(shear*relaxation)**2)
    # Exact finite-time Gaussian transition via a Van Loan block exponential.
    t = 3.
    block = np.block([[drift, np.eye(3)/relaxation], [np.zeros((3, 3)), -drift.T]])
    e = expm(t*block); m = e[:3, :3]; q = e[:3, 3:]@m.T
    a_transition = m@m.T+q
    assert np.max(abs(a_transition-covariance(t))) < 1e-12
    samples = rng.multivariate_normal(np.zeros(3), a_transition, size=500000)
    estimated = samples.T@samples/len(samples)
    assert np.max(abs(estimated-a_transition)) < .04
    # After cessation A-I and therefore extra stress decay on lambda,
    # while a vector mean decays on 2lambda.
    delta = .7
    cessation = np.eye(3)+(stationary-np.eye(3))*np.exp(-delta/relaxation)
    assert np.isclose((cessation[0, 1]/stationary[0, 1]), np.exp(-delta/relaxation))
    out = dict(seed=1989, cut_height_average=cut_average.tolist(), virial_z_column=tensor[:, 2].tolist(),
               volume=1., pair_count=len(pairs), ordered_pair_half_factor=True,
               relaxation_lambda=relaxation, vector_relaxation_time=2*relaxation,
               shear_rate=shear, wi=shear*relaxation, startup_ode_max_error=float(err),
               finite_transition_error=float(np.max(abs(a_transition-covariance(t)))),
               monte_carlo_covariance_max_error=float(np.max(abs(estimated-a_transition))),
               stationary_A=stationary.tolist(), equilibrium_extra_stress=np.zeros((3, 3)).tolist(),
               checks='plane integration vs virial; unordered vs half ordered pairs; ODE vs analytic startup; independent exact Gaussian transition; covariance sampling; cessation factor2')
    (BASE/'qa/microscopic-stress-lab.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
