# Interactions, solvent quality, scaling, and shape

A solvent changes the statistical weight of contacts. A longer chain amplifies their collective effect, and a scalar size conceals much of the resulting geometry.

## The same molecule in three solvent conditions

A laboratory holds polymer chemistry and contour length fixed while changing solvent composition or temperature. One condition produces a larger coil, another approximately ideal statistics, and a third a compact object. At higher concentration the coils interpenetrate. Meanwhile, images of individual dilute coils appear elongated even though scattering from the solution is isotropic.

We need a model that connects solvent-mediated contacts to size, identifies the range where a single-chain calculation applies, and measures shape without confusing an average over orientations with the shape of each molecule. The working chain has $N\gg1$ effective segments of statistical length $b$, contour length approximately $Nb$, and short-range nonbonded interactions. Its characteristic size $R$ will be a scaling variable: numerical prefactors relating it to end-to-end or gyration size are not fixed by the Flory approximation.

**Contents**

* [Contacts and solvent quality](#contacts)
* [A contact model with defined coefficients](#virial)
* [Swelling and its crossover](#good)
* [Stabilizing a globule](#poor)
* [Dimension and self-similarity](#dimension)
* [Overlap and concentration](#overlap)
* [Gyration tensors and invariants](#tensor)
* [Which shape average?](#averages)
* [Computational investigation](#lab)
* [Worked exercises](#exercises)

## 1. Spatially nearby segments need not be nearby along the contour [L15 00:24](https://www.youtube.com/watch?v=VVGuNJYKsIw&t=24s)

In an ideal-chain model, local chemistry may already be encoded in $b$ or a persistence length. A nonbonded contact introduces a different dependence: segments far apart along the contour can interact when their positions approach in physical space. A self-avoiding walk excludes overlaps with the entire earlier walk, whereas a non-reversing walk excludes only an immediate backstep. Changing the latter rule cannot reproduce the former ensemble.

Let $u_{\mathrm{eff}}(r;T)$ describe a coarse-grained pair interaction at separation $r$, after the surrounding solvent has been integrated out at specified conditions. It is a potential of mean force, hence a free-energy quantity that can contain both enthalpic and entropic effects. We choose its zero at infinite separation. This convention makes negative values favorable relative to separated segments, but a force depends on $-du_{\mathrm{eff}}/dr$, not merely the sign of the potential. A well has both attractive and repulsive sides.

The ratio $\beta u_{\mathrm{eff}}$, with $\beta=1/(k_BT)$, compares one contact's free-energy scale with thermal energy. It does not provide a sharp rule that contacts weaker than $k_BT$ may be neglected. A long chain has many possible pairs; collectively weak contacts can produce substantial swelling or collapse. We will derive the chain-length-dependent perturbation parameter rather than impose an individual-contact threshold.

Water illustrates why the solvent must enter the model. Favorable hydration can stabilize separated polar groups; association of poorly hydrated surfaces can instead reduce the solvent free-energy cost. A cartoon that counts a fixed number of hydrogen bonds per water molecule is insufficient to determine the sign or temperature dependence of the effective interaction. Molecular geometry, solvent rearrangement, entropy, and specific chemical groups matter. A hydrophilic or hydrophobic label is a useful first description, not a quantitative contact potential for every temperature and composition.

Likewise, a cloudy solution may signal collective phase separation or aggregation. A compact isolated chain and a macroscopic polymer-rich phase are different objects. The single-chain theory below cannot decide a whole solution's coexistence curve. It also assumes equilibrium: a precipitate or glass can have slow kinetics that prevent equilibration during an experiment.

## 2. The excluded-volume parameter measures a net statistical effect [L16 02:31](https://www.youtube.com/watch?v=Q3d4l5cHnSs&t=151s)

For a short-range, isotropic effective pair potential, adopt the convention

$$v=\int_{\mathbb R^3}\left[1-e^{-\beta u_{\mathrm{eff}}(r)}\right]d^3r=2B_2.$$

Here $B_2$ is the ordinary second virial coefficient of the corresponding effective segment pair problem, and $v$ has units of volume. This is not the polymer solution's molecular second virial coefficient without further coarse graining. The Boltzmann factor compares the pair's configurational weight with its noninteracting value. A repulsive core contributes positively; an attractive well contributes negatively. Even a potential with an impenetrable core can therefore have net $v<0$.

Only for a weak potential throughout the important integration region may one expand $1-e^{-\beta u}\simeq\beta u$. An infinite hard core invalidates that expansion but gives a finite contribution to $v$, because the bracket saturates at one. An unscreened Coulomb potential decaying as $1/r$ is also outside this short-range contact treatment: the large-distance integral does not converge in three dimensions. A screened interaction may admit a local approximation on scales much larger than its screening length, provided its other coarse-graining assumptions hold.

Define the instantaneous segment number density $c(\mathbf r)=\sum_{i=1}^{N}\delta^{(3)}(\mathbf r-\mathbf r_i)$, with units of inverse volume. The Dirac delta is a distribution, characterized by $\int f(\mathbf r)\delta^{(3)}(\mathbf r-\mathbf r_i)d^3r=f(\mathbf r_i)$, rather than an ordinary function assigned a finite value at a point. A coarse-grained contact model uses a narrow regularized delta or a density smoothed over a finite cell.

The two-segment contact contribution can be written as $U_2/(k_BT)=(v/2)\sum_{i\ne j}\delta_a^{(3)}(\mathbf r_i-\mathbf r_j)$, where $a$ denotes the regularization scale. The factor one half avoids counting an unordered pair twice. The diagonal $i=j$ is excluded; otherwise the continuum shorthand contains an unphysical self-contact. Very near contour neighbors may also be excluded if their interactions are already absorbed in the segment model. This bookkeeping must be consistent when $b$ and $v$ are calibrated.

In a density representation the same two-body term becomes approximately $(v/2)\int c^2d^3r$, with self terms subtracted or absorbed in conformation-independent constants. A three-body term introduces a coefficient $w$ with units of volume squared:

$$\frac{F_{\mathrm{int}}}{k_BT}\simeq\int d^3r\left[\frac v2c(\mathbf r)^2+\frac w6c(\mathbf r)^3+\cdots\right].$$

Both terms are dimensionless after integration: $v c^2d^3r$ and $w c^3d^3r$ have no residual length units. The denominator six counts permutations of three distinct labels. This is an effective free-energy expansion; a third virial term need not require an irreducible three-particle microscopic force. Pairwise microscopic interactions already generate higher virial coefficients through correlated configurations. Unscreened electrostatics is not a suitable example of a genuinely nonadditive three-body potential.

Keeping only the first few terms requires a density regime and stable coefficients; short range alone does not guarantee convergence at arbitrary concentration. This local contact description belongs to the continuum approach developed in [Edwards's 1965 excluded-volume study](https://doi.org/10.1088/0370-1328/85/4/301). It connects a polymer's conformational probability to spatial contacts rather than replacing the chain with a gas of disconnected molecules.

## 3. Good, theta, and poor refer to specified conditions [L17 11:05](https://www.youtube.com/watch?v=pV6pBwrLGcY&t=665s)

With this convention, $v>0$ defines a good-solvent tendency toward swelling, $v<0$ a poor-solvent tendency toward association, and $v=0$ the cancellation of the leading two-body contribution at a theta condition. Theta does not mean that microscopic repulsions and attractions have disappeared. The remaining higher-body interactions, finite-length corrections, and local chemical stiffness still exist. Ideal-chain statistics at theta are a large-scale leading description; three dimensions also allow logarithmic theta corrections beyond this elementary treatment.

A common local parametrization is $v(T)=v_0(1-\Theta/T)$, where $v_0>0$ has units of volume and $\Theta$ is a temperature in kelvin. It describes a material whose solvent quality improves on heating through $\Theta$. Near that point, $v\simeq v_0(T-\Theta)/\Theta$. It is a material model over a stated range, not a universal temperature law. Coarse-grained segment length and higher coefficients can also change with temperature.

Some aqueous polymers instead become less soluble on heating. The original light-scattering study [“Solution Properties of Poly(N-isopropylacrylamide) in Water” (1990)](https://www.nature.com/articles/pj19903) measured chain properties and their temperature dependence. It supplies a concrete reminder that solvent quality must be measured for the polymer–solvent system. We do not assign a universal transition temperature here: concentration, molar mass, composition, and the distinction between a cloud point and a single-chain crossover matter.

For the running experiment, changing solvent therefore changes effective coefficients in a declared statistical model. It need not change the polymer's chemical connectivity, and it does not automatically preserve $b$. A comparison that attributes all size change to $v$ should either independently measure local stiffness or state the approximation that $b$ remains constant.

## 4. Flory's balance predicts swelling through an uncontrolled closure [L17 13:07](https://www.youtube.com/watch?v=pV6pBwrLGcY&t=787s)

Flory theory replaces a fluctuating conformation by a characteristic size $R$ and approximates its occupied volume as proportional to $R^3$. Treat the density inside as approximately uniform, $c\sim N/R^3$. The pair contribution then scales as $v c^2R^3\sim vN^2/R^3$. This is a strong closure: it ignores the detailed correlations and nonuniform density created by chain connectivity and self avoidance. Connectivity is retained in the Gaussian stretching penalty.

For a swollen flexible chain with $b\sqrt N\lesssim R\ll Nb$, retain the Gaussian stretching term and the repulsive pair term. One representative choice of otherwise undetermined prefactors is

$$\frac{F_F(R)}{k_BT}=\frac{3R^2}{2Nb^2}+\frac{vN^2}{2R^3},\qquad v>0.$$

The first term is an entropy cost of stretching, not covalent bond energy. The second is a coarse-grained contact free energy, not necessarily a purely enthalpic quantity. Minimizing this declared one-variable approximation gives

$$\frac1{k_BT}\frac{dF_F}{dR}=\frac{3R}{Nb^2}-\frac{3vN^2}{2R^4}=0,\qquad R^5=\frac12vb^2N^3.$$

The second derivative, $3/(Nb^2)+6vN^2/R^5$, is positive. The stationary radius is therefore a minimum for $R>0$. Dropping numerical prefactors,

$$R\sim b\left(\frac v{b^3}\right)^{1/5}N^{3/5},\qquad \langle R^2\rangle\sim N^{6/5}.$$

The length units check because $vb^2$ has units of length to the fifth power. This scaling relation fixes neither the exact gyration prefactor nor the ratio between endpoint and gyration sizes. Neither the uniform-density closure nor the use of Gaussian stretching has a small error parameter in the three-dimensional swollen regime. A narrative about favorable cancellation of errors explains its historical effectiveness; it is not a proof of an exact exponent.

Indeed, [Clisby's 2010 cubic-lattice pivot calculation](https://arxiv.org/abs/1002.0494) estimated the three-dimensional self-avoiding-walk exponent $\nu$, defined by $R\sim N^\nu$ as $N\to\infty$, as $\nu=0.587597(7)$, rather than $3/5$. Parentheses report the numerical uncertainty in the last digit. A [later high-precision analysis by Clisby and Dünweg, published in 2016 and archived in 2020](https://arxiv.org/html/2001.03138v1), reported $0.58759700(40)$. These are asymptotic numerical estimates within the short-range self-avoiding universality class, not exact mathematical values and not exponents for every biomolecular sequence or charged polymer. The Flory prediction remains valuable because it derives the direction, dimensional dependence, and approximate magnitude of swelling from a simple competition.

## 5. Weak contacts accumulate over a long chain [L15 contact comparison, extended](https://www.youtube.com/watch?v=VVGuNJYKsIw&t=24s)

Evaluate the pair penalty on an ideal coil of size $R_0\sim b\sqrt N$. It is of order $k_BT(v/b^3)\sqrt N$. Thus a useful dimensionless excluded-volume crossover variable in three dimensions is $z=(v/b^3)\sqrt N$. When $|z|\ll1$, the leading perturbation is small on the scale of the whole coil. When $z\gg1$, repulsive contacts collectively matter even if each microscopic contact is weak. For $v/b^3=0.01$, the crossover occurs around $N\sim10^4$ under this estimate.

The good-solvent Flory formula has $R/R_0\sim z^{1/5}$. It is inappropriate as $z\to0$: the stretching-only penalty would minimize at zero radius if the pair term vanished. That failure concerns the approximation's regime, not a physical collapse at theta. Compression has an entropy cost too. A useful computational interpolation adds a term proportional to $Nb^2/R^2$, while acknowledging that this is not the full exact distribution of gyration size.

For small positive $v$, a thermal blob contains $g_T$ segments such that the contact perturbation within it is of order one: $(v/b^3)\sqrt{g_T}\sim1$. Therefore $g_T\sim(b^3/v)^2$ and its size is $\xi_T\sim b\sqrt{g_T}\sim b^4/v$. Below $\xi_T$ a flexible subchain is approximately ideal; above it the chain behaves as a self-avoiding sequence of blobs. This construction requires $g_T\gg1$, $N\gg g_T$, and lengths above the local stiffness scale. It is an explanatory scaling extension to the lecture's ideal-versus-swollen comparison.

Combining $N/g_T$ blobs with exponent $\nu$ gives $R\sim\xi_T(N/g_T)^\nu=bN^\nu(v/b^3)^{2\nu-1}$. Substituting Flory's $\nu=3/5$ recovers its $v^{1/5}$ dependence. The result identifies which part of a coil may still look ideal near theta, and explains why a finite chain can display an apparent exponent between the ideal and swollen asymptotic values.

## 6. A negative pair term requires a stabilizing dense-state model [L18 00:24](https://www.youtube.com/watch?v=L4K43KD4b_E&t=24s)

Set $v<0$ in the two-term free energy above. For every positive $R$, both terms in its first derivative are positive; the free energy decreases without bound as $R\to0$ because the attractive $R^{-3}$ term dominates. There is no physical positive stationary radius. Although a negative number has a real negative fifth root, a negative radius cannot solve this size problem. The useful diagnosis is missing short-distance stabilization, not an imaginary fifth root.

Retain a positive third-order coefficient $w>0$. Under the same uniform-density closure, the interaction contribution is

$$\frac{F_{\mathrm{int}}}{k_BT}\simeq\frac{vN^2}{2R^3}+\frac{wN^3}{6R^6}.$$

At fixed solvent conditions deep enough in a large-$N$ compact regime, these contributions are extensive in $N$, while the omitted conformational and surface terms are subleading for the bulk density estimate. Differentiation gives $-3vN^2/(2R^4)-wN^3/R^7=0$, hence

$$R^3=-\frac{2w}{3v}N,\qquad c_{\mathrm{glob}}\sim\frac N{R^3}=-\frac{3v}{2w}>0,\qquad R\sim N^{1/3}.$$

The units are consistent: $w/v$ is a volume and $v/w$ an inverse volume. The prefactors belong to this chosen free-energy convention and volume estimate. Writing $c=N/R^3$ gives $F_{\mathrm{int}}/(Nk_BT)=vc/2+wc^2/6$, whose positive curvature $w/3$ confirms stability against this uniform density variation. Without $w>0$, the truncated model does not stabilize the globule.

A real globule has an interface with solvent. A positive surface tension contributes a term of order $R^2$, or $N^{2/3}$ at fixed density, affecting finite chains, nucleation, and shape. The virial truncation also becomes questionable if the inferred density approaches local packing density. Neither the prefactor nor a sharply uniform interior should be trusted in that regime. Near theta, the separation between bulk and surface regimes fails and a crossover description is needed.

The three useful leading size laws are therefore $N^{1/2}$ for ideal statistics, approximately $N^{0.588}$ for a long dilute good-solvent flexible chain in three dimensions, and $N^{1/3}$ for a dense compact globule. These refer to equilibrium scaling regimes. Aggregation of several chains can produce a compact scattering object without representing the collapse of one chain; the running laboratory must establish its aggregation number independently.

## 7. Dimensional generalization has a domain of validity [L19 02:44](https://www.youtube.com/watch?v=38ADWECqhF8&t=164s)

In $d$ spatial dimensions, replace the occupied volume estimate by $R^d$ and give $v_d$ units of length to power $d$. The Flory balance becomes $F/(k_BT)\sim R^2/(Nb^2)+v_dN^2/R^d$. Differentiating and balancing the two powers yields $R^{d+2}\sim v_db^2N^3$, so the formal prediction is $\nu_F=3/(d+2)$. The result is dimensionally consistent and gives $\nu_F=1$ in one dimension, $3/4$ in two, and $3/5$ in three.

The one-dimensional self-avoiding lattice walk is a useful exact check: after choosing its first direction it cannot reverse without revisiting a site, so it becomes a rod. It is not legitimate to extrapolate the formal Flory formula to arbitrarily high $d$. At an ideal coil, the contact perturbation scales as $(v_d/b^d)N^{2-d/2}$. It grows with $N$ below four dimensions, becomes marginal at four, and decreases above four. This identifies the upper critical dimension $d_c=4$: good-solvent chains have leading Gaussian exponent $1/2$ above it, with marginal logarithmic corrections at four. The formal expression $3/(d+2)<1/2$ for $d>4$ is outside the self-consistent swollen balance.

A compact uniform object instead has $N\propto R^d$ and exponent $1/d$. The mass-size or contour scaling relation $N\sim(R/b)^{d_f}$ gives $d_f=1/\nu$ in the applicable self-similar regime. In three dimensions an ideal chain has mass-size exponent two and a swollen chain approximately $1.70$. A globule has compact large-scale mass exponent three. A statistical fractal need not have a noninteger dimension; integer mass dimension alone also does not imply ordinary smooth microscopic geometry.

Self-similarity is statistical and bounded by physical cutoffs. A chain looks like local chemistry below its segment scale, may be ideal below a thermal blob, and takes its full finite-coil shape above its size. Moreover, counting contour segments with multiplicity differs from counting distinct occupied spatial sites. A recurrent one-dimensional random walk still obeys endpoint $R\sim\sqrt N$, but its set of visited sites cannot have geometric dimension two in a one-dimensional space. Always state what is counted before interpreting $1/\nu$ as a geometric dimension.

## 8. Overlap compares molecular number density with coil volume [L19 15:31](https://www.youtube.com/watch?v=38ADWECqhF8&t=931s)

A single isolated coil occupies a diffuse region rather than an impermeable sphere. Let $n_{\mathrm{ch}}$ be the number of chains per unit volume and $c=Nn_{\mathrm{ch}}$ the segment number concentration for monodisperse chains. Coil overlap begins, as a scaling crossover, when $n_{\mathrm{ch}}R^3\sim1$. Therefore

$$n_{\mathrm{ch}}^*\sim R^{-3},\qquad c^*\sim\frac N{R^3}\sim b^{-3}N^{1-3\nu}.$$

A fixed spherical-volume definition supplies an order-one geometrical factor; no exact packing transition is implied by drawing touching coil envelopes. For ideal chains the exponent of $N$ in $c^*$ is $-1/2$, for the Flory swollen approximation $-4/5$, and for compact globules zero. The latter means independence of $N$ at fixed interior density, not a universal numerical concentration equal to one. Using the numerical good-solvent exponent instead gives about $-0.763$.

Specify concentration units when applying the formula. If each effective segment has molar mass $m_s$ in grams per mole, then mass concentration is $\rho_m=c\,m_s/N_A$, provided the length-volume unit in $c$ is converted consistently. Chain molarity, segment molarity, and grams per liter are different. A quoted “millimolar polymer” value is ambiguous until the counted entity is stated.

For an illustrative scaling law $R=bN^{3/5}$ with $N=1000$ and $b=1$ nm, $R\simeq63.1$ nm and $c^*\simeq0.00398$ segments per cubic nanometer. If $m_s=100$ g/mol, this is about $0.661$ g/L and $6.61$ micromoles of chains per liter, omitting geometric prefactors. These are calculations from a stipulated size law, not predictions for a chemically identified polymer.

For $c\ll c^*$ the solution is dilute. At $c\gtrsim c^*$ it can be semidilute: coils interpenetrate while substantial solvent remains. Increasing concentration further eventually produces concentrated solutions and, without solvent, a melt. Overlap is a geometric/statistical criterion; entanglement requires additional chain-length and dynamical constraints and may occur at a substantially higher concentration. It should not be inferred merely from intersecting projected coil drawings. In poor solvent, macroscopic phase separation can pre-empt a homogeneous overlapping-globule construction.

As a scaling extension, a good-solvent semidilute correlation blob of size $\xi$ contains $g$ segments with $\xi\sim bg^\nu$ and $c\sim g/\xi^3$. Eliminate $g$ to obtain $\xi/b\sim(cb^3)^{-\nu/(3\nu-1)}$ and $g\sim(cb^3)^{-1/(3\nu-1)}$. The exponent denominator requires $3\nu>1$, and the construction requires a window between segment and whole-chain scales. At $c=c^*$ it returns $g\sim N$ and $\xi\sim R$. This correlation blob is not the same as a whole-coil envelope or a thermal blob, even though all three use the word “blob.”

## 9. A gyration tensor retains directional information [L20 00:24](https://www.youtube.com/watch?v=RVUGHaQCoJg&t=24s)

Size describes overall extent; shape describes the distribution of that extent among directions; structure includes spatial order and correlations. Two objects can have the same $R_g$ and quite different shapes, and two conformations with the same principal sizes can still have different internal structure. A tensor records more than the scalar radius but does not specify the full conformation.

For points with mass fractions $w_i>0$, $\sum_iw_i=1$, define $\mathbf q_i=\mathbf r_i-\mathbf r_{\mathrm{cm}}$ and the gyration tensor

$$S_{\alpha\beta}=\sum_iw_iq_{i\alpha}q_{i\beta},\qquad \alpha,\beta\in\{x,y,z\}.$$

The two component indices here are free, not summed. Equal-mass nodes have $w_i=1/n$, where $n$ is the number of nodes; a chain of $N$ links has $n=N+1$ in the discrete convention used by the laboratory's simulation. The distinction is small asymptotically but matters for exact short-chain tests. Every tensor component has units of length squared.

The matrix is real symmetric. For any real vector $\mathbf a$, $\mathbf a^TS\mathbf a=\sum_iw_i(\mathbf a\cdot\mathbf q_i)^2\ge0$, so it is positive semidefinite. Its three eigenvalues are real and nonnegative. Order them as $\lambda_1\ge\lambda_2\ge\lambda_3\ge0$. The associated orthogonal eigenvectors define the principal axes, and $\sqrt{\lambda_i}$ are the principal root-mean-square spreads. An eigenvalue is a squared length, not an axis length. In particular, a uniform thin rod of length $L$ has $\lambda_1=L^2/12$, not $L^2$.

Translating every position leaves $\mathbf q_i$ and the whole tensor unchanged. Under a rotation $Q$, $S$ changes to $QSQ^T$, so its eigenvalues and scalar invariants remain unchanged. Degenerate eigenvalues make the associated eigenvectors nonunique; their invariant subspace and eigenvalues remain meaningful. A program should use a symmetric eigensolver and tolerate tiny roundoff errors rather than interpret numerical eigenvector flips as physical rotations.

The characteristic polynomial is $\det(\lambda I-S)=\lambda^3-I_1\lambda^2+I_2\lambda-I_3$, where

$$I_1=\operatorname{tr}S=\lambda_1+\lambda_2+\lambda_3=R_g^2,\qquad I_2=\lambda_1\lambda_2+\lambda_2\lambda_3+\lambda_3\lambda_1,\qquad I_3=\det S=\lambda_1\lambda_2\lambda_3.$$

The respective units are length squared, fourth power, and sixth power. These invariants can often be computed without diagonalization; the eigenvectors are needed when orientation relative to an external field, channel, or flow is itself of interest. Diagonalizing in each conformation captures its shape, while preserving the laboratory-frame tensor captures alignment with the apparatus. Both are useful measurements with different questions.

For a homogeneous solid ellipsoid with semiaxes $a_1,a_2,a_3$, a rescaling of the unit ball gives $\lambda_i=a_i^2/5$. Two comparable large eigenvalues and one smaller one describe an oblate, flattened object. One large eigenvalue and two comparable smaller ones describe a prolate, elongated object. Three unequal eigenvalues describe a triaxial case. These are equivalent-ellipsoid descriptions of a second moment, not proof that the actual polymer has a sharp ellipsoidal boundary.

## 10. Derive a bounded shape measure before averaging it [L20 21:23](https://www.youtube.com/watch?v=RVUGHaQCoJg&t=1283s)

Raw axis ratios can diverge when a principal spread vanishes. For a nonzero-size conformation, define relative shape anisotropy by

$$\kappa^2=\frac{I_1^2-3I_2}{I_1^2}=\frac{3\operatorname{tr}(S^2)}{2[\operatorname{tr}S]^2}-\frac12.$$

Some authors call this an asphericity; other authors use that name for dimensional combinations or different ensemble averages. A name alone does not identify the observable. Our $\kappa^2$ is dimensionless and is defined separately for each conformation. The superscript is conventional notation, not an instruction to square the displayed expression again.

Expand $I_1^2$ and collect cross terms to get

$$I_1^2-3I_2=\frac12\left[(\lambda_1-\lambda_2)^2+(\lambda_2-\lambda_3)^2+(\lambda_3-\lambda_1)^2\right].$$

This identity proves nonnegativity and shows the correct counting: each unordered pair appears once inside the brackets, with a factor one half. Since $I_2\ge0$, the original numerator is at most $I_1^2$, giving $0\le\kappa^2\le1$. Equal eigenvalues give zero. A thin rod has eigenvalues $(\lambda,0,0)$ and gives one. An infinitesimally thin circular disk has $(\lambda,\lambda,0)$ and gives one quarter. A collapsed point has $I_1=0$ and no defined shape by this ratio; a numerical implementation should reject it explicitly.

In $d>1$ dimensions, a normalized expression is $\kappa_d^2=[d\,\operatorname{tr}(S^2)/I_1^2-1]/(d-1)$. The inequalities $I_1^2/d\le\operatorname{tr}(S^2)\le I_1^2$ follow respectively from Cauchy–Schwarz and the nonnegative eigenvalues. They establish the same zero-to-one bounds. The three-dimensional pair-difference factor cannot be generalized merely by inserting a new spatial dimension without checking the pair-counting convention.

One scalar does not distinguish all shapes: several different eigenvalue triples share the same $\kappa^2$. To distinguish prolate from oblate configurations, retain more invariants or the ordered normalized eigenvalues. The research study [Aronovitz and Nelson, “Universal Features of Polymer Shapes” (1986)](https://nelson.hsites.harvard.edu/publications/universal-features-polymer-shapes) treats rotationally invariant polymer-shape quantities and their universal long-chain behavior. Its central connection here is that shape statistics can remain informative after an overall scale and orientation are removed. Our algebra above establishes the stated normalization directly; no numerical shape constant is imported from that paper.

## 11. A spherical average does not imply spherical molecules [L20 05:40](https://www.youtube.com/watch?v=RVUGHaQCoJg&t=340s)

For an isotropic unconfined ensemble, rotational symmetry implies $\langle S\rangle=\langle R_g^2\rangle I/3$. This statement holds even for freely rotating rigid rods. In a rod's own frame the tensor is $\operatorname{diag}(L^2/12,0,0)$; averaging its uniformly distributed orientation gives $L^2I/36$. Thus evaluating shape from the eigenvalues of the averaged tensor would assign zero anisotropy to an ensemble consisting exclusively of rods.

Instead diagonalize each conformation, order its eigenvalues, and then form the desired statistics. The operation of sorting eigenvalues and averaging does not commute with averaging the tensor. For the chain ensemble, $\langle\lambda_1\rangle\ge\langle\lambda_2\rangle\ge\langle\lambda_3\rangle$ can therefore coexist with equal average laboratory-frame diagonal components. A single freely jointed chain is generally aspherical even though its ensemble has no preferred direction.

There is a second noncommuting operation. The mean anisotropy $\langle\kappa^2\rangle$ differs from the ratio of averages

$$\widehat A=\frac{\langle I_1^2-3I_2\rangle}{\langle I_1^2\rangle}=\frac{\langle\kappa^2R_g^4\rangle}{\langle R_g^4\rangle}.$$

The latter weights larger conformations by $R_g^4$ rather than giving every conformation equal weight. Equivalently, $\widehat A-\langle\kappa^2\rangle=\operatorname{Cov}(\kappa^2,R_g^4)/\langle R_g^4\rangle$. Neither is inherently an incorrect observable, but they cannot be compared without matching definitions. An average gyration tensor, a mean of sorted eigenvalues, a mean of ratios, and a ratio of means are four different outputs. The distinction is explicit in [Blavatska, von Ferber, and Holovatch's 2010 original study, equation 3 and the discussion following it](https://icmp.lviv.ua/sites/default/files/articles/blavatska-vonferber-holovatch_physleta.pdf).

![Nearly equal eigenvalues of the average laboratory tensor contrast with the widely separated mean ordered eigenvalues of individual ideal chains.](../figures/05-shape-averaging.svg)

Computed from 20,000 independent freely jointed chains of 100 unit links. The first operation erases intrinsic shape by averaging over random orientations. The second preserves it. Values and seed are in the executable lab; no interacting-chain dynamics is simulated.

An external channel or flow breaks laboratory-frame rotational symmetry. For confinement in a cylinder narrower than the free coil, transverse spread is restricted and longitudinal extension may increase. The laboratory tensor can then show a preferred axis. A chain-fixed tensor still characterizes intrinsic shape but loses information about its orientation relative to the channel. Store both if the scientific question involves alignment, and distinguish equilibrium confinement from deformation driven by flow.

## 12. A computational experiment with explicit claims

The file [solvent\_scaling.py](../labs/solvent_scaling.py) checks a square-well virial integral, minimizes a declared Flory interpolation, tests tensor invariance and geometric limits, and samples independent ideal chains. It requires NumPy and SciPy. Its saved results are in [the numerical receipt](../qa/solvent-scaling-lab.json); [solvent\_figures.py](../scripts/solvent_figures.py) generates the figures from these same models.

The illustrative interpolation is $F/(k_BT)=\tfrac32[R^2/(Nb^2)+Nb^2/R^2]+vN^2/(2R^3)+wN^3/(6R^6)$. The added compression term makes the noninteracting case minimize at $b\sqrt N$ when $w=0$. For the plotted curves $w=b^6$; its positive theta contribution preserves the $N^{1/2}$ power while changing a prefactor. Minimization is over logarithmic radius to enforce positivity. This is not an exact free energy of $R_g$, a molecular simulation, or a procedure for estimating the true self-avoiding exponent.

```
python labs/solvent_scaling.py
python scripts/solvent_figures.py
```

![The declared mean-field minimized size divided by ideal size grows with segment count for positive v, stays constant for zero v, and decreases for negative v.](../figures/05-flory-crossover.svg)

Numerical minima of the stated interpolation, with $v/b^3=0.2,0,-0.2$ and $w/b^6=1$. Large-$N$ fitted slopes over $10^6$–$10^8$ are about 0.5991, 0.5000, and 0.3332. They validate the model implementation, not its accuracy for a real polymer.

The independent-chain sample gives $\langle\kappa^2\rangle=0.39477$ with estimated standard error $0.00134$, while $\widehat A=0.52557$. Mean sorted eigenvalues are approximately $(12.9168,2.8884,1.0794)b^2$, despite almost equal diagonal components of the average laboratory tensor. The scalar $\langle R_g^2\rangle=16.8846b^2$ agrees within sampling error with the exact finite-node value $N(N+2)b^2/[6(N+1)]=16.8317b^2$. This links a new shape calculation to an independent analytic size test.

To extend the experiment responsibly, vary sample count and segment count, inspect error bars, and compare multiple independent seeds. An interacting-chain simulation needs an appropriate equilibrium measure and an equilibration analysis; deleting overlaps from naively grown walks generally changes sampling weights. A numerical log-log slope from short chains is also affected by crossover and finite-length corrections. Those difficulties motivate the Monte Carlo methods developed in the next module.

## Worked exercises

### 1. A hard core does not force positive net excluded volume

A pair potential is infinite for $r<a$, equals $-\epsilon$ for $a\le r<\ell a$ with $\ell>1$, and is zero outside. Derive $v$ and its zero. Distinguish $a$ from the radius of an individual hard sphere.

Solution

The core contributes the integration volume $4\pi a^3/3$. In the well the integrand is $1-e^{\beta\epsilon}$, and the shell volume is $4\pi a^3(\ell^3-1)/3$. Thus $v=(4\pi a^3/3)[1-(\ell^3-1)(e^{\beta\epsilon}-1)]$. Setting the bracket to zero gives $\beta\epsilon=\ln[1+1/(\ell^3-1)]$. For $\ell=1.5$ this is approximately 0.351398, as checked by direct radial quadrature. Deeper attraction makes $v$ negative despite the core. Here $a$ is the center-to-center contact distance; for equal hard spheres their individual radius is $a/2$. Mistaking that radius for $a$ would change the core volume by a factor of eight.

### 2. Diagnose the failed poor-solvent minimum

Using $F/(k_BT)=3R^2/(2Nb^2)+vN^2/(2R^3)$ with $v<0$, show why the model fails for a positive radius. Then stabilize it with the cubic density term.

Solution

The derivative is $3R/(Nb^2)-3vN^2/(2R^4)>0$ for all $R>0$, and $F\to-\infty$ as $R\to0$. A formal negative real fifth root is irrelevant because radius is positive. Add $wN^3/(6R^6)$ with $w>0$; it dominates positively as $R\to0$. In the large dense globule, balance the two interaction derivatives to get $R^3=-2wN/(3v)$. The density is $-3v/(2w)$, independent of $N$ at fixed coefficients. This balance predicts the bulk scaling only; surface energy and near-theta crossover remain outside it.

### 3. A tiny pair coefficient can matter

Suppose $v/b^3=0.02$. Estimate the thermal-blob segment count and determine whether chains with $N=100$ and $N=10^6$ are in a strong swollen asymptotic regime.

Solution

The ideal-coil perturbation is $z=0.02\sqrt N$. It equals 0.2 and 20 for the two chains. The thermal blob has $g_T\sim(1/0.02)^2=2500$ segments and $\xi_T\sim50b$. The shorter chain lies below one thermal blob and is approximately ideal on this criterion. The long chain contains about 400 blobs, so there is room for swollen statistics above $\xi_T$, subject to finite-size corrections and dilution. The calculation does not imply that every microscopic pair interaction exceeds $k_BT$.

### 4. Find the upper critical dimension from contact counting

Estimate the pair term on an ideal coil in $d$ dimensions. Explain why mechanically substituting $d=6$ in the Flory exponent is unreliable.

Solution

With $R_0=b\sqrt N$, the dimensionless pair contribution is $v_dN^2/R_0^d=(v_d/b^d)N^{2-d/2}$. At $d=6$ it decreases as $N^{-1}$, so contacts do not drive a strong stretched balance for sufficiently long weakly interacting chains. The formal $\nu_F=3/8$ is smaller than the Gaussian value and contradicts the assumed swollen regime. Leading good-solvent statistics above four dimensions are Gaussian; at four the simple power count is marginal and cannot settle logarithmic corrections.

### 5. Convert overlap concentration without confusing chains and segments

A model chain has $N=1000$, $b=1$ nm, $R=bN^{3/5}$, and effective-segment molar mass 100 g/mol. Compute scaling estimates of chain number density, segment number density, chain molarity, and mass concentration at overlap.

Solution

The stipulated radius is 63.0957 nm, so $R^3=251188.6$ nm$^3$. Chain number density is $3.9811\times10^{-6}$ nm$^{-3}$; segment number density is $0.0039811$ nm$^{-3}$. One liter is $10^{24}$ nm$^3$, so the chain molarity is $(3.9811\times10^{-6})(10^{24})/N_A=6.6107\times10^{-6}$ mol/L. Chain molar mass is $10^5$ g/mol, giving 0.66107 g/L. Segment molarity is 1000 times the chain molarity. These estimates omit order-one coil-volume prefactors and assume a monodisperse unaggregated population.

### 6. Verify rotationally invariant shape

A conformation has eigenvalues $(9,1,1)$ nm$^2$. Calculate $R_g$, $I_2$, and $\kappa^2$. Can these tell you whether its most extended axis points along the laboratory's flow direction?

Solution

$I_1=11$ nm$^2$, so $R_g=\sqrt{11}$ nm. $I_2=9+1+9=19$ nm$^4$. Therefore $\kappa^2=(121-57)/121=64/121\simeq0.52893$. The repeated small eigenvalues describe a prolate second-moment ellipsoid. None of these invariants specifies its orientation. Compare the largest-eigenvalue eigenvector with the flow direction, or retain laboratory-frame tensor components. Translation leaves the entire centered tensor unchanged; rotation changes its components but preserves these invariants.

### 7. Construct two incompatible but legitimate ensemble averages

Consider two equally probable conformations: a sphere-like tensor with $R_g^2=1$ and $\kappa^2=0$, and a rod-like tensor with $R_g^2=3$ and $\kappa^2=1$. Find the mean anisotropy and the ratio of invariant averages.

Solution

The equal-conformation mean is $\langle\kappa^2\rangle=1/2$. Since $I_1^2=R_g^4$ takes values one and nine, the ratio is $\widehat A=(0\cdot1+1\cdot9)/(1+9)=0.9$. The factor one half cancels between numerator and denominator. The difference reflects weighting by the fourth power of size and does not indicate an arithmetic error. A paper or simulation should report its precise averaging convention before comparing shape numbers.

### 8. Use semidilute blobs as a consistency test

For good-solvent Flory exponent $\nu=3/5$, obtain the concentration powers of $\xi$ and $g$. Check their behavior at overlap and identify the invalidity of substituting a compact-globule exponent.

Solution

Substituting $3\nu-1=4/5$ gives $\xi/b\sim(cb^3)^{-3/4}$ and $g\sim(cb^3)^{-5/4}$. At $c^*b^3\sim N^{-4/5}$, these become $\xi/b\sim N^{3/5}$ and $g\sim N$, matching the whole coil. If $\nu=1/3$, the denominator vanishes because a compact object has a scale-independent interior density. The derivation no longer selects a variable correlation length from concentration; it cannot be extended by dividing by zero. In a poor solvent, stability and coexistence must also be considered.

## Source and review boundaries

Lecture spine: [15, nonbonded interactions and solvent examples](https://www.youtube.com/watch?v=VVGuNJYKsIw); [16, contact density and excluded volume](https://www.youtube.com/watch?v=Q3d4l5cHnSs); [17, virial expansion and good-solvent Flory theory](https://www.youtube.com/watch?v=pV6pBwrLGcY); [18, poor-solvent balance and scaling](https://www.youtube.com/watch?v=L4K43KD4b_E); [19, dimension and overlap](https://www.youtube.com/watch?v=38ADWECqhF8); [20, shape and gyration invariants](https://www.youtube.com/watch?v=RVUGHaQCoJg). Full normalized captions were read in sequence. Exact section spans, model qualifications, source provenance, and added research are recorded in [the source ledger](../source-map.html#module-05). The linked original research separates numerical exponent evidence from the Flory approximation. Thermal and correlation blobs, square-well integration, finite-node checks, and the computational experiments are explicit teaching extensions.

Review is caption-grounded assistant self-review, with analytic and numerical checks. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. Captions do not by themselves establish the exact board notation or an error by the speaker; potentially ambiguous expressions are resolved here by independent derivation. No full audiovisual or independent specialist review is claimed. All artifacts remain local.