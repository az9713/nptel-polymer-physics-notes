# Rubber elasticity and polymer networks

Permanent connectivity converts the entropy of fluctuating strands into a macroscopic restoring stress. Geometry and boundary conditions determine how that stress is measured.

## Can cross-linker concentration predict tensile force?

A network has a measured strand density and is stretched to twice its original length. Does its force double? Does every chemical strand contribute equally? Can a pressure multiplier make all normal stresses vanish in shear? Answering requires a statistical reference ensemble, a deformation rule, a constitutive model and a specified area convention. The affine Gaussian model supplies a controlled starting point, rather than a universal calibration for every gel.

**Contents**

* [Network assumptions](#network)
* [Conditional strand average](#average)
* [Shear modulus and normal stress](#shear)
* [Uniaxial extension and Young's modulus](#extension)
* [Finite extensibility and defects](#limits)
* [Other material closures](#closures)
* [Numerical checks](#lab)
* [Worked exercises](#exercises)

## 1. A strand is the chain between two junctions [L50 01:18](https://www.youtube.com/watch?v=WbnwMNifd2s&t=78s)

A polymer network contains junctions and connecting strands. A strand is usually a subchain of a precursor molecule, not the entire precursor. Random cross-linking produces a distribution of contour lengths and reference end-to-end vectors. Permanent covalent connectivity prevents unrestricted terminal translation of an ideal infinite network. Reversible associations and uncrossable-chain constraints instead have finite relaxation times; an entangled melt can look elastic over a short observation window and flow over a long one.

A dry permanent network is the present model. A swollen gel also exchanges solvent and stores mixing and possibly ionic free energy, so swelling combines network elasticity with chemical-potential balance. It is not obtained by merely lowering an elastic modulus. A connected solid may be soft in shear while nearly incompressible in volume; softness is not evidence that it has ceased to be a solid.

Assume isothermal, homogeneous deformation, affine strand-end motion $\mathbf R=F\mathbf R_0$, isotropic Gaussian reference strands, negligible deformation-dependent interaction energy, and a fixed population of elastically active strands. The number $n_s$ is active strands per reference volume, in m$^{-3}$. For the incompressible model current and reference volumes agree. Affine junction motion suppresses junction fluctuations; real topology, dangling chains and loops can invalidate a direct conversion from chemical cross-linker count to $n_s$.

## 2. Average the free-energy change over the prepared reference ensemble [L50 05:59](https://www.youtube.com/watch?v=WbnwMNifd2s&t=359s)

Let $N\ge1$ be a strand's number of Kuhn steps of length $b$. At fixed $N$, its Gaussian vector density is $P_0(\mathbf R_0\mid N)=[3/(2\pi Nb^2)]^{3/2}\exp[-3R_0^2/(2Nb^2)]$. In particular, $\langle R_{0i}R_{0j}\mid N\rangle=Nb^2\delta_{ij}/3$. A strand-length distribution $q_N$ satisfies $\sum_Nq_N=1$. The joint law is $q_NP_0(\mathbf R_0\mid N)$; replacing it by independent $P(\mathbf R_0)q_N$ would generally be wrong because the vector variance depends on length.

The Gaussian constrained strand free energy is $a(\mathbf R,N)=3k_BT R^2/(2Nb^2)+c(N,T)$. Only its deformation-dependent difference matters. Connectivity fixes the ensemble prepared at cross-linking; we average the change for those reference strands, rather than re-equilibrating every strand end independently after imposing a macroscopic shape. Write $C=F^TF$ and use the conditional second moment:

$$\begin{aligned}W(F)&=n_s\sum_Nq_N\frac{3k_BT}{2Nb^2}\left\langle\mathbf R_0^T(C-I)\mathbf R_0\mid N\right\rangle\\&=n_s\sum_Nq_N\frac{k_BT}{2}\operatorname{tr}(C-I)=\boxed{\frac{G}{2}(\operatorname{tr}C-3),\quad G=n_sk_BT.}\end{aligned}$$

The cancellation of $N$ is conditional: longer Gaussian strands are weaker springs but have proportionally larger mean-square reference span. It does not say their configurations or finite-extension limits are identical. The Gaussian model admits arbitrary vector lengths; for short strands or nearly taut strands that approximation fails. A broad $q_N$ can matter strongly beyond the quadratic regime.

$W$ has pressure units and is zero at $F=I$. For an incompressible deformation its trace form is frame indifferent and nonnegative, since the squared principal stretches have product one and sum at least three. This energy alone is not a compressible equation of state; an independent volumetric term or incompressibility constraint is required. The derivation fills the explicit Gaussian average left implicit in the source discussion.

## 3. Shear identifies $G$ but does not remove normal stresses [L50 19:27](https://www.youtube.com/watch?v=WbnwMNifd2s&t=1167s)

Using the preceding module's work-conjugate derivative gives $\sigma=G B-pI$, where $B=FF^T$ and $p$ enforces incompressibility. Under $x=X+\gamma Y$, $y=Y$, $z=Z$, one has $F=I+\gamma\mathbf e_x\otimes\mathbf e_y$, $J=1$, and

$$B=\begin{pmatrix}1+\gamma^2&\gamma&0\\\gamma&1&0\\0&0&1\end{pmatrix},\quad W=\frac{G\gamma^2}{2},\quad \sigma_{xy}=G\gamma,\quad N_1=\sigma_{xx}-\sigma_{yy}=G\gamma^2,\quad N_2=\sigma_{yy}-\sigma_{zz}=0.$$

The modulus is therefore $d\sigma_{xy}/d\gamma=G$. Its units follow from energy per strand times strands per volume. A shear component linear in $\gamma$ coexists with a quadratic first normal-stress difference. Pressure shifts all diagonal components equally and cannot cancel $N_1$. Setting $p=G$ makes $\sigma_{yy}=\sigma_{zz}=0$ and leaves $\sigma_{xx}=G\gamma^2$. Setting $p=G(1+\gamma^2)$ instead makes $\sigma_{xx}=0$ but gives $\sigma_{yy}=\sigma_{zz}=-G\gamma^2$.

The source's worked shear geometry and attempt to infer pressure from an unloaded normal direction motivate this check. An imposed homogeneous shear cannot simultaneously have every diagonal component zero in this constitutive model when $\gamma\ne0$. Boundary tractions must match the full tensor; an imposed displacement can generate reactive normal forces. This is an independently derived consistency requirement, not a claim about exact board wording from captions.

At $T=300$ K and $n_s=10^{25}$ m$^{-3}$, the declared ideal model gives $G=4.141947\times10^4$ Pa. The ideal-gas isothermal bulk modulus $K_T=nk_BT$ has the same dimensional structure but counts gas molecules rather than strands and describes compression rather than shear. A gas has zero equilibrium static shear modulus. Equal-looking formulas do not imply equal modes of response or universal numerical softness.

## 4. Axial extension exposes the area convention [L51 07:56](https://www.youtube.com/watch?v=CLr1OtAC7wo&t=476s)

Stretch the $z$ direction by $\lambda>0$ with equal transverse contractions and incompressibility. The map is $F=\operatorname{diag}(\lambda^{-1/2},\lambda^{-1/2},\lambda)$, since $\lambda\lambda_x\lambda_y=1$. Thus $W(\lambda)=G(\lambda^2+2/\lambda-3)/2$. A specimen with initial length $L_0$ and area $A_0$ has current area $A=A_0/\lambda$. With total Helmholtz energy $A_0L_0W$ and length change $dL=L_0d\lambda$, reversible work gives

$$\mathcal F=A_0\frac{dW}{d\lambda},\qquad \boxed{s\equiv\frac{\mathcal F}{A_0}=G(\lambda-\lambda^{-2}),\quad \sigma_{zz}\equiv\frac{\mathcal F}{A}=G(\lambda^2-\lambda^{-1})=\lambda s.}$$

The scalar force is denoted $\mathcal F$ to distinguish it from the deformation gradient. The same true stress follows from $\sigma=GB-pI$ and traction-free transverse surfaces: $p=G/\lambda$, $\sigma_{xx}=\sigma_{yy}=0$. Specifying the lateral condition is essential; a confined specimen has a different pressure and axial response. At $\lambda=2$, $s/G=1.75$ and $\sigma_{zz}/G=3.5$, both referring to the same tensile force.

For engineering axial strain $\epsilon=\lambda-1$ near zero, either stress convention gives $3G\epsilon+O(\epsilon^2)$. Hence the incompressible small-strain Young's modulus is $E_Y=3G$. More generally an isotropic linearly elastic solid with Poisson ratio $\nu$ and bulk modulus $K$ has $E_Y=2G(1+\nu)$ and $K=E_Y/[3(1-2\nu)]$; the incompressible limit $\nu\to1/2$ makes $K$ large while keeping $E_Y=3G$. Large finite deformations can remain reversible and be described by a stored free energy. Small strain, Gaussian strand extension and near-equilibrium relaxation are distinct assumptions, not interchangeable limits.

![Calculated nominal and true tensile stresses differ at finite stretch; a declared finite-extensibility energy stiffens near its domain limit.](../figures/13-network-stress.svg)

Computed dimensionless curves, without experimental fitting. Left: two area conventions and their common small-strain tangent. Right: the Gaussian network versus a declared logarithmic finite-extensibility energy. The right curve is a model comparison, not a prediction for a particular rubber.

## 5. The model's failure modes have different molecular causes [L51 19:44](https://www.youtube.com/watch?v=CLr1OtAC7wo&t=1184s)

A freely jointed strand has contour length $Nb$ but typical undeformed span $b\sqrt N$. The ratio $\sqrt N$ is a typical available stretch scale, not a common sharp macroscopic maximum for every orientation and length in a random network. The Gaussian force grows linearly without divergence and assigns probability to $R>Nb$; it loses validity well before that unphysical region matters appreciably.

The finite-length single-chain alternative follows directly from its force-biased angular partition function. For force magnitude $f$, define $x=fb/(k_BT)$. A freely jointed step has normalized angular integral proportional to $\sinh x/x$; differentiating its logarithm yields $R/(Nb)=\mathcal L(x)=\coth x-1/x$. The small-$x$ limit is $x/3$ and the large-$x$ limit is $1-1/x$. Thus the inverse relation diverges as $R\to Nb$. Building a network requires averaging that nonquadratic strand energy over orientation and length, not replacing every strand by its root-mean-square span.

A compact phenomenological teaching extension is $W_{\mathrm{lim}}=-GJ_m\ln[1-(I_1-3)/J_m]/2$, with $I_1=\operatorname{tr}C$ and domain $I_1-3<J_m$. Taylor expansion recovers the Gaussian energy as $(I_1-3)/J_m\to0$. Differentiation multiplies the Gaussian deviatoric stress by $[1-(I_1-3)/J_m]^{-1}$, illustrating strain stiffening. This declared Gent-type comparison is not a new molecular derivation or a calibrated estimate of $N$. The [original Gent paper (1996)](https://doi.org/10.5254/1.3538357) proposed a two-constant rubber relation; its bibliographic abstract was verified, while full publisher text was unavailable during this construction.

Defects are a separate issue. A dangling strand is not equivalent to an active connection between load-bearing parts; a loop joining the same local junction does not act like an independent affine strand spanning the network. Junction fluctuations and entanglements further alter the relation between chemical strand count and modulus. The [2016 primary study by Zhong, Wang, Kawamoto, Olsen and Johnson](https://pubmed.ncbi.nlm.nih.gov/27634530/) combined rheology, network disassembly measurements and simulations to relate counted loop populations to hydrogel elasticity. Its abstract supports the conclusion that topology must be measured; it does not justify applying a universal defect correction to all networks.

At fixed active topology and reference density, the ideal entropic prediction is $G\propto T$. Thermal expansion, solvent uptake, energetic elasticity, crystallization or bond changes can modify measured temperature dependence. More cross-linker often increases stiffness, but the simple monotonic argument presumes the active strand count increases without compensating defects or swelling changes. A physically associated gel and an entangled melt need a time scale for their apparent plateau modulus; a permanent ideal network has a nonzero long-time modulus below damage conditions.

## 6. Constitutive laws must specify storage and dissipation [L51 25:14](https://www.youtube.com/watch?v=CLr1OtAC7wo&t=1514s)

The source closes by contrasting ideal elastic and Newtonian materials and returning to Brownian/Rouse/Zimm dynamics under deformation. For small strain an isotropic elastic law is $\sigma=\lambda_L\operatorname{tr}(\epsilon)I+2G\epsilon$ relative to a stress-free reference. For an incompressible Newtonian liquid it is $\sigma=-pI+2\eta D$. A compressible Newtonian form adds an isotropic viscous term proportional to $\operatorname{tr}D$. Elastic strain is dimensionless; $D$ has inverse-time units; $G$ is Pa and $\eta$ is Pa s. A viscosity cannot be substituted for a modulus without a time scale.

Both laws close the same momentum and mass balances, but their responses to holding a deformation differ. A purely elastic material stores the reversible work; a Newtonian liquid dissipates under continuing rate and has no residual shear stress after rate stops. Polymer models need state dynamics between these extremes. Their microscopic stress and relaxation will be developed next. Deformation rate may enter dissipative constitutive equations or thermodynamic potentials with additional structure; declaring every viscous stress to be a derivative of ordinary equilibrium shape free energy would be insufficient.

## 7. Conditional statistics and independent mechanical checks

[rubber.py](../labs/rubber.py) samples 600,000 strands from a declared three-length mixture. At $\lambda=2$, the exact energy is $k_BT$ per active strand; conditional sampling gives 0.99909. Deliberately breaking the length–span correlation by shuffling $N$ gives 2.45725, a large error despite retaining both marginal populations. This is an error demonstration, not another physical network model.

The lab independently checks the energy derivative, integrated tensile work, current/original area conversion, Young's tangent, angular-partition Langevin response and the pressure-invariant normal-stress difference. Results are in [the receipt](../qa/rubber-lab.json). NumPy/SciPy are required; figures additionally use Matplotlib.

```
python labs/rubber.py
python scripts/rubber_figures.py
```

## Worked exercises

### 1. Does polydispersity change the Gaussian affine modulus?

Let half the active strands have $N=20$ and half $N=100$. Derive the modulus without replacing $N$ by its mean.

Solution

At each $N$, $\langle R_{0i}R_{0j}/N\mid N\rangle=b^2\delta_{ij}/3$. Each normalized population therefore contributes $k_BT(\operatorname{tr}C-3)/2$ per strand. Summing the two weights gives $G=n_sk_BT$. Using an unconditional variance divided by an unrelated $N$ would not perform this conditional average. Finite extensibility still distinguishes the populations.

### 2. Infer an ideal active density

A dry ideal affine network has $G=50$ kPa at 300 K. Estimate $n_s$ and identify what this inference does not measure directly.

Solution

$n_s=G/(k_BT)=5.0\times10^4/(1.380649\times10^{-23}\times300)=1.20716\times10^{25}$ m$^{-3}$. This is an effective active-strand estimate under the stated model. Chemical junction count, loop population and strand length require additional structural information; identifying them with $n_s$ would assume away the question.

### 3. Recover the same force with two stresses

Take $A_0=1$ cm$^2$, $G=40$ kPa and $\lambda=2$. Find force and true stress.

Solution

$A_0=10^{-4}$ m$^2$. Nominal stress is $1.75G=70$ kPa, giving $\mathcal F=7$ N. The current area is $5\times10^{-5}$ m$^2$, so true stress is 140 kPa or $3.5G$. Using true stress with original area would double the predicted force incorrectly.

### 4. Can pressure suppress the shear normal difference?

At $\gamma=1$, choose pressure to make $\sigma_{xx}=0$. What happens to the other normal components?

Solution

$\sigma_{xx}=2G-p$ requires $p=2G$. Then $\sigma_{yy}=\sigma_{zz}=-G$, while $\sigma_{xy}=G$. The difference $N_1=G$ remains. A scalar multiplier only shifts the isotropic part, so no pressure can make all three diagonals vanish.

### 5. Check the small-strain limit and stored work

Find the leading axial energy and stress for $\lambda=1+\epsilon$.

Solution

$\lambda^2=1+2\epsilon+\epsilon^2$ and $2/\lambda=2-2\epsilon+2\epsilon^2+O(\epsilon^3)$. Thus $W=3G\epsilon^2/2+O(\epsilon^3)$ and $s=dW/d\epsilon=3G\epsilon+O(\epsilon^2)$. This agrees with linear elastic energy $E_Y\epsilon^2/2$ and $E_Y=3G$, with no linear energy term at the unstressed reference.

### 6. Compare molecular extension scales

For $N=100$ and $b=1$ nm, compare root-mean-square span and contour length. Explain why $\lambda=10$ is not a universal network limit.

Solution

The rms span is 10 nm and contour length 100 nm. Their ratio is 10. Individual reference vectors have a length/orientation distribution; an affine deformation stretches each vector according to $|F\mathbf R_0|/|\mathbf R_0|$. Other strand lengths and local nonaffinity also matter. The ratio estimates a typical scale, while finite-chain force laws and network averaging determine actual response and failure.

### 7. Identify the missing time scale

Two specimens have the same short-time modulus but one flows after an hour. Does $G=n_sk_BT$ alone distinguish them?

Solution

No. A permanent ideal network has fixed active topology; a transient network or entangled liquid loses memory through bond exchange or chain motion. A plateau modulus counts constraints effective over a specified window. Their lifetime and terminal relaxation spectrum, not a static modulus alone, determine long-time flow.

## Source and review boundaries

Both full selected captions were read: [L50, affine network free energy and shear](https://www.youtube.com/watch?v=WbnwMNifd2s); [L51, softness, uniaxial deformation, finite extension, Young's modulus and constitutive closure](https://www.youtube.com/watch?v=CLr1OtAC7wo). The [construction ledger](../source-map.html#module-13) identifies the independent conditional average, normal-stress consistency check, finite-length extension and dated primary evidence. This is caption-grounded assistant self-review with independent calculations, not complete audiovisual or independent specialist review. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. No particular experimental rubber or gel is fitted by the lab.