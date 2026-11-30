"""Check the finite-population derivations used in Module 1."""
import math


def molar_mass_averages(counts, masses):
    if len(counts) != len(masses) or not counts:
        raise ValueError("matching nonempty inputs required")
    if any(n < 0 for n in counts) or any(m <= 0 for m in masses):
        raise ValueError("invalid count or molar mass")
    total = sum(counts)
    if total <= 0:
        raise ValueError("population must contain chains")
    first = sum(n * m for n, m in zip(counts, masses))
    second = sum(n * m**2 for n, m in zip(counts, masses))
    mn = first / total
    mw = second / first
    return mn, mw, mw / mn


def run_checks():
    counts, masses = [1, 1], [10000, 90000]
    result = molar_mass_averages(counts, masses)
    assert result == (50000.0, 82000.0, 1.64)
    assert molar_mass_averages([17, 17], masses) == result
    scaled = molar_mass_averages(counts, [m / 1000 for m in masses])
    assert scaled == (50.0, 82.0, 1.64)
    assert molar_mass_averages([1, 2, 5], [10, 10, 10]) == (10, 10, 1)
    mn, mw, dispersity = molar_mass_averages([1000, 1], [1, 10**6])
    assert mn == 1000 and mw == 999001 and dispersity == 999.001
    invalid = [([], []), ([0], [1]), ([-1], [1]), ([1], [0]),
               ([1], [1, 2])]
    for args in invalid:
        try:
            molar_mass_averages(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid arguments: {args}")
    z = 1 + 2 * math.exp(-1)
    assert math.isclose(1 / z + 2 * math.exp(-1) / z, 1)
    assert 3**(10 - 3) == 2187
    assert math.isclose(100 * math.log(3 / 2), 40.54651081081644)
    # Exercise 6: weighted three-state entropy per torsion, x = beta * Delta.
    for x, expected in [(0, math.log(3)), (1, 0.975328), (2, 0.665573)]:
        zx = 1 + 2 * math.exp(-x)
        probs = [1 / zx] + [math.exp(-x) / zx] * 2
        gibbs = -sum(p * math.log(p) for p in probs)
        assert math.isclose(gibbs, math.log(zx) + 2 * x * math.exp(-x) / zx)
        assert gibbs <= math.log(3) + 1e-12
        assert math.isclose(gibbs, expected, abs_tol=5e-7)
        if x == 1:
            assert math.isclose(math.log(zx), 0.551445, abs_tol=5e-7)
            assert math.isclose(2 * math.exp(-x) / zx, 0.423883, abs_tol=5e-7)
        print(f"Exercise 6, x={x}: S/kB per torsion {gibbs:.6f}, "
              f"q=100 chain {100 * gibbs:.2f}")
    print("Supplier B:", result)
    print("Ant-elephant teaching mixture:", (mn, mw, dispersity))
    print("Trans probability:", 1 / z)
    print("All population, invariance, limiting and error checks passed.")


if __name__ == '__main__':
    run_checks()
