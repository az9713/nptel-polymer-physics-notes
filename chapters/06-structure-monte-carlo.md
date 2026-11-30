# Order, scattering, and Monte Carlo inference

Scattering measures correlations of contrast. Monte Carlo generates a declared equilibrium measure. Their agreement is meaningful only when normalization, weighting, and sampling errors are controlled.

## Validate a simulated scattering curve

A laboratory has a scattering curve, an estimated gyration radius, and a bead–spring simulation. The simulation gives the same low-angle size. Is its chain structure therefore correct? A second implementation accepts almost every move and produces a very smooth running average. Is it therefore more efficient?

Both conclusions can fail. Different structures share the same low-angle size, and highly correlated moves can produce a smooth but poorly informative sample. We will derive the observation model and the sampling measure, then construct checks that can disprove either conclusion. Throughout, a simulation move count has no physical-time interpretation unless an additional dynamical model supplies one.

**Contents**

* [What spatial order means](#order)
* [Scattering geometry](#geometry)
* [Density correlations and normalization](#density)
* [Polymer form factors](#polymer)
* [The inverse problem](#inverse)
* [A bead–spring Hamiltonian](#energy)
* [Detailed balance and acceptance](#balance)
* [Equilibration and correlated errors](#errors)
* [Cutoffs and computational cost](#cutoffs)
* [Periodic boundaries](#boundaries)
* [Executable investigation](#lab)
* [Worked exercises](#exercises)

## 1. Structural order is a correlation statement [L21 01:34](https://www.youtube.com/watch?v=P6tcPhXKVHI&t=94s)

Begin with the conditional arrangement of particles around a reference particle. An ideal classical gas has no position-dependent pair preference apart from finite-system normalization. A liquid has excluded near-core separations and preferred neighbor shells, with correlations tending toward their bulk background over larger distances. A crystal has positional correlations associated with a repeating arrangement. These are different statements about pair statistics, not simply a ranking of how attractive the interaction energy is.

For a homogeneous isotropic fluid with number density $\rho$, the radial distribution function $g(r)$ is dimensionless and gives a conditional neighbor number $d\overline n=4\pi\rho r^2g(r)dr$ in a thin spherical shell. It is not itself a probability density normalized to one over all radii. The shell factor matters: even an ideal gas with $g=1$ has more neighbors in a larger shell. Integrating to a cutoff $r_c$ gives a coordination number $4\pi\rho\int_0^{r_c}r^2g(r)dr$; the chosen cutoff must be reported.

Water's directional hydrogen bonds illustrate local structural correlations, while a simple cubic lattice of spacing $a$ illustrates long-range positional correlations: axial neighbor distances include $a,2a,\ldots$, and diagonal directions have different geometrical spacings such as $\sqrt2a$. A radial average can still be taken for a crystal, but it discards its orientation information. A universal fixed hydrogen-bond count is unnecessary to define liquid order. Molecular orientation and bond-angle distributions carry information that a scalar center-to-center $g(r)$ omits.

At fixed temperature and pressure, equilibrium phase competition is determined by Gibbs free energy $G=H-TS$; at fixed volume it is Helmholtz free energy $F=U-TS$. Heating often favors a phase with higher entropy, but a smooth change of correlations within a liquid is not automatically a thermodynamic phase transition. A first-order melting transition absorbs latent heat under ordinary equilibrium heating. A quantum crystal can retain zero-point displacement at zero temperature, so a perfectly static classical lattice is a model limit rather than a universal description of $T=0$ matter.

Entropy counts weighted accessible microstates; “disorder” is an informal guide, not a complete order parameter. Structural measurements also do not determine every material property. An amorphous solid and a liquid can have similar short-range radial structure while differing in relaxation and rigidity. A polymer gel's solid-like response requires network and dynamical information; it cannot be read as a unique percentage of “solid” from $g(r)$. The later rheology modules supply that missing measurement.

## 2. Wavevector transfer fixes the length scale, not the intensity [L22 01:16](https://www.youtube.com/watch?v=zfbdzTmn_50&t=76s)

For elastic scattering, incident and outgoing wavevectors $\mathbf k_i$ and $\mathbf k_s$ have equal magnitude $k=2\pi/\lambda$, where $\lambda$ is the wavelength in the relevant propagation medium. Adopt $\mathbf q=\mathbf k_s-\mathbf k_i$. Changing this sign convention conjugates an amplitude and does not change its intensity. If the angle between the beams is $2\theta$, the isosceles wavevector triangle gives

$$q=2k\sin\theta=\frac{4\pi}{\lambda}\sin\theta.$$

Wavevector transfer has units of inverse length. It identifies a spatial frequency; it is not an amount of scattered light. The detector measures intensity as a function of direction, and therefore of $\mathbf q$. Smaller $q$ probes larger spatial scales. A spatial period $d$ corresponds to $q=2\pi/d$ under the angular-wavevector convention; approximate statements that a feature is of scale $1/q$ suppress that factor and should not be used for exact lattice spacings.

For parallel crystal planes separated by $d$, rays scattered at glancing angle $\theta$ from adjacent planes acquire path difference $2d\sin\theta$. Constructive interference requires an integer number $m$ of wavelengths:

$$2d\sin\theta=m\lambda,\qquad q=\frac{2\pi m}{d}.$$

The detector angle is $2\theta$, not $\theta$. At an identified first-order reflection, $d=\lambda/(2\sin\theta)$; higher order requires retaining $m$. Bragg geometry identifies candidate spacings, while a crystal basis and scattering contrast determine which reflections have nonzero intensity. The [IUCr's structure-factor teaching pamphlet](https://circle-test.iucr.org/what-we-do/education/pamphlets/introduction-calculation-of-structure-factors) provides the corresponding geometrical construction.

For light, neutrons, X-rays, and electrons, wavelength, accessible angles, contrast, absorption, and multiple scattering all affect the useful measurement window. Ordinary microscopy is also not unlimited magnification: diffraction and numerical aperture constrain resolution. A larger image does not guarantee new spatial information. The scattering interpretation below assumes a regime in which a single-scattering amplitude model is appropriate; a thick strongly scattering specimen can violate it.

## 3. The self term and the uniform background must be distinguished [L22 14:34](https://www.youtube.com/watch?v=zfbdzTmn_50&t=874s)

Take $n$ identical point scatterers at positions $\mathbf r_j$ with real contrast amplitude $a$. This symbol is separate from segment length $b$. Omitting instrument factors, define $\widehat n(\mathbf q)=\sum_j e^{-i\mathbf q\cdot\mathbf r_j}$ and amplitude $A(\mathbf q)=a\widehat n(\mathbf q)$. The ensemble-averaged intensity is

$$I(\mathbf q)=a^2\left\langle|\widehat n(\mathbf q)|^2\right\rangle=a^2\left\langle\sum_{i,j}e^{-i\mathbf q\cdot(\mathbf r_i-\mathbf r_j)}\right\rangle,\qquad S(\mathbf q)=\frac{I(\mathbf q)}{na^2}.$$

This defines the per-particle structure factor. A per-volume convention is $I/(Va^2)=\rho S$, so one must inspect normalization before comparing curves. Away from special coherent features, intensity often scales extensively with particle count. At exactly $q=0$, however, all amplitudes add and $I(0)=a^2n^2$ for a fixed-$n$ sample. Bragg maxima also have coherent size dependence. “Divide an extensive intensity by $n$” is therefore not a universal argument valid at every wavevector.

The microscopic density is $\widehat n(\mathbf x)=\sum_j\delta^{(3)}(\mathbf x-\mathbf r_j)$, already in units of inverse volume; an additional division by $V$ would give the wrong units. Its average is $\rho$ in a translationally invariant fluid. Define the distinct-particle pair density $\rho^{(2)}(\mathbf x,\mathbf y)=\langle\sum_{i\ne j}\delta(\mathbf x-\mathbf r_i)\delta(\mathbf y-\mathbf r_j)\rangle$. Then the exact decomposition is

$$\left\langle\widehat n(\mathbf x)\widehat n(\mathbf y)\right\rangle=\langle\widehat n(\mathbf x)\rangle\delta^{(3)}(\mathbf x-\mathbf y)+\rho^{(2)}(\mathbf x,\mathbf y).$$

Excluding $i=j$ removes correlation of a particle with itself; it does not prohibit two distinct ideal point particles from occupying arbitrarily close positions. In a homogeneous system write $\rho^{(2)}(\mathbf x,\mathbf y)=\rho^2g(\mathbf y-\mathbf x)$. The conditional density of other particles given one at $\mathbf x$ is therefore $\rho g$, while $\rho^{(2)}$ itself has inverse-volume-squared units. Translation invariance reduces two positions to a displacement vector; isotropy is the additional condition that reduces it to a radial distance.

Use the Fourier convention $\widetilde f(\mathbf q)=\int e^{-i\mathbf q\cdot\mathbf r}f(\mathbf r)d^3r$, with inverse factor $(2\pi)^{-3}$. Separating the uniform background from the pair correlation gives, for nonzero bulk wavevectors in the thermodynamic limit,

$$\boxed{S(\mathbf q)=1+\rho\int [g(\mathbf r)-1]e^{-i\mathbf q\cdot\mathbf r}d^3r.}$$

The one is the self term. The subtracted one removes the uniform-density forward-scattering contribution. For an isotropic fluid, angular integration yields $S(q)=1+4\pi\rho\int_0^\infty r^2[g(r)-1]\sin(qr)/(qr)\,dr$. In a fixed-$n$ finite ideal-gas box, the distinct-particle normalization gives $g=(n-1)/n$, rather than exactly one; the difference disappears locally in the large-system limit. The literal canonical $q=0$ mode and the limit of nonzero bulk modes must not be conflated.

A pinned crystal breaks translational symmetry and has periodic average density. Averaging freely over its global translations can instead make the one-point density uniform while preserving crystalline pair order. Thus the definition of the ensemble and its symmetry breaking matter; one-point uniformity alone is not a test that a material is liquid. Anisotropic systems also require the full vector structure factor rather than a radial reduction.

## 4. A single-chain form factor is a different normalization [L23 12:51](https://www.youtube.com/watch?v=GhR9xBZZF6g&t=771s)

For one chain of $n$ identical scattering nodes, define its normalized form factor $P(q)=n^{-2}\langle\sum_{i,j}e^{-i\mathbf q\cdot(\mathbf r_i-\mathbf r_j)}\rangle$. It has $P(0)=1$. The corresponding per-node intrachain structure factor is $S_{\mathrm{chain}}=nP$, so it has value $n$ at zero angle and approaches one when all distinct-node phases decorrelate. A solution's total structure factor also includes correlations between chains; at sufficient dilution these may be neglected away from the forward beam. With multiple species or nonuniform contrast, the amplitude has weights and measures the corresponding partial correlations.

For an isotropic conformation ensemble, angular averaging a pair's phase gives $\sin(qr_{ij})/(qr_{ij})$. Expand this as $1-q^2r_{ij}^2/6+\cdots$ and use the pair identity $\sum_{ij}r_{ij}^2=2n^2R_g^2$. Thus $P(q)=1-q^2\langle R_g^2\rangle/3+\cdots$, which gives the small-$q$ Guinier size. It fixes a second moment, not the entire pair-distance distribution. Different conformations and mixtures can share the same low-$q$ coefficient.

For a Gaussian chain of $N$ independent effective links with $n=N+1$ equal nodes, $\langle\mathbf r_{i+s}-\mathbf r_i\rangle=0$ and the displacement covariance gives $\langle e^{-i\mathbf q\cdot(\mathbf r_{i+s}-\mathbf r_i)}\rangle=e^{-q^2b^2s/6}$. Here $b^2$ is mean-squared link length; unlike a fixed-length FJC, this discrete Gaussian model has an exactly Gaussian link distribution. Counting $n-s$ pairs at positive contour separation $s$ gives the exact finite-node form factor

$$P_n(q)=\frac1{n^2}\left[n+2\sum_{s=1}^{n-1}(n-s)e^{-q^2b^2s/6}\right].$$

Its coefficient of $q^2$ near zero reproduces $\langle R_g^2\rangle=b^2N(N+2)/[6(N+1)]$. At very high $q$ it tends to $1/n$ from the self terms. The familiar continuum-chain expression instead resolves scales above one link, where $qb\ll1$ while $qR_g$ may be large. Replace sums by contour integrals and put $x=q^2Nb^2/6=q^2R_g^2$ in that long-chain convention:

$$P_D(x)=2\int_0^1(1-t)e^{-xt}dt=\frac{2(e^{-x}-1+x)}{x^2}.$$

This is the Debye form factor. Taylor expansion gives $P_D=1-x/3+x^2/12-\cdots$, while for $x\gg1$ it gives $P_D\sim2/x\propto q^{-2}$. The apparent $0/0$ at $x=0$ is removed by the series; a stable numerical implementation uses that series or `expm1`. The same convention is documented in [SasView's official Gaussian-coil model](https://www.sasview.org/docs/user/models/mono_gauss_coil.html). Our derivation also shows why its continuum high-$q$ power cannot be extrapolated through a real segment's internal structure.

## 5. A fractal scattering slope needs an actual scale window [L23 13:19](https://www.youtube.com/watch?v=GhR9xBZZF6g&t=799s)

Suppose a tagged segment sees $M(r)\sim(r/b)^{d_f}$ same-chain segments within radius $r$, over a self-similar intermediate window. Differentiating and dividing by the shell volume gives conditional intrachain density $c_{\mathrm{intra}}(r)\sim b^{-d_f}r^{d_f-3}$. Its units are inverse volume, unlike dimensionless bulk $g(r)$. Dividing by a specified bulk segment density would produce a dimensionless intrachain contribution to a solution's pair function.

Inserting this density into the isotropic Fourier integral and changing variable to $u=qr$ exposes a factor $q^{-d_f}$. The conclusion holds in the mass-fractal window $R^{-1}\ll q\ll b^{-1}$, with cutoffs and noncompact $0<d_f<3$ behavior treated consistently. It gives $q^{-2}$ for an ideal Gaussian subchain and approximately $q^{-1/\nu}$ for a good-solvent coil, about $q^{-1.70}$ using the numerical exponent or $q^{-5/3}$ in the Flory approximation. Finite chain size, thermal blobs, concentration screening, and local stiffness can each interrupt that window.

The boundary case of a compact globule cannot be decided by substituting $d_f=3$ into that power law. A uniform density has a Fourier transform dominated by its finite boundary, not a universal $q^{-3}$ tail. As a counterexample, integrate the amplitude of a uniform sphere of radius $a$ over its volume: $F(q)=3[\sin(qa)-qa\cos(qa)]/(qa)^3$. Its normalized intensity is

$$P_{\mathrm{sph}}(q)=\left[\frac{3(\sin y-y\cos y)}{y^3}\right]^2,\qquad y=qa.$$

For large $y$ the leading envelope is proportional to $y^{-4}$ with oscillations, the sharp-interface Porod behavior. Its small-$q$ expansion gives $R_g^2=3a^2/5$. These formulas agree with [SasView's uniform-sphere model](https://www.sasview.org/docs/user/models/sphere.html). A polymer globule can additionally reveal internal subchain correlations or a diffuse interface at other scales. A measured slope alone therefore does not uniquely establish solvent quality or a compact-chain conformation.

![Equal-gyration-radius Gaussian coil and uniform sphere have matching low-wavevector behavior but very different high-wavevector form factors and Kratky curves.](../figures/06-form-factors.svg)

Calculated continuum form factors with identical $R_g$. The Kratky representation multiplies $P(q)$ by $(qR_g)^2$: the ideal coil approaches two in its continuum regime; the uniform sphere ultimately decreases with oscillations. These are model curves, not measured data.

## 6. Inverting pair correlations is not reconstructing a unique conformation [L22 29:50](https://www.youtube.com/watch?v=zfbdzTmn_50&t=1790s)

If the complete noiseless bulk $S(\mathbf q)$ were known over all wavevectors with the stated normalization and assumptions, the Fourier relation could be inverted to recover its pair correlation. Formally, $g(\mathbf r)-1=[\rho(2\pi)^3]^{-1}\int[S(\mathbf q)-1]e^{i\mathbf q\cdot\mathbf r}d^3q$. Fourier inversion is not mathematically forbidden in general. The practical experiment supplies a finite, noisy wavevector window, backgrounds, angular averages, resolution broadening, and contrast-weighted correlations, so the inverse problem is limited and often ill conditioned.

Furthermore, intensity is a squared amplitude. Its pair correlation does not in general specify the lost phases or a unique microscopic arrangement. Powder or isotropic averaging discards directional information as well. Distinguish recovering a correlation function within assumptions from recovering a unique three-dimensional conformation. The finite point-set counterexample in Exercise 9 gives two inequivalent arrangements with exactly the same intensity at every wavevector, so even a perfect intensity experiment need not remove the ambiguity. The laboratory should forward-calculate the measured observable from candidate ensembles, include instrument and contrast effects, and report which alternatives remain consistent with the data.

## 7. Declare the microscopic model before sampling it [L23 25:20](https://www.youtube.com/watch?v=GhR9xBZZF6g&t=1520s)

A representative simulation box is a finite model of the intended material, not a literal miniature beaker with invented reflecting walls. Specify particle count, concentration, connectivity, solvent treatment, temperature, and boundary conditions. A single isolated chain can be studied without a finite confining box at all; a bulk solution usually needs many chains or a checked periodic approximation. Finite-size effects must be tested against larger boxes and the relevant correlation or coil lengths.

For node positions $X=\{\mathbf r_i\}_{i=1}^n$, one possible model energy is $U(X)=\sum_{i=1}^{n-1}U_b(\mathbf r_{i+1}-\mathbf r_i)+\sum_{i<j}^{\prime}u(r_{ij})$. The prime declares any bonded-neighbor exclusions. Every unordered nonbonded pair appears once, and self pairs are absent. Some force fields apply repulsion even between adjacent beads; others incorporate it in the bonded model. Excluding all adjacent nonbonded interactions is a choice to document, not an automatic rule.

A Gaussian connector has $U_b(\mathbf r)=K|\mathbf r|^2/2$ with $K=3k_BT/b^2$ and zero preferred vector. Its radial distribution nevertheless has a nonzero most probable distance because of the $4\pi r^2$ measure. A radial bond potential $K(r-r_0)^2/2$ with a nonzero preferred length is a different model; even there $r_0$ is not generally the exact mean length at finite temperature. An entropic connector represents eliminated internal degrees of freedom, so its effective parameters must match temperature and coarse-graining scale.

A familiar nonbonded choice is the Lennard–Jones potential

$$u_{\mathrm{LJ}}(r)=4\epsilon\left[\left(\frac\sigma r\right)^{12}-\left(\frac\sigma r\right)^6\right],\qquad \epsilon>0,\quad\sigma>0.$$

Here $\epsilon$ is an energy and $\sigma$ a length at which the potential crosses zero. Differentiation gives its minimum at $r_m=2^{1/6}\sigma$, with value $-\epsilon$. The radial force is $24\epsilon[2(\sigma/r)^{12}-(\sigma/r)^6]/r$, positive outward for $r<r_m$ and attractive for $r>r_m$. Thus part of the negative-potential region has a repulsive force. The $r^{-12}$ term is a convenient steep-core model rather than a universal microscopic repulsion law; it is not a literal finite-radius hard sphere. Temperature enters through $\epsilon/(k_BT)$, and this model's solvent quality must be inferred from its full effective interactions.

## 8. Detailed balance concerns equilibrium probability flux [L24 04:24](https://www.youtube.com/watch?v=OX0GsRrvvvM&t=264s)

At fixed particle number, volume, and temperature, let the target configurational density be $\pi(X)=Z^{-1}e^{-\beta U(X)}$ relative to the declared position measure. Translational freedom must be confined, periodically represented, or factored out so the normalization exists. The objective is an ensemble, not the lowest-energy conformation. Higher-energy states have nonzero probability; the number of such states can make their collective weight important.

Write a proposed transition as a proposal density $Q(Y\mid X)$ followed by acceptance probability $a(X,Y)$. Off the diagonal the resulting kernel is $P(Y\mid X)=Q(Y\mid X)a(X,Y)$; rejected proposals add probability to remaining at $X$. A sufficient stationarity condition is detailed balance:

$$\pi(X)Q(Y\mid X)a(X,Y)=\pi(Y)Q(X\mid Y)a(Y,X).$$

It equates the probability-weighted pair fluxes, not bare forward and backward transition probabilities. Integrating over $X$ proves that $\pi$ is stationary, because the reverse kernel sums or integrates to one. This is an algebraic property of the chosen kernel from the start of a run. The realized forward and reverse fluxes need only agree statistically when the actual distribution has reached stationarity; a nonequilibrium initialization need not already satisfy that equality.

Detailed balance is sufficient, not necessary, for stationarity. Also require that the move set reaches the intended state space and avoids problematic periodicity; a correct balance equation within a disconnected component does not guarantee global exploration. Topological sectors, dense packing, strong attractions, or a restricted set of local moves can prevent effective mixing on feasible runs. These issues are not resolved by a high acceptance rate.

Define the ratio $r=\pi(Y)Q(X\mid Y)/[\pi(X)Q(Y\mid X)]$. Choosing $a(X,Y)=\min(1,r)$ makes the two fluxes equal to the smaller of their unaccepted values. For a symmetric proposal, $Q(Y\mid X)=Q(X\mid Y)$, this reduces to

$$a(X,Y)=\min\{1,e^{-\beta\Delta U}\},\qquad \Delta U=U(Y)-U(X).$$

A downhill proposal is accepted, and an uphill proposal is accepted with its Boltzmann probability. The unknown partition function cancels. Compare $\ln u$ with $\min(0,-\beta\Delta U)$ for a uniform random $u\in(0,1)$ to avoid exponent overflow. This construction follows the original [Metropolis, Rosenbluth, Rosenbluth, Teller, and Teller paper (1953)](https://doi.org/10.1063/1.1699114); [Hastings's 1970 paper](https://doi.org/10.1093/biomet/57.1.97) gives the general proposal-ratio framework and discusses correlated-sample errors.

Uniformly choosing a bead and adding independent Cartesian increments $\Delta_\alpha(u_\alpha-1/2)$, with fixed widths $\Delta_\alpha>0$ and independent $u_\alpha$ uniform on $(0,1)$, is a convenient symmetric proposal. Equal $\Delta_\alpha$ gives cubic symmetry, not exact rotational symmetry of the proposal, but exact spherical proposal symmetry is unnecessary for a correct isotropic target. Fixed unequal bead-selection probabilities can also be valid when included consistently; selection based on the current state can require a proposal correction. The quantity that must match the acceptance formula is the actual forward/reverse proposal density.

## 9. Equilibrium fluctuates, and correlated samples can still have an unbiased mean [L25 03:40](https://www.youtube.com/watch?v=NTGaQwB7_KA&t=220s)

Discard an initial equilibration interval before estimating stationary averages, but do not assume that an apparently flat energy or size trace proves equilibration. Compare contrasting starting conformations, inspect slow observables such as global size and contact number, lengthen runs, and examine replica-to-replica agreement. A state trapped for a long time can have a very flat trace. The necessary diagnostics depend on the observable and barriers; no finite plot supplies an absolute proof of mixing.

During production, measure the current state after each scheduled step, including a repeated old state whenever a move is rejected. Keeping only accepted moves changes the measure unless residence-time weights correct it. A two-state example makes this exact: target weights $(0.8,0.2)$ and always proposing the other state gives transition matrix $\begin{pmatrix}0.75&0.25\\1&0\end{pmatrix}$. The full chain spends 80% of its steps in the first state. Its accepted-jump sequence alternates between the states and would assign 50% to each if retained without weights.

Neither $R_g$ nor its mean is zero for an ideal coil. It is the vector endpoint's mean that vanishes under isotropy. Choose the actual observable $A(X)$—for example $R_g^2$, energy, or $P(q)$—and estimate its mean from production states. At exact stationarity every recorded $A_t$ has the correct expectation, so correlation does not by itself bias their arithmetic mean. It increases its uncertainty and slows convergence; initial-condition bias is a separate issue.

For a stationary sequence with variance $\sigma_A^2$ and normalized lag correlation $\rho_A(k)$, expanding the variance of $\overline A=M^{-1}\sum_{t=1}^MA_t$ gives

$$\operatorname{Var}(\overline A)=\frac{\sigma_A^2}{M}\left[1+2\sum_{k=1}^{M-1}\left(1-\frac kM\right)\rho_A(k)\right].$$

If the correlations are summable and the run is sufficiently long, define $\tau_{\mathrm{int},A}=1/2+\sum_{k\ge1}\rho_A(k)$, in recorded-step units. Then $\operatorname{Var}(\overline A)\simeq2\tau_{\mathrm{int},A}\sigma_A^2/M$ and an effective independent sample count is $M_{\mathrm{eff}}\simeq M/(2\tau_{\mathrm{int},A})$. Autocorrelation estimates and block-mean error estimates themselves require enough data, especially for slow chains. Different observables can have very different correlation times.

Spacing stored configurations can reduce storage and correlation between retained states, but thinning is not generally required to make the mean unbiased and may discard useful information. Reporting an independent-sample standard error for a correlated series is the more direct mistake. The original Hastings paper treats dependent-sample uncertainty and grouping into blocks; our equation follows directly from counting lagged pairs in the sum.

Very small proposal displacements often accept almost every move but explore slowly; very large ones often reject. A 40–60% acceptance heuristic can be a useful starting point for some local bead moves, but it is not a universal optimum. Compare effective information per unit computational work for the observables of interest. Tune during a pilot or equilibration stage and hold the kernel fixed for the simple production analysis here; continual adaptation needs its own validity conditions.

## 10. A cutoff changes both computation and the physical model [L25 11:32](https://www.youtube.com/watch?v=NTGaQwB7_KA&t=692s)

A full pair-energy evaluation costs order $n^2$. For a single-bead proposal, however, only bonds and pairs involving that bead change; a direct local energy difference costs order $n$, while a sweep of $n$ such proposals costs order $n^2$. Recomputing every pair after every single-bead trial is unnecessary. Test the optimized energy difference against complete before/after evaluations on small systems before trusting its speed.

For short-range interactions choose a cutoff $r_c$ and state how the potential is modified. Simple truncation sets $u=0$ beyond $r_c$ and leaves an energy jump at the boundary. A shifted-and-truncated model uses $u_{\mathrm{ST}}(r)=u(r)-u(r_c)$ for $r<r_c$, zero otherwise. This makes energy continuous, but generally leaves a force discontinuity. A shifted-force variant subtracts $u(r_c)+(r-r_c)u'(r_c)$ inside the cutoff, making both value and first derivative vanish at the boundary. Those are different Hamiltonians.

A Metropolis calculation can sample a deliberately discontinuous potential if energy changes are computed correctly; differentiability is not a requirement of its acceptance proof. Molecular dynamics additionally requires forces and a suitable treatment of discontinuities. Shifting an energy by a constant for each currently interacting pair also changes relative energies when pairs cross the cutoff; it is not merely one constant added to every conformation.

At $r_c=2.5\sigma$, the unshifted LJ pair value is about $-0.0163169\epsilon$. Whether this is small relative to $k_BT$ depends on temperature, and many weak omitted pairs can add up. For illustration, a homogeneous fluid with pair correlation approximated as one beyond the cutoff has omitted energy per particle

$$\frac{U_{\mathrm{tail}}}{n}\simeq2\pi\rho\int_{r_c}^{\infty}u_{\mathrm{LJ}}(r)r^2dr=8\pi\rho\epsilon\sigma^3\left[\frac19\left(\frac\sigma{r_c}\right)^9-\frac13\left(\frac\sigma{r_c}\right)^3\right].$$

For $\rho\sigma^3=0.8$ and that cutoff, its magnitude is approximately $0.428\epsilon$ per particle, far larger than the single-pair value. This estimate assumes a homogeneous bulk tail and should not be applied automatically to an isolated coil, interface, or inhomogeneous globule. Cutoff convergence, pressure corrections, and solvent-quality changes should be assessed for the actual problem.

Merely testing a cutoff inside an all-pairs loop still requires all those distance tests. Spatial cell lists or neighbor/Verlet lists reduce the search workload for finite-range systems at bounded density. Neighbor lists require a skin and safe rebuild rule so that pairs entering the interaction range cannot be missed. Long-range Coulomb interactions need an appropriate long-range method or a justified physical screening model, rather than adopting an LJ cutoff on visual grounds.

## 11. Periodicity removes walls but preserves finite-box correlations [L25 20:56](https://www.youtube.com/watch?v=NTGaQwB7_KA&t=1256s)

Reflecting or repulsive walls describe an actual confined system. If the intention is an approximately homogeneous bulk material, periodic boundary conditions replace the box by identical translated images. A particle leaving one face reappears through the opposite face; there is no physical collision with an imaginary wall. The images are exact replicas, not additional independent molecules drawn from the equilibrium ensemble.

For a cubic box of side $L$, a minimum-image separation is computed componentwise as $\Delta\mathbf r_{\mathrm{min}}=\Delta\mathbf r-L\,\operatorname{nint}(\Delta\mathbf r/L)$, where nearest-integer rounding is applied to each component. A short-range minimum-image calculation ordinarily requires $r_c<L/2$ to prevent ambiguity about multiple images in the cutoff sphere. General cells and long-range interactions require more careful geometry and image sums.

Periodic coordinates are suitable for interactions but can be wrong for a whole-chain radius. Nodes at $x=(9.8,0.1,0.4)$ in a box of side 10 represent a short chain crossing the boundary. Naively centering these wrapped coordinates gives a huge apparent spread. Reconstruct successive bond images to obtain $(9.8,10.1,10.4)$, whose one-dimensional gyration variance is 0.06 instead of 20.2822. This reconstruction assumes bonds are short enough for their image choice to be unambiguous; image flags or unwrapped coordinates are safer general records.

An isolated chain must not spuriously interact with its own periodic images, and a solution box must be large enough for relevant structure and fluctuations. Increase $L$ and particle count at fixed density, or for a single isolated chain increase empty surrounding volume, to test the desired limit. Periodic boundaries suppress actual wall effects but do not make a finite system statistically identical to an infinite one. For static isotropic structure, small accessible wavevectors are also limited by the box, with periodic modes spaced by $2\pi/L$.

## 12. Test the observation model and the sampler separately

The executable [structure\_monte\_carlo.py](../labs/structure_monte_carlo.py) verifies Debye and finite-Gaussian form-factor limits, the exact finite-node Guinier coefficient, sphere size, a three-state asymmetric proposal, a rejected-state counterexample, local versus full LJ/bond energy change, shifted-cutoff continuity, and wrapped versus unwrapped chain geometry. It then samples a one-dimensional harmonic target $\pi(x)\propto e^{-x^2/2}$, whose exact second moment is one. These bounded checks are deliberately small enough to have independent answers.

```
python labs/structure_monte_carlo.py
python scripts/structure_figures.py
```

Three seeded runs each discard 15,000 trials and retain 240,000 production states, including rejections. For proposal widths 0.15, 2, and 15, observed acceptances are about 98.5%, 80.4%, and 21.2%; estimated effective sample counts for $x^2$ are about 277, 22,098, and 28,828. All means agree with one within their block-based errors. The smallest move accepts the most but produces the least independent information. These estimates compare only these runs and this observable; they do not establish a globally optimal width or a universal acceptance target.

The exact asymmetric-proposal test has target probabilities $(0.5,0.3,0.2)$. Including the Hastings ratio gives the correct stationary distribution and symmetric probability flux. Omitting it leaves a maximum stationarity residual of 0.09, which does not disappear with a longer simulation. This distinguishes an algorithmic bias from ordinary Monte Carlo uncertainty. Results and seeds are retained in [the lab receipt](../qa/structure-monte-carlo-lab.json).

For an extended polymer calculation, first recover ideal-chain sizes and form factors, then validate energy differences and balance for added interactions, and only then estimate swelling from several chain lengths with independent starts and finite-size analysis. Comparing one fitted $R_g$ is insufficient. Agreement in the wavevector-dependent observable, its uncertainty, and the target ensemble provides a much stronger test.

## Worked exercises

### 1. Use the detector angle correctly

X-rays of wavelength 0.154 nm give a first-order peak at detector angle $2\theta=30^\circ$. Find $d$ and $q$, and verify the reciprocal-space relation.

Solution

The glancing angle is 15 degrees. Thus $d=0.154/[2\sin(15^\circ)]\simeq0.2975$ nm. The wavevector magnitude is $q=4\pi\sin(15^\circ)/0.154\simeq21.12$ nm$^{-1}$. Multiplying gives $qd=2\pi$, as required for first order. Substituting 30 degrees as the glancing angle would give an incorrect spacing. An unidentified higher-order reflection also changes the inferred fundamental plane spacing.

### 2. Recover the ideal-gas limit without deleting the self term

Why does a nonzero bulk wavevector have $S=1$ for an ideal gas, while a fixed-$n$ sample has $I(0)=a^2n^2$?

Solution

In the bulk ideal-gas limit $g-1=0$, so the only nonzero-wavevector contribution to $S$ is the unit self term. At exactly zero wavevector every phase factor in the full double sum equals one, yielding $n^2$ terms. The uniform-density forward mode was separated when deriving the bulk formula. The two statements refer to different modes and normalizations; setting $S=0$ because distinct-particle correlations vanish would improperly discard the self term.

### 3. Derive the Debye power law and explain a compact counterexample

Use $P_D(x)=2(e^{-x}-1+x)/x^2$ to obtain its low- and high-$x$ limits. Why does a compact sphere not validate a universal $q^{-3}$ law?

Solution

Expand the exponential: its constant and linear terms cancel the explicit terms, leaving $P_D=1-x/3+x^2/12+\cdots$. For large positive $x$, the exponential is negligible, so $P_D=2/x-2/x^2+\cdots$. Since $x=q^2R_g^2$, the intermediate continuum-chain tail is $q^{-2}$. A sharp uniform sphere instead has amplitude $3(\sin y-y\cos y)/y^3$, whose leading large-$y$ term is $-3\cos y/y^2$. Squaring gives a $q^{-4}$ oscillatory envelope. The compact boundary case falls outside a noncompact mass-fractal extrapolation.

### 4. Correct an asymmetric proposal

Two states have target weights $\pi_A=0.8$, $\pi_B=0.2$. Suppose $Q(B\mid A)=0.1$ and $Q(A\mid B)=0.6$, with remaining proposals staying put. Find the off-diagonal accepted transition probabilities.

Solution

The forward ratio is $(0.2\cdot0.6)/(0.8\cdot0.1)=1.5$, so $a(A,B)=1$. The reverse acceptance is $2/3$. Thus $P(B\mid A)=0.1$ and $P(A\mid B)=0.4$. Their equilibrium fluxes are both 0.08. Using the symmetric-proposal formula without correction would accept $A\to B$ only one quarter of the time, producing unequal equilibrium fluxes and the wrong target. A high acceptance rate cannot detect or repair this error.

### 5. Quantify the cost of correlation

A stationary production run has $M=10^5$ observations with marginal standard deviation 2 and integrated autocorrelation time 25 recorded steps. Estimate the standard error and compare it with an independent-sample calculation.

Solution

The effective sample count is $M/(2\tau_{\mathrm{int}})=2000$. The standard error is $2/\sqrt{2000}\simeq0.04472$. Treating all observations as independent gives $2/\sqrt{10^5}\simeq0.006325$, an underestimate by $\sqrt{50}\simeq7.071$. This calculation assumes stationarity, a sufficiently long run, and a reliable correlation-time estimate. It does not include initial-condition bias or failure to cross between metastable regions.

### 6. Check force continuity separately from energy continuity

A potential is shifted to zero at $r_c$ by subtracting $u(r_c)$ inside the cutoff. Is its force continuous? Give a modification that makes both quantities continuous.

Solution

Inside the cutoff the derivative remains $u'(r)$, while outside it is zero. Unless $u'(r_c)=0$, the force jumps at the cutoff. Define $u_{\mathrm{SF}}(r)=u(r)-u(r_c)-(r-r_c)u'(r_c)$ for $r<r_c$, zero outside. Its value and derivative approach zero from both sides. This modifies forces throughout the interior, so it is a different model requiring an appropriate convergence or calibration check. Metropolis itself can handle an explicitly discontinuous potential because it requires energy differences rather than force derivatives.

### 7. Separate a neighbor-search improvement from an energy-update improvement

A chain has $n$ beads and pairwise interactions. Compare full energy recomputation after each single-bead trial, local energy differences, and a validated finite-range neighbor list.

Solution

A full pair sum costs order $n^2$ per trial, or $n^3$ per $n$-trial sweep. A local difference changes only pairs involving the selected bead, costing order $n$ per trial and $n^2$ per sweep; bonded terms cost order one for linear connectivity. At bounded density and fixed cutoff, a safe neighbor list can make the typical local pair work order one and a sweep order $n$, with list-building overhead. A cutoff inserted into an all-pairs loop does not by itself eliminate its distance-search cost. These scalings also omit equilibration and observable correlation times, which can dominate the work per effective sample.

### 8. Unwrap before computing a chain size

Three equal-mass nodes have wrapped x-coordinates $(9.8,0.1,0.4)$ in a periodic interval of length 10. Adjacent bonds are known to be shorter than half the box. Find their unwrapped coordinates up to a common translation and their gyration variance.

Solution

The first raw connector is $-9.7$, whose minimum image is $0.3$; the next is $0.3$. Starting at 9.8 gives coordinates $(9.8,10.1,10.4)$. Their center is 10.1 and variance $[(-0.3)^2+0+0.3^2]/3=0.06$. A common translation leaves it unchanged. Applying the variance formula directly to wrapped coordinates gives about 20.2822 and describes an artificial split object. If a bond could span more than half the box, nearest-image reconstruction alone would be ambiguous and image-history information would be needed.

### 9. Prove an exact structural ambiguity

Consider six identical point scatterers on a line. Compare sets $A=\{0,1,4,10,12,17\}$ and $B=\{0,1,8,11,13,17\}$, in the same length unit. Show that neither a translation nor a reflection identifies them, but their scattering intensities agree for every one-dimensional wavevector. What does this establish about a perfect inverse experiment?

Solution

Both sets have minimum zero and maximum 17, so a translation matching them must be zero; the sets are visibly different. The only endpoint-matching reflection sends $A$ to $17-A=\{0,5,7,13,16,17\}$, which is also different from $B$. Yet each set's 15 unordered pair distances are $\{1,2,3,4,5,6,7,8,9,10,11,12,13,16,17\}$, each once. For real equal scattering amplitudes, the unnormalized unit-contrast intensity is $I(q)=6+2\sum_{i<j}\cos[q(x_i-x_j)]$. It depends only on that distance multiset and is therefore identical for all real $q$. Both gyration variances are $341/9$ in squared length units. The executable lab verifies the distance lists and a dense wavevector sample; the cosine identity proves equality for every wavevector. These are called homometric arrangements. Thus a noiseless complete intensity can recover pair information without uniquely recovering positions, even before angular averaging or experimental noise is introduced. This is an observation-model counterexample, not a claim that these point sets constitute connected equilibrium polymer conformations.

## Source and review boundaries

The lecture spine is [21, order and correlation](https://www.youtube.com/watch?v=P6tcPhXKVHI); [22, scattering and density correlations](https://www.youtube.com/watch?v=zfbdzTmn_50); [23, polymer structure and the simulation model](https://www.youtube.com/watch?v=GhR9xBZZF6g); [24, Metropolis acceptance and proposal size](https://www.youtube.com/watch?v=OX0GsRrvvvM); [25, equilibration, cutoffs, and periodicity](https://www.youtube.com/watch?v=NTGaQwB7_KA). Full selected captions were read sequentially. The [section source ledger](../source-map.html#module-06) records spans, primary-source access, and independent qualifications. The Debye derivation, sphere counterexample, finite-state balance tests, correlation-error derivation, and image example are teaching extensions.

Review is caption-grounded assistant self-review with analytic, numerical, offline layout, and source checks. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. It does not assert that ambiguous caption wording reproduces the exact spoken or board notation. No complete audiovisual or independent specialist review is claimed. Molecular dynamics and solution thermodynamics follow in the next group; Monte Carlo move count is not a molecular clock.