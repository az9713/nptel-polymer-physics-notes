# Entropic elasticity, diffusion, and chain size

A useful chain model must agree with how a force is imposed, how conformations are sampled, and how an experimental size is weighted.

## Three tests of the same chain

A laboratory fits a polymer's small-extension spring constant, simulates random conformations, and measures a small-angle scattering curve. The fitted end-to-end size looks reasonable. Does agreement with that one number validate the simulation and establish the scattering size?

It can fail in three ways. A harmonic spring can be extrapolated beyond finite extensibility; a biased orientation sampler can reproduce the scalar second moment while breaking isotropy; and scattering can weight a polydisperse population differently from a number average. The common objects will be chain-node positions, segment vectors, and explicit averages over their ensemble.

**Contents**

* [Entropic thermal response](#thermal)
* [Finite extensibility](#finite)
* [Beads and Gaussian subchains](#beads)
* [Sampling directions correctly](#sampling)
* [The contour diffusion equation](#propagator)
* [Radius of gyration](#gyration)
* [The measurement's weighting](#scattering)
* [Ideal-chain and geometric checks](#ideal)
* [Worked exercises](#exercises)

## 1. Heating an entropic spring requires a stated constraint [L11 01:06](https://www.youtube.com/watch?v=LcZGx_OMWWA&t=66s)

For a long Gaussian chain, let $B=\langle R^2\rangle$ be its equilibrium mean-squared endpoint size in square meters. The endpoint-constrained free energy is $F(\mathbf R)-F(\mathbf0)=3k_BTR^2/(2B)$, where $T$ is temperature and $k_B$ is Boltzmann's constant. If $B$ is treated as temperature independent over the comparison, the harmonic stiffness $K=3k_BT/B$ increases with temperature. The restoring response can therefore strengthen without increasing the stiffness of each covalent bond.

To infer contraction on heating, specify the loading protocol. At a fixed small holding force $f$, the mean extension along that force is $z=fB/(3k_BT)$ in the Gaussian model. Under the stated constant-$B$ approximation, $z$ decreases as $1/T$. At fixed extension, instead, the holding force rises with $T$. Those are different experiments. An unconstrained piece of rubber also has density, network, and ordinary thermal-expansion effects, so “rubber always shrinks when heated” is not a general law.

If the equilibrium size changes with temperature, the force-controlled relation gives $d\ln z/d\ln T=d\ln B/d\ln T-1$. This isolates the competition. The model predicts contraction only when the growth of $B(T)$ is insufficient to cancel the explicit thermal factor. A claim based only on a desire to increase entropy omits the imposed work and the permitted variables. The later network module will add many-chain constraints and sample geometry.

## 2. A harmonic spring must fail near its contour limit [L11 04:52](https://www.youtube.com/watch?v=LcZGx_OMWWA&t=292s)

An inextensible freely jointed chain has $m$ segments of length $b$, with contour length $L=mb$. Its endpoint separation cannot exceed $L$, whereas a Gaussian spring has no finite maximum extension. The source names inverse-Langevin elasticity as one remedy. Deriving the force-controlled relation makes its assumptions and limit visible.

Apply a uniform force $f\geq0$ along the $z$ axis. For a single segment, let $u=\cos\theta\in[-1,1]$, where $\theta$ is its polar angle to the force. The external potential is $-fbu$. Define the dimensionless force $\alpha=fb/(k_BT)$. Relative to the normalized isotropic angular measure, the single-segment partition function is

$$Z_1(\alpha)=\frac12\int_{-1}^{1}e^{\alpha u}du=\frac{\sinh\alpha}{\alpha}.$$

Independent segments give $Z=Z_1^m$. Differentiating its logarithm with respect to $f$ yields the mean projection along the force, not the radius in every conformation:

$$\frac{\langle R_z\rangle}{L}=\mathcal L(\alpha),\qquad \mathcal L(\alpha)=\coth\alpha-\frac1\alpha.$$

The function $\mathcal L$ is the Langevin function. At small $\alpha$, expansion gives $\mathcal L(\alpha)=\alpha/3-\alpha^3/45+\cdots$. Thus $f\approx3k_BT\langle R_z\rangle/(mb^2)$, recovering the Gaussian small-extension law. At large positive $\alpha$, $\mathcal L\approx1-1/\alpha$, so the mean projection approaches $L$ and the force required to approach that limit diverges.

An inverse-Langevin description solves $\alpha=\mathcal L^{-1}(\langle R_z\rangle/L)$. At an extension fraction 0.1, the exact dimensionless force is approximately 0.301817, close to the Gaussian value 0.3. At fraction 0.5, the values are 1.796756 and 1.5; at fraction 0.8, they are 4.997721 and 2.4. Fig. 1 makes the increasing discrepancy visible. A threshold such as “half the contour” should be interpreted through an allowed error, not as a sharp phase boundary.

![Calculated inverse Langevin dimensionless force bends upward near full extension while the Gaussian force remains linear](../figures/04-finite-extension.svg)

Exact force-controlled freely jointed mean extension versus its Gaussian small-extension approximation. The nonlinear response enforces finite contour length. This is not the worm-like force law and does not include chemical bond stretching.

These equations are exact for the independent-segment constant-force ensemble. Inverting the mean relation is a common large-chain constitutive approximation; it does not equate every finite-chain fixed-force and fixed-endpoint experiment. The experimental constraint must be kept alongside the formula.

## 3. A bead–spring model restores internal coordinates [L11 11:15](https://www.youtube.com/watch?v=LcZGx_OMWWA&t=675s)

One spring represents only a chain's endpoint response. To retain internal rearrangements, divide a long ideal chain into $n_s$ subchains, where $n_s$ is a positive integer, and place beads at their boundaries. Let $\mathbf r_0,\ldots,\mathbf r_{n_s}$ be bead positions in meters, and let $\mathbf Q_j=\mathbf r_j-\mathbf r_{j-1}$ be connector vectors. Suppose each subchain contains $g$ effective freely jointed segments of length $b$, with $g$ large enough for a central Gaussian approximation. Its connector mean square is $a^2=gb^2$.

The effective chain free energy is

$$U_{\mathrm{eff}}=\frac{3k_BT}{2a^2}\sum_{j=1}^{n_s}Q_j^2.$$

Fix $\mathbf r_0=\mathbf0$ to remove arbitrary translation. In connector coordinates the equilibrium density is a product of normalized Gaussian densities, each with component variance $a^2/3$. The transformation from $\mathbf Q_1,\ldots,\mathbf Q_{n_s}$ to the remaining bead positions is triangular with unit Jacobian. It therefore preserves the normalization. Without fixing translation or specifying a finite spatial volume, a joint density over all bead positions in infinite space would have a divergent translation factor.

Independent connectors do not make bead positions independent. Since $\mathbf r_j=\sum_{k=1}^{j}\mathbf Q_k$, two bead positions share connectors. For Cartesian components $\alpha$ and $\beta$, their covariance is $\langle r_{i\alpha}r_{j\beta}\rangle=\min(i,j)a^2\delta_{\alpha\beta}/3$. Here $\delta_{\alpha\beta}$ is one when the component indices agree and zero otherwise. The endpoint size is $n_sa^2$, matching the sum of the subchain variances.

This model introduces internal degrees of freedom but no time evolution yet. Friction, thermal noise, hydrodynamic interactions, or inertial equations must be supplied to obtain dynamics. The same equilibrium density can be sampled by algorithms with very different—and sometimes physically meaningless—time parameters. The distinction will be central in the Rouse and Brownian-motion modules.

## 4. A sphere sampler can pass the wrong validation test [L11 17:44](https://www.youtube.com/watch?v=LcZGx_OMWWA&t=1064s)

To simulate a freely jointed chain, generate independent unit directions and accumulate steps of length $b$. In spherical coordinates, a unit direction is $(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$, with polar angle $\theta\in[0,\pi]$ and azimuth $\phi\in[0,2\pi)$. Uniformly drawing both angles does not produce a uniform surface distribution because the surface-area element is $\sin\theta\,d\theta\,d\phi$.

Instead draw $u=\cos\theta$ uniformly on $[-1,1]$ and $\phi$ uniformly on $[0,2\pi)$. Since $du=-\sin\theta d\theta$, this gives the correct normalized area measure. The direction is $(\sqrt{1-u^2}\cos\phi,\sqrt{1-u^2}\sin\phi,u)$. This fixes a sampling bias, not merely a computational inefficiency.

For a correct isotropic unit direction with Cartesian components $u_\alpha$ (so $u_z=u$), $\langle u_\alpha u_\beta\rangle=\delta_{\alpha\beta}/3$. If $\theta$ is drawn uniformly instead, the $z$ component has mean square 1/2 while the other two have mean square 1/4. The mean direction can still be zero, and every direction still has unit length. Independently summing such steps therefore still gives $\langle R^2\rangle=mb^2$ while assigning the wrong directional variances. Matching the scalar size is an insufficient test of isotropy.

The laboratory checks the orientation covariance as well as chain size. A lattice sampler must likewise use the intended step probabilities, treat interval endpoints consistently, and condition or reject moves when a local rule forbids them. A non-reversing sampler need only exclude the immediately previous node; a self-avoiding sampler needs a history of occupied regions. Those are different ensembles, not interchangeable numerical implementations.

## 5. A chain propagator obeys a diffusion equation in contour index [L12 00:24](https://www.youtube.com/watch?v=VwVhNvkJKz4&t=24s)

Let $G(\mathbf r,m)$ be the endpoint propagator after $m$ independent steps, starting at the origin. On a lattice it begins as a site probability; the smooth continuum description below uses an endpoint density. For step vectors $\mathbf a_i$ chosen with probabilities $p_i$, the corresponding exact recursion is $G(\mathbf r,m+1)=\sum_i p_iG(\mathbf r-\mathbf a_i,m)$. It states that the next endpoint can be reached from any permitted predecessor. Normalization is preserved because the probabilities sum to one.

To expose the continuum limit, use Cartesian component notation in $d$ spatial dimensions. A repeated component index is summed from 1 to $d$; an index appearing once is free. For example, $v_\alpha w_\alpha=\sum_{\alpha=1}^d v_\alpha w_\alpha$ is a scalar, while $v_\alpha w_\beta$ has two free indices and represents an outer-product tensor. The Kronecker delta $\delta_{\alpha\beta}$ satisfies $\delta_{\alpha\beta}v_\beta=v_\alpha$ and $\delta_{\alpha\alpha}=d$. A repeated index must be a consistent summation index, not an unexplained extra coordinate.

Expand the recursion in small steps and a slowly varying step count. The right-hand side becomes $G-\langle a_\alpha\rangle\partial_\alpha G+\tfrac12\langle a_\alpha a_\beta\rangle\partial_\alpha\partial_\beta G+\cdots$. For an unbiased isotropic step of length $b$, $\langle a_\alpha\rangle=0$ and $\langle a_\alpha a_\beta\rangle=(b^2/d)\delta_{\alpha\beta}$. Diagonal covariance follows from symmetry; it does not require the components of a single fixed-length vector to be independent.

On the left, $G(\mathbf r,m+1)=G+\partial_mG+\cdots$. In diffusive scaling, spatial variations occur over length of order $b\sqrt m$, so second spatial derivatives and the first contour derivative enter at the same leading order. Higher contour derivatives and higher spatial gradients are omitted within that controlled long-scale approximation. Cancel the common $G$ terms and contract the Kronecker delta to obtain

$$\boxed{\partial_mG=D_c\nabla^2G,\qquad D_c=\frac{b^2}{2d}.}$$

The Laplacian is $\nabla^2=\sum_{\alpha=1}^d\partial_\alpha^2$. In three dimensions $D_c=b^2/6$. Its units are length squared per step index, rather than square meters per second. Increasing $m$ grows a chain contour; it does not follow a fixed chain through physical time.

For an unbounded space with point initial condition $G(\mathbf r,0)=\delta^{(d)}(\mathbf r)$, the normalized solution is

$$G(\mathbf r,m)=\frac{1}{(4\pi D_cm)^{d/2}}e^{-r^2/(4D_cm)}.$$

Its second moment is $2dD_cm=mb^2$, and in three dimensions it reproduces the Gaussian density of Module 3. A confining boundary, a biased step, or an external field changes the problem and potentially the solution. A formal resemblance to diffusion does not remove initial and boundary conditions.

Physical Fickian diffusion combines conservation, $\partial_tc+\nabla\cdot\mathbf J=0$, with flux $\mathbf J=-D\nabla c$ for constant diffusivity $D$. Here $t$ is time in seconds, $c$ is number concentration per unit spatial volume, and $\mathbf J$ is the corresponding number flux per unit area and time. To identify a random walk with physical jumps of duration $\Delta t$, one would set $D=b^2/(2d\Delta t)$ under the relevant jump assumptions. Such a time mapping must be supplied independently. Randomly constructing equilibrium conformations is not a molecular dynamics trajectory.

## 6. Radius of gyration measures spread about a center [L13 00:43](https://www.youtube.com/watch?v=ux9v4mHEVsQ&t=43s)

An endpoint vector can vanish for a large loop. To measure the spread of all material, let $n$ points have positive mass fractions $w_i$ summing to one and positions $\mathbf r_i$. Define the center of mass $\mathbf r_{\mathrm{cm}}=\sum_iw_i\mathbf r_i$. The squared radius of gyration is

$$R_g^2=\sum_iw_i|\mathbf r_i-\mathbf r_{\mathrm{cm}}|^2.$$

It has units of length squared and is defined for each conformation before any ensemble average. For equal masses,$w_i=1/n$. The [IUPAC mean-square gyration definition](https://goldbook.iupac.org/terms/view/12192) specifies this mass-weighted spread. It is not, in general, the radius of a sphere with equal occupied volume. A coil has no unique sharp occupied-volume boundary, and different mass distributions with the same volume need not share $R_g$.

Expand the square and substitute the center definition. The cross term is $-2|\mathbf r_{\mathrm{cm}}|^2$ and the last term is $+|\mathbf r_{\mathrm{cm}}|^2$, giving $R_g^2=\sum_iw_i r_i^2-|\sum_iw_i\mathbf r_i|^2$. A symmetric pairwise form follows independently:

$$\begin{aligned}\frac12\sum_{i,j}w_iw_j|\mathbf r_i-\mathbf r_j|^2&=\frac12\sum_{i,j}w_iw_j(r_i^2+r_j^2-2\mathbf r_i\cdot\mathbf r_j)\\&=\sum_iw_i r_i^2-\left|\sum_iw_i\mathbf r_i\right|^2=R_g^2.\end{aligned}$$

The identity holds for every conformation. Translation and rigid rotation leave it unchanged. The two equal-mass formulas are $n^{-1}\sum_i|\mathbf r_i-\mathbf r_{\mathrm{cm}}|^2$ and $(2n^2)^{-1}\sum_{i,j}|\mathbf r_i-\mathbf r_j|^2$. The diagonal pairs contribute zero, and the full double sum counts every distinct pair twice.

The pair form is often analytically convenient, but a literal pairwise implementation costs order $n^2$ operations. A center calculation followed by a centered second-moment pass costs order $n$. Counting two loops versus one nested loop does not reverse that complexity. The source's suggestion that eliminating the center necessarily makes computation faster is incorrect. Centering also avoids subtracting two very large nearly equal uncentered moments when absolute coordinates are large.

Coarse graining introduces another distinction. If beads are the centers of mass of subgroups, replacing every subgroup by a point discards its internal spread. The exact decomposition is $R_g^2=\sum_a W_a(|\mathbf c_a-\mathbf r_{\mathrm{cm}}|^2+R_{g,a}^2)$, where $W_a$ is subgroup mass fraction,$\mathbf c_a$ its center, and $R_{g,a}^2$ its internal radius. The cross term within each subgroup vanishes by its center-of-mass definition. A coarse bead model needs the internal contribution when the observable resolves that scale.

## 7. A scattering radius is weighted by scattering contrast [L13 22:56](https://www.youtube.com/watch?v=ux9v4mHEVsQ&t=1376s)

Small-angle scattering uses interference rather than an enlarged direct image. Let $q$ be the magnitude of the scattering-vector change, in inverse meters. Under isotropic orientation averaging and equal point-scatterer contrast, the normalized intensity for one object is $I(q)/I(0)=n^{-2}\sum_{i,j}\operatorname{sinc}(q r_{ij})$, where $r_{ij}=|\mathbf r_i-\mathbf r_j|$ and $\operatorname{sinc}(x)=\sin x/x$, with value 1 at zero. The averaging and contrast assumptions are part of the observation model.

Expand $\operatorname{sinc}(x)=1-x^2/6+\cdots$ at small $q$. The constant sums to one and the quadratic pair sum is precisely the gyration expression. Therefore

$$\frac{I(q)}{I(0)}=1-\frac{q^2R_g^2}{3}+\cdots,\qquad \ln\frac{I(q)}{I(0)}\approx-\frac{q^2R_g^2}{3}.$$

This Guinier approximation is restricted to sufficiently small $q$ relative to the object's size and structure. It is not a general fit over the entire scattering curve. The official [SasView model documentation](https://www.sasview.org/docs/user/models/guinier.html) specifies the exponential fit and emphasizes that scattering-density weighting need not be mass weighting. With uniform positive contrast proportional to mass they coincide; heterogeneous or sign-changing contrast can yield an apparent radius with a different interpretation.

Polydispersity adds a population weighting. For dilute noninteracting chains with comparable contrast per unit mass, class $i$, with $n_i$ chains of molar mass $M_i$ and squared gyration radius $R_{g,i}^2$, contributes a forward intensity proportional to $n_iM_i^2$. The small-$q$ slope therefore returns $\sum_i n_iM_i^2R_{g,i}^2/\sum_i n_iM_i^2$, not the number-average $R_g^2$. For the equal-number 10/90 kg mol⁻¹ mixture of Module 1, if $R_{g,i}^2=cM_i$ with common coefficient $c$, the scattering-weighted size is $c$ times 89.02439 kg mol⁻¹. The number-weighted value would be $c$ times 50 kg mol⁻¹. The moment selected by the instrument must be matched to the model's average.

The experiment's wavelength and angle determine which spatial frequencies are accessible; concentration, background subtraction, contrast, and finite range affect the inference. A microscope's magnification alone does not specify its resolution, and scattering does not simply reveal an unweighted occupied volume. Full structure-factor analysis will return to these conditions after interactions are introduced.

## 8. The factor six is a model result, not a geometric identity [L14 04:16](https://www.youtube.com/watch?v=dHJ-pRLIL4M&t=256s)

For an equal-node ideal chain with $m$ independent links of length $b$, there are $n=m+1$ nodes indexed 0 through $m$. Nodes separated by $q$ links have mean-squared separation $qb^2$. There are $m+1-q$ unordered node pairs at that separation. The pair identity therefore gives

$$\langle R_g^2\rangle=\frac{b^2}{(m+1)^2}\sum_{q=1}^{m}(m+1-q)q=\frac{b^2m(m+2)}{6(m+1)}.$$

To evaluate the sum, use $\sum q=m(m+1)/2$ and $\sum q^2=m(m+1)(2m+1)/6$. The resulting ratio to $\langle R^2\rangle=mb^2$ is $(m+2)/[6(m+1)]$. It tends to one sixth for long chains; it is not exactly one sixth for a short discrete equal-node model. One link has two endpoints and $R_g^2=b^2/4$, an immediate check.

In the continuous ideal-chain description with dimensionless contour index $s\in[0,m]$, the subchain mean-square displacement is $b^2|s-s'|$. Replacing the pair sum by its contour integral gives

$$\langle R_g^2\rangle=\frac{b^2}{m^2}\int_0^m ds\int_s^m(s'-s)ds'=\frac{mb^2}{6}=\frac{\langle R^2\rangle}{6}.$$

The inner integral is$(m-s)^2/2$, and the outer integral is $m^3/6$. This derivation identifies both the continuum weighting and ideal subchain statistics. The equality concerns ensemble second moments; it is not an assertion that every instantaneous conformation obeys $R_g=R/\sqrt6$.

A uniform slender rod of length $L$ has center at its midpoint, so $R_g^2=L^{-1}\int_{-L/2}^{L/2}s^2ds=L^2/12$. Its endpoint square is $L^2$, giving a factor twelve rather than six. A uniform solid sphere of physical radius $a$ has $R_g^2=\int_0^a r^4dr/\int_0^a r^2dr=3a^2/5$. A thin circular ring of radius $a$ has $R_g^2=a^2$ even when its coincident endpoints give $R=0$. These are explicit counterexamples to interpreting gyration as either a universal endpoint conversion or a volume-equivalent radius.

Nonbonded interactions provide the next reason to depart from ideal subchain statistics. They depend on spatial separation$|\mathbf r(s)-\mathbf r(s')|$, even when contour separation$|s-s'|$ is large. Charges, dispersion forces, solvent effects, and steric exclusion are not erased by decay of local bonded directional correlations. The following interaction module will change the ensemble weighting rather than only its geometric resolution.

## 9. A laboratory that tests more than one scalar moment

The [executable laboratory](../labs/elasticity_size.py) checks inverse-Langevin forces, correct and deliberately biased orientation samplers, the center and pair forms of gyration, invariance under translations and rotations, finite ideal-chain averages, and the polydisperse weighting example. Simulation results are reported with sampling uncertainty. The code changes no external data and generates no physical time trajectory.

```
import numpy as np


def gyration_squared(points):
    points = np.asarray(points, dtype=float)
    if points.ndim != 2 or len(points) == 0:
        raise ValueError("nonempty array of point coordinates required")
    centered = points - points.mean(axis=0)
    return np.mean(np.sum(centered**2, axis=1))


print(gyration_squared([[0, 0, 0], [2, 0, 0]]))
```

Output: `1.0` in the squared coordinate unit. Two equal point masses separated by 2 units have center at 1 and squared gyration 1. The complete lab compares this linear-time calculation with an independent pairwise form. Nonuniform masses require explicit weights rather than silently reusing the arithmetic mean.

## 10. What the linked calculations establish

The Gaussian and finite-extension calculations specify different force regimes and experimental ensembles. The bead model preserves internal coordinates at a selected resolution. The propagator's diffusion equation concerns growth along a contour index, while the gyration and scattering calculations specify which positions and weights a size measurement actually probes.

Agreement with one scalar endpoint moment is therefore only one validation condition. Orientation covariance can expose a biased sampler; a support boundary can reject harmonic extrapolation; finite-node corrections can expose discretization effects; and contrast or mass weighting can explain an apparent disagreement between scattering and a number-based model. The next module adds nonbonded interactions and asks when even the ideal-chain scaling itself must change.

## Exercises with worked solutions

### 1. Specify the heating experiment

A chain contracts on heating at fixed force. Under the Gaussian relation, what condition on $B(T)$ supports that observation?

Solution

The relation is $z=fB(T)/(3k_BT)$. At fixed $f$, logarithmic differentiation gives $d\ln z/d\ln T=d\ln B/d\ln T-1$. Contraction requires the right side to be negative. If $B$ is constant, it is minus one. If $B$ grows faster than proportionally to $T$, the simple model instead predicts extension. The loading constraint and temperature dependence must both be specified.

### 2. Detect a biased sphere sampler

A simulation has zero mean segment vector and correctly reproduces $\langle R^2\rangle=mb^2$. Give an additional check capable of detecting a uniform-polar-angle error.

Solution

Measure the component covariance. Correct isotropy gives one third along each axis and zero cross covariance for unit directions. Uniform polar angle gives one half along the polar axis and one quarter along each transverse axis. Its scalar sum remains one, so the endpoint scalar second moment alone cannot distinguish it. The covariance test targets the actual symmetry assumption.

### 3. Compare computational complexity

For $n$ points, compare a center-plus-variance algorithm with the literal pair-distance formula for $R_g^2$. Why can the pair expression still be useful?

Solution

Computing the center and then deviations takes two linear passes, hence order $n$ operations. Enumerating all ordered or unordered pairs takes order $n^2$ distances. The pair expression is still valuable analytically because chain statistics often give pair separations directly, and it can be an independent implementation check for small samples. Algebraic convenience does not imply lower computational complexity.

### 4. Keep the finite-node correction

For an ideal chain with ten links and eleven equal-mass nodes, calculate $\langle R_g^2\rangle/b^2$. Compare it with the continuum estimate.

Solution

The exact result is $m(m+2)/[6(m+1)]=120/66=20/11\approx1.81818$. The continuum estimate is $m/6=1.66667$. The finite-node weighting differs because endpoints are discrete mass points. The discrepancy shrinks in relative terms for long chains; it should not be removed by asserting the continuum identity at every node count.

### 5. Is contour diffusion a clock?

A conformation generator adds one random segment each iteration and has coefficient $b^2/6$ in its propagator equation. Can it report a physical diffusion coefficient in m² s⁻¹?

Solution

No physical time increment has been specified. The coefficient describes spreading as a function of segment count, with units of area per contour-index increment. A physical random-jump process would require a duration $\Delta t$ and appropriate independent-jump dynamics, yielding $b^2/(6\Delta t)$ in three dimensions. An equilibrium chain-growth sampler does not supply that mapping.

### 6. A geometric counterexample to the factor six

Show that a uniform rod does not obey $R_g^2=R^2/6$.

Solution

The endpoint distance is $R=L$. Relative to its midpoint, the uniform line has $R_g^2=L^{-1}\int_{-L/2}^{L/2}s^2ds=L^2/12$. Thus $R_g^2/R^2=1/12$. The factor one sixth was derived from ideal subchain statistics, not from the definition of gyration alone.

[Course reader](../index.html) · [Markdown](04-elasticity-size.md) · [Coverage and source corrections](../source-map.html#module-04) · [QA](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/QA.md)

Lectures 11–14 were read sequentially, using the corrected L13 caption track. Finite-force, finite-node, sampling, and contrast-weighting examples are explicit teaching extensions. Assistant caption-based self-review; no full audiovisual or specialist review is claimed. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review.