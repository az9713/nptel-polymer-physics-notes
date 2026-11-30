"""Rouse viscosity identity and absorbing-interval tube-memory problem."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh_tridiagonal
BASE = Path(__file__).resolve().parent.parent


def survival(t, tau_d=1., terms=400):
    t = np.asarray(t)
    p = np.arange(1, 2*terms, 2)
    result = 8/np.pi**2*np.sum(np.exp(-t[..., None]*p*p/tau_d)/p**2, axis=-1)
    return np.where(t == 0, 1., result)


def main():
    identity_errors = []
    for beads in [2, 3, 10, 100]:
        p = np.arange(1, beads)
        eigenvalues = 4*np.sin(p*np.pi/(2*beads))**2
        actual = np.sum(1/eigenvalues)
        exact = (beads*beads-1)/6
        identity_errors.append(float(abs(actual-exact)))
        assert np.isclose(actual, exact, rtol=1e-12)
    n = 300
    dx = 1/(n+1)
    dc = 1/np.pi**2  # L=1 and tau_d=L²/(pi² Dc)=1
    diag = -2*dc/dx**2*np.ones(n)
    off = dc/dx**2*np.ones(n-1)
    w, v = eigh_tridiagonal(diag, off)
    weights = dx*np.sum(v, axis=0)**2
    times = np.array([.01, .05, .2, 1., 3.])
    finite = np.exp(times[:, None]*w)@weights
    exact = survival(times)
    max_error = np.max(abs(finite-exact))
    assert max_error < .00012
    # Independent mean first-passage solution D T''=-1, T(0)=T(1)=0.
    x = np.arange(1, n+1)*dx
    mean_exit = dx*np.sum(x*(1-x)/(2*dc))
    spectral_exit = np.sum(weights/(-w))
    analytical_mean = np.pi**2/12
    assert abs(mean_exit-spectral_exit) < 1e-10
    assert abs(mean_exit-analytical_mean) < 1e-5
    # Rouse versus tube scaling at fixed bead density and entanglement length.
    length = np.array([100., 200., 400.]); ne = 20.
    # Build tau_d from its parts (b=zeta=kBT=1): a^2=ne, L=N/a, Dc=1/N.
    tau_r = length**2
    contour = length/np.sqrt(ne)
    tau_d = contour**2/(np.pi**2*(1/length))
    diffusion = length/tau_d
    assert np.allclose(tau_d[1:]/tau_d[:-1], 8)
    assert np.allclose(diffusion[1:]/diffusion[:-1], .25)
    # A stationary number of temporary junctions does not retain old stress.
    lifetime = 2.; birth = 5.; population = birth*lifetime
    ages = np.linspace(0, 12, 100)
    old = population*np.exp(-ages/lifetime)
    new = population*(1-np.exp(-ages/lifetime))
    assert np.allclose(old+new, population)
    out = dict(rouse_reciprocal_eigenvalue_errors=identity_errors, fd_points=n,
               interval_length=1., contour_diffusivity=dc, tau_d=1., test_times=times.tolist(),
               analytical_survival=exact.tolist(), finite_difference_survival=finite.tolist(),
               max_survival_error=float(max_error), mean_exit_fd=float(mean_exit),
               mean_exit_spectral=float(spectral_exit), mean_exit_exact=analytical_mean,
               tube_time_doubling_factor=8., spatial_diffusion_doubling_factor=.25,
               steady_junction_count=population, old_memory_at_12=float(old[-1]),
               checks='exact finite Rouse reciprocal sum; absorbing diffusion vs sine series; mean first passage vs integrated spectrum; molecular scaling; stationary count does not imply permanent memory')
    (BASE/'qa/entanglements-lab.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
