# Rheometry and viscoelastic relaxation

Choose a loading protocol, convert measured torque through the geometry, and infer a constitutive response within a stated time, frequency and amplitude window.

## What does one rheometer curve actually identify?

A polymer sample shows a storage modulus larger than its loss modulus at one frequency. Is it a permanent solid? Another sample has a stress that levels off during steady shear: does that prove its viscosity is independent of rate? A convincing interpretation requires the loading history, linearity range, geometry, observation window and model identifiability. This final module supplies those links and returns the measurement to the molecular relaxation spectrum.

**Contents**

* [Flow curves and material distinctions](#classify)
* [From plate motion and torque to stress](#geometry)
* [Linear superposition and step protocols](#memory)
* [Oscillatory moduli and dissipation](#oscillatory)
* [A plateau plus one relaxation](#spectrum)
* [Maxwell element: series mechanics](#maxwell)
* [Relaxation, startup and creep](#protocols)
* [From a fit to a physical conclusion](#inference)
* [Numerical experiment](#lab)
* [Course synthesis and further study](#route)
* [Worked exercises](#exercises)

## 1. A flow curve does not specify a complete material memory [L56 04:14](https://www.youtube.com/watch?v=sz4nYm4DjWk&t=254s)

Rheology studies flow and deformation. Water, honey, toothpaste, shampoo, yogurt, mayonnaise and cornstarch suspensions illustrate diverse responses, but a product name does not guarantee one constitutive category at every temperature, formulation and rate. For steady homogeneous shear, measure shear stress $\sigma$ versus shear rate $\dot\gamma$ and define apparent viscosity $\eta_{\mathrm{app}}=\sigma/\dot\gamma$ where the ratio is meaningful. For a reversible solid one instead relates stress to strain; a general viscoelastic material requires history as well.

A Newtonian liquid obeys $\sigma=\eta\dot\gamma$ with constant positive $\eta$ under the tested conditions. A scalar power-law fit uses $\sigma=K|\dot\gamma|^{n-1}\dot\gamma$, so $\eta_{\mathrm{app}}=K|\dot\gamma|^{n-1}$. $K$ has units Pa s$^n$, not Pa s unless $n=1$. For positive rates $0<n<1$ gives shear thinning, $n>1$ thickening and $n=1$ Newtonian response. The power law usually fits a limited rate range: its unbounded or vanishing limits need not describe the actual zero- or high-rate plateau.

An ideal Bingham material is unyielded at $|\sigma|\le\sigma_y$ and has $\sigma=\sigma_y\operatorname{sgn}\dot\gamma+\eta_{\mathrm{pl}}\dot\gamma$ while flowing. Its post-yield differential slope is the constant plastic viscosity $\eta_{\mathrm{pl}}$, but apparent viscosity is $\sigma_y/|\dot\gamma|+\eta_{\mathrm{pl}}$ and is not constant. A Herschel–Bulkley extension replaces the linear flowing term by a power law. A measured yield threshold also depends on time resolution and structural history; a finite observation does not establish that creep is exactly absent forever.

Rate dependence and memory are distinct. A generalized Newtonian shear-thinning law can have no elastic memory, while a Maxwell liquid has linear small-amplitude viscoelastic memory and a constant linear-response viscosity. Likewise an amplitude-dependent elastic curve does not by itself establish time-dependent relaxation. In linear viscoelasticity, a solid has a nonzero long-time shear modulus and a terminal liquid loses its shear memory; a gel may be either permanent or transient depending on connectivity and observation time. The source's qualitative sketches motivate these distinctions but do not replace a timed protocol.

## 2. A rheometer measures torque and angular motion, not a universal stress directly [L57 01:18](https://www.youtube.com/watch?v=fTupDZyHDfk&t=78s)

The source's translating-plate thought experiment has gap $h$, upper displacement $u(t)$, strain $\gamma=u/h$, rate $\dot\gamma=\dot u/h$, and stress equal to tangential force divided by loaded area. A hanging weight approximates controlled force only when rope/pulley inertia and acceleration are negligible. The practical limitations are travel distance, liquid confinement, force resolution and maintaining contact. A rotating fixture provides continuous motion in a compact workspace, with a motor/torque sensor, angular-position sensing, sample geometry and temperature control. Some instruments use other drive arrangements; calibration is instrument specific.

For parallel circular plates of radius $R$ and gap $h\ll R$, with the upper plate rotating at angular velocity $\Omega$ in rad/s, no slip and a laminar approximately simple-shear field give $\dot\gamma(r)=\Omega r/h$. It varies radially. With torque $\mathcal T$ about the axis, each annulus contributes stress times area times lever arm:

$$\mathcal T=2\pi\int_0^R\sigma(r)r^2dr.\quad\text{For a Newtonian liquid:}\quad \mathcal T=\frac{\pi\eta\Omega R^4}{2h},\quad \sigma_R=\frac{2\mathcal T}{\pi R^3}.$$

Torque has N m units; dividing it by plate area alone would not give stress. For a homogeneous steady generalized Newtonian response, changing variable from radius to local rate and differentiating the torque integral gives the non-Newtonian rim correction $\sigma_R=\mathcal T[3+d\ln\mathcal T/d\ln\Omega]/(2\pi R^3)$. It presumes the same sample state and constitutive curve across the sweep. A power-law material has derivative $n$; using the Newtonian factor4 instead of $3+n$ biases its rim stress.

A cone of small angle $\alpha$ over a plate has local gap approximately $r\alpha$, so $\dot\gamma\simeq\Omega/\alpha$ is nearly uniform away from the truncated tip. Uniform shear stress then gives $\mathcal T=2\pi\sigma R^3/3$. In concentric-cylinder geometry of wetted length $\ell$, inner radius $R_i$ and outer radius $R_o$, torque balance gives $\sigma_{r\theta}(r)=\mathcal T/(2\pi\ell r^2)$ in magnitude. For an inner cylinder rotating at $\Omega$ and fixed outer cylinder, a Newtonian no-slip creeping solution gives

$$\eta=\frac{\mathcal T}{4\pi\ell\Omega}\left(\frac1{R_i^2}-\frac1{R_o^2}\right).$$

The cylinder formula neglects end torque; the narrow-gap uniform-rate approximation is an additional limit. Cone/plate formulas also assume the stated geometry and negligible secondary flow. A cylinder cup helps contain a liquid; parallel plates require proper loading and edge trimming. Temperature control, evaporation control, wall slip, edge fracture, sample ejection, instrument inertia, torque floor and viscous heating can invalidate otherwise correct geometric conversions. These are mechanisms for interpreting a measurement, not a claim that every test suffers them.

## 3. Superposition converts a sequence of small steps into a causal kernel [L57 11:48](https://www.youtube.com/watch?v=fTupDZyHDfk&t=708s)

Define a small step strain $\gamma(t)=\gamma_0\Theta(t)$ from an equilibrated reference. The relaxation modulus is $G(t)=\sigma(t)/\gamma_0$ for $t>0$ in the linear regime. Linearity requires additivity and scaling of the response, not merely a smooth curve. Time-translation invariance additionally makes the response to a step at $t_i$ depend only on elapsed time $t-t_i$; aging materials may violate that assumption.

Approximate a general strain history by small jumps $\Delta\gamma_i$. Each contributes $G(t-t_i)\Delta\gamma_i$ only after its application. Their sum becomes the Boltzmann superposition integral, with any instantaneous Newtonian term stated separately:

$$\boxed{\sigma(t)=\eta_s\dot\gamma(t)+\int_{-\infty}^tG(t-s)\dot\gamma(s)ds.}$$

The lower limit expresses the prepared history; it need not mean an actual infinite-duration experiment. The kernel here is the regular shear-relaxation part and $\eta_s$ accounts explicitly for an instantaneous viscous response. A spring contributes a nondecaying constant to $G$. A pure Newtonian liquid has only the local rate term; treating its ideal step response requires an impulse or a finite ramp. One scalar kernel characterizes this linear homogeneous shear response under its symmetries, not all compressional, thermal or nonlinear properties of an arbitrary material.

For constant rate $\dot\gamma_0$ started at zero, $\sigma(t)=\eta_s\dot\gamma_0+\dot\gamma_0\int_0^tG(u)du$. If $G$ is integrable, the linear zero-shear viscosity is $\eta_0=\eta_s+\int_0^\infty G(u)du$. A persistent plateau $G_e>0$ instead gives indefinite elastic stress growth under this ideal maintained ramp and no finite terminal shear viscosity. Existence of a steady state is a property to establish, not a guarantee for aging, damage or every driven sample. In nonlinear flow, steady viscosity can still depend on rate.

Both step strain and startup shear are useful for viscoelastic liquids and solids. Oscillation provides an especially convenient frequency-domain probe; it is not the only way to characterize a memory kernel. A real strain step has finite rise time, so relaxation faster than that ramp cannot be identified from a literal ideal-step formula without accounting for the actual input.

## 4. Oscillation separates in-phase and quadrature response [L58 01:10](https://www.youtube.com/watch?v=hQTp9k59KjA&t=70s)

Apply $\gamma(t)=\gamma_0\cos\omega t$ after startup transients have settled. Its rate is $-\omega\gamma_0\sin\omega t$. In linear response the stress has only the fundamental frequency:

$$\boxed{\sigma(t)=\gamma_0[G'(\omega)\cos\omega t-G''(\omega)\sin\omega t]=\Re\{\gamma_0G^*(\omega)e^{i\omega t}\},\quad G^*=G'+iG''.}$$

The primes name storage and loss moduli, not derivatives. The storage term is in phase with strain; the loss term is in phase with strain rate. Both have Pa units. For a decaying integrable kernel, expanding the sine/cosine of the elapsed-time convolution gives $G'=\omega\int_0^\infty G(u)\sin\omega u\,du$ and $G''=\omega\eta_s+\omega\int_0^\infty G(u)\cos\omega u\,du$. Equivalently $G^*=i\omega\int_0^\infty G(u)e^{-i\omega u}du+i\omega\eta_s$. Nondecaying elastic parts need the explicit treatment below.

With this $e^{i\omega t}$ convention, stress leads strain by $\delta=\arg G^*$, and $\tan\delta=G''/G'$ when $G'>0$. Elastic dominance at one frequency does not prove a permanent solid: a slowly relaxing liquid can have $G'>G''$ there. A Newtonian liquid has $G'=0$, $G''=\omega\eta$; a perfect elastic solid has $G'=G_e$, $G''=0$. The complex viscosity is $\eta^*=G^*/(i\omega)$, and $|\eta^*|=|G^*|/\omega$. Equating it with the steady apparent viscosity at a numerically equal rate is an empirical additional relation, not a theorem of linear response.

The signed work over a cycle is $\int\sigma\dot\gamma dt=\pi\gamma_0^2G''$ per volume. The in-phase elastic term contributes zero net cycle work; passive linear loss has nonnegative $G''$. This gives a mechanical interpretation of the quadratures without assuming a unique molecular partition of the stored and dissipated parts. The [instrument manufacturer's SAOS treatment](https://www.tainstruments.com/applications-notes/understanding-small-amplitude-oscillatory-shear-tb112/) also emphasizes an amplitude range where moduli cease to depend on amplitude. An amplitude sweep establishes that range at specified conditions before a frequency sweep; high harmonics or amplitude dependence signal departure from the linear model.

## 5. A plateau plus one exponential makes the limits explicit [L58 17:35](https://www.youtube.com/watch?v=hQTp9k59KjA&t=1055s)

Consider the source's empirical example, written unambiguously as $G(t)=G_e+g e^{-t/\lambda}$ for $t\ge0$, with nonnegative moduli $G_e,g$ and positive time $\lambda$. The constant's ordinary Fourier integral is not absolutely convergent. Introduce convergence factor $e^{-\epsilon t}$, take $\epsilon\to0^+$ at fixed $\omega>0$, and obtain $i\omega G_e/(\epsilon+i\omega)\to G_e$. The decaying part integrates directly to $g i\omega\lambda/(1+i\omega\lambda)$. Thus

$$\boxed{G'=G_e+\frac{g(\omega\lambda)^2}{1+(\omega\lambda)^2},\qquad G''=\frac{g\omega\lambda}{1+(\omega\lambda)^2}+\omega\eta_s.}$$

The convergence limit is taken before the zero-frequency limit; simply inserting $\omega=0$ into an unregularized oscillatory integral would lose the elastic plateau. For $G_e=0$ and no solvent, low frequency gives $G'\sim g\omega^2\lambda^2$, $G''\sim g\omega\lambda$ and viscosity $g\lambda$. At high frequency this mode has $G'\to g$ and $G''\sim g/(\omega\lambda)$. Its crossover is $\omega\lambda=1$. A solvent term eventually grows as $\omega\eta_s$; a permanent elastic plateau changes the low-frequency classification and can shift or remove a crossing.

Generalizing to $G=G_e+\sum_pg_pe^{-t/\lambda_p}$ adds these positive-mode contributions. The Rouse model supplies a particular spectrum with $\lambda_p\propto p^{-2}$ and mode weights set by chain density. A phenomenological Maxwell fit can represent a measured spectrum without proving which molecular process each fitted mode denotes. Nonlinear viscoelasticity requires more information than the two amplitude-independent functions $G',G''$; large-amplitude harmonic coefficients depend on amplitude and protocol.

## 6. In series, stresses are equal and strains add [L59 01:05](https://www.youtube.com/watch?v=yyXTCDRW4pE&t=65s)

The scalar Maxwell element is an ideal spring of shear modulus $g$ in series with a dashpot of viscosity $\eta$. These are mechanical analog variables, with common reference cross section so their force equality becomes stress equality. Total shear is $\gamma=\gamma_e+\gamma_v$, while

$$\sigma=g\gamma_e=\eta\dot\gamma_v,\qquad \dot\gamma=\frac{\dot\sigma}{g}+\frac{\sigma}{\eta},\qquad \boxed{\lambda\dot\sigma+\sigma=\eta\dot\gamma,\quad\lambda=\eta/g.}$$

One must not add the spring and dashpot stresses in this series arrangement; stress addition belongs to parallel elements. The Maxwell form is phenomenological, but the same scalar linear-response equation follows from the Hookean dumbbell shear covariance under its assumptions. Thus mathematical correspondence can exist without a literal molecular spring/dashpot identification.

Observation times short compared with $\lambda$ reveal spring-like response; long times reveal terminal flow for this model. This is a relaxation crossover, not a thermodynamic phase change occurring during the experiment. A permanent solid is not forced to become a liquid at infinite time: it needs an equilibrium spring in parallel or another constitutive model. Generalized Maxwell elements in parallel have a common strain and additive stresses, yielding the exponential spectrum above.

## 7. The same element passes several distinct loading tests [L59 10:32](https://www.youtube.com/watch?v=yyXTCDRW4pE&t=632s)

**Step strain.** For $\gamma=\gamma_0\Theta(t)$, an ideal finite-viscosity dashpot cannot jump in strain without an impulsive stress. The finite Maxwell stress jump initially stretches only the spring: $\gamma_e(0^+)=\gamma_0$, $\gamma_v(0^+)=0$. For $t>0$ the total strain is held fixed, giving

$$\sigma=g\gamma_0e^{-t/\lambda},\qquad \gamma_e=\gamma_0e^{-t/\lambda},\qquad \gamma_v=\gamma_0(1-e^{-t/\lambda}).$$

The spring contracts while the dashpot extends; their rates sum to zero, so the specimen's imposed total strain does not continue growing. The stored energy initially is $g\gamma_0^2/2$ and is dissipated as stress relaxes. A perfect spring retains stress; an ideal Newtonian dashpot has only the step's impulsive stress and zero stress afterward. A viscoelastic solid relaxes to a finite plateau rather than the Maxwell liquid's zero.

**Startup at constant rate.** For $\dot\gamma=\dot\gamma_0\Theta(t)$ from a relaxed state, integrate the same ODE with $\sigma(0)=0$:

$$\sigma=\eta\dot\gamma_0(1-e^{-t/\lambda}),\quad \gamma_e=\lambda\dot\gamma_0(1-e^{-t/\lambda}),\quad \gamma_v=\dot\gamma_0[t-\lambda(1-e^{-t/\lambda})].$$

Initially $\dot\gamma_e=\dot\gamma_0$ and $\dot\gamma_v=0$; later $\dot\gamma_e\to0$ and $\dot\gamma_v\to\dot\gamma_0$. Both strains start at zero. Their sum is exactly the prescribed ramp $\dot\gamma_0t$. Stress grows toward $\eta\dot\gamma_0$, while viscous strain continues increasing; a finite steady stress is not a finite total accumulated shear. Integrating the step-relaxation modulus yields $\int_0^\infty ge^{-t/\lambda}dt=g\lambda=\eta$, independently matching the startup plateau viscosity. This is the source's final worked calculation.

**Controlled stress and creep, an added check.** A constant stress $\sigma_0$ produces $\gamma_e=\sigma_0/g$ and $\gamma_v=\sigma_0t/\eta$. Its creep compliance is $J(t)=1/g+t/\eta$. This is a different protocol and $J(t)$ is not in general the pointwise reciprocal of $G(t)$. Spring recovery after unloading and irreversible dashpot strain distinguish storage and dissipation in another observable.

![Calculated Maxwell relaxation and startup curves, storage/loss crossover and an elliptical oscillatory stress–strain loop.](../figures/16-rheology-protocols.svg)

Three computed views of declared linear models. Step strain and rate startup have complementary normalized stress histories; one Maxwell mode crosses at $\omega\lambda=1$; the oscillatory loop's enclosed dissipated work is $\pi\gamma_0^2G''$.

## 8. Parameter fitting is an inverse problem with a finite window [L58 27:02](https://www.youtube.com/watch?v=hQTp9k59KjA&t=1622s)

A rheological fit should reproduce the actual imposed history, geometry and measured observables within their errors. Positive moduli and times in a Maxwell spectrum give a useful passive class, but a close fit is not a unique microscopic explanation. Modes much faster than the accessible window contribute mainly a viscosity $g\lambda$; modes much slower contribute an almost constant elastic modulus. Their individual amplitude and time may be poorly identifiable without extending the window or adding independent data.

The [2018 primary study of parameter non-identifiability in shear-thinning models](https://arxiv.org/abs/1810.02292) demonstrates that nearly indistinguishable flow-curve fits can yield very different inferred parameters and predictions outside the fitted conditions. Its examples concern a different constitutive family; the spectral ambiguity in our lab is independently constructed, not attributed as an identical theorem. Cross-validation across protocols tests predictive use more strongly than refitting each curve separately.

The source closes by describing polymer physics as a bridge across scales. Molecular simulation can compute stress correlations or nonequilibrium response, while molecular models connect chain modes to relaxation kernels. The finite sizes, accessible times, coarse-graining, potential models and uncertainty then limit comparison with a macroscopic experiment. Neither a molecular calculation nor a phenomenological fit is automatically more accurate at every scale. The practical question is which observables and regimes were validated, and whether omitted slow modes or topology matter.

## 9. A reproducible numerical rheology experiment

[rheology.py](../labs/rheology.py) integrates plate torque radially, verifies a power-law rim correction, solves a driven Maxwell ODE, fits its settled sinusoid by independent quadratures, compares those moduli with direct memory integrals, and integrates work around the stress–strain cycle. It also checks the startup element partition. At $g=120$ Pa, $\lambda=0.7$ s, $G_e=30$ Pa, $\eta_s=0.2$ Pa s, $\omega=2$ rad/s and $\gamma_0=0.01$, the predicted $G'=109.45946$ Pa and $G''=57.15676$ Pa match the ODE fit. Cycle dissipation is 0.0179563 J/m$^3$.

A parallel-plate test with $R=0.02$ m, $h=0.001$ m, $\Omega=2$ s$^{-1}$ and $\eta=3$ Pa s yields torque 0.00150796 N m. For the declared $n=0.6$ power law with $K=5$ Pa s$^{0.6}$ in the same geometry, using a Newtonian conversion gives 50.8117 Pa instead of the correct rim stress 45.7305 Pa. Finally, fast modes $(g,\lambda)=(100\ \mathrm{Pa},10^{-4}\ \mathrm{s})$ and $(1000\ \mathrm{Pa},10^{-5}\ \mathrm{s})$ have the same viscosity 0.01 Pa s; with a shared slow background their complex responses differ by less than one part per million across 0.1–10 rad/s. Their short-time moduli differ tenfold. No noisy data or actual instrument measurements are represented as collected.

The [receipt](../qa/rheology-lab.json) includes inputs and errors. NumPy/SciPy are required; figures use Matplotlib.

```
python labs/rheology.py
python scripts/rheology_figures.py
```

## 10. The course's models form a connected chain of questions [L60 17:24](https://www.youtube.com/watch?v=iL4wpdxq1jg&t=1044s)

Single-chain statistics establishes coarse-grained populations and conformation measures. Mixing thermodynamics adds interactions, chemical potentials, osmotic response and phase stability. Brownian dynamics adds thermal forcing and friction; Rouse and Zimm specify how internal motion relaxes. Continuum balances convert molecular stress into material motion, and network/tube models identify stored and transient constraints. Rheometry measures their response and tests whether those closures predict independent observations. A successful description carries its assumptions along each conversion, rather than declaring one toy model a complete material.

The source's further directions include block-copolymer self-assembly, polyelectrolytes and biopolymers such as DNA. A productive extension is to compare how the same Gaussian-chain entropy competes respectively with composition segregation, electrostatics and bending/topological constraints. Those are next-study directions rather than topics fully taught in these 60 lectures.

Verified book routes corresponding to the closing discussion are [Doi, *Soft Matter Physics* (2013)](https://academic.oup.com/book/32680) for a broad variational/soft-matter perspective; [Rubinstein and Colby, *Polymer Physics* (2003)](https://academic.oup.com/book/54754?login=false) for a systematic polymer treatment; and [de Gennes, *Scaling Concepts in Polymer Physics* (1979)](https://cornellpress.cornell.edu/book/9780801412035/) for blob and scaling arguments. The source also names Doi and Edwards, *The Theory of Polymer Dynamics* (1986), whose bibliographic identity is confirmed by [Edwards's institutional publication list](https://www.tcm.phy.cam.ac.uk/~mw141/Edwards_pubs_08.pdf). These links verify identities and scope; they do not claim full books were read during note construction. The unnamed introductory-book author in the caption is not guessed.

## Worked exercises

### 1. What does a power-law coefficient measure?

For $\sigma=K\dot\gamma^{0.6}$ at positive rate, find the viscosity ratio when rate rises tenfold and the units of $K$.

Solution

$\eta_{\mathrm{app}}=K\dot\gamma^{-0.4}$, so the ratio is $10^{-0.4}=0.398107$. $K$ has units Pa s$^{0.6}$. Treating it as a constant Newtonian viscosity would confuse the fitted consistency with a rate-dependent ratio.

### 2. Convert a Newtonian plate torque

Given $R=2$ cm, gap 1 mm, $\Omega=2$ rad/s and torque 1.50796 mN m, estimate viscosity and rim rate.

Solution

$\dot\gamma_R=\Omega R/h=40$ s$^{-1}$. Using $\eta=2\mathcal T h/(\pi\Omega R^4)$ gives approximately 3 Pa s. The rim stress is 120 Pa; stress varies linearly with radius. Dividing torque by area would have wrong units and omit the lever arm.

### 3. Check a shear-thinning rim correction

At a fixed geometry, torque scales as $\Omega^{0.6}$. What factor relates the Newtonian rim-stress estimate to the correct generalized-Newtonian value?

Solution

The correct factor multiplying $\mathcal T/(2\pi R^3)$ is $3+0.6=3.6$. Newtonian conversion uses4, so its ratio is $4/3.6=1.11111$: an 11.1% overestimate. The correction assumes steady homogeneous material response and no slip, not merely a fitted slope from an arbitrary aging sweep.

### 4. Add two strain steps

A Maxwell material receives $+\gamma_0$ at zero and $-\gamma_0$ at time $T$. Find stress for $t>T$.

Solution

Superposition gives $\sigma(t)=g\gamma_0[e^{-t/\lambda}-e^{-(t-T)/\lambda}]$. It is negative after the second step because viscous strain accumulated during the hold. It decays to zero, whereas a purely elastic spring returns immediately to zero stress when net strain returns to zero. This is a direct memory test.

### 5. Identify a single Maxwell time

With no solvent or equilibrium spring, $G'=G''$ at 10 rad/s and both equal 500 Pa. Find $g,\lambda,\eta$.

Solution

Equality implies $\omega\lambda=1$, so $\lambda=0.1$ s. At crossover each modulus is $g/2$, giving $g=1000$ Pa and $\eta=g\lambda=100$ Pa s. This inference requires a single mode and those absent background terms; a generic crossing need not identify one molecular time.

### 6. Compute cycle dissipation

A linear test has $\gamma_0=0.02$ and $G''=80$ Pa. Find dissipated energy per volume per cycle.

Solution

$W_{\mathrm{cycle}}=\pi\gamma_0^2G''=\pi(0.02)^2(80)=0.100531$ J/m$^3$. The storage term integrates to zero net work over the closed cycle. Frequency sets the period and therefore power, with mean power $\omega\gamma_0^2G''/2$.

### 7. Partition a startup ramp

For $\lambda=1$ s and $\dot\gamma_0=0.1$ s$^{-1}$, find both element strains at 1 s and their initial rates.

Solution

$\gamma_e=0.1(1-e^{-1})=0.0632121$ and $\gamma_v=0.1-\gamma_e=0.0367879$. Initially $\dot\gamma_e=0.1$ s$^{-1}$ and $\dot\gamma_v=0$. Eventually spring strain saturates at 0.1 while dashpot strain grows nearly as $0.1t-0.1$. Constant stress at long times does not imply constant total strain.

### 8. Can a high-frequency plateau prove a solid?

A sample has $G'\gg G''$ at high frequency. What additional limit distinguishes a permanent linear solid from a terminal liquid?

Solution

Determine whether the regular relaxation modulus tends to a nonzero $G_e$ at long times, or equivalently the equilibrium low-frequency storage plateau under the stated stationary model. A Maxwell liquid also has a high-frequency elastic plateau but relaxes completely. A finite experimental window may only bound the slow time, so permanence cannot be established by one high-frequency comparison.

### 9. Why does a fast mode become unidentifiable?

Expand $g i\omega\lambda/(1+i\omega\lambda)$ for $\omega\lambda\ll1$ and state which parameter combination is measured first.

Solution

The leading terms are $i\omega g\lambda+g\omega^2\lambda^2+O((\omega\lambda)^3)$. The dominant loss measures the product $g\lambda$, a viscosity. The smaller storage term contains another combination, but finite precision can hide it. Widely different $g,\lambda$ with equal product can then fit the measured band while predicting different short-time response.

## Source and review boundaries

All full selected captions L56–60 were read. The [source ledger](../source-map.html#module-16) maps flow classes, translating/rotating fixtures, superposition, oscillation, convergence-factor calculation, series Maxwell mechanics, both worked protocols, viscosity integral and final course/reading route. Geometry derivations, cycle-work proof, creep and finite-band counterexample are teaching extensions. This is caption-grounded assistant self-review with independent analytic/numerical checks; comprehensive audiovisual and independent specialist review are not claimed. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. The numerical lab uses declared synthetic models rather than measured material data.