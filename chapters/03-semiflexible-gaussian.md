# Semiflexible chains and Gaussian distributions

A chain can cross from rod-like to coil-like geometry while the distinction between a probability, a density, and a free energy remains essential.

## Interpreting a tethered molecule

An experiment follows the end of a molecular tether. Short tethers appear almost straight; longer ones bend. A histogram of endpoint coordinates peaks at zero displacement, while a histogram of radial distance peaks away from zero. Does the molecule prefer to be collapsed or extended, and does its resistance to extension imply stretched chemical bonds?

Two model choices must be separated. A worm-like chain describes how tangent directions remain correlated along a semiflexible contour. A Gaussian endpoint distribution describes a long-chain limit of many contributing segments. A measured second moment alone does not make these models interchangeable. The measurement's coordinate and probability measure must also be specified.

**Contents**

* [Sources of stiffness](#stiffness)
* [A controlled continuum limit](#continuum)
* [Rod-to-coil second moment](#wlc)
* [Masses, densities, and parity](#density)
* [The Gaussian limit and its boundaries](#gaussian)
* [Coordinate versus radial density](#radial)
* [A potential of mean force](#spring)
* [Numerical checks](#lab)
* [Worked exercises](#exercises)

## 1. Stiffness depends on the molecular object and its environment [L7 03:14](https://www.youtube.com/watch?v=vtWsR4ZGe0A&t=194s)

A semiflexible chain retains directional memory over a substantial part of the contour being observed. “Stiff” and “flexible” therefore require a scale comparison. The same molecule can look locally rod-like and globally coiled. Shortening a molecule at fixed local bending properties increases its rod-like character without necessarily changing its material persistence length.

Conjugated backbones, sterically obstructed torsions, intermolecular or intramolecular association, and charge repulsion can all restrict accessible configurations. These mechanisms are not equivalent. A bulky group can change local torsional energies; long-range electrostatic interactions can depend strongly on salt; an associated pair of strands introduces additional constraints. A single fitted stiffness can summarize some of their effects over a specified range while failing outside it.

Double-stranded DNA is a useful semiflexible example, and it is polymeric. Its duplex structure should not be attributed to hydrogen bonding alone. Base stacking, pairing, solvent, and ionic conditions contribute. [Yakovchuk, Protozanova, and Frank-Kamenetskii's original experiments](https://doi.org/10.1093/nar/gkj454) separated stacking and pairing contributions under stated conditions. Their result is a reason to specify the experimental chemical environment, not to replace one single-cause explanation with another universal one.

For the tether, define the contour length $L\gt0$ in meters and the persistence length $\ell_p\gt0$ in meters. Their dimensionless ratio $x=L/\ell_p$ will decide whether the whole observed chain is nearly straight or contains many directional-memory lengths. The worm-like model below is isotropic, unforced, and locally inextensible; its contour cannot stretch. Solvent-mediated nonlocal interactions and self-avoidance are absent unless separately added.

## 2. A continuum limit must hold a physical scale fixed [L7 10:13](https://www.youtube.com/watch?v=vtWsR4ZGe0A&t=613s)

Parameterize the chain by arc length $s\in[0,L]$, and let $\mathbf r(s)$ be its position in three-dimensional space. Define the unit tangent $\mathbf u(s)=d\mathbf r/ds$. Because $s$ is arc length, $|\mathbf u|=1$. The derivative has no units: both numerator and denominator are lengths. In a discretization of segment length $b$, the tangent is the limit of $\mathbf b_i/b$, not of the vanishing vector $\mathbf b_i$ itself.

The fixed-angle model in Module 2 has normalized directional correlation $(\cos\theta)^q$ between segments separated by $q$ links. For contour separation $a=qb$, where $a$ is a length, write this as $\exp[(a/b)\ln(\cos\theta)]$. For small $\theta$ in radians, $\cos\theta=1-\theta^2/2+O(\theta^4)$ and $\ln(\cos\theta)=-\theta^2/2+O(\theta^4)$. Consequently, a nontrivial continuum limit is obtained by taking $b\to0$ and $\theta\to0$ while holding $\theta^2/(2b)\to1/\ell_p$.

$$\lim(\cos\theta)^{a/b}=e^{-a/\ell_p},\qquad \langle\mathbf u(s)\cdot\mathbf u(s')\rangle=e^{-|s-s'|/\ell_p}.$$

The joint scaling is the substantive condition. Two quantities tending to zero do not automatically have a finite ratio. If $\theta^2$ vanished much faster than $b$, the persistence length would diverge and the continuum chain would approach a rod. The prescribed finite $\ell_p$ retains a finite rate of tangent decorrelation per contour length.

This exponential correlation is the model property needed for the second-moment calculation. It describes correlations along the contour, not correlations as a function of spatial separation. Two distant contour points can still approach each other in space. The local model does not acquire excluded volume merely because its tangent remains correlated over short scales.

## 3. The finite-length worm-like result contains both limits [L7 24:58](https://www.youtube.com/watch?v=vtWsR4ZGe0A&t=1498s) [L8 02:33](https://www.youtube.com/watch?v=s3BuBn8WVjg&t=153s)

The endpoint vector is $\mathbf R=\mathbf r(L)-\mathbf r(0)=\int_0^L\mathbf u(s)ds$. Squaring the integral introduces two independent contour variables, just as squaring the discrete sum introduced two segment indices. Substitute the tangent correlation to obtain

$$\langle R^2\rangle=\int_0^L\!\int_0^L e^{-|s-s'|/\ell_p}\,ds'\,ds.$$

The square integration domain consists of two equal triangles on either side of $s=s'$. The diagonal has zero area and contributes no extra term. In the triangle $0\leq s'\leq s\leq L$, the absolute difference is $s-s'$. Therefore

$$\begin{aligned}\langle R^2\rangle&=2\int_0^L ds\int_0^s ds'\,e^{-(s-s')/\ell_p}\\&=2\ell_p\int_0^L(1-e^{-s/\ell_p})ds\\&=2\ell_p L-2\ell_p^2(1-e^{-L/\ell_p}).\end{aligned}$$

Every term has units of length squared. The inner integral is $\ell_p(1-e^{-s/\ell_p})$; this is the step at which local directional memory becomes accumulated size. Writing $x=L/\ell_p$ makes the complete crossover dimensionless:

$$\frac{\langle R^2\rangle}{L^2}=\frac{2(x-1+e^{-x})}{x^2}.$$

For $x\ll1$, expand the exponential through the first noncanceling terms. The constant and linear terms cancel, leaving $\langle R^2\rangle/L^2=1-x/3+x^2/12+O(x^3)$. Thus a chain much shorter than its persistence length approaches $R^2=L^2$, the rod limit. The leading correction quantifies the bending rather than merely naming the regime.

For $x\gg1$, the exponential is negligible and $\langle R^2\rangle=2\ell_p L[1-\ell_p/L+\cdots]$. The leading ideal-chain relation is $\langle R^2\rangle\approx2\ell_p L$. Matching to an equivalent long freely jointed chain gives $b_K=2\ell_p$. This comparison uses the effective Kuhn discretization; its finite segment length must not be identified with the infinitesimal $b$ used to derive the continuum limit.

### How long is long enough?

At $L/\ell_p=0.01$, the exact squared-size ratio is approximately 0.996675, close to a rod. At $L/\ell_p=1$, it is 0.735759, so the chain is already measurably bent even though it has only one persistence length. At $L/\ell_p=10$, the exact second moment is about 90.0005% of the leading long-chain expression. At $L/\ell_p=100$, that fraction is 99%. Stating “long compared with persistence” without an error tolerance conceals how an approximation is being used.

Fig. 1 plots the exact dimensionless ratio. Its upper bound has a simple geometric proof: $|\mathbf R|\leq\int_0^L|\mathbf u(s)|ds=L$, so $\langle R^2\rangle\leq L^2$. Numerical formulas and fitted parameters must respect that bound. A Gaussian distribution with the same second moment can nevertheless violate the finite support, which will matter below.

![Computed squared endpoint size divided by contour length squared decreases from rod limit1 toward long chain2 divided byL over persistence length](../figures/03-wlc-crossover.svg)

The exact worm-like second moment crosses continuously from rod-like behavior to a long-coil regime. The dashed long-chain approximation is shown only where the contour exceeds several persistence lengths; it is not an admissible small-$L$ approximation.

The molecular environment can affect fitted parameters and can also require physics beyond this local model. A salt-dependent change in electrostatic interactions need not be represented faithfully by one constant $\ell_p$ over every length scale. [Marko and Siggia's original DNA stretching treatment](https://doi.org/10.1021/ma00130a008) used worm-like statistics to analyze controlled force–extension experiments and examined electrostatic effects. That supplies a concrete validation route, while the present unforced second moment alone does not predict a full stretching experiment.

Atomistic simulation can help estimate local structure and effective parameters, but feasibility depends on particle count, solvent, force field, sampling time, and hardware. The source lecture's small fixed carbon-count limit should not become a permanent computational law. More importantly, fitting a crossover from a short unequilibrated trajectory can confuse finite observation time with equilibrium stiffness. The ideal model's missing solvent and temperature effects will be developed in the interaction modules.

## 4. A probability density includes its coordinate measure [L9 01:18](https://www.youtube.com/watch?v=BncMsmH7qBU&t=78s)

For a discrete random variable $X$, the probability mass $\Pr(X=x)$ is dimensionless. For a continuous scalar coordinate $X$ in meters, a density $f(x)$ satisfies $\Pr(x\leq X\leq x+dx)\approx f(x)dx$ for a small interval. The density has units of inverse meters. Its value at one point is not itself a probability, and it can exceed one when its units or scale permit. Normalization means $\int f(x)dx=1$.

For a vector endpoint $\mathbf R$, the density is defined relative to the volume element $d^3\mathbf R=dR_x\,dR_y\,dR_z$. The scalar radius $r=|\mathbf R|$ has a different measure, $dr$, and a different density. A signed Cartesian coordinate can be negative; the radius cannot. Calling all of them “end-to-end distance” without the measure creates ambiguity in the most probable state and in the associated free energy.

The one-dimensional unbiased walk provides an exact discrete starting point. Let $m$ be the positive integer number of steps and $b\gt0$ their length. If $k$ steps are to the right, then $X=b(2k-m)$. For a specified allowed displacement $x$, $k=(m+x/b)/2$ must be an integer between 0 and $m$. Each sequence has probability $2^{-m}$, and choosing which $k$ positions contain right steps gives

$$\Pr(X=x)=2^{-m}\binom{m}{(m+x/b)/2}.$$

The mass is zero when the integer and parity conditions fail. For fixed $m$, admissible displacements are spaced by $2b$, even though each individual step has length $b$. For example, an even number of unit steps cannot end at an odd displacement. This support condition explains the factor two that appears when the binomial mass is converted to a continuous Gaussian approximation.

## 5. The Gaussian is a central limit with a regime of validity [L9 12:29](https://www.youtube.com/watch?v=BncMsmH7qBU&t=749s) [L10 01:26](https://www.youtube.com/watch?v=gANcXRitqzU&t=86s)

To approximate the central part of the distribution, use Stirling's formula $n!\sim\sqrt{2\pi n}(n/e)^n$ as integer $n\to\infty$. Its logarithmic version is $\ln(n!)=n\ln n-n+\tfrac12\ln(2\pi n)+O(1/n)$. The [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/5.11) records the asymptotic expansion and its domain. Retaining the logarithmic prefactor matters when converting a count into a normalized local probability mass.

Put $a=x/(mb)$ and $k=m(1+a)/2$. Substitution in the binomial coefficient separates an exponential rate from its slowly varying prefactor. The rate function is

$$I(a)=\frac12\big[(1+a)\ln(1+a)+(1-a)\ln(1-a)\big]=\frac{a^2}{2}+\frac{a^4}{12}+\cdots.$$

In the central regime, $x$ is of order $b\sqrt m$, so $a$ is of order $m^{-1/2}$. The leading exponent $-mI(a)$ becomes $-x^2/(2mb^2)$, while the quartic term contributes a relative exponent of order $1/m$. Together with the leading prefactor, this yields a local mass approximation on the allowed lattice sites:

$$\Pr(X=x)\approx\sqrt{\frac{2}{\pi m}}e^{-x^2/(2mb^2)}=(2b)f(x),\qquad f(x)=\frac{e^{-x^2/(2mb^2)}}{\sqrt{2\pi mb^2}}.$$

The factor $2b$ is the spacing between admissible endpoint locations. It is not an unexplained normalization error to be removed after the derivation. The normalized density $f$ has units of inverse length, while the approximate lattice mass is dimensionless. For $m=100$ and $b=1$ length unit, the exact central mass is 0.07958924 and $2bf(0)$ is 0.07978846. Using $f(0)$ alone as a probability would miss a factor of about two and confuse units.

The central limit theorem concerns the limiting distribution of suitably centered and scaled sums under hypotheses such as independent identical summands with finite variance. A law of large numbers instead concerns concentration of the sample mean near its expectation. Neither says that every probability distribution becomes Gaussian when a system contains many particles. Heavy-tailed variables with divergent variance, sufficiently strong dependence, and observables not formed as such sums require other analyses.

The Gaussian is especially unreliable near full extension. At $x=mb$, the exact all-right path has probability $2^{-m}=e^{-m\ln2}$. The Gaussian exponent alone would give $e^{-m/2}$. The two decay at different exponential rates. Beyond $|x|=mb$, the physical walk has zero probability while the Gaussian still has a tail. Its central approximation cannot describe the finite-extensibility boundary.

For a long isotropic three-dimensional ideal chain, define $B=\langle R^2\rangle\gt0$ in square meters. Each Cartesian component has variance $B/3$. In a multivariate Gaussian limit the endpoint density is

$$P_{\mathrm{vec}}(\mathbf R)=\left(\frac{3}{2\pi B}\right)^{3/2}\exp\left[-\frac{3(R_x^2+R_y^2+R_z^2)}{2B}\right].$$

The normalization factors are the product of three one-dimensional normalizations with variance $B/3$. Integrating $R_x^2+R_y^2+R_z^2$ returns $B$, supplying a consistency check. Finite fixed-length segment components are not generally independent; the Gaussian factorization is a long-chain approximation. For a long worm-like chain, $B\approx2\ell_p L$ can be used in this regime. Inserting the exact finite worm-like second moment into a Gaussian does not make the Gaussian distribution exact for a short stiff rod.

## 6. The most probable radius is not the most probable vector [L10 17:18](https://www.youtube.com/watch?v=gANcXRitqzU&t=1038s)

For an isotropic vector density, a spherical shell of radius $r$ and thickness $dr$ has volume approximately $4\pi r^2dr$. Therefore the radial density is $p_r(r)=4\pi r^2P_{\mathrm{vec}}(r)$ for $r\geq0$. The extra factor is the Jacobian, the geometric conversion between coordinate measures. It counts how much endpoint-space volume is available at a given radius.

The vector density is maximal at $\mathbf R=\mathbf0$. The radial density vanishes at $r=0$ because a zero-radius shell has zero volume. For $r\gt0$, differentiate its logarithm: $d\ln p_r/dr=2/r-3r/B$. The maximum therefore occurs at $r_{\mathrm{mode}}=\sqrt{2B/3}$. Direct Gaussian integration also gives $\langle r\rangle=\sqrt{8B/(3\pi)}$ and $r_{\mathrm{rms}}=\sqrt B$. These are three distinct measures of typical size.

For $B=100$ nm², the mode is approximately 8.165 nm, the mean radius 9.213 nm, and the rms radius 10 nm. An endpoint-coordinate histogram centered at zero and a radial histogram centered away from zero are compatible observations of the same ensemble. Fig. 2 compares them in dimensionless variables. There is no need to infer two different preferred molecular structures.

![A signed coordinate density peaks at zero while the radius density for the same Gaussian chain peaks at0.816 times the root mean squared radius](../figures/03-coordinate-radial.svg)

The same Gaussian vector ensemble produces different scalar histograms under different coordinate measures. Left: one signed Cartesian coordinate divided by $\sqrt B$. Right: the nonnegative radius divided by $\sqrt B$. Both curves are separately normalized densities in their displayed dimensionless coordinate.

A claim that “a folded conformation is more probable” must specify whether it concerns an individual microscopic state, a vector endpoint neighborhood, or a radius bin. In an ideal freely jointed ensemble, allowed microscopic orientations can have equal weight even though many more of them lead to some coarse endpoint regions than to others. The density measures that multiplicity after microscopic coordinates have been removed.

## 7. Gaussian elasticity is a free-energy cost [L10 25:04](https://www.youtube.com/watch?v=gANcXRitqzU&t=1504s)

Define $F(\mathbf R)$ as the endpoint-constrained potential of mean force, up to an additive constant and with a fixed Cartesian reference measure. Its defining relation is $F(\mathbf R)=-k_BT\ln P_{\mathrm{vec}}(\mathbf R)+\text{constant}$. Comparing two fixed endpoint vectors cancels the measure-dependent normalization. For the Gaussian density,

$$F(\mathbf R)-F(\mathbf0)=\frac{3k_BT}{2B}R^2.$$

This is a coarse-grained free energy, not generally a change in microscopic internal energy. If allowed ideal-chain conformations have the same energy, extension can still reduce their number and therefore reduce entropy. The constraint cost is then $-T\Delta S$. Calling this an elastic “energy” is convenient only when the thermodynamic meaning is retained.

The external force needed to hold the constrained endpoint follows from the gradient: $\mathbf f_{\mathrm{hold}}=\nabla_{\mathbf R}F=(3k_BT/B)\mathbf R$. The chain's restoring force has the opposite sign. The effective harmonic spring constant is $K=3k_BT/B$, in newtons per meter. Larger ideal chains have larger $B$ and a smaller small-extension spring constant under these assumptions.

### A dimensional force check

At $T=300$ K, the exact SI Boltzmann constant gives $k_BT=4.141947$ pN nm. Its value is fixed in the [NIST constants record](https://physics.nist.gov/cgi-bin/cuu/Value?k). For $B=100$ nm², $K=0.12425841$ pN nm⁻¹. A constrained endpoint vector of magnitude 10 nm then requires 1.2425841 pN in the Gaussian model. This calculation is a teaching example; no chemical identity or experimental fit has been assumed.

Using the radial density instead gives a different potential, $F_r(r)=-k_BT\ln p_r(r)=3k_BTr^2/(2B)-2k_BT\ln r+\text{constant}$, where a reference length is implicit inside the logarithm. The additional term is geometric: it results from grouping all directions into shells. Its derivative must not be substituted without thought for a Cartesian holding force. A coordinate transformation changes the density and the associated reduced potential together.

The Gaussian spring is a low-to-moderate extension approximation for a sufficiently long ideal chain. It predicts an unbounded extension under increasing force, whereas an inextensible chain cannot exceed $L$. Nonlinear worm-like or freely jointed force–extension relations are needed near full extension, and actual bond stretching adds further physics. A fitted harmonic constant therefore does not certify the model at every force.

## 8. Numerically check limits, support, and normalization

The laboratory evaluates the worm-like formula using a series at small $L/\ell_p$ to avoid cancellation of nearly equal numbers. It compares a numerical double integral with the closed form, checks rod and coil limits, sums exact binomial masses over admissible endpoints, and integrates the Gaussian coordinate and radial densities. It also checks the thermal force example. No inference about a measured molecule is made.

```
import math


def wlc_size_ratio(length_over_persistence):
    x = length_over_persistence
    if x <= 0 or not math.isfinite(x):
        raise ValueError("positive finite ratio required")
    if x < 1e-3:
        return 1 - x / 3 + x**2 / 12 - x**3 / 60 + x**4 / 360
    return 2 * (x + math.expm1(-x)) / x**2


print(round(wlc_size_ratio(1), 6))
```

Output: `0.735759`. The function returns $\langle R^2\rangle/L^2$, not a distance. Its complete tested implementation is in [the semiflexible/Gaussian lab](../labs/semiflexible_gaussian.py). A simulation that happens to match $B$ has passed one check; the support and histogram tests deliberately probe other information.

## 9. What the two models capture and miss

The worm-like second moment captures a controlled transition from a locally stiff contour to a long ideal coil. The Gaussian distribution captures the central endpoint fluctuations of an appropriate long-chain regime. Their overlap is useful, but neither follows from the other solely by matching a second moment.

The local continuum model omits self-avoidance, sequence-dependent local bending, nonlocal charge interactions, and contour extensibility. The Gaussian additionally smooths a discrete distribution, removes parity, and assigns nonzero tails beyond a finite chain's reach. The potential of mean force captures entropic constraint costs in a stated coordinate measure; it does not identify every microscopic energetic mechanism. These boundaries determine which observable can be used to fit, validate, or reject each model.

## Exercises with worked solutions

### 1. Control the continuum limit

Why is the instruction “let segment length and angle both go to zero” insufficient to obtain a finite persistence length?

Solution

The correlation exponent is approximately $-a\theta^2/(2b)$. Its limit depends on the ratio $\theta^2/b$, not on the separate limits alone. Holding this ratio at $2/\ell_p$ gives finite persistence. If the ratio tends to zero, the correlation remains one over finite contour separations and the chain approaches a rod. Thus the scaling condition carries the physical content of the continuum limit.

### 2. Estimate a long-chain error

At $L/\ell_p=20$, estimate the fractional reduction of the exact second moment relative to $2\ell_p L$.

Solution

Divide the exact expression by $2\ell_p L$ to get $1-(1-e^{-x})/x$. At $x=20$, the exponential is negligible and the ratio is about 0.95. The leading long-chain expression is therefore about 5% above the exact value when the error is measured relative to that leading expression. If error is instead divided by the exact value, it is about 5.263%; naming the denominator matters.

### 3. Explain the binomial factor two

An even-step unit walk has exact central probability approximately 0.0796 at $m=100$. A normalized Gaussian density gives approximately 0.0399 at zero. Is the density incorrectly normalized?

Solution

No. The quantities have different measures. The allowed endpoints of the even-step walk are spaced by 2 length units, so the local mass is approximated by density times that spacing: $2bf(0)\approx0.07979$. The Gaussian integral is one. Its pointwise value is not a discrete event probability.

### 4. Locate the radial mode

Starting from the isotropic Gaussian vector density, derive its radial mode and explain why it differs from the maximum of the vector density.

Solution

Multiply by the shell volume factor: $p_r(r)\propto r^2e^{-3r^2/(2B)}$. Differentiate its logarithm to obtain $2/r-3r/B$. Setting the derivative to zero gives $r^2=2B/3$. The shell factor suppresses the zero-radius probability even though the vector density itself is greatest there. The two maxima concern different coordinate measures.

### 5. Is a Gaussian spring a bond-stretching law?

An ideal-chain microscopic model gives every allowed conformation the same energy. Explain how it can nevertheless have a nonzero holding force at a constrained endpoint.

Solution

The endpoint constraint selects a subset of conformations. Its statistical weight changes with the endpoint vector, so the entropy changes even when microscopic internal energy does not. The resulting free-energy difference is $3k_BTR^2/(2B)$ in the Gaussian limit. Differentiating that free energy gives the holding force. The mechanism is a loss of conformational multiplicity, not a required elongation of each chemical bond.

### 6. Test an invalid model transfer

A short worm-like chain has $\langle R^2\rangle\approx L^2$. A researcher inserts this value into a Gaussian endpoint distribution. What observable immediately exposes a limitation?

Solution

The true locally inextensible chain satisfies $R\leq L$ in every realization. The Gaussian assigns positive probability to $R\gt L$ regardless of its fitted second moment. A histogram near the support boundary or a high-force experiment therefore distinguishes the models. Matching one moment did not preserve finite extensibility or the nearly rod-like orientation geometry.

[Course reader](../index.html) · [Markdown](03-semiflexible-gaussian.md) · [Coverage/correction ledger](../source-map.html#module-03) · [QA](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/QA.md)

Lectures 7–10 were read sequentially. Correct continuum scaling, density measures/parity, limit conditions, and free-energy interpretation were checked explicitly. No full audiovisual or independent specialist review is claimed.