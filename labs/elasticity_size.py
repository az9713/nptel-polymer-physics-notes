"""Independent checks of finite extension, sphere sampling, and gyration."""
import math

import numpy as np
from scipy.optimize import brentq


def langevin(alpha):
    if abs(alpha) < 1e-3:
        return alpha / 3 - alpha**3 / 45 + 2 * alpha**5 / 945
    return 1 / math.tanh(alpha) - 1 / alpha


def inverse_langevin(fraction):
    if not 0 <= fraction < 1:
        raise ValueError("extension fraction must lie in [0, 1)")
    if fraction == 0:
        return 0.
    upper = max(1., 2 / (1 - fraction))
    return brentq(lambda a: langevin(a) - fraction, 0, upper)


def gyration_squared(points):
    points = np.asarray(points, dtype=float)
    if points.ndim != 2 or len(points) == 0:
        raise ValueError("nonempty array of point coordinates required")
    centered = points - points.mean(axis=0)
    return np.mean(np.sum(centered**2, axis=1))


def gyration_pair_squared(points):
    points = np.asarray(points, dtype=float)
    differences = points[:, None, :] - points[None, :, :]
    return np.sum(differences**2) / (2 * len(points)**2)


def sphere_directions(count, rng):
    u = rng.uniform(-1, 1, size=count)
    phi = rng.uniform(0, 2 * math.pi, size=count)
    transverse = np.sqrt(1 - u**2)
    return np.column_stack((transverse * np.cos(phi),
                            transverse * np.sin(phi), u))


def run_checks():
    rng = np.random.default_rng(20261130)
    for fraction in [.1, .5, .8]:
        exact = inverse_langevin(fraction)
        assert math.isclose(langevin(exact), fraction, abs_tol=1e-10)
        print(f"Extension {fraction}: force={exact:.9f}; Gaussian={3*fraction:.9f}")
    for fraction in [-.01, 1, 2, float('nan')]:
        try:
            inverse_langevin(fraction)
        except ValueError:
            pass
        else:
            raise AssertionError("accepted inadmissible extension")
    directions = sphere_directions(200000, rng)
    covariance = directions.T @ directions / len(directions)
    assert np.max(np.abs(covariance - np.eye(3) / 3)) < .005
    assert np.max(np.abs(directions.mean(axis=0))) < .005
    assert np.allclose(np.sum(directions**2, axis=1), 1)
    theta = rng.uniform(0, math.pi, size=200000)
    bad_z_second = float(np.mean(np.cos(theta)**2))
    assert abs(bad_z_second - .5) < .005
    print("Correct sampler diagonal second moments:", np.diag(covariance))
    print("Biased uniform-polar sampler z second moment:", bad_z_second)
    points = rng.normal(size=(17, 3))
    direct = gyration_squared(points)
    pair = gyration_pair_squared(points)
    assert math.isclose(direct, pair)
    assert math.isclose(gyration_squared(points + [100, -50, 20]), direct)
    rotation = np.array([[0., -1, 0], [1, 0, 0], [0, 0, 1]])
    assert math.isclose(gyration_squared(points @ rotation), direct)
    assert gyration_squared([[0, 0, 0], [2, 0, 0]]) == 1
    links, chains = 40, 15000
    directions = sphere_directions(chains * links, rng).reshape(chains, links, 3)
    positions = np.concatenate((np.zeros((chains, 1, 3)),
                                np.cumsum(directions, axis=1)), axis=1)
    centers = positions.mean(axis=1, keepdims=True)
    sample_rg2 = np.mean(np.sum((positions - centers)**2, axis=2), axis=1)
    expected = links * (links + 2) / (6 * (links + 1))
    mean = float(sample_rg2.mean())
    error = float(sample_rg2.std(ddof=1) / math.sqrt(chains))
    assert abs(mean - expected) < 6 * error
    print(f"Ideal Rg squared: exact={expected:.6f}, sampled={mean:.6f}, SE={error:.6f}")
    effective_mass = (10**3 + 90**3) / (10**2 + 90**2)
    assert math.isclose(effective_mass, 89.02439024390245)
    print("Scattering-weighted effective molar mass, kg/mol:", effective_mass)
    print("All sampling, geometry, invariance and finite-extension checks passed.")


if __name__ == '__main__':
    run_checks()
