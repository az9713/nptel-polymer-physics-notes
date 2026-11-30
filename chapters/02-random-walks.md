# Random walks and local directional correlations

The ideal-chain exponent survives local stiffness because a summable directional memory contributes a finite factor, not an extra power of chain length.

## Which chain model should determine a bridge length?

A designer needs a flexible molecular linker to span a fluctuating separation. A freely jointed model predicts a root-mean-square size of ten segment lengths. A model that forbids immediate reversal predicts a larger value, although both use one hundred segments. Is one model wrong, or do the two models preserve different microscopic constraints?

Keep the same observable throughout: the squared endpoint separation of a chain. The task is to separate three statements that are easily conflated: the ensemble has no preferred direction; the chain has a nonzero typical size; and that size follows a particular large-chain scaling law. Their assumptions are different.

**Contents**

* [What is averaged?](#averaging)
* [The freely jointed chain](#fjc)
* [Lattice walks and directional bias](#lattice)
* [Non-reversal creates local memory](#memory)
* [Fixed angles and finite-chain corrections](#frc)
* [Kuhn and persistence lengths](#kuhn)
* [Numerical laboratory](#lab)
* [Worked exercises](#exercises)

## 1. An ensemble average is a specified probability operation [L4 01:47](https://www.youtube.com/watch?v=Usz8zP2I0R4&t=107s)

Let $\Gamma$ be a chain conformation and $P(\Gamma)$ its equilibrium probability. The ensemble average of an observable $A$ is $\langle A\rangle=\sum_\Gamma P(\Gamma)A(\Gamma)$, with a corresponding integral for continuous coordinates. This definition supplies a target quantity before any experiment or simulation is chosen to estimate it.

A time average follows one chain for an observation duration $\mathcal T\gt0$, measured in seconds: $\overline A_{\mathcal T}=\mathcal T^{-1}\int_0^{\mathcal T}A[\Gamma(t)]\,dt$. A population average measures several chains at one time. These procedures are not interchangeable merely because there are many atoms or the specimen is large. Population sampling must represent the intended ensemble; a time trajectory must explore it adequately.

Ergodicity concerns the relation between long-time behavior and an invariant ensemble, subject to the conditions of the dynamical system and observable. It is not a theorem that every large polymer sample equilibrates during an experiment. Birkhoff's [original ergodic-theorem paper](https://doi.org/10.1073/pnas.17.2.656) makes mathematical hypotheses and almost-everywhere statements; neither its existence theorem nor the word “ergodic” supplies a practical mixing time for an arbitrary polymer.

For the linker, repeated camera frames can remain strongly correlated if the chain relaxes slowly. A thousand frames then do not provide a thousand independent conformations. Likewise, many chains in a concentrated sample may interact. The calculation below concerns an explicitly defined model ensemble; later dynamics will determine how an experiment samples it. That division prevents a correct equilibrium formula from being mistaken for an observation-time guarantee.

## 2. The freely jointed chain exposes the decisive cross terms [L4 09:26](https://www.youtube.com/watch?v=Usz8zP2I0R4&t=566s)

Represent a chain by $m$ segments, where $m$ is a positive integer. Segment $i$ has vector $\mathbf b_i$ in three-dimensional Euclidean space, with fixed length $|\mathbf b_i|=b\gt0$, measured in meters. There are $m+1$ nodes. Choose the initial node as the origin. The endpoint vector is then $\mathbf R=\sum_{i=1}^{m}\mathbf b_i$. The freely jointed chain assumes that each segment direction is independently and uniformly distributed on the unit sphere. The model includes no nonlocal exclusion or bending energy. This idealization agrees with the [IUPAC freely jointed-chain definition](https://goldbook.iupac.org/terms/view/F02517).

Uniform orientation implies $\langle\mathbf b_i\rangle=\mathbf0$: every direction has an equally weighted opposite. By linearity of averaging, $\langle\mathbf R\rangle=\sum_i\langle\mathbf b_i\rangle=\mathbf0$. This result expresses the lack of a preferred direction. It is not the mean of the scalar distance $R=|\mathbf R|$, which is nonnegative and is usually positive.

To compute size, square the vector sum before averaging. Independent dummy indices are essential because squaring a sum creates cross terms:

$$\langle R^2\rangle=\sum_{i=1}^{m}\sum_{j=1}^{m}\langle\mathbf b_i\cdot\mathbf b_j\rangle.$$

When $i=j$, the dot product is exactly $b^2$. When $i\ne j$, independence gives $\langle\mathbf b_i\cdot\mathbf b_j\rangle=\langle\mathbf b_i\rangle\cdot\langle\mathbf b_j\rangle=0$. The second equality uses zero mean as well as independence. Only the $m$ diagonal terms survive, giving

$$\boxed{\langle R^2\rangle=mb^2,\qquad R_{\mathrm{rms}}\equiv\sqrt{\langle R^2\rangle}=b\sqrt m.}$$

The root-mean-square size, abbreviated rms, grows like the square root of the number of segments; the contour length of this model is $L=mb$. Thus $R_{\mathrm{rms}}/L=1/\sqrt m$. Increasing a flexible ideal chain's contour length spreads it over a larger region, but its typical endpoint separation becomes a smaller fraction of the contour. For $m=100$, the rms size is $10b$ while the contour length is $100b$.

The segment is an effective model element. It need not be one monomer or one chemical bond. A relation between segment count and molar mass requires a specified mapping. If one segment represents a fixed number of repeat units over a series of chain lengths, then $m$ is proportional to the degree of polymerization and the same proportionality holds for $\langle R^2\rangle$. Changing that mapping midway through a comparison invalidates the inference.

## 3. Different walks can share a moment without sharing a distribution [L4 22:22](https://www.youtube.com/watch?v=Usz8zP2I0R4&t=1342s) [L5 02:37](https://www.youtube.com/watch?v=rwej2Ci3LR8&t=157s)

In a one-dimensional unbiased walk, each step is $+b$ or $-b$ with probability one half, independently of previous choices. Its mean displacement vanishes and its mean-squared displacement is $mb^2$ by the same cross-term calculation. For a two-dimensional square lattice, the four steps are $\pm b\mathbf e_x$ and $\pm b\mathbf e_y$, each with probability one quarter; $\mathbf e_x$ and $\mathbf e_y$ are orthogonal unit vectors. A three-dimensional cubic lattice adds the two $z$ directions. Independence, equal step length, and zero mean again yield the same scalar second moment.

Let $d$ be the spatial dimension and $z$ the coordination number, the number of allowed neighboring directions at a lattice site. For a hypercubic lattice, $z=2d$. These quantities must not share a symbol: a square lattice has $d=2$ and $z=4$, not four spatial dimensions. Other lattice geometries can have different coordination at the same dimension.

Matching $\langle R^2\rangle$ does not match every observable. The one-dimensional endpoint is confined to a line, while a three-dimensional chain explores a volume. Even for independent steps, the component variance in an isotropic $d$-dimensional model is $mb^2/d$, because the sum over the $d$ orthogonal component variances equals $mb^2$. A bridge geometry sensitive to direction or a scattering measurement sensitive to the full distribution can distinguish models with the same scalar rms size.

### Independent steps need not give ideal second-moment scaling

Let the one-dimensional right-step probability be $p$, with $0\leq p\leq1$. One step has mean $\mu=b(2p-1)$ and variance $b^2-\mu^2$. Independence makes the total mean $m\mu$ and total variance $m(b^2-\mu^2)$. Since second moment equals variance plus squared mean,

$$\langle R^2\rangle=m(b^2-\mu^2)+m^2\mu^2.$$

For $p=0.6$ and $m=100$, this is $96b^2+400b^2=496b^2$, rather than $100b^2$. A directional bias adds a quadratic drift contribution. The centered fluctuations still grow linearly. This is why assumptions about a field, applied tension, or preferential direction belong beside an ideal-chain formula.

## 4. Forbidding one reversal creates a Markov memory [L5 10:23](https://www.youtube.com/watch?v=rwej2Ci3LR8&t=623s)

Now use a symmetric lattice with $z\gt2$ allowed directions, but forbid the next step from being exactly opposite the current step. All other $z-1$ choices have equal conditional probability. A Markov rule specifies the next-step distribution from the current state, here the current segment direction. The first direction is chosen from an inversion-symmetric distribution so that the whole chain still has zero preferred orientation.

For a fixed current vector $\mathbf b_i$, the sum of all $z$ candidate vectors is zero by inversion symmetry. The excluded vector is $-\mathbf b_i$, so the sum of the remaining candidates is $\mathbf b_i$. Divide by their number to get

$$\mathbb E[\mathbf b_{i+1}\mid\mathbf b_i]=\frac{\mathbf b_i}{z-1}.$$

Here $\mathbb E[\cdot\mid\mathbf b_i]$ means an average over the next step while holding the current one fixed. Define $c=1/(z-1)$. Repeated conditional averaging gives $\mathbb E[\mathbf b_{i+q}\mid\mathbf b_i]=c^q\mathbf b_i$ for integer contour separation $q\geq0$. Taking a dot product with $\mathbf b_i$ and averaging the initial direction yields the correlation

$$\langle\mathbf b_i\cdot\mathbf b_{i+q}\rangle=b^2c^q.$$

This is the hinge of the calculation. A local restriction creates nonzero correlations between different steps, but their magnitude decreases geometrically with contour separation when $|c|\lt1$. A loop remains possible: four steps $+x,+y,-x,-y$ return to the initial node without an immediate reversal. Non-reversal is therefore much weaker than self-avoidance, which excludes revisiting occupied regions according to a specified rule. It does not model a finite atomic volume.

For a square lattice, $c=1/3$; for a cubic lattice, $c=1/5$. At $z=2$, the rule leaves only the forward direction. Every chain is straight after its first orientation is selected, and $R^2=m^2b^2$. The apparent divergence of a long-chain coefficient at $z=2$ marks a change of regime. It must not be hidden by substituting into a formula derived for $z\gt2$.

## 5. Fixed-angle chains lead to the same correlation sum [L6 06:45](https://www.youtube.com/watch?v=lAC7yMBixWQ&t=405s)

A freely rotating chain fixes the angle $\theta$ between consecutive forward segment vectors and permits uniform azimuthal rotation around the current vector. Segment lengths remain $b$. Thus $\mathbf b_{i+1}$ lies on a cone around $\mathbf b_i$. Perpendicular components cancel under azimuthal averaging, while the component along the current direction equals $b\cos\theta$. Consequently, $\mathbb E[\mathbf b_{i+1}\mid\mathbf b_i]=c\mathbf b_i$, now with $c=\cos\theta$.

The angle convention matters. The chemical interior angle at an atom is the angle between the incoming vector reversed and the outgoing vector. It equals $\pi-\theta$ in this convention. Using the chemical angle directly in $c=\cos\theta$ would reverse the sign of the correlation. A freely rotating model also permits a continuous torsion angle and therefore differs from the hindered three-state dihedral example in Module 1.

The conditional-averaging argument gives the same $b^2c^q$ correlation as before. For a chain of $m$ segments, there are $m-q$ pairs at separation $q$ in each orientation of the double sum. Separating the diagonal terms therefore gives the exact finite-chain expression

$$\langle R^2\rangle=b^2\left[m+2\sum_{q=1}^{m-1}(m-q)c^q\right].$$

The factor $m-q$ is not optional bookkeeping. Near a chain end there are fewer partner segments at a given separation. Extending every correlation sum to infinity ignores this finite-size correction. To evaluate it, use $\sum_{q=1}^{m-1}c^q=(c-c^m)/(1-c)$ and obtain the weighted sum by differentiating this finite geometric series and multiplying by $c$. Substitution and collection of terms gives, for $c\ne1$,

$$\boxed{\langle R^2\rangle=b^2\left[m\frac{1+c}{1-c}-\frac{2c(1-c^m)}{(1-c)^2}\right].}$$

For fixed $|c|\lt1$ and sufficiently large $m$, the second term remains bounded while the first grows with $m$. Define the long-chain characteristic ratio $C_\infty=(1+c)/(1-c)$. Then $\langle R^2\rangle\sim mb^2C_\infty$, where the symbol $\sim$ means that the ratio of the two sides tends to one in this limit. Local stiffness changes the coefficient. The ideal exponent remains one for mean-squared size.

### The finite chain is sometimes far from its asymptote

For a square-lattice non-reversing chain with $m=100$, $c=1/3$ gives $C_\infty=2$. The exact dimensionless second moment is $\langle R^2\rangle/b^2\approx198.5$, close to the asymptotic value 200. The rms size is about $14.09b$, compared with $10b$ for an independently jointed chain. Both can be correct descriptions of their own ensembles.

For $c=0.9$ and $m=10$, the exact value is approximately $72.7621b^2$, while the asymptote predicts $190b^2$. That asymptote even exceeds the absolute geometric upper bound $m^2b^2=100b^2$ at this chain length. A long-chain expression used outside its limit can violate a bound that the exact model respects. Fig. 1 shows the crossover. For positive $c$ near one, $m(1-c)\gg1$ is a useful diagnostic for suppressing relative endpoint corrections.

![Exact mean squared size divided by segment count approaches different constant asymptotes for independent and correlated chains](../figures/02-correlation-crossover.svg)

Computed exact finite-chain second moments divided by $mb^2$. Stronger directional memory delays the long-chain limit. Horizontal dashed lines show the asymptotic characteristic ratios; they are limits, not finite-chain predictions.

Several checks anchor the formula. With $m=1$ it gives $b^2$ for any allowed $c$. With $c=0$ it recovers the freely jointed result. Taking $c\to1$ at fixed $m$ in the finite sum gives $m^2b^2$, the straight-rod limit. Taking $m\to\infty$ first instead produces the characteristic-ratio divergence. The order of limits carries physical information.

More generally, let the dimensionless stationary correlation be $C_q=\langle\mathbf b_i\cdot\mathbf b_{i+q}\rangle/b^2$, with $C_0=1$. If the sum of $q|C_q|$ is finite, the pair-count expression becomes $\langle R^2\rangle=mb^2[1+2\sum_{q=1}^{\infty}C_q]+O(1)$. The notation $O(1)$ denotes a contribution bounded as $m$ grows. Ordinary ideal scaling also requires the bracketed coefficient to be positive. This is a precise reason that many different local rules can share one exponent; it is not a claim that all conceivable short-memory models must have the same size.

## 6. A Kuhn length preserves two quantities [L6 14:30](https://www.youtube.com/watch?v=lAC7yMBixWQ&t=870s) [L6 23:52](https://www.youtube.com/watch?v=lAC7yMBixWQ&t=1432s)

Writing $\langle R^2\rangle\approx m b_{\mathrm{eff}}^2$ with $b_{\mathrm{eff}}=b\sqrt{C_\infty}$ matches the long-chain second moment at fixed segment count. It does not preserve the original contour length $L=mb$, because $mb_{\mathrm{eff}}$ generally differs from $L$. Calling that effective step automatically a Kuhn length conflates two matching procedures.

An equivalent freely jointed Kuhn representation matches a specified contour length $L$ and mean-squared size using segment length $b_K$ and segment count $n_K$. By definition, $n_Kb_K=L$ and $n_Kb_K^2=\langle R^2\rangle$. Divide the second relation by the first to get

$$b_K=\frac{\langle R^2\rangle}{L},\qquad n_K=\frac{L^2}{\langle R^2\rangle}.$$

For the long correlated chain with $L=mb$, this gives $b_K\approx bC_\infty$ and $n_K\approx m/C_\infty$. For $c=1/3$, the equivalent long-chain Kuhn length is $2b$, not $\sqrt2b$. Changing resolution changes both the count and length if these two targets are to remain matched. It does not physically change a molecule's stiffness merely because a different drawing uses fewer segments.

Kuhn's [1934 original statistical treatment](https://doi.org/10.1007/BF01451681) connects chain geometry with the freedom of internal orientations. Modern use of an equivalent segment should retain the intended observable and matching conditions. The Kuhn chain does not reproduce every short-scale feature or the entire force–extension curve of a fixed-angle chemical backbone. In particular, the contour traced along successive bonds is not automatically its maximum endpoint projection when bond angles remain constrained.

A persistence length quantifies directional memory, but discrete conventions need care. For the positive discrete correlation $C_q=c^q$, an exponential decay distance along the contour is $\xi_{\mathrm{corr}}=-b/\ln c$. The average infinite-chain projection onto the initial tangent, counting the first segment, is instead $b\sum_{q=0}^{\infty}c^q=b/(1-c)$. These are distinct finite-step quantities. The [IUPAC projection-based definition](https://goldbook.iupac.org/terms/view/P04515) makes the relevant observable explicit.

In a continuum worm-like chain with unit tangent $\mathbf u(s)$ at contour coordinate $s$ in meters, assume $\langle\mathbf u(0)\cdot\mathbf u(s)\rangle=e^{-s/\ell_p}$, defining the persistence length $\ell_p$. The projection integral is $\int_0^{\infty}e^{-s/\ell_p}ds=\ell_p$. For a long chain, the double contour integral for size supplies $b_K=2\int_0^{\infty}\langle\mathbf u(0)\cdot\mathbf u(s)\rangle ds=2\ell_p$. The familiar factor two belongs to this continuum long-chain model. It is not a universal identity for every freely jointed or discrete angular convention.

The original [Kratky–Porod scattering paper](https://doi.org/10.1002/recl.19490681203) distinguished statistical chain-element and persistence measures and related stiffness to changes in scattering regime. That research connection is operational: a stiffness parameter should constrain a measurable scale dependence, not merely rename an adjustable step. The next module will derive the finite contour-length worm-like result and show its rod-to-coil crossover.

## 7. Check the finite expression against an independent sum

The function below computes the exact finite pair sum for a chain with $C_q=c^q$. Inputs are a positive integer segment count and a dimensionless correlation parameter between minus one and one. Its output is $\langle R^2\rangle/b^2$, so it has no units. It does not include excluded volume or a dynamic time step. The explicit sum also avoids numerical cancellation in the closed expression when $c$ is extremely close to one.

```
def second_moment(segments, correlation):
    if not isinstance(segments, int) or segments < 1:
        raise ValueError("positive integer segment count required")
    if not -1 <= correlation <= 1:
        raise ValueError("correlation must lie in [-1, 1]")
    return segments + 2 * sum(
        (segments - q) * correlation**q
        for q in range(1, segments)
    )


print(round(second_moment(100, 1 / 3), 6))
```

Output: `198.5`. The [complete laboratory](../labs/random_walks.py) independently compares the finite sum and closed form, checks the freely jointed, single-link, rod, and alternating limits, and simulates non-reversing square-lattice chains. Simulation estimates are compared using their measured sampling uncertainty rather than asserted to equal an analytical number exactly.

## 8. What the local-memory model captures and misses

The model explains why different local angular restrictions can preserve ideal large-chain scaling while changing its coefficient and crossover. It distinguishes contour distance from spatial separation and shows why independence, zero directional mean, and finite correlation memory are separate assumptions.

It permits distant segments to overlap and does not enforce a finite occupied volume, knots, electrostatic interactions, solvent-mediated attraction, or chemical torsional barriers. A non-reversing lattice loop remains possible. A measured ideal exponent over one range does not establish that those neglected mechanisms are absent. It establishes that this observable is compatible with a particular effective regime over the measured range.

## Exercises with worked solutions

### 1. Which zero does isotropy establish?

A student observes $\langle\mathbf R\rangle=\mathbf0$ and concludes that both $\langle R\rangle$ and $\langle R^2\rangle$ vanish. Construct a counterexample.

Solution

Take one segment of length $b$ with uniformly distributed orientation. Opposite directions cancel, so the mean vector is zero. Every realization nevertheless has $R=b$ and $R^2=b^2$. Hence the scalar mean is $b$ and the second moment is $b^2$. Symmetry determines a vector mean; it does not collapse the distribution onto zero.

### 2. Derive the square-lattice non-reversal coefficient

Find the conditional directional mean, correlation, and long-chain characteristic ratio when immediate reversal is forbidden on a square lattice.

Solution

There are four candidate directions and three allowed next steps. Their vector sum equals the current vector because the excluded opposite cancels it in the full zero sum. Thus the conditional mean is $\mathbf b_i/3$ and $c=1/3$. Repeated conditioning gives $b^2(1/3)^q$ at contour separation $q$. The characteristic ratio is $(1+1/3)/(1-1/3)=2$. The finite-chain second moment is $b^2[2m-\tfrac32(1-3^{-m})]$, not exactly $2mb^2$.

### 3. Diagnose an illegal asymptotic prediction

For $m=10$ and $c=0.9$, the long-chain formula gives $190b^2$. Explain why it cannot describe this finite chain without evaluating the exact expression.

Solution

The triangle inequality gives $R\leq\sum_i|\mathbf b_i|=10b$ in every realization, hence $\langle R^2\rangle\leq100b^2$. The proposed 190 value violates this deterministic bound. The long-chain approximation has been used before directional memory has decayed sufficiently along the available contour. Evaluating the exact finite sum gives approximately 72.7621, consistent with the bound.

### 4. Match a Kuhn chain correctly

A long correlated chain has $m=1000$, segment length $b=0.5$ nm, and $c=1/3$. Find the matched Kuhn length and segment count at leading order. Explain what goes wrong if only $b$ is replaced by $b\sqrt2$.

Solution

The chosen contour length is $L=500$ nm, while $\langle R^2\rangle\approx1000(0.5)^2(2)=500$ nm². Therefore $b_K=\langle R^2\rangle/L=1$ nm and $n_K=L/b_K=500$. Replacing $b$ by $b\sqrt2$ at fixed count 1000 reproduces 500 nm² but changes the model contour to about 707.1 nm. It matches one moment and loses the second constraint.

### 5. Separate local non-reversal from self-avoidance

Give a four-step path on the square lattice that never immediately reverses yet returns to its start. What property does this disprove?

Solution

The steps $+x,+y,-x,-y$ trace a square. Each next direction differs from the immediate opposite, but the endpoint coincides with the starting node after four steps. Thus the local rule does not guarantee globally distinct visited sites. It cannot by itself represent an excluded-volume self-avoiding chain.

### 6. Examine the alternating limit

Use the finite sum at $c=-1$ to describe a chain that alternates exactly between a direction and its opposite. Does the usual positive ideal prefactor survive?

Solution

Opposite adjacent vectors cancel pairwise. If $m$ is even, $\mathbf R=\mathbf0$; if $m$ is odd, one segment remains and $R^2=b^2$. The second moment remains bounded rather than growing with a positive multiple of $m$. The correlation does not decay in this limit, so the hypotheses behind the ordinary long-chain geometric asymptote fail. This boundary case tests the domain of the derivation rather than contradicting it.

[Course reader](../index.html) · [Markdown](02-random-walks.md) · [Source and correction ledger](../source-map.html#module-02) · [QA](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/QA.md)

Lectures 4–6 were read sequentially. Finite-chain corrections, biased-walk counterexample, precise Kuhn matching, and numerical experiments are teaching extensions. Caption review and assistant self-review do not constitute full audiovisual or independent specialist review. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review.