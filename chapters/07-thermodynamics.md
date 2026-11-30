# Molecular dynamics and solution thermodynamics

An equilibrium distribution, a physical trajectory, and a free-energy stability test are connected descriptions with different assumptions.

## Three tests of a proposed solution model

A researcher replaces Monte Carlo bead moves by Newtonian trajectories, obtains a stable mean chain size, and concludes that the simulation is canonical. Separately, the proposed solution free energy has positive curvature at the sample's composition, so the researcher predicts complete stability against phase separation. Finally, an osmotic-pressure measurement seems inconsistent with a numerical chemical potential.

Each conclusion needs a more precise comparison. Newtonian dynamics conserves a total energy rather than imposing a canonical distribution; positive curvature establishes local stability rather than a global free-energy minimum; and osmotic and chemical quantities must use the same species volumes, thermodynamic constraints, and reference states. We will derive these distinctions and reduce the incompressible binary solution to one free-energy density.

**Contents**

* [Forces and dynamical integration](#md)
* [Which equilibrium ensemble?](#ensembles)
* [Thermodynamic potentials and extensivity](#potentials)
* [Composition and partial volumes](#composition)
* [Mixing, chords, and curvature](#convex)
* [Osmotic pressure](#osmotic)
* [Chemical potentials](#chemical)
* [Common tangents and coexistence](#coexistence)
* [Diffusion and metastability](#diffusion)
* [Computational investigation](#lab)
* [Worked exercises](#exercises)

## 1. Molecular dynamics needs initial momenta as well as positions [L26 01:12](https://www.youtube.com/watch?v=-0WqP9pyP64&t=72s)

Let $n$ beads have positions $\mathbf r_i$, momenta $\mathbf p_i$, and masses $m_i$. For a time-independent conservative potential $U(\{\mathbf r_i\})$, the Hamiltonian is $H=\sum_i p_i^2/(2m_i)+U$. Newtonian molecular dynamics solves $\dot{\mathbf r}_i=\mathbf p_i/m_i$ and $\dot{\mathbf p}_i=\mathbf F_i=-\nabla_iU$. The negative sign makes the force point downhill in potential energy. A central pair potential contributes $\mathbf F_{ij}=-u'(r_{ij})(\mathbf r_i-\mathbf r_j)/r_{ij}$, and the full force includes bonded as well as nonbonded terms.

Initial positions alone do not specify this second-order problem; supply initial velocities or momenta and all constraints. The potential determines force units: a derivative of joules with respect to meters gives newtons. A simulation using reduced units must also specify its mass, energy, and length scales before translating the trajectory's time to seconds. For example, LJ units define $t_0=\sigma\sqrt{m/\epsilon}$ for a reference mass $m$. A coarse-grained model can reproduce equilibrium sizes while having inaccurate dynamical time scales because eliminated solvent or internal modes contribute friction and memory.

For a smooth force, a useful velocity-Verlet update over a time step $h$ is

$$\mathbf v_i^{1/2}=\mathbf v_i(t)+\frac{h}{2m_i}\mathbf F_i(t),\qquad \mathbf r_i(t+h)=\mathbf r_i(t)+h\mathbf v_i^{1/2},\qquad \mathbf v_i(t+h)=\mathbf v_i^{1/2}+\frac{h}{2m_i}\mathbf F_i(t+h).$$

Compute the new forces after updating the positions. This gives a second-order, time-reversible symplectic method for the unconstrained conservative problem. Its steps are not Metropolis proposals and have no routine acceptance or rejection. The method generally has bounded small energy oscillations at suitable steps, rather than exact conservation of the original Hamiltonian at every step. Long-time accuracy is not guaranteed solely by seeing a visually smooth trajectory.

The harmonic oscillator provides an independent stability calculation. For mass $m$, spring constant $K$, and frequency $\omega=\sqrt{K/m}$, the velocity-Verlet update has determinant one and trace $2-(\omega h)^2$. Its eigenvalues stay on the unit circle only for $0<\omega h<2$, with the boundary requiring care. This is a stability bound, not an accuracy target; useful time steps must be substantially smaller when precise phases or stiff forces matter. Forward Euler instead has eigenvalues $1\pm i\omega h$ and magnitude greater than one, producing growing oscillator energy at any nonzero step.

The original [Verlet fluid simulations (1967)](https://doi.org/10.1103/PhysRev.159.98) integrated interacting LJ trajectories and compared equilibrium properties with a real-fluid model. Here the oscillator calculation tests numerical integration independently of that historical fluid result. Halving $h$ in the executable velocity-Verlet check reduces its maximum energy error by approximately four, as expected for this second-order test.

![Forward Euler oscillator energy grows while velocity-Verlet energy remains bounded; halving the Verlet step reduces its energy oscillation by a factor of four.](../figures/07-md-integration.svg)

Computed oscillator tests with $m=K=E_0=1$. The left panel uses $h=0.1$; the right compares two Verlet step sizes. Initial energy is one. These checks validate the declared numerical update, not a many-chain material model.

## 2. Matching a mean does not establish a canonical distribution [L26 07:53](https://www.youtube.com/watch?v=-0WqP9pyP64&t=473s)

An isolated conservative trajectory has fixed $n$, volume, and total energy in the exact continuous dynamics: it is designed for a microcanonical or NVE setting. A canonical NVT distribution instead weights phase-space points by $e^{-\beta H}$ and allows total-energy fluctuations. For separable quadratic momenta, integrating them out gives the configurational Boltzmann weight used by the canonical Monte Carlo method. A long Newtonian trajectory does not automatically change from one ensemble to the other.

One oscillator makes the distinction explicit. At fixed energy $E$, let $x=\sqrt{2E/K}\cos\omega t$. A complete phase average gives $\overline{x^2}=E/K$ and $\overline{x^4}=3E^2/(2K^2)$. In the canonical distribution, Gaussian integration instead gives $\langle x^2\rangle=k_BT/K$ and $\langle x^4\rangle=3(k_BT/K)^2$. Choosing $E=k_BT$ makes the second moments identical while the fourth moments differ by a factor of two. A successful chain-size check alone therefore does not identify the ensemble or its fluctuations.

For large short-range systems, compatible ensembles often give the same leading bulk averages in an appropriate thermodynamic limit. Small systems, fluctuations, phase coexistence, conserved quantities, and lack of ergodicity require additional care. Even a trajectory with the desired invariant distribution must explore it sufficiently; energy conservation by itself does not prove ergodicity or equilibration. The production and uncertainty checks of Module 6 remain necessary.

| Setting | Externally fixed variables | Important fluctuating quantity | Equilibrium potential |
| --- | --- | --- | --- |
| Microcanonical | Species counts, volume, total energy | Kinetic and potential energies exchange | Entropy $S(E,V,\{N_i\})$ |
| Canonical | Species counts, volume, temperature | Total energy | Helmholtz $A(T,V,\{N_i\})$ |
| Isothermal–isobaric | Species counts, pressure, temperature | Volume and energy | Gibbs $G(T,p,\{N_i\})$ |
| Grand canonical | Species chemical potentials, volume, temperature | Species counts | Grand potential $\Omega=A-\sum_i\mu_iN_i$ |

A thermostat modifies dynamics to target a temperature-controlled distribution, and a barostat adds a prescribed pressure/volume sampling rule. A correct mean kinetic energy is not alone sufficient to establish the canonical distribution or correct dynamics. [Hoover's original canonical-dynamics study (1985)](https://doi.org/10.1103/PhysRevA.31.1695) analyzes extended phase-space distributions and illustrates the issue with an oscillator. Correct invariant measures and actual exploration are separate requirements. Thermostats may also alter dynamical correlations, so matching equilibrium thermodynamics does not guarantee a transport coefficient is unaffected.

The canonical Metropolis code already specifies temperature in its acceptance weight; it does not need an MD thermostat. NPT Monte Carlo instead needs volume proposals and the appropriate pressure and coordinate-measure factors; grand-canonical methods need particle-exchange moves and their measure factors. These are changes of target and move set. Neither all MC algorithms nor all MD algorithms belong to a single ensemble. Likewise, parallel efficiency and equilibration speed depend on the particular algorithms and slow modes, not an unconditional ranking of the two families.

The lecture names LAMMPS as a production MD engine. Its [NVE documentation](https://docs.lammps.org/fix_nve.html), checked 30 November 2026, specifies velocity-Verlet integration. Its [thermostat documentation](https://docs.lammps.org/Howto_thermostat.html) distinguishes thermostat options that also integrate positions and velocities from those that only modify velocities and require a separate integrator. Selecting the intended force model and ensemble therefore includes checking which operations a software command actually performs.

## 3. Natural variables follow from the fundamental relation [L26 12:10](https://www.youtube.com/watch?v=-0WqP9pyP64&t=730s)

For a homogeneous simple compressible equilibrium mixture with no omitted work coordinates, write

$$dU=T\,dS-p\,dV+\sum_i\mu_i\,dN_i.$$

Here $U$ is internal energy, $S$ entropy, $T$ absolute temperature, $p$ pressure, $V$ volume, and $N_i$ the number of particles of species $i$. In this convention $\mu_i$ is joules per particle; replacing counts by moles changes chemical potentials to joules per mole and introduces $R$ rather than $k_B$ in ideal mixing formulas. The temperature/entropy, minus-pressure/volume, and chemical-potential/species-count pairs are thermodynamically conjugate. Additional magnetic, elastic, surface, electrical, or reaction constraints require the corresponding terms.

Define enthalpy $H=U+pV$, Helmholtz free energy $A=U-TS$, and Gibbs free energy $G=U+pV-TS$. Product differentiation gives

$$\begin{aligned}dH&=T\,dS+V\,dp+\sum_i\mu_i\,dN_i,\\dA&=-S\,dT-p\,dV+\sum_i\mu_i\,dN_i,\\dG&=-S\,dT+V\,dp+\sum_i\mu_i\,dN_i.\end{aligned}$$

Thus their natural variable sets are $(S,p,\{N_i\})$, $(T,V,\{N_i\})$, and $(T,p,\{N_i\})$. The partial derivatives hold the other natural variables fixed. For example, $\mu_i=(\partial G/\partial N_i)_{T,p,N_{j\ne i}}=(\partial A/\partial N_i)_{T,V,N_{j\ne i}}$ evaluated at corresponding thermodynamic states. A derivative with different constraints is not automatically that same chemical potential.

The Legendre-transform structure is useful bookkeeping, not a rule that temperature by itself determines entropy or that pressure by itself determines volume. Entropy in a canonical description generally depends jointly on $T,V$, and composition. Other coordinates can sometimes be used when the equation of state is invertible. Natural variables identify particularly convenient thermodynamic representations rather than forbidding every other experimentally possible choice.

Assume the internal energy is first-degree homogeneous in its extensive arguments: $U(\lambda S,\lambda V,\{\lambda N_i\})=\lambda U(S,V,\{N_i\})$. Differentiating in $\lambda$ at one gives Euler's relation $U=TS-pV+\sum_i\mu_iN_i$. Differentiate this expression and subtract the fundamental differential to obtain

$$S\,dT-V\,dp+\sum_iN_i\,d\mu_i=0.$$

This is the Gibbs–Duhem relation. It is a consequence of extensivity and equilibrium derivatives, not an arbitrary mnemonic for moving intensive variables inside a differential. At fixed $T,p$, a binary mixture has $N_p\,d\mu_p+N_s\,d\mu_s=0$, so its two chemical-potential changes are constrained. Interfaces, long-range nonadditive systems, and finite-size contributions can require qualifications to the simple homogeneous Euler relation.

## 4. Partial molecular volume is a response, not a geometrical bead volume [L27 02:07](https://www.youtube.com/watch?v=8m1orfrmAbM&t=127s)

Consider a nonreacting binary liquid with solute species $p$ and solvent species $s$. Gibbs's phase rule for ordinary unconstrained equilibrium is $F=C-P+2$, where $C$ is the number of independent components and $P$ the number of phases. A single binary phase therefore has three independent intensive state variables, conveniently $T,p$, and one composition. Specifying $N_p$ and $N_s$ also fixes an overall amount, which an intensive phase description does not include. Reactions or additional constraints change this counting.

The partial volume per particle is $\overline v_i=(\partial V/\partial N_i)_{T,p,N_{j\ne i}}$. It measures the bulk volume response to adding species $i$ under specified conditions. It is not defined by an electron-cloud boundary, and it may depend on composition, temperature, and pressure. For an extensive volume, Euler's theorem gives $V=\sum_iN_i\overline v_i$ at a state even when the partial volumes vary between states. General partial volumes need not behave as positive nonoverlapping geometrical pieces; a lattice model requires an additional physical approximation.

Now make the lecture's incompressible additive-volume approximation: take positive constants $v_p,v_s$ independent of composition and pressure over the range under study, so $V=N_pv_p+N_sv_s$. Define solute volume fraction $\phi=N_pv_p/V$, solvent fraction $1-\phi=N_sv_s/V$. These are dimensionless, lie between zero and one in this model, and sum to one. Holding the two species counts fixed then fixes volume. Adding molecules still changes volume; incompressibility does not mean that every process has the same volume.

Restrict the Helmholtz free energy to this constant-density family of states. Scaling both counts and volume by the same factor scales its bulk value by that factor. It can therefore be written as $A=Vf(\phi,T)$, where $f$ has units of joules per cubic meter. We suppress the displayed $T$ argument when it is held fixed, rather than asserting that temperature has no effect. The corresponding Gibbs energy is $G=V[p+f(\phi,T)]$.

This reduced expression does not mean that the unrestricted Helmholtz free energy is independent of volume. Its volume has been linked to species counts by the incompressible model; pressure acts as the mechanical constraint. At fixed $T,p$ and fixed total counts, the total additive volume is the same for homogeneous and separated states. Their $pV$ terms then cancel in the comparison, permitting phase stability to be discussed using $f$. If mixing changes volume appreciably, if phases have different compressibilities, or if surface work matters, that cancellation is no longer the complete thermodynamic calculation.

## 5. A chord compares two admissible states at the same overall composition [L28 01:03](https://www.youtube.com/watch?v=q9MrneyLeeE&t=63s)

Combine solutions of volumes $V_1,V_2$ and compositions $\phi_1,\phi_2$ at the same temperature and pressure. Additive-volume conservation gives $V=V_1+V_2$ and solute balance gives $V\overline\phi=V_1\phi_1+V_2\phi_2$. Writing $x=V_1/V$, the overall composition is $\overline\phi=x\phi_1+(1-x)\phi_2$. The separated state's bulk free energy per total volume is the chord value $xf(\phi_1)+(1-x)f(\phi_2)$.

A homogeneous mixture is favored over that particular separation when $f(\overline\phi)$ lies below this chord. The converse favors separation, before finite interface and kinetic costs are included. The standard mathematical terminology is *convex* for a function lying below all its chords, with $f''\ge0$ when it is twice differentiable. A concave function lies above its chords and has $f''\le0$. These definitions avoid ambiguous “upper concave” labels and make the inequality the controlling statement.

For a local check, split equal volumes into compositions $\phi+\delta$ and $\phi-\delta$. The mean composition stays $\phi$; Taylor expansion gives their average density as $f(\phi)+\tfrac12f''(\phi)\delta^2+O(\delta^4)$. Positive curvature penalizes sufficiently small composition fluctuations. Negative curvature lowers free energy under such a perturbation and signals local compositional instability. At zero curvature, higher derivatives and spatial terms decide the marginal behavior.

Positive curvature at one composition does not prove global stability. A distant pair of compositions can still have a lower chord. Global equilibrium minimizes free energy over all allowed phase fractions and compositions: the bulk answer is the lower convex envelope of the homogeneous free-energy curve. A point locally stable to small disturbances but above that envelope is metastable. Interfaces and nucleation barriers explain why such a state can persist despite a lower equilibrium free energy being available.

The slope and zero of a plotted free energy depend on reference choices. Adding $a+b\phi$ changes all states by terms linear in their conserved total volume and solute content, so it does not change their mixing free-energy differences or curvature. It can move apparent minima of the raw curve. Therefore two coexisting compositions should not be identified simply by finding its two lowest stationary points unless the relevant common-tangent slope happens to be zero.

## 6. Osmotic pressure is a constrained solvent-exchange response [L28 17:46](https://www.youtube.com/watch?v=q9MrneyLeeE&t=1066s)

Separate a solution from pure solvent by an ideal semipermeable constraint that allows solvent but not solute exchange. The solution has fixed $N_p$ and variable volume $V$; the total volume of solution plus reservoir is $V_{\mathrm{tot}}$. With the same incompressible model and uniform temperature, its bulk Helmholtz free energy is $A_{\mathrm{tot}}(V)=Vf(\phi)+(V_{\mathrm{tot}}-V)f(0)$, where $\phi=N_pv_p/V$.

Increasing solution volume by $dV$ lowers the free energy by the osmotic work when the system tends to absorb solvent. Define the required opposing pressure difference by $\Pi=-(\partial A_{\mathrm{tot}}/\partial V)_{T,N_p,V_{\mathrm{tot}}}$. Since $d\phi/dV=-\phi/V$, product and chain differentiation give

$$\frac{dA_{\mathrm{tot}}}{dV}=f(\phi)-\phi f'(\phi)-f(0),\qquad \boxed{\Pi(\phi)=\phi f'(\phi)-f(\phi)+f(0).}$$

The units are pressure because every term is an energy density. The reference term $f(0)$ is essential unless the pure-solvent free-energy zero has explicitly been chosen to make it vanish. It ensures $\Pi(0)=0$ when the indicated limit exists. It also makes the result invariant to an additive constant in $f$; a linear term cancels separately. A formula missing the reference term can assign a spurious pressure to pure solvent.

The selective constraint may be represented by a real membrane or a reversible thought experiment, but it is part of the thermodynamic definition. The spreading of smoke in a room illustrates diffusion qualitatively; without a specified solvent-selective constraint and mechanical balance it is not itself an osmometer. Likewise, bulk gas pressure does not simply “defeat” osmotic pressure because it has a numerically larger value. The relevant observable is the pressure difference required for solvent chemical equilibrium.

A useful limit is a dilute ideal solute with number concentration $c_p=N_p/V=\phi/v_p$. A reduced solute free-energy density $f_{\mathrm{id}}=(k_BT/v_p)\phi(\ln\phi-1)$, up to constant and linear reference terms, gives $\Pi=k_BT\phi/v_p=k_BTc_p$. A polymer counted as one solute molecule contributes one translational particle to this ideal limit; substituting the number of monomer segments would overcount the ideal osmotic pressure by its segment count.

Differentiation gives a sharper relation than a qualitative “mixing tendency”: $d\Pi/d\phi=\phi f''(\phi)$ at fixed temperature. Thus the osmotic-pressure slope has the same local stability sign for positive $\phi$. The magnitude of $\Pi$ alone neither proves global miscibility nor gives a kinetic mixing rate. Both require further information.

## 7. Chemical potentials require the correct constrained derivative [L29 01:57](https://www.youtube.com/watch?v=sacZZ44Vzic&t=117s)

At fixed $T,p$, define $\mu_p=(\partial G/\partial N_p)_{N_s}$ and $\mu_s=(\partial G/\partial N_s)_{N_p}$. For the reduced Gibbs energy $G=V[p+f(\phi)]$, adding a particle changes both $V$ and $\phi$. The required derivatives are $\partial V/\partial N_p=v_p$, $\partial\phi/\partial N_p=v_p(1-\phi)/V$, $\partial V/\partial N_s=v_s$, and $\partial\phi/\partial N_s=-v_s\phi/V$. Applying the chain rule yields

$$\boxed{\mu_p=v_p\left[p+f+(1-\phi)f'\right],\qquad \mu_s=v_s\left[p+f-\phi f'\right].}$$

The entire bracket is multiplied by the species volume. Its pressure and density terms must have the same units, and each product is energy per added particle. Holding pressure fixed in these derivatives does not assert that pressure is generally independent of composition in a different experiment; it states the thermodynamic control condition under which the chemical potentials are defined.

Three checks follow immediately. First, subtract the volume-normalized potentials to get $\mu_p/v_p-\mu_s/v_s=f'$. Second, use $N_pv_p=V\phi$ and $N_sv_s=V(1-\phi)$ to obtain $N_p\mu_p+N_s\mu_s=V[p+f]=G$, consistent with Euler's relation. Third, differentiate in composition at fixed $T,p$:

$$\frac{d\mu_p}{d\phi}=v_p(1-\phi)f'',\qquad \frac{d\mu_s}{d\phi}=-v_s\phi f''.$$

Multiplying by the species counts makes their sum vanish, verifying Gibbs–Duhem. The two chemical potentials are therefore related driving quantities, not two independently specifiable arbitrary concentration functions.

At the same reference pressure, pure-solvent chemical potential is $\mu_s^0(p)=v_s[p+f(0)]$ in this constant-volume approximation. The osmotic expression gives $\mu_s(\phi,p)-\mu_s^0(p)=-v_s\Pi(\phi)$. Raising the solution pressure from $p_0$ to $p_0+\Pi$ increases its solvent chemical potential by $v_s\Pi$, restoring equality with pure solvent at $p_0$. This recovers the mechanical osmotic-pressure interpretation from the chemical-potential definition, including the sign.

More generally, a composition-dependent partial solvent volume must be integrated over pressure in the solvent-equilibrium condition. Replacing that integral by $v_s\Pi$ is the constant-partial-volume approximation. Pure-component reference states, mole-based versus particle-based chemical potentials, and bulk pressure must all match before comparing measured osmotic and chemical data.

## 8. Equal chemical potentials give the common tangent [L30 01:18](https://www.youtube.com/watch?v=jI3Bn43FBr8&t=78s)

Consider two macroscopic liquid phases $a,b$ at the same temperature and mechanical pressure, neglecting interface curvature, gravity, and other work. Solute and solvent can both exchange. Equilibrium requires $\mu_p^a=\mu_p^b$ and $\mu_s^a=\mu_s^b$. Subtracting their volume-normalized expressions gives $f'(\phi_a)=f'(\phi_b)=m$. Equality of solvent potentials then gives $f(\phi_a)-\phi_am=f(\phi_b)-\phi_bm$.

$$\boxed{f'(\phi_a)=f'(\phi_b)=\frac{f(\phi_b)-f(\phi_a)}{\phi_b-\phi_a},\qquad \phi_a\ne\phi_b.}$$

The derivatives are equal, and their shared value is the chord slope: one line is tangent to both endpoints. Its intercept is $f-\phi f'$, whose equality also gives equal osmotic pressure relative to the same pure-solvent reference. This osmotic equality follows from the same chemical-equilibrium conditions; it is not an extra independent law that replaces mechanical equilibrium or the species conditions.

A stable common tangent must support the lower convex envelope. Solving the derivative equations can also return the trivial equal-composition root or an inadmissible tangent above another lower state. Check ordered distinct endpoints, the allowed composition range, local stability of the candidate phases, and that the supporting line lies below the relevant homogeneous curve. Global free-energy comparison is the final criterion.

For overall composition $\overline\phi$ between the endpoints, material balance gives the lever rule. The rich-phase volume fraction is $x_b=(\overline\phi-\phi_a)/(\phi_b-\phi_a)$, and $x_a=1-x_b$. The endpoints depend on temperature and model parameters; changing the overall composition inside the two-phase interval changes phase amounts while leaving equilibrium endpoint compositions fixed. These are volume fractions of phases under the additive-volume model, not generally the same as species mole fractions or mass fractions.

A strictly convex free-energy curve has no lower distinct-endpoint chord. A strictly concave curve on the entire allowed closed interval has its lower convex envelope given by the endpoint chord, corresponding in that idealized model to complete demixing into endpoint compositions. A physically realistic mixing entropy often produces strongly curved endpoint behavior, so finite-temperature coexisting phases need not be exactly pure. One should not infer endpoint coexistence from the absence of a visually obvious interior tangent without comparing the full admissible domain.

The inflection compositions where $f''=0$ bound the local unstable region of a typical double-well model. Between those points, negative curvature amplifies small composition variations. Between a coexistence endpoint and its adjacent inflection point, a homogeneous state can have $f''>0$ while still lying above the coexistence chord: it is metastable. Small disturbances initially decay; sufficiently large fluctuations or nuclei can access a lower separated state. “Only negative-curvature samples can phase separate” would omit this entire nucleation regime.

## 9. Chemical-potential gradients can drive uphill concentration transport [L29 16:20](https://www.youtube.com/watch?v=sacZZ44Vzic&t=980s)

For $f''>0$, increasing solute volume fraction raises $\mu_p$ and lowers $\mu_s$ at fixed temperature and pressure. Solute transfer from a more concentrated region to a less concentrated one can then lower free energy, accompanied by solvent countertransport under the volume constraint. For $f''<0$, the derivative signs reverse: increasing local concentration can lower the solute chemical potential. Diffusion should therefore be described through the relevant chemical driving force, not a universal assertion that matter always moves downhill in concentration.

As a controlled kinetic extension, let $\phi(\mathbf r,t)$ be a slowly varying conserved composition field with free energy $\mathcal F=\int f(\phi)d^3r$. In an incompressible setting with no imposed flow, take composition flux $\mathbf J_\phi=-M\nabla\mu_{\mathrm{ex}}$, positive mobility $M$, and exchange driving density $\mu_{\mathrm{ex}}=\delta\mathcal F/\delta\phi=f'$. Here $\mathbf J_\phi$ has units of length per time; $\mu_{\mathrm{ex}}$ has energy-density units and equals the volume-normalized chemical-potential difference above. The corresponding mobility has units $\mathrm{m}^5/(\mathrm{J\,s})$. This convention absorbs species-volume factors into $M$.

Conservation gives $\partial_t\phi=\nabla\cdot(M\nabla f')$. At constant mobility and near uniform $\phi_0$, the linearized equation is $\partial_t\delta\phi=Mf''(\phi_0)\nabla^2\delta\phi$. Positive curvature gives ordinary smoothing; negative curvature gives an apparent negative diffusion coefficient. With periodic or no-flux boundaries, $d\mathcal F/dt=-\int M|\nabla\mu_{\mathrm{ex}}|^2d^3r\le0$, so the sign change remains consistent with decreasing free energy.

A purely local negative-curvature model lets arbitrarily short wavelengths grow fastest and is incomplete. Add a positive gradient penalty, $\mathcal F=\int[f(\phi)+\tfrac12\kappa|\nabla\phi|^2]d^3r$, with $\kappa$ in joules per meter. Then $\mu_{\mathrm{ex}}=f'-\kappa\nabla^2\phi$. Such a nonuniform free-energy construction is the central connection to [Cahn and Hilliard's original interfacial study (1958)](https://doi.org/10.1063/1.1744102). The factor one half here is our coefficient convention.

A Fourier perturbation proportional to $e^{i\mathbf q\cdot\mathbf r+\sigma t}$ has growth rate $\sigma(q)=-Mq^2[f''(\phi_0)+\kappa q^2]$. If $f''<0$, long enough wavelengths grow and short ones are stabilized. The fastest wavevector magnitude is $q_*^2=-f''/(2\kappa)$. This derives a length-selection mechanism from the same curvature that determines local thermodynamic stability. A fitted mobility and gradient coefficient are still needed for physical times and lengths; this extension does not infer them from the equilibrium curve alone. Nucleation from a metastable state also requires finite perturbations or fluctuations and cannot be inferred from this linear unstable-mode calculation.

## 10. A calibrated model ties the identities together

The executable [thermodynamics.py](../labs/thermodynamics.py) checks the oscillator integrator, its step-size convergence and stability bound, fixed-energy versus canonical moments, free-energy derivatives, chemical potentials by finite differences of the full Gibbs energy, Gibbs–Duhem, osmotic-pressure slope, affine-reference invariance, distinct-endpoint coexistence, and a gradient-model growth rate. Its saved numerical results are in [the numerical receipt](../qa/thermodynamics-lab.json). NumPy and SciPy are required; the figure script additionally uses Matplotlib.

```
python labs/thermodynamics.py
python scripts/thermodynamics_figures.py
```

The solution example is a declared quartic teaching model, not a measured or molecularly derived polymer free energy. With density scale $f_*$, set $f/f_*=(\phi-1/2)^4-0.12(\phi-1/2)^2+0.07+0.2\phi$. Its common-tangent endpoints are approximately 0.255051 and 0.744949, while zero-curvature points are approximately 0.358579 and 0.641421. The original common tangent has slope $0.2f_*$, so its endpoints are not minima of the unshifted function.

At overall $\overline\phi=0.3$, the curvature is positive, $f''=0.24f_*$, yet the separated state's density is lower by $0.0004f_*$. The rich phase occupies approximately 9.175% of the total volume. This is an explicit metastable counterexample to replacing the global convex-envelope criterion by a local curvature test. The computed diagram removes the affine baseline only for display; coexistence and curvature are unchanged.

![A quartic free-energy common tangent identifies coexistence endpoints outside the two zero-curvature points; positive-curvature metastable intervals lie between each coexistence endpoint and its nearest spinodal point.](../figures/07-common-tangent.svg)

Computed teaching model over $0.1\le\phi\le0.9$. The left panel subtracts $0.07+0.2\phi$ to expose the common tangent; the raw curve's slope is not zero. The right panel distinguishes locally unstable negative-curvature compositions from metastable positive-curvature intervals.

In the MD check, a step of 0.1 gives maximum energy error about 0.0025 for the stated unit oscillator, while 0.05 gives about 0.000625 over the same elapsed time. Forward Euler reaches energy about 144.77 after 500 steps of 0.1 from initial energy one. The fixed-energy shell has second and fourth position moments one and 1.5; the unit canonical target has one and three. These independent checks isolate numerical integration, ensemble choice, and phase stability instead of allowing agreement with one observable to conceal a different error.

## Worked exercises

### 1. Derive the grand potential and identify the missing amount scale

Starting with $dA=-S\,dT-p\,dV+\sum_i\mu_i\,dN_i$, derive the differential of $\Omega=A-\sum_i\mu_iN_i$. Under the bulk extensivity assumptions, relate it to pressure. Why does specifying only intensive variables not determine the total amount?

Solution

Product differentiation cancels the $\mu_i dN_i$ terms and gives $d\Omega=-S\,dT-p\,dV-\sum_iN_i\,d\mu_i$. Euler's relation gives $A=-pV+\sum_i\mu_iN_i$, hence $\Omega=-pV$. Its natural variables are $T,V,\{\mu_i\}$. Scaling volume and particle counts together preserves the intensive state and changes the total amount; without an extensive scale there is no unique total particle count or energy. Gibbs–Duhem also constrains the intensive variables, so specifying every chemical potential, pressure, and temperature independently generally overdetermines an equilibrium bulk state.

### 2. Prove the elementary integrator stability test

For a unit oscillator, write the velocity-Verlet update matrix in $(x,v)$. Find its trace and determinant, then compare with forward Euler's exact discrete energy growth.

Solution

The matrix is $\begin{pmatrix}1-h^2/2&h\\-h(1-h^2/4)&1-h^2/2\end{pmatrix}$. Its determinant is one and trace $2-h^2$. A reciprocal pair of eigenvalues has unit modulus in the interior interval $|2-h^2|<2$, giving $0<h<2$. Accuracy usually needs a much smaller step. Forward Euler maps $(x,v)$ to $(x+hv,v-hx)$, so $x_{n+1}^2+v_{n+1}^2=(1+h^2)(x_n^2+v_n^2)$ and $E_n=E_0(1+h^2)^n$. With $h=0.1,n=500$, this is about $144.7728E_0$, matching the lab. A failure of the numerical method is distinguishable from a physical energy source.

### 3. A matched second moment can conceal the wrong ensemble

A one-dimensional oscillator has fixed energy $E=k_BT$. Compare its phase-averaged second and fourth moments with canonical moments. Does a long run remove the discrepancy?

Solution

Write $x=\sqrt{2E/K}\cos\theta$ and average a uniform phase. Since $\overline{\cos^2\theta}=1/2$ and $\overline{\cos^4\theta}=3/8$, the moments are $E/K$ and $3E^2/(2K^2)$. The canonical Gaussian with variance $k_BT/K$ instead has fourth moment $3(k_BT/K)^2$. Matching $E=k_BT$ makes the second moments equal and leaves a factor-two fourth-moment discrepancy. An indefinitely long conservative trajectory remains on its energy shell. More samples reduce uncertainty within that shell and do not change its ensemble.

### 4. Count phase-rule freedoms and phase amounts separately

A nonreacting binary liquid has two coexisting phases at specified temperature and pressure. How many independent intensive degrees of freedom remain? How can the overall composition still change?

Solution

The ordinary phase rule gives $F=C-P+2=2$. Fixing temperature and pressure leaves zero independent intensive phase-composition freedoms away from degeneracies. The equilibrium endpoint compositions are fixed by the coexistence conditions at that temperature and pressure. The total sample composition can still change between those endpoints by changing the relative phase amounts. The lever rule describes that change; it does not create a new independent intensive composition for either phase.

### 5. Derive chemical and osmotic quantities for a convex model

Let $f=C\phi^2$ with positive constant $C$ in pressure units and pure-solvent reference $f(0)=0$. Find $\Pi$, $\mu_p$, and $\mu_s$ in the additive-volume model and check the local stability sign.

Solution

Here $f'=2C\phi$ and $f''=2C>0$. Thus $\Pi=C\phi^2$, $\mu_p=v_p[p+C(2\phi-\phi^2)]$, and $\mu_s=v_s[p-C\phi^2]$. Their derivatives are $2Cv_p(1-\phi)>0$ and $-2Cv_s\phi<0$ in the interior. The osmotic derivative is $2C\phi=\phi f''$. A nonzero positive osmotic pressure is compatible with a globally convex model; its meaning is the selective-solvent pressure difference, not an independent binary classification of phases.

### 6. Do not count monomers as ideal osmotic particles

An unaggregated dilute polymer solution has chain molarity one micromole per liter at 300 K. Each chain has 1,000 segments. Estimate ideal osmotic pressure and the error from using segment molarity.

Solution

The chain concentration is $10^{-3}$ mol/m$^3$. The ideal molar form is $\Pi=RTc_p$, giving approximately $8.31446\times300\times10^{-3}=2.49434$ Pa. Segment molarity is 1,000 times larger and would give approximately 2,494.34 Pa, overcounting the ideal translational contribution by 1,000. Interchain interactions can generate nonideal osmotic corrections, but they do not justify replacing a polymer molecule by 1,000 independently translating ideal solute molecules.

### 7. Exhibit a positive-curvature metastable composition

For the lab's quartic, derive coexistence and zero-curvature points, then apply the lever rule at overall composition 0.3. Show that the local curvature test and global free-energy comparison answer different questions.

Solution

Remove the affine baseline for calculation and set $x=\phi-1/2$. The reduced function is $x^4-ax^2$ with $a=0.12$. Its symmetric common-tangent points satisfy $x^2=a/2$, giving $\phi_{a,b}=1/2\mp\sqrt{0.06}$, approximately 0.255051 and 0.744949. The raw common-tangent slope remains 0.2. Curvature is $12x^2-2a$, so its zeros are $1/2\mp\sqrt{0.02}$, approximately 0.358579 and 0.641421. At 0.3 the curvature is 0.24 and the reduced density is $0.0016-0.0048=-0.0032$. The coexistence chord has reduced density $-a^2/4=-0.0036$, lower by 0.0004. The rich phase volume fraction is $(0.3-0.255051)/(0.744949-0.255051)\simeq0.091752$. Small perturbations cost free energy, yet a finite separation can lower it.

### 8. Check that a reference shift changes no phase prediction

Replace $f$ by $\widetilde f=f+a+b\phi$. Find the changes in chemical potentials, osmotic pressure, common-tangent slope, and curvature.

Solution

The derivatives are $\widetilde f'=f'+b$ and $\widetilde f''=f''$. The solute potential changes by $v_p(a+b)$ and the solvent potential by $v_sa$, independent of composition. Their equality between phases is unaffected. In $\Pi=\phi f'-f+f(0)$, the $a$ terms cancel between the last two terms and the $b\phi$ terms cancel between the first two, so $\Pi$ is unchanged. The common-tangent slope increases by $b$ and its intercept by $a$, leaving its endpoint compositions fixed. Minima of the raw curve may move, which is why a common tangent is the invariant coexistence construction.

### 9. Derive a finite unstable wavelength window

For conserved gradient dynamics with constant mobility, local curvature $f''=-0.24$, and gradient coefficient $\kappa=0.01$ in consistent reduced units, find the unstable wavevector interval and the fastest mode. Explain what the result does not determine.

Solution

The growth rate is $\sigma=Mq^2(0.24-0.01q^2)$. Excluding the conserved uniform mode at $q=0$, growth occurs for $0<q<\sqrt{24}$. Differentiate in $q^2$: the maximum occurs at $q_*^2=0.24/(2\cdot0.01)=12$, so $q_*=\sqrt{12}\simeq3.46410$ and wavelength $2\pi/q_*\simeq1.81380$ reduced length units. Finite box sizes allow only discrete modes, so the nearest allowed fastest mode may differ. Physical lengths and times require calibrated coefficient units and mobility. The linear analysis addresses local unstable growth, not nucleation barriers, later domain coarsening, or an independently measured material phase diagram.

## Source and review boundaries

The lecture spine is [26, molecular dynamics and thermodynamic review](https://www.youtube.com/watch?v=-0WqP9pyP64); [27, binary incompressible solutions](https://www.youtube.com/watch?v=8m1orfrmAbM); [28, mixing curvature and osmotic pressure](https://www.youtube.com/watch?v=q9MrneyLeeE); [29, chemical potentials and diffusion](https://www.youtube.com/watch?v=sacZZ44Vzic); [30, common tangents and metastability](https://www.youtube.com/watch?v=jI3Bn43FBr8). All selected captions were read sequentially. The [source ledger](../source-map.html#module-07) records actual topic spans, assumptions, source access, and teaching extensions. Velocity-Verlet stability, ensemble moment tests, reference invariance, the quartic computation, and the gradient-dynamics extension are independent teaching derivations rather than claims that these details were all presented in the lectures.

Review is assistant self-review grounded in captions, primary sources, analytic checks, numerical calibration, and offline rendering. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. No complete audiovisual or independent specialist verification is claimed. Ambiguous caption expressions are resolved using explicit definitions and algebra without attributing errors to the speaker. No material-specific transition temperature or modern experimental phase diagram is inferred from the teaching model.