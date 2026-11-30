# Hydrodynamic interactions and the Zimm model

A solvent transmits force between beads. Averaging that transmission simplifies a model, but does not automatically diagonalize it or make every resulting mobility physical.

## A better exponent with an impossible covariance

The laboratory adds solvent-mediated coupling to its chain simulation. The predicted diffusion exponent moves toward the dilute-solution observation, but some configurations produce a mobility with a negative eigenvalue. A second implementation runs successfully yet confuses a short-time center mobility with a long-time diffusion coefficient. Which calculation has actually been validated?

We will derive the flow kernel, fix the thermal-noise requirements, perform the Gaussian preaverage, and distinguish exact finite linear dynamics from further modal approximations. The expected scaling will emerge, while explicit counterexamples show why matching an exponent does not validate every coefficient or implementation.

**Contents**

* [Point forces and the Stokes problem](#stokes)
* [Derive the Oseen tensor](#oseen)
* [Self mobility, positivity and thermal noise](#positive)
* [Gaussian preaveraging](#average)
* [What diagonalization requires](#modes)
* [Short and long center diffusion](#center)
* [Theta and good-solvent scaling](#scaling)
* [Reproducible checks](#lab)
* [Worked exercises](#exercises)

## 1. A bead force is a source for a solvent field [L46 03:00](https://www.youtube.com/watch?v=evG8pIMcfpU&t=180s)

Let $\mathbf u(\mathbf x)$ be solvent velocity in m s $^{-1}$, $p(\mathbf x)$ pressure in Pa, and $\eta\gt0$ dynamic viscosity in Pa s. A Newtonian incompressible solvent has stress $\boldsymbol\sigma=-p\mathsf I+\eta[\nabla\mathbf u+(\nabla\mathbf u)^T]$. In an unbounded quasistatic creeping-flow problem,
$$\nabla\cdot\mathbf u=0,\qquad
0=\nabla\cdot\boldsymbol\sigma+\mathbf f
=-\nabla p+\eta\nabla^2\mathbf u+\mathbf f.$$
Stress is force per area; its divergence and the body-force density $\mathbf f$ have units N m $^{-3}$. The pressure enforces incompressibility rather than acting as an independent bead potential.

Represent bead forces by $\mathbf f(\mathbf x)=\sum_j\mathbf F_j\delta^{(3)}(\mathbf x-\mathbf r_j)$. Each $\mathbf F_j$ is in newtons and the three-dimensional delta is inverse volume. This is a point-force approximation, valid away from the unresolved bead surface. The finite radius will reappear in self mobility and short-range corrections.

Low Reynolds number makes convective fluid inertia small. Dropping fluid acceleration as well requires an appropriate time-scale separation: for a forcing frequency $\omega$ on length $\ell$, the unsteady ratio $\rho\omega\ell^2/\eta$ must also be small for a quasistatic treatment. Here $\rho$ is solvent mass density. An arbitrarily fast experiment can have small flow speed and still require fluid memory. Walls, compressibility and non-Newtonian solvent response are additional changes to this boundary-value problem.

## 2. Pressure removes the longitudinal Fourier component [L46 06:35](https://www.youtube.com/watch?v=evG8pIMcfpU&t=395s)

Use Fourier convention $\widehat{\mathbf u}(\mathbf q)=\int e^{-i\mathbf q\cdot\mathbf x}\mathbf u(\mathbf x)d^3x$, with inverse measure $d^3q/(2\pi)^3$. The spatial wavevector $\mathbf q$ has units m $^{-1}$ and is distinct from a chain mode index. Incompressibility gives $\mathbf q\cdot\widehat{\mathbf u}=0$. Applying the transverse projector $\mathsf P(\mathbf q)=\mathsf I-\mathbf q\mathbf q^T/q^2$ to the transformed force balance removes pressure:
$$\widehat{\mathbf u}(\mathbf q)=\frac{\mathsf P(\mathbf q)}{\eta q^2}\widehat{\mathbf f}(\mathbf q),\qquad q\ne0.$$
The far-field condition and treatment of net flow fix the corresponding real-space solution. This is the main step hidden by merely announcing a Fourier-transform answer.

For a unit point source the inverse of $1/q^2$ is $1/(4\pi r)$, and an inverse of $1/q^4$ relevant to its differentiated kernel is $-r/(8\pi)$. Here $r=|\mathbf r|\gt0$. Consequently
$$T_{\alpha\beta}(\mathbf r)=\frac1\eta\left[\frac{\delta_{\alpha\beta}}{4\pi r}
+\partial_\alpha\partial_\beta\left(-\frac r{8\pi}\right)\right]
=\frac{\delta_{\alpha\beta}+\widehat r_\alpha\widehat r_\beta}{8\pi\eta r}.$$
The identity $\partial_\alpha\partial_\beta r=\delta_{\alpha\beta}/r-r_\alpha r_\beta/r^3$ supplies the last equality. The dyad $\widehat{\mathbf r}\widehat{\mathbf r}^{T}$ is a matrix, not a scalar dot product. This is the Oseen tensor, or Stokeslet velocity response.

A point force $\mathbf F$ produces $\mathbf u=\mathsf T(\mathbf r)\mathbf F$ and $p=\mathbf F\cdot\mathbf r/(4\pi r^3)$ away from its location. Velocity parallel to $\mathbf r$ has mobility $1/(4\pi\eta r)$, twice the transverse value $1/(8\pi\eta r)$. Direct differentiation verifies $\partial_\alpha T_{\alpha\beta}=0$ and $\eta\nabla^2\mathbf u=\nabla p$ for $r\gt0$; the singular source supplies the missing delta at the origin. These checks fix the tensor's sign, angular structure and normalization.

For separated beads, the far-field response block is $\mathsf H_{ij}=\mathsf T(\mathbf r_i-\mathbf r_j)$ for $i\ne j$. A bead is advected by the incident solvent field, while its own relative motion requires a separate self-drag relation. Setting $\mathbf r=0$ in the point-force kernel cannot calculate that relation.

## 3. A finite diagonal entry does not guarantee a physical matrix [L46 13:25](https://www.youtube.com/watch?v=evG8pIMcfpU&t=805s)

For a no-slip sphere of radius $a$ use $\mathsf H_{ii}=\mathsf I/(6\pi\eta a)$. The complete $3B$-by-$3B$ mobility $\mathsf H$ maps all bead forces to all bead velocities. A symmetric positive mobility satisfies $\mathbf F^T\mathsf H\mathbf F\ge0$: deterministic forcing cannot produce negative viscous dissipation. A thermal increment also needs covariance $2k_BT\mathsf H\,dt$, so a negative eigenvalue would require a negative variance.

A counterexample shows why the self replacement alone is insufficient. Put two nominal bead centers at separation $r=a$ and apply equal opposite forces along their connecting line. The longitudinal off-diagonal Oseen mobility is $1/(4\pi\eta a)$, larger than the diagonal self value $1/(6\pi\eta a)$. The antisymmetric mode therefore has eigenvalue $-1/(12\pi\eta a)$. This is an invalid extrapolation into an overlapping, non-far-field configuration, not a prediction that an actual fluid has negative dissipation. Gaussian coarse chains can sample close centers unless a model prevents or regularizes them.

[Rotne and Prager's 1969 original abstract](https://doi.org/10.1063/1.1670977) identifies the failure of positive definiteness caused by neglecting short-range hydrodynamic contributions. Their work motivates a finite-size treatment; the notes do not claim that clipping negative eigenvalues is an equivalent physical repair. Our two-bead calculation provides a directly reproducible diagnosis without requiring an unread regularization formula.

For a position-dependent positive mobility, a consistent constant-temperature Itô equation is
$$d\mathbf R=\mathsf H\mathbf F\,dt+k_BT(\nabla\cdot\mathsf H)\,dt
+\sqrt{2k_BT}\,\mathsf G\,d\mathbf W,\qquad
\mathsf G\mathsf G^T=\mathsf H.$$
Here $\mathbf R$ collects all bead coordinates, $\mathbf F=-\nabla U$, and $(\nabla\cdot\mathsf H)_I=\sum_J\partial_{R_J}H_{IJ}$. The derivative term and noise covariance combine to give probability current $-\mathsf H(\nabla U\,p+k_BT\nabla p)$. Thus the Boltzmann density is stationary under compatible boundaries. For a constant preaveraged mobility the derivative term vanishes. It also vanishes in some special geometries; it is not an extra force to add blindly without specifying the mobility.

Adding coupled deterministic motion while retaining independent bead noise generally violates this thermal balance. A matrix square root changes the cross-covariance, not only each bead's marginal kick size. The laboratory must test positive definiteness and equilibrium consistency before interpreting an improved diffusion exponent.

## 4. Preaveraging removes orientation, not bead coupling [L46 21:46](https://www.youtube.com/watch?v=evG8pIMcfpU&t=1306s)

For an ideal Gaussian chain, two contour points separated by $s=|i-j|\gt0$ have separation density
$$P_s(\mathbf r)=\left(\frac3{2\pi b^2s}\right)^{3/2}
\exp\left(-\frac{3r^2}{2b^2s}\right).$$
The parameter $b^2$ is mean-squared Gaussian segment length. The distribution is isotropic. Writing $\alpha=3/(2b^2s)$, radial integration gives
$$\left\langle\frac1r\right\rangle
=4\pi\left(\frac{\alpha}{\pi}\right)^{3/2}\int_0^\infty r e^{-\alpha r^2}dr
=\frac{2\sqrt\alpha}{\sqrt\pi}
=\frac{\sqrt{6/\pi}}{b\sqrt s}.$$
The radial measure $4\pi r^2dr$ is essential; replacing $\langle1/r\rangle$ by $1/\sqrt{\langle r^2\rangle}$ gives the wrong prefactor.

Isotropy makes $\langle\widehat{\mathbf r}\widehat{\mathbf r}^T/r\rangle=(\mathsf I/3)\langle1/r\rangle$. Substituting into the Oseen tensor yields
$$\langle\mathsf H_{ij}\rangle=h(s)\mathsf I,\qquad
h(s)=\frac{C}{\sqrt s},\qquad
C=\frac1{\eta b\sqrt{6\pi^3}},\quad i\ne j.$$
The diagonal remains $h(0)=1/\zeta$, with its separately specified self friction. Every block is now diagonal in Cartesian components. The bead-index matrix $h_{ij}$ is still off diagonal: forces on bead $j$ continue to affect bead $i$. Calling this a diagonal mobility without specifying which indices are diagonal would erase the mechanism being modeled.

Replacing a fluctuating tensor by its equilibrium average is a closure. In general $\langle\mathsf H(\mathbf R)\mathbf F(\mathbf R)\rangle$ does not factor into the product of averages. For a deformed or interacting chain, the Gaussian equilibrium distribution itself can be wrong. Preaveraging offers a calculable model; it does not make hydrodynamic correlations or nonequilibrium distortions exact.

![The Oseen response is anisotropic before averaging; its Gaussian preaverage decays with inverse square root of contour separation.](../figures/zimm-kernel.svg)

Calculated point-force and Gaussian-average responses. Independent radial and angular quadratures check the prefactors. Isotropic orientation weights solid angle, rather than averaging uniformly over the plotted angle. The plot does not extend the far-field tensor to a physical bead self response.

## 5. A finite preaverage need not commute with the spring operator [L47 02:31](https://www.youtube.com/watch?v=4kRc0_62Kpg&t=151s)

For one spatial component let $\mathsf H$ now denote the constant $B$-by-$B$ preaveraged bead mobility and $\mathsf L$ the finite spring Laplacian of Module 10. The drift is $-k\mathsf H\mathsf L\mathbf r$. A Rouse cosine transform remains an invertible coordinate change, but it does not automatically diagonalize $\mathsf H$. Free-end row sums and boundary effects generally leave off-diagonal modal couplings. Preaveraging, a modal-diagonal approximation and a bulk large-chain approximation are separate steps.

A finite linear model with positive $\mathsf H$ can instead be diagonalized exactly. Write $\mathbf r=\mathsf H^{1/2}\mathbf y$. Its equation is
$$d\mathbf y=-k\mathsf H^{1/2}\mathsf L\mathsf H^{1/2}\mathbf y\,dt
+\sqrt{2k_BT}\,d\mathbf W.$$
The middle matrix is symmetric positive semidefinite because $\mathbf z^T\mathsf H^{1/2}\mathsf L\mathsf H^{1/2}\mathbf z\ge0$. Its orthogonal eigenvectors supply independent Gaussian normal coordinates, one of which is translational. The nonsymmetric product $\mathsf H\mathsf L$ is similar to this matrix and has the same real nonnegative relaxation spectrum. Passing that product to a routine that assumes symmetry is a numerical error.

[Zimm's original 1956 discussion, printed p.271](https://doi.org/10.1063/1.1742462), constructs normal coordinates from the mobility–spring product and distinguishes the required transformations. The simpler classroom cosine-diagonal treatment captures useful scaling while making further approximations. For the lab's assigned Gaussian preaverage with $\eta=b=1,a=0.2$ and32 beads, the off-diagonal fraction of the mobility in the orthonormal cosine basis is about 6.83% in Frobenius norm. It is not zero merely because each Cartesian block became scalar.

## 6. Specify which center diffusion coefficient is being approximated [L47 08:16](https://www.youtube.com/watch?v=4kRc0_62Kpg&t=496s)

Let $\mathbf1$ be the $B$-component vector of ones. The instantaneous noise of the arithmetic center $R_{\rm cm}=\mathbf1^T\mathbf r/B$ has variance rate $2D_{\rm short}$, where
$$D_{\rm short}=\frac{k_BT}{B^2}\mathbf1^T\mathsf H\mathbf1.$$
This follows by projecting the full mobility covariance. Internal spring forces cancel in a sum of forces, but their contribution to the arithmetic-center velocity is weighted by $\mathsf H$ and need not cancel. Constant row sums are an additional condition.

For this *constant-mobility linear model*, define weights $\mathbf c=\mathsf H^{-1}\mathbf1/(\mathbf1^T\mathsf H^{-1}\mathbf1)$ and coordinate $R_h=\mathbf c^T\mathbf r$. They sum to one, and
$\mathbf c^T\mathsf H\mathsf L=\mathbf1^T\mathsf L/(\mathbf1^T\mathsf H^{-1}\mathbf1)=0$.
Thus $R_h$ has no spring drift and its diffusion coefficient is
$$D_{\rm long}=\frac{k_BT}{\mathbf1^T\mathsf H^{-1}\mathbf1}.$$
The difference $R_{\rm cm}-R_h$ is a bounded internal coordinate in equilibrium, so both centers have the same long-time MSD slope. This construction does not supply an exact long-time formula for a fully configuration-dependent hydrodynamic model.

Cauchy–Schwarz applied to $\mathsf H^{1/2}\mathbf1$ and $\mathsf H^{-1/2}\mathbf1$ gives $(\mathbf1^T\mathsf H\mathbf1)(\mathbf1^T\mathsf H^{-1}\mathbf1)\ge B^2$, hence $D_{\rm short}\ge D_{\rm long}$. Equality holds if $\mathsf H\mathbf1$ is proportional to $\mathbf1$. For free draining both reduce to $k_BT/(B\zeta)$. In the assigned 32-bead example they are approximately0.0361868 and0.0357738 in the declared model units, a 1.14% difference. The distinction is modest here but conceptually real; the lab checks it against an independent finite-time covariance propagator.

This is why a projected zero-mode mobility must not silently become an exact measured long-time coefficient after other modal couplings have been neglected. The source's separate zero-mode treatment is useful within its preaveraged/modal approximations. Explicitly naming those approximations preserves the intended scaling without overclaiming a universal prefactor.

## 7. Derive the exponents and retain their regime [L47 10:16](https://www.youtube.com/watch?v=4kRc0_62Kpg&t=616s)

In the long-contour Gaussian approximation, the off-diagonal projected center mobility contains
$$\frac1{N^2}\int_0^N\!\int_0^N\frac{C\,dn\,dm}{\sqrt{|n-m|}}
=\frac{2C}{N^2}\int_0^N(N-s)s^{-1/2}ds
=\frac{8C}{3\sqrt N}.$$
Thus the projected diffusivity scales as $D_{\rm proj}\simeq8Ck_BT/(3\sqrt N)$ when this contribution dominates the self term. The corresponding nominal zero-mode friction is $3\sqrt N/(8C)$. Endpoint, self-mobility and dynamic-coupling corrections affect finite-chain coefficients. The exponent $-1/2$ is the leading theta-coil prediction in this hydrodynamic regime.

For internal modes, a bulk Fourier transform of the contour kernel gives $\int_{-\infty}^{\infty}|s|^{-1/2}e^{-iqs}ds=\sqrt{2\pi}|q|^{-1/2}$. Multiplying the elastic $q^2$ restoring factor by this mobility gives a rate proportional to $|q|^{3/2}$. At $q\sim p/N$ this yields $\tau_p\propto(N/p)^{3/2}$. With the source's cosine-conjugate force convention, a bulk diagonal estimate has $h_{pp}\simeq C/\sqrt{2Np}$ and $\zeta_p\simeq\sqrt{2Np}/C$. Combining with $k_p=6\pi^2k_BT p^2/(Nb^2)$ gives the nominal estimate
$$\tau_p\simeq\frac{\eta b^3N^{3/2}}{\sqrt{3\pi}\,k_BT\,p^{3/2}}.$$
Extending a finite contour to an infinite bulk changes boundary-sensitive prefactors, especially for the slowest mode. This is an approximation with a named convention, not the exact finite-end eigenvalue formula.

A physical scaling argument exposes the same powers. A subchain of $s$ segments with size $R_s\sim b s^\nu$ has unscreened hydrodynamic drag of order $\eta R_s$. Its thermal restoring stiffness is of order $k_BT/R_s^2$, so its relaxation time is of order $\eta R_s^3/(k_BT)$. For the whole chain, $D\sim k_BT/(\eta R_N)\propto N^{-\nu}$ and $\tau_p\sim(N/p)^{3\nu}$ on the corresponding contour scale. At theta conditions $\nu=1/2$ gives the previous powers. The familiar three-dimensional Flory good-solvent estimate $\nu=3/5$ is an approximation, not an exact self-avoiding exponent.

Good solvent also changes the static model. One possible regularized contact energy is $U_{\rm EV}=(k_BT v/2)\sum_{i\ne j}w_\epsilon(\mathbf r_i-\mathbf r_j)$, where $v\gt0$ has units of volume and $w_\epsilon$ is a smooth inverse-volume kernel with integral one. Its gradient supplies additional repulsive forces. A bare spatial delta is not a directly usable ordinary stochastic force without a cutoff or interpretation. This interacting chain is not generally an exactly independent set of Gaussian Ornstein–Uhlenbeck modes obtained solely by changing $\zeta_p$.

Screening and other constraints set further limits. [Ahlrichs, Everaers and Dünweg's 2001 simulation](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.64.040501) finds semidilute crossover dependent on time as well as length. A dynamic exponent can therefore change with the observation regime. Entanglements, finite stiffness, walls and solvent memory introduce additional scales. Scaling compresses physical assumptions into powers; it does not license discarding the assumptions once a power resembles data.

![The finite preaveraged mobility retains off-diagonal cosine-mode coupling, and short-time and long-time center diffusivities differ while approaching a hydrodynamic chain-length scaling.](../figures/zimm-modes-diffusion.svg)

Computed constant-Gaussian-mobility benchmarks. Each off-diagonal heatmap entry is divided by the geometric mean of its two diagonal entries; diagonal cells are set to zero for visibility. The horizontal reference is a projected bulk scale and does not assert an exact long-time prefactor. The diffusion curves describe the declared model, not an experimental fit.

## 8. Check a hydrodynamic implementation before fitting its exponent

[zimm\_hydrodynamics.py](../labs/zimm_hydrodynamics.py) checks the Stokeslet's incompressibility and force balance away from its source, independently integrates radial and angular preaverages, and demonstrates the invalid near-contact two-bead mobility. It then builds positive constant Gaussian preaverages, measures their cosine-mode off-diagonal terms, diagonalizes the symmetric relaxation matrix, and compares the two center coefficients with an independent finite-time Gaussian covariance calculation.

Inputs are finite positive viscosity, bead radius, segment scale and thermal energy, with an integer finite bead count. The lab's finite-chain examples assign $\eta=b=k_BT=1$, $k=3$ and $a=0.2$, so the Gaussian spring size matches the preaverage; positivity is explicitly checked rather than assumed for arbitrary input ratios. An invalid point separation or non-positive full mobility fails. The program writes a local JSON receipt, uses NumPy/SciPy, and performs no experimental fitting or configuration-dependent Brownian simulation.

```
python labs/zimm_hydrodynamics.py
python scripts/zimm_figures.py
```

[The numerical receipt](../qa/zimm-hydrodynamics-lab.json) records the actual tolerances, finite matrices and comparisons. [The figure script](../scripts/zimm_figures.py) regenerates both computed figures. This is an instructive intermediate model: it tests the consequences of the stated closure while preserving the difference between that model and the full fluctuating hydrodynamic problem.

## Exercises with worked solutions

### 1. Find the missing units in a point force

Why must the force-density expression contain a three-dimensional delta function? What would be wrong with inserting $\sum_j\mathbf F_j$ alone into the Stokes equation?

Solution

The divergence of stress and the pressure gradient have units N m $^{-3}$. A bead force has units N, so multiplying by $\delta^{(3)}(\mathbf x-\mathbf r_j)$ supplies inverse volume and localizes the forcing. Integrating the density around a bead recovers its total force. A force sum without spatial localization has the wrong units and describes neither a point source nor a specified distributed loading.

### 2. Recover the Oseen anisotropy

Apply the tensor to forces parallel and perpendicular to its separation vector. Compare the responses and identify why its value at zero separation is unusable.

Solution

For a parallel force, the dyad returns the force itself, so the identity plus dyad gives $2\mathbf F$ and mobility $1/(4\pi\eta r)$. For a perpendicular force the dyad gives zero, leaving $1/(8\pi\eta r)$. Both diverge as $r\to0$ because a point-force source has no resolved surface size. Self translation requires a finite-body drag calculation; selecting a finite diagonal does not regularize every near-pair interaction.

### 3. Diagnose an impossible covariance

For two nominal beads at separation $r=a$, calculate the mobility of their antisymmetric longitudinal mode using Oseen off-diagonal and Stokes self terms.

Solution

The scalar block in that direction has diagonal $h_0=1/(6\pi\eta a)$ and off-diagonal $t=1/(4\pi\eta a)$. Its antisymmetric eigenvalue is $h_0-t=-1/(12\pi\eta a)$. Thermal covariance $2k_BT\mathsf H\,dt$ would then have a negative eigenvalue. The model has been used outside its far-field/nonoverlap regime; neither taking the absolute eigenvalue nor clipping it proves a physical replacement. A finite-size regularization or a justified exclusion/interaction model is required.

### 4. Perform the Gaussian preaverage

Derive the scalar prefactor in $\langle\mathsf T\rangle=h(s)\mathsf I$ and distinguish Cartesian from bead-index diagonality.

Solution

The radial integral gives $\langle1/r\rangle=\sqrt{6/\pi}/(b\sqrt s)$. Angular isotropy gives $\langle\widehat r_\alpha\widehat r_\beta/r\rangle=\delta_{\alpha\beta}\langle1/r\rangle/3$. Thus $h=\langle1/r\rangle/(6\pi\eta)=1/(\eta b\sqrt{6\pi^3s})$. Its block contains no Cartesian cross terms, but it is nonzero at distinct bead indices. Deleting all such blocks would revert to free draining rather than implement the preaverage.

### 5. Find the freely diffusing center of a constant mobility

Use the defined vector $\mathbf c$ to prove the long-time coefficient and its bound by the instantaneous arithmetic-center coefficient.

Solution

Since $\mathbf c^T\mathsf H=\mathbf1^T/(\mathbf1^T\mathsf H^{-1}\mathbf1)$ and $\mathbf1^T\mathsf L=0$, its spring drift vanishes. Its noise variance rate is $2k_BT\mathbf c^T\mathsf H\mathbf c=2k_BT/(\mathbf1^T\mathsf H^{-1}\mathbf1)$. The arithmetic center differs only by a stationary internal coordinate, giving the same long-time slope. Cauchy–Schwarz gives $(\mathbf1^T\mathsf H\mathbf1)(\mathbf1^T\mathsf H^{-1}\mathbf1)\ge B^2$, proving the stated bound. The proof assumes constant positive mobility and bounded internal equilibrium fluctuations.

### 6. Does the Rouse basis remain an exact normal basis?

The preaveraged mobility depends only on $|i-j|$ in a finite free-end chain. Why is this not enough to declare the cosine mobility matrix diagonal? Give a safe exact procedure.

Solution

A finite matrix with distance-dependent entries has edge-dependent row sums and need not commute with the free-end spring Laplacian. Rouse eigenvectors diagonalize that Laplacian, not every other symmetric matrix. Compute the positive square root of $\mathsf H$, form the symmetric matrix $k\mathsf H^{1/2}\mathsf L\mathsf H^{1/2}$, and diagonalize it. Its nonnegative rates and one zero translation mode define the finite linear dynamics. A cosine-diagonal approximation must be identified and assessed separately.

### 7. Obtain both Zimm exponents from a subchain

Assume an unscreened subchain of $s$ segments has size $b s^\nu$. Derive its relaxation scaling and the whole-chain diffusion scaling. What changes at theta conditions?

Solution

Hydrodynamic drag scales as $\eta b s^\nu$, while an entropic restoring stiffness scales as $k_BT/(b^2s^{2\nu})$. Their ratio is a relaxation time of order $\eta b^3s^{3\nu}/k_BT$. Taking $s\sim N/p$ gives $\tau_p\sim(N/p)^{3\nu}$. Whole-chain mobility gives $D\sim k_BT/(\eta bN^\nu)$. At $\nu=1/2$, these become $p^{-3/2}$ and $N^{-1/2}$ with the corresponding overall size powers. Numerical prefactors and finite-boundary corrections do not follow from this scaling argument alone.

### 8. What has an exponent fit failed to test?

A simulation gives $D\propto N^{-1/2}$. List three consequential checks that still remain before calling it a validated Zimm implementation.

Solution

The full mobility must be positive for configurations actually sampled, and the noise covariance/drift must preserve the intended thermal equilibrium. The measured coefficient must be identified as a short-time projection or a long-time limit and sampled at appropriate lags. Numerical diagonalization must respect the mobility–spring operator and its boundary conditions. Also test preaveraging, bead-size/cutoff choices and the physical solvent regime. An exponent alone cannot distinguish failures that leave the same leading power.

## Source and review boundaries

Full selected captions for L46–47 were read sequentially; their topic intervals and mathematical reconstructions are in [the source ledger](../source-map.html#module-11). The finite mobility counterexample, exact constant-mobility center construction and numerical comparisons are independent teaching developments. Selected original Zimm text and bounded Rotne–Prager/Ahlrichs abstracts support the identified assumptions; no full-paper reading or successful local download is claimed where access failed.

The treatment uses classical incompressible Newtonian creeping flow and declared coarse-grained thermal closures. It does not claim that an approximate tensor, an ideal-chain preaverage or a correct power law validates every polymer environment. No full audiovisual or independent expert review was performed. L48 begins the separate continuum deformation unit.

[Course reader](../index.html) · [Markdown notes](11-zimm.md) · [Source ledger](../source-map.html#module-11) · [Checks and limits](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/QA.md)