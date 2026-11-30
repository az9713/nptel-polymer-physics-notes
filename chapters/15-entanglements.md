# Entanglements, tubes and reptation

Uncrossable chains can have familiar equilibrium sizes and radically different relaxation times. The tube describes a transient constraint, not a permanent chemical bond.

## Why does a longer melt become so much harder to flow?

At fixed segment density, the free-draining Rouse model predicts viscosity proportional to chain length. Many sufficiently long linear-chain melts rise much more steeply. Merely weakening a spring or adding more solvent drag does not represent the missing topology: one chain cannot pass freely through another. We first finish the linear-response calculation, then construct the tube's restricted motion and test its memory mathematically.

**Contents**

* [Rouse memory and viscosity](#memory)
* [What entanglement changes](#topology)
* [Temporary networks and slip links](#temporary)
* [Primitive paths and scale relations](#primitive)
* [Curvilinear diffusion and tube survival](#reptation)
* [Fluctuations, moving constraints and branches](#corrections)
* [Reproducible checks](#lab)
* [Worked exercises](#exercises)

## 1. Finish the mode solution before changing the model [L54 02:13](https://www.youtube.com/watch?v=7lckKO6QG9A&t=133s)

The weak-shear mode equation from the previous module is $\dot A_{p,xy}+A_{p,xy}/\lambda_p=\dot\gamma(t)$, with stress relaxation time $\lambda_p=\tau_p/2$ and vector relaxation time $\tau_p$. Starting from an equilibrium past, its integrating factor gives $A_{p,xy}(t)=\int_{-\infty}^t e^{-(t-s)/\lambda_p}\dot\gamma(s)\,ds$. Summing each internal mode's stress yields a causal memory relation:

$$\boxed{\sigma_{xy}^{\mathrm{poly}}(t)=\int_{-\infty}^tG_R(t-s)\dot\gamma(s)\,ds,\qquad G_R(u)=n_ck_BT\sum_{p=1}^{B-1}e^{-u/\lambda_p},\quad u\ge0.}$$

$n_c$ counts chains per volume and a finite chain has $B$ beads and $B-1$ internal modes. $G_R$ has Pa units. The translation mode does not enter spring stress. A small ideal step shear $\gamma_0$ gives $\sigma(t)=\gamma_0G_R(t)$; constant slow shear gives polymer zero-shear viscosity $\eta_{p,0}=\int_0^\infty G_R(u)du=n_ck_BT\sum_p\lambda_p$, in Pa s. The Newtonian solvent adds $\eta_s$ separately.

For the exact finite path-chain spring constant $k=3k_BT/b^2$ and bead drag $\zeta$, $\lambda_p=\zeta/[2k\kappa_p]$ with $\kappa_p=4\sin^2[p\pi/(2B)]$. The reciprocal sum is $\sum_{p=1}^{B-1}\kappa_p^{-1}=(B^2-1)/6$, checked independently in the lab. Consequently

$$\eta_{p,0}=\frac{n_c\zeta b^2(B^2-1)}{36}=\frac{c_b\zeta b^2}{36}\left(B-\frac1B\right),\qquad c_b=Bn_c.$$

The familiar $c\zeta Nb^2/36$ is its large-chain approximation with a consistent segment/bead convention. At fixed bead density and local friction, viscosity grows linearly with $B$. Holding chain density fixed instead would change the scaling because it also increases total polymer concentration. The continuum $\lambda_p\simeq\lambda_1/p^2$ gives a Rouse intermediate-time $G\propto t^{-1/2}$ between microscopic and longest internal times; the finite cutoff prevents an unphysical instantaneous infinite modulus.

## 2. Overlap, uncrossability and entanglement are different statements [L54 08:01](https://www.youtube.com/watch?v=7lckKO6QG9A&t=481s)

Static coarse-grained random walks can revisit spatial regions; that mathematical convenience is not a dynamical rule allowing two material chains to pass through one another. Uncrossability restricts trajectories through configuration space. In the noodle or cable analogy, sideways extraction encounters surrounding contours while motion along an existing route can release an end. The analogy identifies the constraint but does not supply a friction coefficient or prove a constitutive law.

Coil overlap occurs near $c^*\sim N/R^3\sim N^{1-3\nu}$ when concentration counts segments. For an ideal coil this scales as $N^{-1/2}$, and for a good-solvent coil with $\nu\simeq0.588$ as approximately $N^{-0.764}$. A chain-number concentration would carry a different power. Overlap does not automatically mean a strongly entangled solution: semidilute unentangled regimes exist. Entanglement also depends on chain length, concentration, stiffness and architecture. Lowering imposed shear rate does not remove topological constraints; it moves an entangled sample toward its linear-response regime.

In a dense flexible linear-chain melt, screened excluded volume can leave chain dimensions approximately Gaussian while uncrossability strongly slows relaxation and self-diffusion. Self-diffusion measured at equilibrium is a *dynamical* property, so calling it equilibrium does not make it insensitive to entanglements. Conversely, topology can also affect static properties in constrained architectures such as rings. The source's broad comparison between equilibrium and flow is useful motivation, but the controlled distinction here is static distribution versus accessible trajectories and relaxation.

Rouse behavior is valuable for unentangled melts and screened free-draining scales. Very dilute solutions often require hydrodynamic interactions and Zimm behavior even without entanglement. These are two separate corrections. The empirical rise of zero-shear viscosity with molecular weight $M$, often summarized as $\eta_0\sim M^{3.4}$, is a finite-range observation for certain entangled linear polymers under specified conditions; the simplest asymptotic reptation scaling is $M^3$. Neither exponent is a universal law for every solution, molecular weight, branch architecture or temperature.

## 3. Three pictures encode transient constraints [L54 19:19](https://www.youtube.com/watch?v=7lckKO6QG9A&t=1159s)

A temporary-network or pseudo-network model treats constraints as junctions created and destroyed with finite lifetimes. In a scalar teaching example, $\dot n=k_{\mathrm{birth}}-n/\tau_j$ has stationary count $n_*=k_{\mathrm{birth}}\tau_j$. A population present at time zero survives as $n_*e^{-t/\tau_j}$. New junctions can replace the lost population without remembering its old strain, so constant total count does not imply permanent elastic stress. If newborn strands are stress free and old strands deform affinely until independent exponential death, a small step strain gives $G(t)=G_0e^{-t/\tau_j}$. This model's explicit assumptions are stronger than the visual analogy.

A slip-link model represents constraints by virtual rings through which contour can slide, preserving some transverse restrictions while permitting contour redistribution. Its state includes link locations, contour lengths between links and rules for creation, sliding and loss. Rings are bookkeeping devices, not literal molecular rings or chemical cross-links at every crossing in a drawing. Many such models use pairwise constraints and must preserve their own force and detailed-balance rules.

The tube picture replaces the surrounding-chain constraints by a confining region around a coarse-grained primitive path. Segments can fluctuate locally inside it; long-scale transverse escape is restricted until ends renew the occupied path or the surrounding constraints move. Reptation is curvilinear motion along the tube, not a rule forbidding every local transverse fluctuation. These three approaches share physical motivation but are not mathematically identical models with interchangeable parameters.

## 4. A primitive path retains topology while removing local wiggles [L55 08:49](https://www.youtube.com/watch?v=8g-85sgmncY&t=529s)

A primitive path is a shortened path between fixed chain ends subject to the relevant uncrossability constraints. It is not the unconstrained Euclidean straight line between the ends: such a line could cross neighboring chains. Operational algorithms and their treatment of intrachain versus interchain constraints matter. At short times a primitive path omits fluctuations within the tube; at longer scales it characterizes the constrained route and its renewal.

Let $L$ be primitive-path contour length, $a$ its effective random-walk step length and $Z=L/a\gg1$ the effective number of steps. Approximate the path as Gaussian on scales beyond $a$. For contour arclength $s$, $\langle|r(s)-r(s')|^2\rangle\simeq a|s-s'|$ when $|s-s'|\gg a$, so $\langle R^2\rangle\simeq aL$. Matching the underlying ideal-chain span $Nb^2$ gives

$$\boxed{L\simeq\frac{Nb^2}{a},\qquad Z\simeq\frac{Nb^2}{a^2}\equiv\frac{N}{N_e},\qquad a^2\simeq N_eb^2.}$$

$Nb$ is the molecular contour length and generally differs from $L$; matching spans does not equate contours. The equality is at the level of the declared coarse-grained second moments. With molecular weight $M=Nm_K$, one writes $Z=M/M_e$ under a consistent Kuhn-step mass $m_K$ and entanglement convention. The parameter $a$ is often associated with tube diameter up to convention-dependent factors; do not identify every geometric and rheological length exactly.

[Everaers's primary analysis, submitted in 2011](https://arxiv.org/abs/1111.4895), explicitly distinguishes topological and rheological entanglement lengths obtained by different primitive-path protocols. Its abstract discusses a factor-of-two relation in a particular loosely entangled analogy, rather than a universal conversion for every architecture. Thus a count of kinks, a rheological plateau estimate and a fitted tube parameter require their definitions before comparison.

## 5. Restricted motion produces a cubic terminal-time scale [L55 11:02](https://www.youtube.com/watch?v=8g-85sgmncY&t=662s)

In the simplest fixed-tube model, hold $L$ constant, let the primitive chain slide along its contour with diffusivity $D_c$, and ignore constraint release and contour-length fluctuations. If local frictions add, a curvilinear coordinate has $D_c\sim k_BT/(N\zeta)$. This has length-squared per time units but is not the chain center-of-mass spatial diffusion coefficient. Renewing a path of length $L$ takes a time of order $L^2/D_c$; defining the longest absorbing-diffusion time as $\tau_d=L^2/(\pi^2D_c)$ gives at fixed $N_e,b,\zeta,T$, with Rouse longest time $\tau_R\sim\zeta b^2N^2/(k_BT)$, end-to-end span $R\simeq bN^{1/2}$ and center-of-mass spatial diffusivity $D_{\mathrm{cm}}$,

$$\tau_d\sim\frac{\zeta b^2N^3}{k_BTN_e},\qquad \frac{\tau_d}{\tau_R}\sim\frac{N}{N_e}=Z,\qquad D_{\mathrm{cm}}\sim\frac{R^2}{\tau_d}\sim\frac{k_BTN_e}{\zeta N^2}. $$

These are scaling relations; the numerical prefactors depend on how curvilinear displacement and relaxation times are defined. The Rouse longest time scales as $N^2$ and the reptation terminal time as $N^3$. Diffusion changes from $N^{-1}$ to $N^{-2}$ in these idealized regimes. This demonstrates explicitly why topology affects equilibrium dynamical measurements as well as driven flow.

A useful independently solvable teaching extension models survival of the *initial tube memory* by diffusion on an interval. Let $q(s,t)$ satisfy $\partial_tq=D_c\partial_s^2q$, $q(0,t)=q(L,t)=0$ and initially $q=1$ inside. The absorbing ends represent loss of old memory, not destruction of polymer mass. Expanding the initial constant in sine modes and averaging over $s$ gives

$$\boxed{\mu(t)=\frac1L\int_0^Lq(s,t)ds=\frac8{\pi^2}\sum_{p=1,3,5,\ldots}\frac1{p^2}e^{-p^2t/\tau_d}.}$$

Only odd sine modes have nonzero initial coefficients and spatial averages. At zero time $\sum_{p\ \mathrm{odd}}p^{-2}=\pi^2/8$, so $\mu(0)=1$. At long times it approaches $(8/\pi^2)e^{-t/\tau_d}$, whose amplitude is less than one. Within this ideal survival-based stress model, $G(t)=G_N\mu(t)$ after faster local processes, and

$$\eta_0^{\mathrm{tube}}=G_N\int_0^\infty\mu(t)dt=\frac{\pi^2}{12}G_N\tau_d.$$

The integral uses $\sum_{p\ \mathrm{odd}}p^{-4}=\pi^4/96$. An independent first-passage check solves $D_cT''=-1$ with absorbing endpoints: $T(s)=s(L-s)/(2D_c)$; uniform averaging gives $L^2/(12D_c)=\pi^2\tau_d/12$. At fixed melt density and chemistry the plateau $G_N$ is roughly independent of large $N$, while $\tau_d$ grows cubically. This produces the ideal cubic viscosity, rather than deriving an exact exponent 3.4 from the model.

![Computed old-tube survival versus its longest exponential and illustrative viscosity slopes one, three and three point four.](../figures/15-tube-memory.svg)

Left: the independently solved absorbing-interval memory model and its late-time approximation. Right: scaling curves matched at an arbitrary reference length; the dashed 3.4 slope is an empirical comparison, not data or an exact tube-theory exponent.

## 6. Moving constraints, length fluctuations and branches alter the simple tube [L55 21:24](https://www.youtube.com/watch?v=8g-85sgmncY&t=1284s)

Surrounding chains also move, so the confining tube can lose constraints through their relaxation: constraint release. The primitive contour can retract and fluctuate, shortening the distance needed to erase old end memory: contour-length fluctuations. Longitudinal modes can relax tension before complete tube renewal. These processes change the spectrum and apparent molecular-weight slopes over experimentally accessible chain lengths.

The source outlines a free-energy treatment for fluctuating primitive length without a full derivation. A declared local harmonic illustration is $\mathcal A(L)=\mathcal A(L_*)+k_L(L-L_*)^2/2$ around a stable equilibrium $L_*$. Then $\langle(\Delta L)^2\rangle=k_BT/k_L$ if the harmonic distribution is untruncated and its width is small compared with $L_*$. Here $k_L$ has force-per-length units; the restoring tension is $\partial\mathcal A/\partial L=k_L\Delta L$. This example explains how a stiffness controls length fluctuations; it does not reconstruct unseen coefficients or equate primitive length with an inextensible covalent contour.

[Likhtman and McLeish's 2002 primary paper](https://pure.york.ac.uk/portal/en/publications/quantitative-theory-for-linear-dynamics-of-linear-entangled-polym/) combines contour-length fluctuations, constraint release and longitudinal stress relaxation with reptation. Its author-institution abstract reports comparisons with different polymers and limitations across chemistries. This is evidence that quantitative spectra require more processes than the fixed-tube survival model, not a claim that the present lab implements that complete theory.

For a branched chain, translating a branch point along one arm's tube would force other arms sideways through their constraints. Simple linear-chain reptation therefore fails. Arm retraction, branch-point motion and dynamic constraint changes become relevant; a network with permanent junctions retains a long-time modulus instead of the terminal flow of a linear melt. Architecture changes the accessible relaxation pathways, so a single $Z$ cannot determine every branched-polymer spectrum.

## 7. Independent spectral and first-passage checks

[entanglements.py](../labs/entanglements.py) checks the exact finite Rouse reciprocal-eigenvalue sum, solves absorbing diffusion with 300 interior finite-difference points, compares it with the odd sine series, and compares the integrated discrete spectrum with the independently solved mean exit time. In units $L=1$, $D_c=1/\pi^2$, the exact $\tau_d=1$ and mean exit time is 0.822467. The finite-grid value is 0.822458; the largest tested survival discrepancy is $4.89\times10^{-5}$. The slight initial-grid quadrature deficit is a discretization effect, not physical instantaneous tube loss.

It also verifies cubic-time and inverse-square spatial-diffusion scaling and demonstrates how a stationary temporary-junction population can lose old memory. No full entangled many-chain molecular simulation is claimed. Results are in [the local receipt](../qa/entanglements-lab.json). NumPy/SciPy and, for plots, Matplotlib are needed.

```
python labs/entanglements.py
python scripts/entanglement_figures.py
```

## Worked exercises

### 1. Derive viscosity from stress memory

A model has $G(t)=\sum_pg_pe^{-t/\lambda_p}$ and is sheared at a constant rate from a relaxed past. Find its steady stress and viscosity.

Solution

Insert the constant rate in the causal convolution and integrate each exponential: $\sigma_{xy}=\dot\gamma\sum_pg_p\lambda_p$ after transients. Thus $\eta_0=\sum_pg_p\lambda_p$. Each $g_p\lambda_p$ has Pa s units. A solvent contribution adds $\eta_s$ to the viscosity, while a permanent nonzero long-time modulus would make the integral diverge rather than define a terminal liquid viscosity.

### 2. Check a two-bead chain

Set $B=2$ in the finite Rouse formula. Recover the dumbbell viscosity.

Solution

$\kappa_1=2$ and $\lambda_1=\zeta/(4k)$. The formula gives $\eta=n_c\zeta b^2(4-1)/36=n_c\zeta b^2/12$. Since $k=3k_BT/b^2$, $n_ck_BT\lambda_1$ has exactly this value. Counting a nonexistent center-of-mass spring mode would spoil the check.

### 3. Distinguish concentration thresholds

If an ideal coil has $R\sim bN^{1/2}$, derive the overlap scaling in segment and chain number concentrations. Does either prove entanglement?

Solution

One coil per volume $R^3$ gives chain concentration $n_c^*\sim b^{-3}N^{-3/2}$ and segment concentration $c^*=Nn_c^*\sim b^{-3}N^{-1/2}$. Neither establishes sufficiently persistent topological constraints or $N/N_e\gg1$. The concentration definition explains why quoting an exponent without its counted object is ambiguous.

### 4. Compute a primitive path

Take $N=1000$, $b=1$ nm and $N_e=100$ under the stated ideal convention. Find $a,L,Z$ and compare molecular contour length.

Solution

$a=b\sqrt{N_e}=10$ nm, $L=Nb^2/a=100$ nm, and $Z=L/a=10$. Both descriptions give $R^2=1000$ nm$^2$. The molecular contour is $Nb=1000$ nm, ten times the primitive contour. Equal spans do not imply equal contour lengths.

### 5. Doubling molecular weight

At fixed local friction, density and $N_e$, double $N$ in the ideal tube regime. How do terminal time, diffusion and viscosity change?

Solution

$\tau_d\propto N^3$ increases eightfold; $D_{\mathrm{cm}}\propto N^{-2}$ falls by four; $G_N$ stays roughly fixed, so ideal terminal viscosity rises eightfold. A fitted 3.4 power would instead give $2^{3.4}\simeq10.56$, showing that these are distinguishable statements rather than equivalent expressions.

### 6. Normalize and integrate tube survival

Verify the initial survival fraction and mean memory lifetime from the series.

Solution

Odd inverse squares sum to $(1-1/4)\pi^2/6=\pi^2/8$, giving $\mu(0)=1$. Integrating adds $\tau_d/p^2$; odd inverse fourth powers sum to $(1-1/16)\pi^4/90=\pi^4/96$. The mean is therefore $(8\tau_d/\pi^2)(\pi^4/96)=\pi^2\tau_d/12$. The late-time first term alone has initial amplitude $8/\pi^2$ and cannot normalize short-time survival.

### 7. A constant count with vanishing memory

A transient network has birth rate 5 per unit volume per second and lifetime 2 s. It starts stationary. How many original junctions survive at 12 s?

Solution

The stationary count is $n_*=10$ per unit volume. The original population at 12 s is $10e^{-6}=0.0247875$ per unit volume, while newly formed survivors supply the rest. The count remains 10 but almost none of the original strain-bearing population remains. Stress memory requires tracking cohorts and their reference states, not only total count.

### 8. Which primitive path is admissible?

Why is replacing every chain by the straight chord between fixed endpoints unsuitable for an entanglement analysis?

Solution

A chord minimizes length without topological restrictions and can cut through other chains. A primitive-path procedure must shorten while respecting the prescribed uncrossability constraints. Otherwise the procedure removes precisely the constraints it intends to measure and cannot infer a meaningful entanglement length.

## Source and review boundaries

Full selected captions read: [L54, Rouse memory/viscosity, uncrossability and three entanglement pictures](https://www.youtube.com/watch?v=7lckKO6QG9A); [L55, primitive paths, length scales, fluctuations and branching](https://www.youtube.com/watch?v=8g-85sgmncY). The [ledger](../source-map.html#module-15) distinguishes source outline from independent finite-chain sums, absorbing-interval derivation, diffusion scaling and dated research context. This remains caption-grounded assistant self-review, with no comprehensive audiovisual or independent specialist review. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. Scaling predictions and empirical slopes are explicitly separated.