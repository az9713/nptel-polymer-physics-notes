# Brownian motion and fluctuation-dissipation

A particle can have zero mean velocity, a finite thermal speed, and a growing mean-squared displacement. The observation time determines how those statements fit together.

## Which motion did the camera measure?

A laboratory tracks a dilute spherical tracer in a liquid and wants to infer a polymer segment's friction. The tracer wanders while the liquid appears still. Multiplying a thermal speed by one second predicts far more motion than the recorded displacement. A later trapping experiment shows a displacement plateau. Is the diffusion estimate wrong, has the temperature changed, or has the observable changed?

We will keep one model hierarchy in view: a position and velocity coupled to a thermal bath, followed by a controlled overdamped limit and a conservative trap. Correlation functions connect the hierarchy to measured fluctuations. They also reveal why neither a constant mean nor a time-independent covariance is sufficient to establish equilibrium.

**Contents**

* [Thermal speed and observation time](#thermal)
* [Centered correlations](#covariance)
* [Time reversal and its parity signs](#reversal)
* [Displacement and velocity identities](#increments)
* [Friction and an eliminated solvent](#drag)
* [Noise amplitude from equilibrium](#noise)
* [The velocity correlation](#velocity)
* [Exact crossover and Einstein relation](#einstein)
* [What a tracking fit identifies](#measurement)
* [Conservative forces and the trap](#potential)
* [From a tracer to connected beads](#polymer)
* [Executable checks](#lab)
* [Worked exercises](#exercises)

## 1. Thermal speed is not a one-second drift speed [L36 06:05](https://www.youtube.com/watch?v=Bx0c3yyN8i0&t=365s)

Let a tracer of mass $m$ have Cartesian position $x$ and velocity $v=\dot x$ along one laboratory axis. Temperature $T$ is in kelvins, and $k_B=1.380649\times10^{-23}$ J K $^{-1}$. In a classical equilibrium model with kinetic energy $mv^2/2$, equipartition gives $m\langle v^2\rangle/2=k_BT/2$. Thus the one-coordinate thermal root-mean-square speed is $v_{\mathrm{th}}=\sqrt{k_BT/m}$. Three independent translational coordinates give $\langle|\mathbf v|^2\rangle=3k_BT/m$. Molecular rotation and vibration add other energy coordinates; they do not change this single translational-coordinate factor under the stated classical assumptions.

The lecture's water-density cubes are useful for checking units. At density $10^3$ kg m $^{-3}$, a 1 cm cube has mass $10^{-3}$ kg, whereas a 1 micrometer cube has mass $10^{-15}$ kg. At 300 K their one-axis thermal speeds in this hypothetical freely moving-body model are about $2.04\times10^{-9}$ and $2.04\times10^{-3}$ m s $^{-1}$. The micron conversion requires multiplying a volume by density in consistent units; $10^{-12}$ cm $^3$ is not $10^{-12}$ kg. The square root is also essential: $k_BT/m$ has units of speed squared.

Neither number specifies a displacement after one second. Velocity repeatedly changes as the body exchanges momentum with its surroundings. To predict displacement, we need its persistence time and the correlations between velocities at different instants. A macroscopic block supported on a table also has constraints absent from this free-body example. There is no universal particle diameter at which thermal motion switches off; visibility depends on the displacement, the observation lag, resolution, and competing motion.

Brownian motion is an effective description of unresolved agitation. A classical molecular model can be deterministic conditional on all initial data, while a coarse description assigns a probability distribution to unobserved solvent states. That makes its trajectories stochastic without proving anything about fundamental determinism. A random process can retain temporal correlations; independent coin tosses are one special process, not the definition of randomness. Likewise, at equilibrium the absence of a net concentration current does not eliminate a tagged particle's self diffusion.

## 2. Stationarity removes the time origin, not the dynamics [L36 20:48](https://www.youtube.com/watch?v=Bx0c3yyN8i0&t=1248s)

For real scalar observables $A_i(t)$ with finite second moments, define the centered fluctuation $\delta A_i(t)=A_i(t)-\langle A_i\rangle$. Angular brackets denote an ensemble expectation. A stationary process has time-independent joint distributions; in particular its covariance depends on a lag rather than two absolute times. Define $C_{ij}(t)=\langle\delta A_i(t)\delta A_j(0)\rangle$. The units are the product of the two observable units. At zero lag, $C_{ii}(0)$ is a variance, not a mean displacement or an automatic measure of directional flow.

For classical scalar products, commutativity and a common shift of the two times give
$$C_{ij}(-t)=\langle\delta A_i(0)\delta A_j(t)\rangle=C_{ji}(t).$$
Setting $i=j$ proves that a scalar autocovariance is even. The argument uses stationarity, not a separate microscopic-reversal theorem. For different observables, it exchanges their labels. Dropping that exchange is an additional step requiring additional physics. Complex or quantum operator correlations need their corresponding conjugation or ordering conventions; the present chapter concerns real classical observables.

Constant means are weaker than stationarity, but stationarity is itself weaker than equilibrium. A steady driven experiment can have stationary fluctuations and sustained dissipation. To see this explicitly, consider two time-even coordinates collected into $\mathbf X$, with
$$d\mathbf X=(-a\mathsf I+\Omega\mathsf J)\mathbf X\,dt+\sqrt{2D_0}\,d\mathbf W,\qquad
\mathsf J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$
Here $a\gt0$ and $\Omega$ are rates in s $^{-1}$, $D_0\gt0$ is a diffusivity, $\mathsf I$ is the identity, and the components of $\mathbf W$ are independent standard Wiener processes. A Wiener increment over time $h$ has mean zero and variance $h$.

The stationary covariance is $\mathsf\Sigma=(D_0/a)\mathsf I$, because the damping contributes $-2a\mathsf\Sigma$ and the noise contributes $2D_0\mathsf I$. The stationary Gaussian density $p$ therefore exists even when $\Omega\ne0$. Its probability current is $\mathbf j=\Omega\mathsf J\mathbf Xp$: substitution into $\mathbf j=(-a\mathsf I+\Omega\mathsf J)\mathbf Xp-D_0\nabla p$ cancels the radial terms but leaves circulation. Ordinary detailed balance for these time-even coordinates requires zero current and fails at nonzero $\Omega$. This is a constructed counterexample to diagnosing equilibrium solely from an unchanging distribution or covariance.

## 3. Reversing a trajectory also reverses odd observables [L37 00:24](https://www.youtube.com/watch?v=ncaFLLDcsEA&t=24s)

Under physical time reversal, position is even and velocity is odd. Write $\epsilon_i=+1$ or $-1$ for an observable's definite reversal parity. For an equilibrium ensemble with reversible dynamics and with no fixed time-odd background, comparing a path with its reversed path gives $C_{ij}(t)=\epsilon_i\epsilon_j C_{ij}(-t)$. Combined with stationarity, this yields $C_{ij}(t)=\epsilon_i\epsilon_j C_{ji}(t)$. At a magnetic field or another time-odd control, the corresponding comparison reverses that control as well. Membership in the broad category “functions of positions and momenta” does not guarantee equal parity.

[Kubo's original treatment, printed p.275, Eq.9.18](https://doi.org/10.1088/0034-4885/29/1/306), explicitly retains parity factors and reversal of the magnetic field in its correlation-matrix relation. Our classical examples below expose why those qualifications matter. Statistical reversibility concerns probabilities of properly reversed paths; it does not imply that playing an arbitrary macroscopic film backward is physically ordinary, or establish a claim about literal time travel.

Take an equilibrium harmonic oscillator with spring constant $k_s=m\omega^2$, angular frequency $\omega\gt0$, and canonical initial conditions. Its solution is $x(t)=x_0\cos\omega t+v_0\sin\omega t/\omega$, with $\langle x_0^2\rangle=k_BT/k_s$, $\langle v_0^2\rangle=k_BT/m$, and $\langle x_0v_0\rangle=0$. Multiplying by the initial observables gives
$$C_{xv}(t)=\frac{k_BT}{m\omega}\sin\omega t,\qquad
C_{vx}(t)=-\frac{k_BT}{m\omega}\sin\omega t.$$
These equilibrium cross-correlations are odd and have opposite signs. The autocorrelations are even cosines. They need not decay in this undamped model: equilibrium and stationarity alone do not imply mixing or irreversible loss of all memory.

The rotating stationary process from Section 2 instead has, for $t\ge0$, $\mathsf C(t)=e^{-at}\mathsf R(\Omega t)\mathsf\Sigma$, where $\mathsf R$ is the plane rotation matrix. Its two position cross-correlations have opposite sine terms despite both coordinates being even. Their mismatch with the equilibrium same-parity relation is consistent with the nonzero circulation. The test is stronger than inspecting either zero mean or an even scalar autocorrelation, both of which this driven stationary process possesses.

## 4. A displacement identity has a domain of validity [L37 11:34](https://www.youtube.com/watch?v=ncaFLLDcsEA&t=694s) [L38 00:24](https://www.youtube.com/watch?v=Bp-nYv6GwiE&t=24s)

For stationary observables define $\Delta A_i(t)=A_i(t)-A_i(0)$ and the displacement covariance $B_{ij}(t)=\langle\Delta A_i(t)\Delta A_j(t)\rangle$. “Displacement” here means an increment; an observable such as a dipole moment keeps its own units. Expanding the product into four terms and shifting equal-time terms gives
$$B_{ij}(t)=2C_{ij}(0)-C_{ij}(t)-C_{ji}(t).$$
The equal-time classical covariance is symmetric. When the cross-correlation is also even, this reduces to $2[C_{ij}(0)-C_{ij}(t)]$. For one scalar observable the reduction always follows from stationarity. The general identity retains both cross terms.

If the observables have mean-square derivatives and differentiation may pass through the expectation, define $K_{ij}(t)=\langle\dot A_i(t)\dot A_j(0)\rangle$. The two-time covariance is $C_{ij}(t-t')$, so differentiating with respect to both times produces $K_{ij}(t)=-C_{ij}''(t)$. The minus sign comes from differentiating the lag with respect to $t'$. Consequently $B_{ij}''=K_{ij}+K_{ji}$; the familiar $K_{ii}=B_{ii}''/2$ is the scalar case. It is not a universal unsymmetrized cross identity.

For a particle with a genuine velocity and zero mean drift, write $\Delta x(t)=\int_0^t v(s)\,ds$. Stationary velocity with autocorrelation $C_v(s)=\langle v(s)v(0)\rangle$ gives
$$M(t)\equiv\langle[x(t)-x(0)]^2\rangle
=\int_0^t\!\int_0^t C_v(s-s')\,ds\,ds'
=2\int_0^t(t-s)C_v(s)\,ds.$$
The square integration domain contains two equal triangles; a lag $s$ occurs with weight $t-s$. This derivation requires stationary velocity, not a stationary unbounded position. A freely diffusing position on an infinite line has no normalizable stationary spatial distribution and cannot be inserted into a finite stationary $C_{xx}(0)$ formula.

In the overdamped idealization, Brownian position paths are not differentiable, so a pointwise velocity variance is not available. Inertial velocities below are well-defined; white-noise “velocities” later are generalized processes. Treating the same derivative formulas as ordinary functions across that change of description would manufacture divergent or missing terms.

## 5. Eliminating the solvent leaves both drag and agitation [L38 05:21](https://www.youtube.com/watch?v=Bp-nYv6GwiE&t=321s)

Consider one solute in a large solvent, with no other solute interactions, walls or imposed flow in the modeled region. For a sphere of radius $a_p$ in a Newtonian continuum solvent of dynamic viscosity $\eta$, steady no-slip creeping-flow drag is $-\zeta v$, with $\zeta=6\pi\eta a_p$. The friction coefficient has units kg s $^{-1}$, so $\zeta v$ is a force. Non-spherical bodies, boundaries, slip, and solvent dynamics can change this relation; a coarse polymer bead's fitted friction need not equal that of an isolated macroscopic no-slip sphere.

If drag were the only force, $m\dot v=-\zeta v$ would give $v(t)=v_0e^{-t/\tau_v}$ with momentum-relaxation time $\tau_v=m/\zeta$. Every initial velocity would die away and the equilibrium kinetic variance would become zero. A thermal bath cannot be represented by dissipation alone. The same unresolved solvent degrees of freedom also transfer fluctuating momentum to the tracer.

Use the Markov Langevin model
$$m\dot v=-\zeta v+R(t),\qquad \langle R(t)\rangle=0,\qquad
\langle R(t)R(t')\rangle=A_R\delta(t-t').$$
The Dirac delta has units s $^{-1}$, so $A_R$ has units N $^2$ s. It is an integrated covariance strength, not a finite value of $\langle R(t)^2\rangle$ at a point. The white-noise approximation replaces bath memory by a correlation time short compared with resolved times. A Gaussian assumption is additional: many weak sufficiently mixing finite-variance contributions can motivate it, but a central-limit argument does not make every distribution Gaussian.

A mathematically explicit version is $m\,dv=-\zeta v\,dt+\sqrt{A_R}\,dW_t$. The increment $dW_t$ represents Gaussian independent increments, not a bounded random force held at each instant. For constant coefficients the stochastic-calculus convention does not change this additive-noise equation. A bath with appreciable memory requires a retarded friction and appropriately correlated noise; the [generalized Langevin discussion in Kubo](https://doi.org/10.1088/0034-4885/29/1/306) identifies that broader setting. The short-memory model is the starting approximation here, not a theorem about every liquid at all frequencies.

## 6. Equipartition fixes the force-noise amplitude [L39 05:07](https://www.youtube.com/watch?v=uKuBs0ZgXik&t=307s)

The integrating factor for the linear velocity equation gives, at $t\ge t_0$,
$$v(t)=e^{-(t-t_0)/\tau_v}v(t_0)+\frac1m\int_{t_0}^t e^{-(t-s)/\tau_v}R(s)\,ds.$$
Assume a preparation for which the initial velocity is independent of subsequent bath increments. Squaring the noise integral and using its delta covariance collapses one integration:
$$\operatorname{Var}_{\rm noise}v(t)=\frac{A_R}{m^2}\int_{t_0}^t e^{-2(t-s)/\tau_v}ds
=\frac{A_R}{2m\zeta}\left[1-e^{-2(t-t_0)/\tau_v}\right].$$
At long times the initial transient vanishes. Equating the stationary variance to $k_BT/m$ determines
$$\boxed{A_R=2\zeta k_BT.}$$

This is the fluctuation-dissipation balance for the declared thermal Markov bath. Larger friction requires a larger force-covariance amplitude to maintain the same equilibrium kinetic variance. It does not imply a larger velocity variance or faster spatial spreading. Once balanced, $\langle v^2\rangle=k_BT/m$ is independent of $\zeta$, while the spatial diffusivity below decreases as $1/\zeta$. Distinguish which quantity is called “the fluctuation.”

One may also construct a stationary velocity by integrating from the remote past, $v(t)=m^{-1}\int_{-\infty}^t e^{-(t-s)/\tau_v}R(s)\,ds$. This stochastic convolution converges in mean square. It does not mean that an equilibrium particle had velocity zero at time minus infinity. The initial-data contribution is forgotten because its coefficient decays; the stationary particle continues to fluctuate. Starting at finite $t_0$ with a Maxwell-distributed initial velocity produces the same stationary covariance without a remote-past boundary claim.

## 7. The absolute lag comes from the overlap of histories [L39 19:20](https://www.youtube.com/watch?v=uKuBs0ZgXik&t=1160s)

For the stationary construction, two velocity histories at $t$ and $t'$ share bath noise only up to their earlier endpoint. Their covariance is therefore
$$\langle v(t)v(t')\rangle=\frac{2\zeta k_BT}{m^2}
\int_{-\infty}^{\min(t,t')}e^{-(t+t'-2s)/\tau_v}ds
=\frac{k_BT}{m}e^{-|t-t'|/\tau_v}.$$
This evaluates both source integration-order cases in one expression. The minimum endpoint, followed by $t+t'-2\min(t,t')=|t-t'|$, determines the sign. We do not select a sign afterward merely to obtain the desired decay.

The correlation equals the equipartition variance at zero lag, is even, and loses velocity memory on the time $\tau_v$. Its normalized version is $e^{-|t|/\tau_v}$. Evenness follows the general scalar stationary argument; the exponential shape follows the particular linear Markov model. A viscoelastic bath or hydrodynamic memory can change the shape while retaining appropriate equilibrium fluctuation-dissipation relations.

## 8. Integrate first, then take the long-time limit [L40 01:57](https://www.youtube.com/watch?v=DQ_HLefO6Z8&t=117s)

Insert $C_v(s)=(k_BT/m)e^{-s/\tau_v}$ into the displacement integral. One integration gives $M'(t)=2(k_BT/m)\tau_v(1-e^{-t/\tau_v})$. Enforcing $M(0)=0$ and integrating again yields
$$\boxed{M(t)=2D\left[t-\tau_v(1-e^{-t/\tau_v})\right],\qquad D=\frac{k_BT}{\zeta}.}$$
At $t\ll\tau_v$, expansion of the exponential cancels the two terms linear in time and gives $M(t)=(k_BT/m)t^2+O(t^3)$. The velocity persists long enough for ballistic displacement. At $t\gg\tau_v$, $M(t)=2D(t-\tau_v)+o(1)$, with asymptotic slope $2D$. In $d$ independent isotropic dimensions the total squared-displacement mean is $d$ times the one-coordinate result and tends to $2dDt$.

The long-time source approximation replaces a velocity integral's upper bound by infinity. Its physical requirement is a resolved lag long compared with correlation time. The inner integration variable still ranges down to zero, so the replacement is not uniformly accurate at every point in a nested integral. The exact expression above exposes the boundary correction. At $t=10\tau_v$, the ratio $M(t)/(2Dt)$ is about 0.900005: a through-origin estimate remains about ten percent low even though the exponentially decaying correlation at that endpoint is tiny. A slope fitted wholly in the long-time range has a different bias.

More generally, if a zero-mean stationary velocity has an absolutely integrable autocorrelation, dominated convergence applied to $M(t)/(2t)=\int_0^t(1-s/t)C_v(s)ds$ gives $D=\int_0^\infty C_v(s)ds$. This is the scalar Green–Kubo transport relation under these assumptions. Nonintegrable memory, confinement, or a mean drift can change the inferred limit. A constant-speed straight path has squared displacement proportional to $t^2$; a projectile with continuing acceleration need not have that same power at all times.

[Einstein's 1905 paper in Cowper's English translation, printed pp.10–13 and16–17](https://portlandphysics.me/downloads/Einstein1905.pdf), balances drift with diffusion and derives the displacement law. The notation here uses $k_B$ and $\zeta$ rather than the scan's gas-constant and particle-count notation. Combining the mobility $\mu_{\rm mech}=1/\zeta$ with the result gives $D=k_BT\mu_{\rm mech}$; mobility here means velocity per mechanical force, not an electrical mobility without its charge factor.

![Computed exact inertial mean-squared displacement and velocity correlation show a ballistic to diffusive crossover; finite-lag diffusion estimates approach the asymptotic value slowly.](../figures/brownian-crossover.svg)

Calculated dimensionless results for the declared Markov model. The numerical lab independently integrates the velocity covariance; ensemble points sample the exact joint displacement/velocity Gaussian law. They are model checks, not measurements from a microscope.

## 9. A camera lag measures integrated motion [L36 08:31](https://www.youtube.com/watch?v=Bx0c3yyN8i0&t=511s) [L40 08:50](https://www.youtube.com/watch?v=DQ_HLefO6Z8&t=530s)

For a numerical teaching specimen choose a sphere with radius $a_p=0.5$ micrometer, material density $10^3$ kg m $^{-3}$, $T=300$ K, and solvent viscosity $\eta=10^{-3}$ Pa s. These are assigned model inputs, not measured material data. They give $m\simeq5.236\times10^{-16}$ kg, $\zeta\simeq9.425\times10^{-9}$ kg s $^{-1}$, $\tau_v\simeq55.6$ ns, and $D\simeq0.4395$ micrometer $^2$ s $^{-1}$. The thermal one-coordinate speed is about 2.81 mm s $^{-1}$, but the one-second diffusive RMS displacement is about 0.938 micrometer.

Multiplying 2.81 mm s $^{-1}$ by one second assumes persistence over that whole second and fails by orders of magnitude. Conversely, a camera resolving milliseconds does not directly measure the instantaneous thermal velocity. At extremely short lags, fluid inertia, added mass and hydrodynamic memory may invalidate instantaneous Stokes drag; the nanosecond inertial crossover is an ideal-model estimate, not a quantitatively validated ultrafast prediction for this physical sphere.

Measurement errors can imitate a different diffusion coefficient. Suppose an observed coordinate is $y_n=x(t_n)+e_n$, with independent zero-mean localization errors of variance $\sigma_{\rm loc}^2$, independent of the true motion. For distinct observations separated by lag $t$, expansion gives $M_{\rm obs}(t)=M(t)+2\sigma_{\rm loc}^2$. At long diffusive lags the extra term is an intercept, whereas constant drift $u$ contributes $u^2t^2$ to the uncentered displacement square. Subtracting the mean displacement removes constant drift; it does not remove localization noise.

For $\sigma_{\rm loc}=0.03$ micrometer at a 10 ms lag, the added $0.0018$ micrometer $^2$ raises a naive one-lag diffusivity from about 0.4395 to 0.5295 micrometer $^2$ s $^{-1}$. Two long-lag points can identify the slope separately from a constant intercept in this idealized measurement model. Finite exposure causes motion blur, localization errors can be correlated, and overlapping increments reduce the number of independent observations. Those effects require an expanded observation model rather than interpreting every departure from $t^1$ as anomalous polymer dynamics.

## 10. A conservative trap can be in equilibrium [L40 17:50](https://www.youtube.com/watch?v=DQ_HLefO6Z8&t=1070s)

Add a potential energy $U(x)$ with force $-U'(x)$, keeping an unchanged constant-temperature bath. On times long compared with momentum relaxation, an overdamped approximation is
$$dx=-\frac{U'(x)}{\zeta}dt+\sqrt{2D}\,dW_t,\qquad D=\frac{k_BT}{\zeta}.$$
Its probability density obeys $\partial_t p=-\partial_x j$, with current $j=-U'p/\zeta-D\partial_xp$. Setting $j=0$ gives $p_{\rm eq}(x)\propto e^{-U(x)/(k_BT)}$ when that density is normalizable and boundaries are compatible. Thus an external conservative potential does not by itself imply a nonequilibrium system. A constant force on an unbounded line, a driven nonconservative circulation, or time-dependent forcing poses a different problem.

The thermal-bath covariance was fixed using equilibrium balance. Extending this Langevin equation to a driven tracer assumes that the solvent remains an appropriate thermal bath and that the chosen friction/noise approximation survives the drive. It does not make the equilibrium FDT valid for every active or strongly perturbed environment. If mobility depends on position, multiplicative noise and a consistent thermal drift must be specified; the constant-friction equation above does not settle that case.

For $U=k_sx^2/2$ with $k_s\gt0$, the restoring drift is *negative*: $dx=-(k_s/\zeta)x\,dt+\sqrt{2D}\,dW_t$. The captioned final expression's sign is resolved by differentiating the stated potential. A positive drift would amplify displacement and have no normalizable harmonic equilibrium. Define $\tau_x=\zeta/k_s$. Solving the stable linear equation gives $\langle x^2\rangle=k_BT/k_s$, $C_x(t)=(k_BT/k_s)e^{-|t|/\tau_x}$, and
$$M_{\rm trap}(t)=\frac{2k_BT}{k_s}(1-e^{-t/\tau_x}).$$
The plateau is twice the equilibrium position variance. At intermediate times long compared with inertia but short compared with $\tau_x$, the initial slope is still $2D$.

With the numerical sphere above and $k_s=10^{-6}$ N m $^{-1}$, $\tau_x\simeq9.42$ ms and the equilibrium position RMS is about 64.4 nm. Applying a constant small force $f_0$ shifts the mean toward $f_0/k_s$ with factor $1-e^{-t/\tau_x}$. Solving the mean equation gives $\langle x(t)\rangle=f_0[C_x(0)-C_x(t)]/(k_BT)$ for an initially equilibrated trap. Here a measurable relaxation response and an equilibrium covariance encode the same parameters. A plateau in the laboratory's trajectory therefore need not indicate failed thermal agitation; it can indicate confinement.

A simulation can create a false temperature even for this simple model. Euler stepping at interval $h$ uses $x_{n+1}=(1-h/\tau_x)x_n+\sqrt{2Dh}Z_n$, where $Z_n$ are independent standard normals. Its stationary variance, obtained by solving the variance recurrence, is $(k_BT/k_s)/(1-h/(2\tau_x))$ when $0\lt h\lt2\tau_x$. At $h=\tau_x/2$ it is one third too large. Exact Gaussian stepping instead uses the exponential decay and variance $(k_BT/k_s)(1-e^{-2h/\tau_x})$. A stable-looking simulated trajectory is not enough to establish the correct equilibrium distribution.

![An equilibrium oscillator has odd position-velocity cross-correlation, and a harmonic trap has a finite mean-squared-displacement plateau with Euler sampling bias.](../figures/brownian-trap-symmetry.svg)

The oscillator counterexample and trap calculations use separate explicitly stated models. Even scalar autocorrelations do not establish even cross-correlations; finite-lag or numerical plateaus need physical and algorithmic interpretation.

## 11. A connected chain has internal motion as well as translation [L40 11:52](https://www.youtube.com/watch?v=DQ_HLefO6Z8&t=712s)

Representing an entire polymer by one effective tracer can describe a chosen center-of-mass observable, but it removes internal conformation changes. A bead–spring description retains bead positions $\mathbf r_i$ and an internal potential $U(\mathbf r_1,\ldots,\mathbf r_N)$. In the free-draining, equal-friction approximation each bead has $d\mathbf r_i=-\nabla_iU\,dt/\zeta_b+\sqrt{2k_BT/\zeta_b}\,d\mathbf W_i$, with independent bead Wiener processes. Here $N$ counts beads, $\zeta_b$ is their friction, and a three-dimensional Wiener process has independent unit-variance-rate components.

For a translationally invariant internal potential, summing bead forces gives $\sum_i\nabla_iU=0$. Dividing the summed equation by $N$ then gives center-of-mass diffusivity $D_{\rm cm}=k_BT/(N\zeta_b)$ within this approximation, while differences of bead coordinates still experience spring forces. This prepares the next module's Rouse calculation; it does not replace its normal-mode derivation or claim that L41–45 have already been read. Hydrodynamic interactions make bead noise and mobility coupled and invalidate the independent free-draining step.

Spring forces are external to a bead's isolated balance but internal to the whole chain. Their presence is compatible with equilibrium conformational fluctuations. The equilibrium free-energy model from earlier modules supplies restoring forces, while friction and bath fluctuations determine how the distribution is explored. Matching a chain's mean size alone cannot establish its relaxation time or validate a center-of-mass reduction for an internal-mode experiment.

## 12. Reproduce the stochastic model without a timestep excuse

[brownian\_motion.py](../labs/brownian_motion.py) checks the derived moment identities, direct covariance quadrature, exact Gaussian propagation, reversal counterexamples, and the trap variance recurrence. Its inputs are positive model mass, friction, temperature-energy and nonnegative lags; the teaching calculations use a declared dimensionless system as well as the assigned SI specimen. It writes a local JSON receipt and uses NumPy/SciPy. It does not fit experimental data or validate a real fluid's ultrafast drag law. A fixed random seed makes the ensemble comparison reproducible; stated sampling errors remain distinct from deterministic quadrature tolerances.

The finite-step free-particle sampler propagates position and velocity *jointly*. With $a=e^{-h/\tau_v}$, write $v'=av+\eta_v$ and $\Delta x=\tau_v(1-a)v+\eta_x$. The centered Gaussian innovations have
$$\begin{aligned}
\langle\eta_v^2\rangle&=(k_BT/m)(1-a^2),\\
\langle\eta_x\eta_v\rangle&=D(1-a)^2,\\
\langle\eta_x^2\rangle&=2D[h-2\tau_v(1-a)+\tfrac12\tau_v(1-a^2)].
\end{aligned}$$
These follow by integrating the same Wiener forcing with the two response kernels. Independent displacement and velocity noise would lose their cross covariance and misrepresent the trajectory even if a marginal variance looked plausible. The lab obtains the same matrix by independent kernel quadrature before drawing samples.

```
python labs/brownian_motion.py
python scripts/brownian_figures.py
```

The [saved numerical receipt](../qa/brownian-motion-lab.json) records the actual checks and errors; the two figures are regenerated by [brownian\_figures.py](../scripts/brownian_figures.py). At very small $h/\tau_v$, subtracting nearly equal exponentials requires stable evaluation or a series, so the sampler rejects numerically unresolved covariance rather than silently manufacturing negative variances. The figures' time points are stated model calculations and independently sampled endpoint ensembles, not an assertion of independent observations from one correlated movie.

## Exercises with worked solutions

### 1. Repair the cube calculation and its interpretation

For a water-density cube of side 1 micrometer at 300 K, compute its mass and one-axis thermal speed. Why does their product with one second not predict its observed displacement?

Solution

The volume is $10^{-18}$ m $^3$, so the mass is $10^{-15}$ kg. Equipartition gives $\sqrt{4.141947\times10^{-21}/10^{-15}}\simeq2.04\times10^{-3}$ m s $^{-1}$. A one-second displacement of 2.04 mm would require the same velocity to persist for a second. Repeated momentum exchange destroys that persistence. The displacement requires a velocity covariance or its integrated diffusion coefficient; the cube's hydrodynamic friction has not even been specified by this calculation.

### 2. What can stationarity prove about a cross-correlation?

Derive the general negative-lag relation, then give an equilibrium counterexample to evenness of every cross-correlation.

Solution

Shift $\langle\delta A_i(-t)\delta A_j(0)\rangle$ by $t$, then commute its classical factors: $C_{ij}(-t)=C_{ji}(t)$. This exchanges labels rather than proving equality to $C_{ij}(t)$. For the canonical oscillator, $C_{xv}(t)=k_BT\sin(\omega t)/(m\omega)$ is odd because position and velocity have opposite reversal parity. It is nonzero at general times while the process remains stationary and in equilibrium.

### 3. Find a stationary system that is not in equilibrium

Use the rotating two-dimensional process to calculate its stationary current. Explain why even scalar autocorrelations do not rescue an equilibrium interpretation.

Solution

The Gaussian density has $\nabla p=-(a/D_0)\mathbf Xp$. Substituting into $\mathbf j=(-a\mathsf I+\Omega\mathsf J)\mathbf Xp-D_0\nabla p$ cancels the damping and diffusive radial terms, leaving $\Omega\mathsf J\mathbf Xp$. At $\Omega\ne0$ this is sustained circulation. Its scalar covariance is $(D_0/a)e^{-a|t|}\cos(\Omega t)$ and is even, as stationarity already requires. Detailed balance concerns reversed path probabilities or currents, not only a scalar function's symmetry.

### 4. Recover the factor of two in thermal forcing

Set $\langle R(t)R(t')\rangle=A_R\delta(t-t')$ and derive $A_R$ using the stationary velocity variance. What units must it have?

Solution

The stationary noise convolution gives $\langle v^2\rangle=A_Rm^{-2}\int_0^\infty e^{-2s/\tau_v}ds=A_R/(2m\zeta)$. Equating to $k_BT/m$ gives $A_R=2\zeta k_BT$. Since the delta function is inverse time, the covariance strength has units N $^2$ s, consistent with $(\mathrm{kg}/\mathrm{s})(\mathrm{kg\,m^2}/\mathrm{s^2})$. It is not the variance of a finite force evaluated at a mathematical point.

### 5. Quantify a premature diffusion estimate

A researcher estimates $D$ from $M(t)/(2t)$ at $t=10\tau_v$. Find the relative error and distinguish it from the error of a local late-time slope.

Solution

The ratio to the true diffusivity is $1-(1-e^{-10})/10\simeq0.90000454$, about ten percent low. The local slope divided by two is $D(1-e^{-10})$, only about $4.54\times10^{-5}$ relatively low. The intercept correction persists in the through-origin ratio after the local transient slope has nearly relaxed. One must specify the actual fitting procedure before assigning its error.

### 6. Distinguish localization, drift and confinement

How do independent localization errors, constant drift and a harmonic trap modify the long-lag free-particle MSD? Which extra measurements help separate them?

Solution

Independent localization adds a lag-independent $2\sigma_{\rm loc}^2$ at distinct samples. Constant drift adds $u^2t^2$ to an uncentered displacement square and a nonzero mean displacement $ut$. A stationary harmonic trap makes the true MSD tend to $2k_BT/k_s$. Mean displacement identifies steady drift; multiple lags help distinguish an offset, a linear regime and a plateau; calibration of localization and exposure tests the observation model. A single power-law fit cannot uniquely identify those mechanisms.

### 7. Diagnose a sign and a timestep

A code for $U=k_sx^2/2$ uses positive drift $+(k_s/\zeta)x$ and reports a stable equilibrium after clipping positions. A corrected Euler code uses $h=\tau_x/2$. Diagnose both.

Solution

The force is $-U'=-k_sx$, so positive drift is anti-restoring. Clipping introduces an artificial boundary and changes the model rather than repairing the equilibrium. With the correct sign, Euler's variance recurrence is $s^2=(1-h/\tau_x)^2s^2+2Dh$. At $h=\tau_x/2$, its solution is $(k_BT/k_s)/(1-1/4)=4k_BT/(3k_s)$, one third too high. Exact stepping or a controlled small-step extrapolation is needed for the intended variance.

### 8. Why must the exact sampler correlate its innovations?

Use the two integrated Wiener kernels to recover $\langle\eta_x\eta_v\rangle$. What would be lost by drawing them independently?

Solution

The velocity kernel is $\sqrt{2\zeta k_BT}\,e^{-(h-s)/\tau_v}/m$ and the displacement kernel is $\sqrt{2\zeta k_BT}(1-e^{-(h-s)/\tau_v})/\zeta$. Their product integrates to $2D[(1-a)-\tfrac12(1-a^2)]=D(1-a)^2$. Both responses contain the same unresolved momentum kicks. Independent sampling erases that common history and gives the wrong joint position–velocity law even if both separate marginal variances are supplied correctly.

### 9. Carry the bath model to a connected chain

For $N$ identical free-draining beads with a translationally invariant internal energy, derive center-of-mass diffusivity. Does that value determine every bead's short-lag displacement?

Solution

Sum the bead equations: pair/internal forces cancel under translation, and the center noise is $N^{-1}\sum_i\sqrt{2k_BT/\zeta_b}\,d\mathbf W_i$. Independence makes its covariance rate $2k_BT/(N\zeta_b)$ per coordinate, giving $D_{\rm cm}=k_BT/(N\zeta_b)$. A bead additionally participates in internal conformational modes, so its displacement need not be a center-of-mass random walk at every lag. Correlated hydrodynamic noise would also require a different summation of the mobility and covariance matrices.

## Source and review boundaries

The source spine is L36–40, read in full from the retained selected captions. [The source ledger](../source-map.html#module-09) maps all major topics, numbers and qualifications, distinguishes reconstructed mathematics from source statements, and records primary-source access. The equilibrium-oscillator, rotating-process, exact-crossover, measurement, trap-timestep and sampler examples are original teaching constructions. No full audiovisual or independent specialist review is claimed. The primary document scans and selected-page checks are retained locally; they are not lecture video frames.

These results assume a classical thermal bath, a stated coarse-graining scale and constant coefficients where used. They do not establish a universal Gaussian or memoryless law for all polymer environments. The next unit develops the chain's modes rather than treating a successful tracer calculation as a completed theory of polymer dynamics.

[Course reader](../index.html) · [Markdown notes](09-brownian-motion.md) · [Source ledger](../source-map.html#module-09) · [Checks and limits](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/QA.md)