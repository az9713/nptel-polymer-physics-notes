"""Finite directional correlations, exact sums, and a sampled non-reversing walk."""
import math

import numpy as np


def second_moment(segments, correlation):
    if not isinstance(segments, int) or segments < 1:
        raise ValueError("positive integer segment count required")
    if not -1 <= correlation <= 1:
        raise ValueError("correlation must lie in [-1, 1]")
    return segments + 2 * sum(
        (segments - q) * correlation**q
        for q in range(1, segments)
    )


def closed_second_moment(segments, correlation):
    if correlation == 1:
        return float(segments**2)
    return (segments * (1 + correlation) / (1 - correlation)
            - 2 * correlation * (1 - correlation**segments)
            / (1 - correlation)**2)


def sample_non_reversing(segments=100, chains=50000, seed=20261130):
    """Return mean R-squared and its estimated standard error, in units b-squared."""
    if segments < 1 or chains < 2:
        raise ValueError("positive segments and at least two chains required")
    rng = np.random.default_rng(seed)
    directions = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])
    current = rng.integers(0, 4, size=chains)
    position = directions[current].copy()
    for _ in range(1, segments):
        opposite = current ^ 1
        proposal = rng.integers(0, 3, size=chains)
        current = proposal + (proposal >= opposite)
        assert np.all(current != opposite)
        position += directions[current]
    squared = np.sum(position**2, axis=1)
    assert np.all(squared <= segments**2)
    mean = float(squared.mean())
    standard_error = float(squared.std(ddof=1) / np.sqrt(chains))
    return mean, standard_error


def run_checks():
    for segments in [1, 2, 10, 100]:
        for correlation in [0, 0.1, 1 / 3, 0.9, -0.5, -1, 1]:
            direct = second_moment(segments, correlation)
            closed = closed_second_moment(segments, correlation)
            assert math.isclose(direct, closed, rel_tol=1e-10, abs_tol=1e-10)
            assert -1e-10 <= direct <= segments**2 + 1e-10
        assert second_moment(segments, 0) == segments
        assert second_moment(segments, 1) == segments**2
        assert second_moment(segments, -1) == segments % 2
    assert math.isclose(second_moment(100, 1 / 3), 198.5)
    assert math.isclose(second_moment(10, .9), 72.762119218)
    for args in [(0, 0), (10.0, 0), (2, 1.1), (2, float('nan'))]:
        try:
            second_moment(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid arguments {args}")
    mean, error = sample_non_reversing()
    exact = second_moment(100, 1 / 3)
    assert abs(mean - exact) < 6 * error
    print(f"Non-reversing square lattice: exact={exact:.6f}")
    print(f"Sample mean={mean:.6f}; estimated standard error={error:.6f}")
    print("Finite sum, closed form, rod, independent and alternating limits pass.")


if __name__ == '__main__':
    run_checks()
