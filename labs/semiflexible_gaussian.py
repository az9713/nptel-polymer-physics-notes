"""Check worm-like chain limits and Gaussian probability measures."""
import math

from scipy.integrate import dblquad, quad


def wlc_size_ratio(length_over_persistence):
    x = length_over_persistence
    if x <= 0 or not math.isfinite(x):
        raise ValueError("positive finite ratio required")
    if x < 1e-3:
        return 1 - x / 3 + x**2 / 12 - x**3 / 60 + x**4 / 360
    return 2 * (x + math.expm1(-x)) / x**2


def binomial_mass(steps, displacement_in_steps):
    if not isinstance(steps, int) or steps < 0:
        raise ValueError("nonnegative integer steps required")
    r = displacement_in_steps
    if not isinstance(r, int):
        return 0.
    if abs(r) > steps or (steps + r) % 2:
        return 0.
    return math.comb(steps, (steps + r) // 2) / 2**steps


def coordinate_density(x, size_squared=1.):
    return math.sqrt(3 / (2 * math.pi * size_squared)) * math.exp(
        -3 * x**2 / (2 * size_squared))


def radial_density(radius, size_squared=1.):
    if radius < 0:
        return 0.
    return (4 * math.pi * radius**2
            * (3 / (2 * math.pi * size_squared))**1.5
            * math.exp(-3 * radius**2 / (2 * size_squared)))


def run_checks():
    assert math.isclose(wlc_size_ratio(1), 2 / math.e)
    assert math.isclose(wlc_size_ratio(1e-8), 1, abs_tol=1e-8)
    assert math.isclose(wlc_size_ratio(100) * 100 / 2, .99)
    for x in [1e-9, 1e-4, .01, 1, 10, 100, 1e6]:
        ratio = wlc_size_ratio(x)
        assert 0 < ratio <= 1
    integral, error = dblquad(lambda t, s: math.exp(-abs(s - t)),
                             0, 1, lambda _: 0, lambda _: 1,
                             epsabs=1e-7)
    assert abs(integral - wlc_size_ratio(1)) < 1e-5
    assert math.isclose(sum(binomial_mass(100, r)
                            for r in range(-100, 101)), 1)
    assert binomial_mass(100, 1) == 0
    assert binomial_mass(100, 101) == 0
    assert binomial_mass(100, 100) == 2**-100
    norm_x = quad(coordinate_density, -math.inf, math.inf)[0]
    norm_r = quad(radial_density, 0, math.inf)[0]
    assert math.isclose(norm_x, 1, abs_tol=1e-10)
    assert math.isclose(norm_r, 1, abs_tol=1e-10)
    mean_r = quad(lambda r: r * radial_density(r), 0, math.inf)[0]
    second_r = quad(lambda r: r**2 * radial_density(r), 0, math.inf)[0]
    assert math.isclose(mean_r, math.sqrt(8 / (3 * math.pi)))
    assert math.isclose(second_r, 1)
    mode = math.sqrt(2 / 3)
    assert radial_density(mode) > radial_density(mode + .01)
    assert radial_density(mode) > radial_density(mode - .01)
    kb = 1.380649e-23
    thermal_pn_nm = kb * 300 / 1e-21
    spring_pn_per_nm = 3 * thermal_pn_nm / 100
    assert math.isclose(spring_pn_per_nm * 10, 1.2425841)
    for x in [0, -1, float('nan'), float('inf')]:
        try:
            wlc_size_ratio(x)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid ratio {x}")
    print(f"WLC double integral={integral:.9f}; quadrature error={error:.2g}")
    print(f"Gaussian normalization: coordinate={norm_x:.12f}, radial={norm_r:.12f}")
    print("Exact binomial center:", binomial_mass(100, 0))
    print("Gaussian local center mass:", 2 / math.sqrt(2 * math.pi * 100))
    print("300 K holding force example, pN:", spring_pn_per_nm * 10)
    print("All continuum, support, probability and force checks passed.")


if __name__ == '__main__':
    run_checks()
