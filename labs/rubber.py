"""Affine Gaussian network: conditional averaging, work and finite extension."""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad

BASE = Path(__file__).resolve().parent.parent


def energy(stretch, modulus=1.):
    return .5*modulus*(stretch**2+2/stretch-3)


def nominal(stretch, modulus=1.):
    return modulus*(stretch-stretch**-2)


def true_stress(stretch, modulus=1.):
    return stretch*nominal(stretch, modulus)


def langevin(x):
    return 1/np.tanh(x)-1/x


def main():
    rng = np.random.default_rng(1989)
    n = rng.choice([12, 50, 200], size=600000, p=[.2, .5, .3])
    r = rng.normal(size=(n.size, 3))*np.sqrt(n[:, None]/3)
    stretch = 2.
    f = np.diag([stretch**-.5, stretch**-.5, stretch])
    sample = np.mean(1.5*(np.sum((r@f.T)**2, axis=1)-np.sum(r*r, axis=1))/n)
    exact = energy(stretch)
    assert abs(sample-exact) < .012
    # Incorrectly shuffling N destroys the conditional variance and cancellation.
    shuffled = rng.permutation(n)
    wrong = np.mean(1.5*(np.sum((r@f.T)**2, axis=1)-np.sum(r*r, axis=1))/shuffled)
    h = 1e-5
    derivative = (energy(stretch+h)-energy(stretch-h))/(2*h)
    assert abs(derivative-nominal(stretch)) < 1e-9
    assert np.isclose(true_stress(stretch), 2*nominal(stretch))
    assert abs((true_stress(1+h)-true_stress(1-h))/(2*h)-3) < 1e-8
    work, error = quad(nominal, 1, stretch, epsabs=1e-12)
    assert abs(work-exact) < 1e-10
    # Discrete angular quadrature independently reproduces Langevin response.
    force = 2.3
    z = quad(lambda u: np.exp(force*u), -1, 1)[0]
    extension = quad(lambda u: u*np.exp(force*u), -1, 1)[0]/z
    assert abs(extension-langevin(force)) < 1e-12
    gamma = 1.2
    shear = np.eye(3); shear[0, 1] = gamma
    b = shear@shear.T
    sigma = b-np.eye(3)
    alternative = b-(1+gamma**2)*np.eye(3)
    assert np.isclose(sigma[0, 0]-sigma[1, 1], gamma**2)
    assert np.isclose(alternative[0, 0], 0)
    assert np.isclose(alternative[1, 1], -gamma**2)
    kbt = 1.380649e-23*300
    density = 1e25
    out = dict(seed=1989, samples=int(n.size), gaussian_affine_energy_kBT_per_strand=exact,
               conditional_monte_carlo=float(sample), incorrect_independent_N=float(wrong),
               nominal_at_lambda2=nominal(stretch), true_at_lambda2=true_stress(stretch),
               integrated_work=float(work), young_over_shear=3.,
               fjc_force_dimensionless=force, fjc_extension_fraction=extension,
               shear_pressure_G=1., sigma_over_G=sigma.tolist(),
               alternative_pressure_G=1+gamma**2, alternative_sigma_over_G=alternative.tolist(),
               strand_density_m3=density, temperature_K=300, modulus_Pa=density*kbt,
               checks='conditional Gaussian average; energy derivative; volume/area stress conversion; small strain; work integral; FJC angular partition; pressure cannot remove normal differences')
    (BASE/'qa/rubber-lab.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
