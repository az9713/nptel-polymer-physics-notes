# Rouse modes and free-draining dynamics

Translation is a zero mode. Internal deformations relax at different rates. A coordinate transformation makes both statements quantitative without changing the physical chain.

## Can one friction fit three measurements?

The laboratory now tracks an entire polymer, measures its equilibrium size, and measures the late-time decay of its end-to-end vector. A free-draining fit reproduces center-of-mass diffusion after adjusting the bead friction, but predicts the wrong relaxation time. Can another friction adjustment repair the discrepancy while preserving the diffusion fit?

The answer requires more than a chain-shaped drawing. We will specify the spring network and thermal bath, solve its finite modes, connect those modes to actual observables, and eliminate the fitted friction from a consistency test. The test distinguishes a numerical or normalization error from missing physics such as solvent-mediated coupling.

**Contents**

* [Beads, springs and endpoint forces](#beads)
* [The continuum and its free boundaries](#continuum)
* [Finite and continuum cosine modes](#basis)
* [Modal friction and fluctuation balance](#normalization)
* [Diffusive zero mode and relaxing internal modes](#relaxation)
* [End-to-end and center-of-mass observables](#observables)
* [Modes are global functions](#scale)
* [A friction-independent consistency ratio](#diagnostic)
* [The hydrodynamic limitation](#hydrodynamics)
* [Reproducible spectral checks](#lab)
* [Worked exercises](#exercises)

## 1. Derive the endpoint forces before taking a limit [L41 01:28](https://www.youtube.com/watch?v=TE2xajN1DiA&t=88s)

Use $B=N+1$ identical beads, indexed $i=0,\ldots,N$, with $N$ connecting springs. Each position $\mathbf r_i$ is a vector in three-dimensional space. A spring has constant $k\gt0$ in N m $^{-1}$ and energy $k|\mathbf r_{i+1}-\mathbf r_i|^2/2$. The total energy counts each spring once:
$$U=\frac{k}{2}\sum_{i=0}^{N-1}|\mathbf r_{i+1}-\mathbf r_i|^2.$$
These are Gaussian entropic springs with zero preferred vector; they are not rigid chemical bonds of fixed length. Choosing $k=3k_BT/b^2$ makes the equilibrium mean-squared spring vector $b^2$, where $b$ is a specified coarse segment length.

Differentiation gives the interior force $\mathbf F_i=k(\mathbf r_{i+1}+\mathbf r_{i-1}-2\mathbf r_i)$ for $1\le i\le N-1$. At the ends there is one spring: $\mathbf F_0=k(\mathbf r_1-\mathbf r_0)$ and $\mathbf F_N=k(\mathbf r_{N-1}-\mathbf r_N)$. “Free end” means no imposed endpoint position or external end load. It does not set the instantaneous spring force on the last bead to zero. Summing all bead forces cancels each internal spring's equal and opposite contributions.

Let the common bead friction be $\zeta\gt0$ in kg s $^{-1}$. In the overdamped, free-draining approximation,
$$d\mathbf r_i=\frac{\mathbf F_i}{\zeta}dt+\sqrt{\frac{2k_BT}{\zeta}}\,d\mathbf W_i.$$
The components and bead labels of the Wiener processes are independent. This is a thermal model: friction and noise are balanced as in Module 9. Excluded-volume forces, hydrodynamic interactions and entanglement constraints have not been included. A successful Gaussian equilibrium size does not establish those dynamical approximations.

For one Cartesian coordinate collect bead positions into a column $\mathbf r$. Define the path Laplacian $\mathsf L$ to have endpoint diagonal entries 1, interior diagonal entries 2, neighboring entries $-1$, and all others zero. Then $U_x=k\mathbf r^{T}\mathsf L\mathbf r/2$ and $d\mathbf r=-(k/\zeta)\mathsf L\mathbf r\,dt+\sqrt{2k_BT/\zeta}\,d\mathbf W$. Its row sums vanish, expressing translational invariance. The matrix representation retains the correct finite endpoint dynamics.

## 2. A free continuum boundary follows from an energy variation [L41 10:40](https://www.youtube.com/watch?v=TE2xajN1DiA&t=640s)

For slowly varying, long-contour deformations, replace bead index by a continuous dimensionless coordinate $n\in[0,N]$ and write $\mathbf r(n,t)$. The interior second difference is approximated by $\partial_n^2\mathbf r$ when the index spacing is one. The continuum energy is $U=(k/2)\int_0^N|\partial_n\mathbf r|^2dn$. Varying it gives
$$\delta U=k[\partial_n\mathbf r\cdot\delta\mathbf r]_0^N
-k\int_0^N\partial_n^2\mathbf r\cdot\delta\mathbf r\,dn.$$
For unconstrained endpoints and no applied end load, arbitrary endpoint variations make the boundary term vanish through the natural condition $\partial_n\mathbf r=0$ at both ends. The bulk restoring force is $k\partial_n^2\mathbf r$.

This derives the Neumann free-boundary condition for the continuum energy. It does not replace the exact finite end-bead equation by a claim that adjacent end beads always coincide. Endpoint mass/friction counting and high spatial frequencies require care when comparing the continuum with a short discrete chain. The source's $N$-length continuum approximates $B=N+1$ finite beads; the difference is small only in the appropriate long-chain limit.

The continuum Langevin equation is $\zeta\partial_t\mathbf r=k\partial_n^2\mathbf r+\mathbf R(n,t)$. Its force noise has covariance
$$\langle R_\alpha(n,t)R_\beta(m,s)\rangle
=2\zeta k_BT\,\delta_{\alpha\beta}\delta(n-m)\delta(t-s).$$
Here $\alpha,\beta$ label spatial components, while $n,m$ are contour coordinates. The Kronecker delta between components and Dirac delta along the contour are different objects. Noise must vary with contour position; one shared random kick for every bead would suppress the intended internal fluctuations.

The stochastic continuum equation is interpreted through its operator and mode expansion. White forcing does not imply an ordinarily smooth sample path along the contour. Its infinite mathematical basis is a representation of coarse fields; a physical chain has a short-length cutoff and a finite number of retained degrees of freedom.

## 3. The cosine transform diagonalizes a specified operator [L42 04:25](https://www.youtube.com/watch?v=xEJIbC2u9cM&t=265s)

For the continuum use the source convention
$$\mathbf X_p(t)=\frac1N\int_0^N\mathbf r(n,t)\cos\frac{p\pi n}{N}\,dn,\qquad p=0,1,\ldots.$$
The mode coordinates have units of length. The factor $1/N$ removes the trivial contour-integration factor; it does not make a physical displacement dimensionless or force every mode to have the same typical magnitude. Other normalizations are possible if their inverse, energy and noise are changed consistently.

Let $\phi(n)$ be the projection function. Two integrations by parts give
$$\int_0^N\phi\,\mathbf r''dn
=[\phi\mathbf r']_0^N-[\phi'\mathbf r]_0^N+\int_0^N\phi''\mathbf r\,dn.$$
The chain's free boundary removes the first term. Choosing $\phi'=0$ at both ends removes the second. The eigenproblem $\phi''=-q^2\phi$ then gives a constant solution at $q=0$ and cosine solutions at $q=p\pi/N$. The constant solution is the translation mode; discarding it as mathematically trivial would discard center-of-mass diffusion.

Orthogonality supplies the inverse:
$$\int_0^N\cos\frac{p\pi n}{N}\cos\frac{q\pi n}{N}\,dn
=\begin{cases}N,&p=q=0,\\N/2,&p=q\gt0,\\0,&p\ne q,\end{cases}
\qquad
\mathbf r(n,t)=\mathbf X_0+2\sum_{p=1}^{\infty}\mathbf X_p\cos\frac{p\pi n}{N}.$$
Projecting the inverse recovers each coefficient, including its special zero-mode factor. Completeness of the basis is what permits reconstruction. Choosing a different complete coordinate basis does not make the physical solution arbitrary once initial data and forcing are specified.

The finite problem has an exact counterpart with only $B$ modes. Define $c_{pi}=\cos[p\pi(i+1/2)/B]$, $\mathbf X_p=B^{-1}\sum_i c_{pi}\mathbf r_i$, and
$$\lambda_p=4\sin^2\frac{p\pi}{2B},\qquad
\mathbf r_i=\mathbf X_0+2\sum_{p=1}^{B-1}c_{pi}\mathbf X_p.$$
Substitution verifies $\mathsf Lc_p=\lambda_pc_p$. The equivalent orthonormal basis is $u_{0i}=B^{-1/2}$ and $u_{pi}=\sqrt{2/B}\,c_{pi}$ for $p\gt0$. Its coordinates are $\mathbf Q_0=\sqrt B\,\mathbf X_0$ and $\mathbf Q_p=\sqrt{2B}\,\mathbf X_p$. Numerical diagonalization provides an independent check of this exact finite formula.

[Rouse's original 1953 paper](https://doi.org/10.1063/1.1699180) uses Gaussian submolecules and coordinated motions to construct relaxation modes. Its coarse-graining assumptions matter: each retained spring represents an already statistical subchain. A finite bead model cannot acquire infinitely many independent physical modes merely by writing a continuous contour.

![Finite free-end cosine modes are global functions on the chain; the discrete relaxation spectrum approaches the continuum at low mode number.](../figures/rouse-modes.svg)

Computed finite-chain basis and relaxation spectrum. Higher modes have shorter contour wavelength, but every cosine extends over the whole chain. The finite spectrum differs from a squared-mode continuum extrapolation near the cutoff.

## 4. Friction and noise must use the same modal convention [L43 05:20](https://www.youtube.com/watch?v=7hCvyGuigDg&t=320s)

In the source-style finite coordinates, cosine orthogonality gives $\sum_i|\dot{\mathbf r}_i|^2=B|\dot{\mathbf X}_0|^2+2B\sum_{p\gt0}|\dot{\mathbf X}_p|^2$. The dissipated power is $\zeta$ times that sum. The spring energy becomes $U=\frac12\sum_{p\gt0}k_p|\mathbf X_p|^2$, with $k_p=2Bk\lambda_p$. Thus the conjugate modal frictions and stiffnesses are
$$\zeta_0=B\zeta,\quad k_0=0;\qquad
\zeta_p=2B\zeta,\quad k_p=2Bk\lambda_p\quad(p\gt0).$$
The factor of two is a normalization consequence, not evidence that an internal mode feels a different solvent temperature.

To verify the same result from forcing, let $\mathbf R_i$ be bead force noise with component covariance $2\zeta k_BT\,\delta_{ij}\delta_{\alpha\beta}\delta(t-s)$. The finite modal forces are $\mathbf F_0=\sum_i\mathbf R_i$ and $\mathbf F_p=2\sum_i c_{pi}\mathbf R_i$ for $p\gt0$. In the nonzero case the squared factor4 multiplies the cosine norm $B/2$, giving
$$\langle F_{p\alpha}(t)F_{q\beta}(s)\rangle
=2\zeta_p k_BT\,\delta_{pq}\delta_{\alpha\beta}\delta(t-s).$$
The zero mode uses norm $B$ and its separate force definition. All projected noises are mutually independent in the Gaussian model because the covariance is diagonal.

The continuum calculation replaces the bead sum by the contour integral. Its zero norm is $N$, its other norms are $N/2$, giving $\zeta_0=N\zeta$ and $\zeta_p=2N\zeta$. The eigenvalue then gives
$$k_p=\frac{2k\pi^2p^2}{N}
=\frac{6\pi^2k_BT\,p^2}{Nb^2},\qquad p\gt0.$$
The factor $b^2$ is required by dimensions: a spring stiffness is energy per length squared. Captions that omit that factor cannot supply a dimensionally complete stiffness. The notes reconstruct it from the declared Gaussian spring law.

Multiplying an entire modal equation by a constant leaves its rate unchanged, but then its named force and covariance change too. With a fixed mode coordinate, fixing the energy and conjugate force convention removes this apparent freedom. A calculation that changes only $\zeta_p$ while retaining the old noise amplitude changes the equilibrium model.

## 5. Translation diffuses; internal coordinates relax [L44 00:24](https://www.youtube.com/watch?v=aE6J3Q0jRYA&t=24s)

For $p\gt0$, each spatial coordinate satisfies $\zeta_p\dot X_p=-k_pX_p+F_p$. This is the stable overdamped harmonic model from Module 9. With equilibrium internal initial conditions,
$$\langle X_{p\alpha}(t)X_{q\beta}(0)\rangle
=\delta_{pq}\delta_{\alpha\beta}\frac{k_BT}{k_p}e^{-|t|/\tau_p},
\qquad \tau_p=\frac{\zeta_p}{k_p}.$$
The corresponding increment variance is $2(k_BT/k_p)(1-e^{-t/\tau_p})$, not the decaying covariance itself. The reference mean is zero for internal modes without imposed deformation. Distinguishing these two observables resolves ambiguous “displacement correlation” wording.

For the exact finite chain, $\tau_p=\zeta/(k\lambda_p)$. At low mode number and large bead count this tends to a squared-wavelength law. In the source continuum,
$$\tau_p=\frac{\tau_1}{p^2},\qquad
\tau_1=\frac{\zeta N^2b^2}{3\pi^2k_BT}.$$
This is a time: friction times length squared divided by energy. The finite expression keeps $B=N+1$ and the sine eigenvalue, whereas the continuum uses its chosen contour length $N$. Those count and dispersion corrections should be retained when testing short chains.

The zero mode instead has no restoring stiffness. Since $\mathbf X_0=\mathbf R_{\rm cm}$, its equation is $B\zeta\,d\mathbf R_{\rm cm}=\sqrt{2B\zeta k_BT}\,d\mathbf W_0$. It has diffusivity $D_{\rm cm}=k_BT/(B\zeta)$ and three-dimensional MSD $6D_{\rm cm}t$. It has no finite stationary spatial variance on an unbounded domain. Dividing by $k_0=0$ in the internal covariance formula is a category error, not a divergent equilibrium size of the chain.

We may sample internal equilibrium shapes with the center fixed to zero and then add an independent diffusing center. That is a separation of translation from shape, not physical clamping of an endpoint. In the continuum, $B$ is approximated by $N$ and the familiar $D_{\rm cm}\simeq k_BT/(N\zeta)$ follows. Friction additivity is the dynamical assumption behind its $N^{-1}$ scaling.

## 6. An observable selects modes through its projection weights [L44 17:58](https://www.youtube.com/watch?v=aE6J3Q0jRYA&t=1078s)

Averaging the inverse continuum transform along the contour removes every nonzero cosine, leaving $\mathbf R_{\rm cm}=\mathbf X_0$. The center need not coincide with a bead or lie on the drawn backbone. Measuring center diffusion selects translation even while every bead also undergoes internal fluctuations.

The end-to-end vector is $\mathbf R_e=\mathbf r(N)-\mathbf r(0)$. Inserting the inverse transform cancels the zero mode and gives
$$\mathbf R_e=-4\sum_{p\ {\rm odd}}\mathbf X_p.$$
Even modes cancel because their two endpoint cosines agree. This is a vector; the autocorrelation of its magnitude $|\mathbf R_e|$ is a different observable with a different nonzero mean. For the continuum Gaussian chain, modal independence yields
$$\langle\mathbf R_e(t)\cdot\mathbf R_e(0)\rangle
=\frac{8Nb^2}{\pi^2}\sum_{p\ {\rm odd}}\frac{e^{-p^2t/\tau_1}}{p^2}.$$
At zero lag, $\sum_{p\ {\rm odd}}p^{-2}=\pi^2/8$ recovers $\langle R_e^2\rangle=Nb^2$.

The $p=1$ term contributes only $8/\pi^2\simeq0.81057$ of the equal-time variance. At late times it dominates because $p=3$ decays nine times faster. At $t=\tau_1$, the $p=3$ contribution relative to $p=1$ is $e^{-8}/9\simeq3.73\times10^{-5}$. Thus one mode describes a long-time tail very well but does not represent the full end vector at every time. Normalizing a one-exponential fit to amplitude one can hide its missing short-time variance.

The exact finite endpoint formula is $\mathbf R_e=-4\sum_{p\ {\rm odd}}c_{p0}\mathbf X_p$, where $c_{p0}=\cos[p\pi/(2B)]$. The extra cosine and finite upper cutoff matter for short chains and fast modes. Summing their equilibrium contributions still gives $Nb^2$: the same static end-vector variance is recovered from the independent Gaussian bond picture and from the finite mode spectrum. The numerical lab checks that agreement rather than relying on an assumed large-$N$ sum.

## 7. A mode wavelength is not a separate subchain [L45 06:09](https://www.youtube.com/watch?v=of3y4OlrFIU&t=369s)

The $p$ th continuum cosine changes significantly over a contour interval of order $N/p$. This motivates the source's useful description of higher modes as more local motions. But the cosine is a global function, with support across the whole chain. There are not $p$ independent pieces each described exclusively by the one coordinate $\mathbf X_p$.

For example, the displacement between contour points $a$ and $b$ is
$$\mathbf r(b)-\mathbf r(a)=2\sum_{p\ge1}\mathbf X_p
\left[\cos\frac{p\pi b}{N}-\cos\frac{p\pi a}{N}\right].$$
For the first half-chain, $a=0,b=N/2$, the coefficient is $2[\cos(p\pi/2)-1]$. It is nonzero for $p=1,2,3$ and many higher indices, not only for $p=2$. A microscope's finite spatial resolution or a scattering measurement likewise applies observable-dependent weights; zooming does not isolate an individual mode by definition.

The full coordinate transform is invertible within the retained finite basis. A truncation that keeps only low modes is a further coarse graining: it preserves large-contour structure while losing local shape and rapid relaxation. Extending a continuum $p^{-2}$ time law to arbitrarily high $p$ ignores the bead cutoff, local stiffness and solvent time scales. An infinite collection of equipartitioned classical modes would also require an ultraviolet energy cutoff for a microscopic interpretation.

## 8. Eliminate friction before fitting it again [L45 12:12](https://www.youtube.com/watch?v=of3y4OlrFIU&t=732s)

Return to the laboratory's three measurements. For a finite ideal chain the radius-of-gyration mean is $R_g^2=(B^2-1)b^2/(6B)$, as derived from bead-pair distances in Module 4. Combine it with $D_{\rm cm}=k_BT/(B\zeta)$ and the exact slowest internal time $\tau_1=\zeta/[4k\sin^2(\pi/(2B))]$. Substituting $b^2=3k_BT/k$ cancels energy, spring scale and friction:
$$\boxed{\frac{D_{\rm cm}\tau_1}{R_g^2}
=\frac1{2(B^2-1)\sin^2[\pi/(2B)]}
\longrightarrow\frac2{\pi^2}.}$$
The ratio is dimensionless. Here $\tau_1$ is the relaxation time of a mode coordinate or the late-time end-vector correlation, not a stress-relaxation time defined from a quadratic observable.

This is a model consistency test, not a new material law established by the measurements. If the measured size, diffusion and identified tail time disagree with the appropriate finite expression beyond uncertainty, changing $\zeta$ alone cannot repair them: it increases $\tau_1$ exactly as it decreases $D_{\rm cm}$. First check the definitions of size, mode versus stress time, chain-length distribution and finite-bead convention. Then test missing interactions or a failure of Gaussian-chain coarse graining.

The continuum prediction $D_{\rm cm}\tau_1/R_g^2=2/\pi^2\simeq0.202642$ also follows from $R_g^2\simeq Nb^2/6$. Finite counts give a calculable correction. The lab evaluates it directly and compares it with independently constructed equilibrium covariance and numerical relaxation eigenvalues. It does not manufacture agreement by fitting the same three quantities separately.

Static and dynamic exponents need not agree merely because both observables are measured at equilibrium. This very free-draining model has ideal-chain size $R_g\propto N^{1/2}$ and diffusion $D_{\rm cm}\propto N^{-1}$. The equilibrium distribution constrains relative configuration probabilities, while the mobility determines how rapidly they are explored. Different thermal dynamics can preserve the same equilibrium shape distribution.

## 9. Diluting chains does not remove coupling inside one chain [L45 17:01](https://www.youtube.com/watch?v=of3y4OlrFIU&t=1021s)

A force on one bead moves the solvent. Another bead responds to the resulting flow as well as to its own applied force. At low Reynolds number the deterministic linear response can be written $\mathbf v_i=\sum_j\mathsf H_{ij}\mathbf F_j$, where $\mathsf H_{ij}$ is a three-by-three mobility block with units of velocity per force. This couples velocities to forces. A velocity-to-velocity relation alone would not specify how an imposed bead force produces a flow.

The free-draining choice is $\mathsf H_{ij}=\delta_{ij}\mathsf I/\zeta$: only the same bead's force contributes. Off-diagonal hydrodynamic blocks alter that assumption. Beads belonging to different far-separated chains may interact weakly, while beads within one dilute chain still share solvent-mediated flows. Lowering the concentration of chains does not send their intrachain distances to infinity. An analogy involving two isolated distant particles cannot establish that an isolated coiled chain is free draining.

[Zimm's 1956 formulation](https://doi.org/10.1063/1.1742462) adds an approximate hydrodynamic interaction to Gaussian bead–spring dynamics and constructs normal coordinates for that model. Its printed original, rather than a hosting filename labeling it 1953, establishes the year. The next module develops the flow kernel and preaveraging. Here the consequential change is already clear: replacing an additive friction by a coupled mobility changes dynamics without requiring a different equilibrium temperature.

In an unscreened dilute-coil scaling picture, hydrodynamic drag is of order $\eta R$, so $D\sim k_BT/(\eta R)$. If $R\sim N^\nu$, this suggests $D\sim N^{-\nu}$. It is a physical drag argument, not a consequence of the word equilibrium. Free-draining or hydrodynamically screened regimes instead motivate Rouse-like large-scale dynamics. Unentangled melts and appropriate semidilute length/time ranges are useful applications; long entangled chains and crossovers need additional constraints. Neither model is a universal law for every solution or melt.

These regime qualifications have empirical model support. [Kremer and Grest's 1990 melt simulation](https://doi.org/10.1063/1.458541) reports Rouse behavior for short chains below its entanglement scale and different long-chain dynamics. [Ahlrichs, Everaers and Dünweg's 2001 semidilute simulation](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.64.040501) finds a crossover from short-scale Zimm behavior to larger-scale Rouse behavior, with time dependence as well as a length scale. These are specified model studies, not proof that a label such as solution or melt uniquely fixes every experiment's relaxation law.

Thermal noise must match the mobility. For a fixed symmetric positive mobility matrix $\mathsf H$, an overdamped thermal increment has covariance $2k_BT\mathsf H\,dt$, which generally correlates different beads. Keeping independent bead kicks while adding arbitrary off-diagonal mobilities would change the stationary ensemble. Configuration-dependent mobilities require a consistent stochastic convention and thermal drift as well. These requirements connect the upcoming hydrodynamic calculation to the fluctuation balance already checked in Module 9.

## 10. Test coordinates, equilibrium and dynamics independently

[rouse\_modes.py](../labs/rouse_modes.py) constructs the path Laplacian from spring edges, compares analytic cosine modes with a numerical eigensolver, checks inverse transforms and forces, and verifies modal energy/friction/noise normalization. It independently compares end-vector covariance from matrix exponentiation with the mode sum, checks the Gaussian bond-size identities and consistency ratio, and samples exact Gaussian mode endpoints with a fixed seed. Its dimensionless examples set $k=\zeta=k_BT=1$; physical formulas retain their units above.

The program accepts a finite integer bead count of at least two and positive model spring, friction and thermal-energy scales. It writes a local JSON receipt and uses NumPy/SciPy. The finite model has no timestep approximation in its spectral propagator. That eliminates one numerical explanation for disagreement without validating the assumed spring Hamiltonian or free-draining bath for a real polymer.

```
python labs/rouse_modes.py
python scripts/rouse_figures.py
```

The [numerical receipt](../qa/rouse-modes-lab.json) records actual finite-size and ensemble results. [rouse\_figures.py](../scripts/rouse_figures.py) regenerates the two computed figures. Internal Gaussian coordinates are sampled in the zero-center frame, with the independent diffusing center treated separately; the code does not suppress physical translation or claim that independently sampled lag ensembles are one experimental trajectory.

![The exact end-vector correlation needs multiple odd modes at short time, while a friction-independent diffusion-relaxation-size ratio approaches its continuum limit with bead count.](../figures/rouse-relaxation.svg)

Declared finite Gaussian-chain calculations, not experimental data. The first-mode curve uses its actual contribution amplitude. The consistency ratio cancels friction and retains the finite-bead correction.

## Exercises with worked solutions

### 1. Count the springs without doubling their energy

Write the energy and all forces for three beads. Check total internal force and identify the translation eigenvector.

Solution

The energy is $k(|\mathbf r_1-\mathbf r_0|^2+|\mathbf r_2-\mathbf r_1|^2)/2$. Forces are $k(\mathbf r_1-\mathbf r_0)$, $k(\mathbf r_0+\mathbf r_2-2\mathbf r_1)$, and $k(\mathbf r_1-\mathbf r_2)$. Their sum is zero. The Laplacian has rows $(1,-1,0)$, $(-1,2,-1)$ and $(0,-1,1)$, which annihilate $(1,1,1)^T$. Summing a two-spring local energy over every bead without correcting repeated edges would double the global energy.

### 2. Is the free end motionless?

A derivation sets the last bead force to zero because the continuum has $\partial_n\mathbf r=0$. Identify the mistaken step.

Solution

The finite end bead has one spring force and its own drag/noise balance. Its spring force need not vanish. The continuum Neumann condition comes from the boundary term in a coarse energy variation with free endpoint displacement and no external end load. It does not impose an exact bond-vector constraint on every finite configuration or remove the end bead's stochastic motion. One must compare the appropriate finite and continuum operators rather than substitute one condition into the other model.

### 3. Keep the allegedly trivial mode

What physical prediction disappears if $p=0$ is discarded? Can its covariance be found from $k_BT/k_p$?

Solution

The constant mode is the center position. Discarding it can retain internal shapes but removes center-of-mass diffusion from a trajectory. Its stiffness is zero, so the finite stationary-variance formula for a stable internal mode does not apply. Its correct observable is an increment: $\langle|\Delta\mathbf R_{\rm cm}|^2\rangle=6k_BTt/(B\zeta)$. A zero-center representation is useful for internal equilibrium sampling only if translation is understood or restored separately.

### 4. Check modal friction from force covariance

For $p\gt0$, use $\mathbf F_p=2\sum_i c_{pi}\mathbf R_i$ and $\sum_i c_{pi}^2=B/2$ to derive its fluctuation amplitude.

Solution

For one component the covariance is $4(2\zeta k_BT)\sum_i c_{pi}c_{qi}\delta(t-s)$. Orthogonality makes it zero for different modes and gives $4B\zeta k_BT\delta(t-s)$ for the same nonzero mode. Comparing with $2\zeta_p k_BT\delta(t-s)$ gives $\zeta_p=2B\zeta$. The zero mode uses $\mathbf F_0=\sum_i\mathbf R_i$ and gives $\zeta_0=B\zeta$. Changing the noise normalization independently would change the equilibrium variances.

### 5. Repair a modal stiffness with missing units

A formula gives $k_p=6\pi^2k_BT p^2/N$. What is missing under the stated mode-coordinate convention? Derive the corresponding relaxation time.

Solution

Since $X_p$ is a length, its quadratic energy requires $k_p$ in energy per length squared. Substitution of $k=3k_BT/b^2$ into $2k\pi^2p^2/N$ supplies the missing $b^2$ denominator. Dividing $\zeta_p=2N\zeta$ by this stiffness gives $\tau_p=\zeta N^2b^2/(3\pi^2k_BT p^2)$. A different coordinate normalization would require corresponding changes throughout the energy and noise, not omission of a length scale.

### 6. When does the first internal mode suffice?

Find its fraction of the continuum end-vector variance and the next odd mode's relative contribution at $t=\tau_1$.

Solution

The full odd sum at zero lag is $\pi^2/8$, so the first term accounts for $8/\pi^2\simeq81.06\%$, leaving nearly 19% at faster modes. At $t=\tau_1$, the third-to-first ratio is $e^{-9}/(9e^{-1})=e^{-8}/9\simeq3.73\times10^{-5}$. A long-time tail is therefore well represented by the first term with its actual amplitude. The same claim is false for full equal-time shape or arbitrary short-lag motion.

### 7. Which mode moves a half-chain?

Evaluate the projection weights of the first half-chain's end displacement. Does “length scale $N/2$” isolate $p=2$?

Solution

The weights are $2[\cos(p\pi/2)-1]$. They equal $-2,-4,-2,0$ for $p=1,2,3,4$ respectively and continue to select many higher modes. The second mode has the expected contour wavelength scale but does not exclusively describe an independently moving half. The observable is a weighted sum of global coordinates. A measurement must specify those weights before interpreting an inferred relaxation spectrum.

### 8. Can friction fix an inconsistent size and time?

The large-chain measurements give $D_{\rm cm}\tau_1/R_g^2=0.35$, with uncertainty much smaller than the discrepancy from the Rouse prediction. Can a new common bead friction alone repair the fit?

Solution

No: the model predicts $2/\pi^2\simeq0.202642$ in that limit, independently of $\zeta$, $b$ and $T$. Raising friction increases $\tau_1$ and decreases $D_{\rm cm}$ inversely. Check whether the reported time is the intended vector-mode tail rather than a stress time, whether bead/chain counts and size definitions match, whether dispersity matters, and whether the finite correction is relevant. If those checks hold, the discrepancy motivates testing the dynamical or static model rather than refitting the same scalar friction.

### 9. Diagnose the dilution argument

A researcher removes all off-diagonal bead mobilities because the polymer concentration tends to zero. What remains unproved, and how must thermal forcing change if coupled mobility is retained?

Solution

Interchain separations grow on dilution, but neighboring and remote parts of the same chain retain their intrachain separation distribution. Their solvent-mediated flow coupling can therefore survive. One must justify free draining or screening on the relevant contour and time scales. For a fixed coupled thermal mobility, increment covariance is $2k_BT\mathsf H\,dt$, so distinct bead kicks are generally correlated. Keeping the old independent noise while changing deterministic mobility violates that thermal balance; configuration-dependent mobility also needs a consistent drift/convention.

## Source and review boundaries

All five selected L41–45 caption texts were read sequentially. [The source ledger](../source-map.html#module-10) preserves their topic/example sequence, finite/continuum distinctions, original-paper access boundaries and independent extensions. The finite spectral benchmarks, subchain counterexample and friction-independent consistency diagnostic are teaching constructions. The primary Rouse/Zimm scan text was inspected through the web tool; local PDF downloads failed certificate verification and are not claimed as retained full-paper access.

The Rouse assumptions are a declared Gaussian spring energy, overdamped thermal dynamics, independent equal bead friction and no topological obstruction. Explanatory success within those assumptions does not establish a universal melt or solution model. Full audiovisual and independent specialist review are not claimed.

[Course reader](../index.html) · [Markdown notes](10-rouse.md) · [Source ledger](../source-map.html#module-10) · [Checks and limits](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/QA.md)