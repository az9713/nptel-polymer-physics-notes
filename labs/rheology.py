"""Rheometer geometry, Maxwell protocols and independently recovered dynamic moduli."""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad, solve_ivp
BASE = Path(__file__).resolve().parent.parent


def moduli(omega, g=120., relaxation=.7, equilibrium=30., solvent=.2):
    x = np.asarray(omega)*relaxation
    return equilibrium+g*x*x/(1+x*x), g*x/(1+x*x)+solvent*np.asarray(omega)


def main():
    radius = .02; gap = .001; omega = 2.; viscosity = 3.
    torque = quad(lambda r: 2*np.pi*r*r*viscosity*omega*r/gap, 0, radius)[0]
    recovered = 2*torque*gap/(np.pi*omega*radius**4)
    assert abs(recovered-viscosity) < 1e-12
    n = .6; consistency = 5.
    power_torque = 2*np.pi*consistency*(omega/gap)**n*radius**(n+3)/(n+3)
    rim = power_torque*(3+n)/(2*np.pi*radius**3)
    assert np.isclose(rim, consistency*(omega*radius/gap)**n)
    wrong_rim = 2*power_torque/(np.pi*radius**3)
    g = 120.; relaxation = .7; equilibrium = 30.; solvent = .2
    amplitude = .01; frequency = 2.; period = 2*np.pi/frequency
    start = 50*relaxation
    times = np.linspace(start, start+period, 4001)
    def ode(t, stress):
        rate = -amplitude*frequency*np.sin(frequency*t)
        return g*rate-stress/relaxation
    sol = solve_ivp(ode, [0, times[-1]], [0.], t_eval=times, rtol=1e-10, atol=1e-12)
    strain = amplitude*np.cos(frequency*times)
    rate = -amplitude*frequency*np.sin(frequency*times)
    stress = sol.y[0]+equilibrium*strain+solvent*rate
    basis = amplitude*np.column_stack([np.cos(frequency*times), -np.sin(frequency*times)])
    fitted = np.linalg.lstsq(basis, stress, rcond=None)[0]
    expected = np.array(moduli(frequency))
    assert np.max(abs(fitted-expected)) < 1e-6
    loop_work = np.trapezoid(stress*rate, times)
    expected_work = np.pi*amplitude**2*expected[1]
    assert abs(loop_work-expected_work) < 1e-9
    # Independent Fourier integrals of the decaying relaxation part.
    storage_quad = equilibrium+frequency*quad(lambda t: g*np.exp(-t/relaxation)*np.sin(frequency*t), 0, np.inf)[0]
    loss_quad = solvent*frequency+frequency*quad(lambda t: g*np.exp(-t/relaxation)*np.cos(frequency*t), 0, np.inf)[0]
    assert np.allclose([storage_quad, loss_quad], expected, atol=1e-8)
    t = np.linspace(0, 5, 301)
    rate0 = .03
    sigma = g*relaxation*rate0*(1-np.exp(-t/relaxation))
    elastic = sigma/g
    viscous = rate0*t-elastic
    assert np.allclose(elastic+viscous, rate0*t)
    assert np.isclose(elastic[0], 0) and np.isclose(viscous[0], 0)
    # Hidden fast modes with equal g*lambda look almost identical in a limited band.
    band = np.logspace(-1, 1, 80)
    def fast(gg, lam):
        z = band*lam
        return gg*(z*z+1j*z)/(1+z*z)
    common = 100*(band*band+1j*band)/(1+band*band)
    first = common+fast(100., 1e-4)
    second = common+fast(1000., 1e-5)
    relative = np.max(abs(first-second)/abs(first))
    assert relative < 1e-5
    out = dict(parallel_plate=dict(radius_m=radius, gap_m=gap, angular_velocity_s=omega,
               torque_Nm=torque, recovered_viscosity_Pas=recovered),
               power_law=dict(index=n, true_rim_stress_Pa=rim, incorrect_newtonian_rim_Pa=wrong_rim),
               maxwell=dict(g_Pa=g, lambda_s=relaxation, equilibrium_Pa=equilibrium, solvent_Pas=solvent,
               frequency_rads=frequency, amplitude=amplitude, analytic_moduli_Pa=expected.tolist(),
               ode_fit_moduli_Pa=fitted.tolist(), loop_energy_Jm3=float(loop_work),
               analytic_loop_energy_Jm3=expected_work),
               finite_band=dict(frequency_rads=[.1, 10.], fast_mode_moduli_Pa=[100., 1000.],
               fast_times_s=[1e-4, 1e-5], same_fast_viscosity_Pas=.01,
               max_relative_complex_difference=float(relative)),
               checks='radial torque integral; non-Newtonian rim correction; Maxwell ODE vs fitted quadratures vs Fourier integrals; cycle work; startup element partition; finite-band ambiguity')
    (BASE/'qa/rheology-lab.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
