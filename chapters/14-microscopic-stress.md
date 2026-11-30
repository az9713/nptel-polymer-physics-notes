# Microscopic stress and molecular constitutive models

A force transmitted across a cut becomes a molecular dyad. A distribution of fluctuating dyads becomes a continuum stress with memory.

## Which molecular motion makes a viscous stress?

An equilibrium Hookean spring fluctuates with a nonzero mean-square extension, yet a dilute solution has no equilibrium shear stress. When shear starts, its end-to-end vectors become correlated and the solution develops stress. We need to connect these statements without losing an isotropic thermal term, double-counting pairs or confusing vector relaxation with quadratic stress relaxation.

**Contents**

* [Forces across a cut](#cut)
* [Height averaging and pair virial](#virial)
* [Solvent and thermal contributions](#thermal)
* [Hookean dumbbell dynamics](#dumbbell)
* [Shear startup and cessation](#flow)
* [Many-mode stress](#rouse)
* [Independent checks](#lab)
* [Worked exercises](#exercises)

## 1. The cut counts interactions crossing it [L52 01:41](https://www.youtube.com/watch?v=8H8l9m6LhNo&t=101s)

Take a box of cross-sectional area $S$ and height $L_z$, with an imaginary horizontal plane at height $h$. Choose the lower region as the material receiving traction from the upper region; its outward normal on the cut is $+\mathbf e_z$. Let $\mathbf f_{ij}$ mean the force on particle $i$ due to $j$, with $\mathbf f_{ji}=-\mathbf f_{ij}$. The configurational force per area across the plane is

$$t_\alpha(h)=\frac1S\sum_{i\ne j} f_{ij,\alpha}\,\Theta(h-z_i)\Theta(z_j-h).$$

The two step functions select a lower particle $i$ and an upper particle $j$. Interactions entirely below the cut cancel in the force balance of the lower group by action and reaction; interactions entirely above do not act on that group. A pair crossing the cut is counted once, rather than once from each end. Equality on the plane is a measure-zero ambiguity for continuous configurations.

This construction uses pair forces and the chosen straight connector between particles. General many-body potentials, local stress assignment, interfaces and periodic images need more care. Homogeneity refers to a statistical average: the instantaneous force across different heights fluctuates. A finite cluster's height-averaged traction can be evaluated algebraically even when it is not a homogeneous equilibrium bulk material.

Momentum carried by particles crossing the imaginary plane adds a kinetic transport term. An overdamped solute model suppresses inertial bead velocities, but that does not justify discarding all thermal or osmotic contributions to the coarse-grained stress. We first derive the pair-force part, then state the solvent/thermal closure separately.

## 2. Height averaging converts crossings into force times separation [L52 17:47](https://www.youtube.com/watch?v=8H8l9m6LhNo&t=1067s)

If $z_j>z_i$ and both particles lie in the box, $\int_0^{L_z}\Theta(h-z_i)\Theta(z_j-h)\,dh=z_j-z_i$. The integration interval is precisely the range of plane positions that separates the endpoints. Divide by $L_z$, use $V=SL_z$, and define $\mathbf r_{ij}=\mathbf r_i-\mathbf r_j$ to obtain

$$\overline t_\alpha=\frac1V\sum_{i\ne j}f_{ij,\alpha}(z_j-z_i)\Theta(z_j-z_i)=-\frac1{2V}\sum_{i\ne j}f_{ij,\alpha}r_{ij,z}.$$

The last step exchanges $i,j$ in a second copy, uses the antisymmetry of both force and separation, and adds the complementary step functions. It does not require equal numbers of particles above and below every cut. Generalizing the cut orientation gives the configurational Cauchy stress in our force-first convention:

$$\boxed{\sigma^{\mathrm{conf}}=-\frac1V\left\langle\sum_{i<j}\mathbf f_{ij}\otimes\mathbf r_{ij}\right\rangle=-\frac1{2V}\left\langle\sum_{i\ne j}\mathbf f_{ij}\otimes\mathbf r_{ij}\right\rangle.}$$

A dyad has components $(f\otimes r)_{\alpha\beta}=f_\alpha r_\beta$; it is not a scalar dot product or a vector cross product. It has force-times-length units, which become Pa on division by volume. For central pair forces the dyad is symmetric. A stretched attractive spring has force on its upper endpoint opposite its separation from the lower endpoint, so the negative sign gives positive tensile stress. A repulsive pair contributes compressive stress. Reversing the definition of separation reverses the written sign, while the physical traction remains unchanged.

An ensemble average replaces one fluctuating configuration. A long time average can estimate it only under appropriate stationarity and ergodicity; a startup experiment needs a time-dependent distribution. Pairwise force dipoles survive even when each dipole has zero total force, explaining how a force-balanced material carries stress.

## 3. A polymer extra stress is not the entire mixture pressure [L53 04:27](https://www.youtube.com/watch?v=mS4kzehvCus&t=267s)

For a Newtonian incompressible solvent of viscosity $\eta_s$, write the mixture stress as $\sigma=-pI+2\eta_sD+\tau_p$. Pressure includes the relevant isotropic mixture terms and the constraint reaction. In an atomistic fluid the kinetic contribution uses peculiar velocities relative to local streaming flow: $-V^{-1}\langle\sum_i m_i\mathbf c_i\otimes\mathbf c_i\rangle$. At equilibrium it is isotropic. Using the full imposed streaming velocity as a thermal fluctuation would spuriously add flow momentum to this stress term.

The [official LAMMPS stress/atom documentation](https://docs.lammps.org/latest/compute_stress_atom.html), inspected on 2026-11-30, explicitly includes kinetic and interaction virial terms and returns stress-times-volume quantities. One must check sign, volume normalization, velocity bias and included force terms before comparing a simulation column with a continuum stress. A per-atom value is also not an automatically unique local continuum pressure.

For a dilute Hookean dumbbell with connector $\mathbf Q=\mathbf r_2-\mathbf r_1$ and spring energy $H Q^2/2$, let $n_p$ be molecules per volume. The spring dyad is $n_pH\langle QQ\rangle$. A convenient Kramers extra-stress convention subtracts its equilibrium isotropic value:

$$\boxed{\tau_p=n_p\left(H\langle\mathbf Q\otimes\mathbf Q\rangle-k_BT I\right)=g(A-I),\quad A=\frac{H}{k_BT}\langle QQ\rangle,\quad g=n_pk_BT.}$$

The thermal subtraction and the isotropic pressure bookkeeping must be consistent. It makes this polymer extra stress zero at equilibrium $A=I$; it does not assert that the solution has zero osmotic pressure. In incompressible shear, an isotropic shift changes pressure conventions but not $\tau_{xy}$ or normal-stress differences. A Hookean dumbbell retains one internal relaxation mode and misses the chain's finer internal motions. Adding a solvent law is a model assumption for a dilute mixture, not a proof that arbitrary solutes in arbitrary non-Newtonian solvents have no additional couplings.

## 4. Thermal dynamics closes the second moment exactly for Hookean springs [L53 08:14](https://www.youtube.com/watch?v=mS4kzehvCus&t=494s)

Assume two identical overdamped beads, each with drag $\zeta$, independent thermal noises, no hydrodynamic interaction and homogeneous flow $v(x,t)=L(t)x$. Subtract the bead equations. The connector obeys the Itô equation $dQ=[LQ-(2H/\zeta)Q]dt+\sqrt{4k_BT/\zeta}\,dW$. The random vector has independent unit Wiener components. Its dimensions are length; $H$ is force per length; $\zeta/H$ has time units.

The connector vector relaxes in quiescence on $\tau_Q=\zeta/(2H)$. Applying Itô's product rule to $QQ$ adds the noise covariance term $4k_BT I/\zeta$ per unit time. The normalized covariance therefore satisfies

$$\boxed{\dot A=LA+AL^T-\frac{A-I}{\lambda},\qquad \lambda=\frac{\zeta}{4H}=\frac{\tau_Q}{2}.}$$

This is an exact moment closure for the declared linear Gaussian model. A nonlinear spring introduces moments such as $\langle Q\otimes F(Q)\rangle$ not generally determined by $\langle QQ\rangle$, and then a second-moment closure is an approximation. With $\tau_p=g(A-I)$ and constant $g,\lambda$, define the upper-convected derivative $\overset{\triangledown}{\tau}=\dot\tau-L\tau-\tau L^T$. Since the corresponding derivative of $I$ is $-2D$,

$$\lambda\overset{\triangledown}{\tau}_p+\tau_p=2\eta_pD,\qquad \eta_p=g\lambda.$$

Together with the Newtonian solvent this is the Hookean dumbbell/Oldroyd-B constitutive model. The objective derivative transports an oriented tensor with the material. Dropping its transport terms is justified only in the corresponding linear-response expansion. With spatially varying flow the dot becomes a material derivative and extra modeling assumptions govern diffusion and concentration.

The [2023 primary analysis by Dębiec and Süli](https://arxiv.org/abs/2306.16901) addresses the coupled kinetic/fluid PDE with center-of-mass diffusion, generalized dissipative solutions and a two-dimensional macroscopic closure result. Its existence analysis illustrates a distinction: a formally closed homogeneous moment calculation does not by itself prove global regularity of the full spatially coupled fluid system. Only the paper's abstract and stated scope are used here; no PDE theorem is claimed proved by this lab.

## 5. Simple shear shows how correlations become stress [L53 20:02](https://www.youtube.com/watch?v=mS4kzehvCus&t=1202s)

For velocity $v_x=\dot\gamma y$, $L_{xy}=\dot\gamma$ and other entries vanish. Starting at $A=I$, the equations give $\dot A_{yy}=-(A_{yy}-1)/\lambda$, $\dot A_{xy}=\dot\gamma A_{yy}-A_{xy}/\lambda$, and $\dot A_{xx}=2\dot\gamma A_{xy}-(A_{xx}-1)/\lambda$. Thus $A_{yy}=A_{zz}=1$ throughout this particular homogeneous startup, and at constant shear rate, with $u=t/\lambda$ and $\mathrm{Wi}=\lambda\dot\gamma$,

$$A_{xy}=\mathrm{Wi}(1-e^{-u}),\qquad A_{xx}-1=2\mathrm{Wi}^2[1-(1+u)e^{-u}].$$

The steady polymer shear viscosity is $\eta_p=g\lambda$ and $N_1=2g\lambda^2\dot\gamma^2$, while $N_2=0$. Normal stress is second order in shear rate, so keeping only the off-diagonal second moment is a linear-response calculation, not a statement that every diagonal moment remains equilibrium-like in every flow. For this special Hookean shear geometry $A_{yy}$ remains exactly one even at finite rate; that does not remove the failure of Gaussian springs at extreme stretch.

When flow stops, all components of $A-I$ decay as $e^{-t/\lambda}$. A vector autocorrelation instead decays as $e^{-t/\tau_Q}$: stress is quadratic in configuration. That factor of two will recur for every Rouse mode. The source ends by outlining the equation for $\langle X_{px}X_{py}\rangle$; the explicit stochastic product and solution here supply the missing steps.

![Calculated startup shear and normal stresses at Wi2.6 and distinct exponential vector and stress relaxation times.](../figures/14-stress-dynamics.svg)

Declared Hookean model, $\lambda=2$ time units and shear rate 1.3 inverse time units. Left: stress startup from the analytic covariance. Right: a quadratic stress perturbation relaxes twice as fast as the connector-vector correlation.

## 6. Many springs become a sum of modal stress contributions [L53 14:28](https://www.youtube.com/watch?v=mS4kzehvCus&t=868s)

For a free-draining Gaussian bead-spring chain, project the homogeneous flow-augmented bead dynamics onto the orthogonal Rouse modes from module 10. The same homogeneous velocity gradient acts on each nonzero mode: $dX_p=[LX_p-X_p/\tau_p]dt+\text{thermal noise}$. Here $\tau_p$ is the mode-vector relaxation time already defined there. The center-of-mass mode translates the chain but supplies no internal spring stress.

Choose modal spring constant $k_p$ consistent with the coordinate normalization so that $k_p\langle X_pX_p\rangle_{\mathrm{eq}}=k_BT I$. Orthogonality diagonalizes both spring energy and independent thermal forcing. The chain contribution to extra stress is $\tau_p^{\mathrm{chain}}=n_ck_BT\sum_{p>0}(A_p-I)$, with $A_p=k_p\langle X_pX_p\rangle/(k_BT)$ and $n_c$ molecules per volume. The subscript on this displayed total is a polymer label, not a single mode. To avoid that overload below write total extra stress simply as $\tau^{\mathrm{poly}}$.

$$\dot A_p=LA_p+A_pL^T-\frac{A_p-I}{\lambda_p},\qquad \lambda_p=\frac{\tau_p}{2},\qquad \tau^{\mathrm{poly}}=n_ck_BT\sum_{p=1}^{B-1}(A_p-I).$$

A chain of $B$ beads has $B-1$ internal modes; a continuum contour approximation formally extends the sum but needs a physical short-scale cutoff. A segment density $c$ gives chain density approximately $c/N$, with $N$ segments per chain, only under the corresponding count convention. Higher modes describe finer contour variations rather than independent nonoverlapping chain pieces. In weak flow the off-diagonal mode equation becomes $\dot A_{p,xy}+A_{p,xy}/\lambda_p=\dot\gamma(t)$. Its integrating factor leads to a spectrum of memory exponentials and a sum of mode viscosities, developed in the next source block.

## 7. Independent plane and stochastic checks

[microscopic\_stress.py](../labs/microscopic_stress.py) integrates all plane cuts exactly between particle heights for a declared seven-particle spring set. The mean traction matches the virial tensor's $z$ column and half the ordered-pair sum matches the unordered sum. This finite cluster is an algebraic test, not a bulk-equilibrium simulation. The lab then compares analytic startup, numerical moment integration and an independently constructed exact Gaussian transition via a block matrix exponential. At 500,000 samples, covariance sampling adds a separately reported finite-sample error.

The moment ODE maximum error is about $1.09\times10^{-9}$; the exact transition agrees to $3.55\times10^{-15}$. At Wi 2.6 the stationary $A_{xy}=2.6$ and $A_{xx}=14.52$. The receipt is [stored locally](../qa/microscopic-stress-lab.json). NumPy/SciPy are required, and Matplotlib for figures.

```
python labs/microscopic_stress.py
python scripts/microscopic_stress_figures.py
```

## Worked exercises

### 1. Check a tensile pair's sign

Two particles are at $z_1=0$, $z_2=a>0$, joined by a zero-rest-length spring $H$. Find the force on the lower particle and its pair contribution to $\sigma_{zz}$.

Solution

$f_{12,z}=Ha$ points upward. Our separation $r_{12,z}=-a$, so $-f_{12,z}r_{12,z}/V=Ha^2/V>0$, tensile. The crossing-plane lower-region traction also points upward. An incorrect reversed separation without sign change would predict compression.

### 2. Derive the half factor

Why does the ordered pair sum require $1/2$?

Solution

$f_{ji}\otimes r_{ji}=(-f_{ij})\otimes(-r_{ij})=f_{ij}\otimes r_{ij}$. Each unordered pair occurs twice in $\sum_{i\ne j}$. Hence half that sum equals $\sum_{i<j}$. This is pair counting and action–reaction, not an assumption of equal populations above and below a cut.

### 3. What vanishes at equilibrium?

For $\langle QQ\rangle=(k_BT/H)I$, distinguish spring stress, polymer extra stress and total pressure.

Solution

Spring dyad is $n_pk_BT I$. The chosen extra stress subtracts that tensor and is zero. Isotropic osmotic and solvent pressure remain in the full mixture stress through consistently defined $p$; a zero extra stress is not a zero total pressure or zero thermal fluctuation.

### 4. Recover the stress relaxation time

An equilibrium connector's vector correlation decays in 8 ms. Find the Hookean stress time and polymer viscosity if $n_pk_BT=200$ Pa.

Solution

$\lambda=\tau_Q/2=4$ ms. Thus $\eta_p=g\lambda=200\times0.004=0.8$ Pa s. The solvent adds its own viscosity to the measured zero-shear mixture viscosity. Using 8 ms would double this model's polymer contribution.

### 5. Solve shear startup

Derive $A_{xy}$ and its steady stress from an equilibrium initial state.

Solution

$A_{yy}=1$, so multiply $\dot A_{xy}+A_{xy}/\lambda=\dot\gamma$ by $e^{t/\lambda}$ and integrate from zero: $A_{xy}=\lambda\dot\gamma(1-e^{-t/\lambda})$. Then $\tau_{xy}=g\lambda\dot\gamma(1-e^{-t/\lambda})$, approaching $\eta_p\dot\gamma$. At early time it is $g\dot\gamma t+O(t^2)$, the elastic response to accumulated small strain.

### 6. Check the normal-stress order

Using the steady shear covariance equation, determine $A_{xx}-A_{yy}$ and explain its absence in a first-order shear calculation.

Solution

Steady $A_{xy}=\lambda\dot\gamma$ and $A_{yy}=1$ give $A_{xx}-1=2\lambda\dot\gamma A_{xy}=2\lambda^2\dot\gamma^2$. Thus $N_1=2g\lambda^2\dot\gamma^2$ is second order. Linear response legitimately omits this order, but setting it identically zero at finite rate would lose a physical prediction.

### 7. Explain why the translation mode does not store spring stress

Translate every bead by the same vector. What changes in spring dyads and the zero mode?

Solution

Each connector $r_{j+1}-r_j$ is unchanged, hence spring energy and internal virial are unchanged. The center of mass and $p=0$ mode shift. It represents physical translation and diffusion but contributes no internal spring stress; it should not be assigned a spurious elastic mode modulus.

## Source and review boundaries

Full selected captions read: [L52, cut-plane force, height averaging and dyads](https://www.youtube.com/watch?v=8H8l9m6LhNo); [L53, solvent stress, dumbbells and Rouse modes in shear](https://www.youtube.com/watch?v=mS4kzehvCus). The [ledger](../source-map.html#module-14) separates source topics from added thermal bookkeeping, Itô closure, startup/cessation solution and primary mathematical context. Caption-grounded assistant self-review includes independent algebra and numerical tests. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. Full audiovisual and independent specialist review are not claimed; notation is reconstructed consistently rather than asserted as a transcription of unseen board formulas.