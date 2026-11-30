# Lattice entropy and polymer phase behavior

Connecting molecules changes the entropy of mixing. A mean-field lattice model makes that effect calculable, while its assumptions identify where the calculation can fail.

## Derive the curve before interpreting its phase diagram

A laboratory has a free-energy framework but still needs its material function. It proposes a fully occupied lattice with short-range pair energies, then joins small solute units into long chains. How do counting, connectivity, and solvent interactions change the coexistence curve? Can the same parameter identify theta conditions and a finite solution's critical point? Does binary miscibility guarantee that a three-component mixture is stable?

We will derive a mean-field free energy, benchmark its closure against exact finite counting, and solve its phase conditions. The ternary extension will provide an explicit counterexample to inferring a multicomponent mixture's stability from its isolated binary subsystems. Model phase diagrams below are calculated examples, not measured material data.

**Contents**

* [Binodal, spinodal, and critical point](#phase)
* [Hamiltonian to free energy](#partition)
* [Contact model and counting](#lattice)
* [Mean field versus exact enumeration](#closure)
* [The symmetric liquid model](#regular)
* [Connectivity and polymer mixing entropy](#polymer)
* [Finite-chain criticality](#critical)
* [Theta and osmotic virial coefficients](#theta)
* [Blends and ternary stability](#blend)
* [Temperature dependence and research extensions](#temperature)
* [Computational investigation](#lab)
* [Worked exercises](#exercises)

## 1. Coexistence and local instability define different curves [L31 00:24](https://www.youtube.com/watch?v=KPmwOVaE1EI&t=24s)

At each fixed temperature, the binodal gives the distinct compositions of equilibrium coexisting phases, determined by a supporting common tangent to the homogeneous free-energy curve. The spinodal marks the loss of local homogeneous compositional stability, where its curvature vanishes. Between them a homogeneous state can be metastable: small disturbances cost free energy, although a finite separation can lower the bulk free energy. Module 7 derived this distinction using a conserved-composition comparison.

A temperature–composition diagram collects those constructions at different temperatures. In an upper critical solution temperature, or UCST, scenario, cooling enters the two-phase region; above the upper critical temperature there is a homogeneous phase throughout the associated composition range. For a lower critical solution temperature, or LCST, scenario, heating instead enters the two-phase region. The unstable and metastable regions lie on the phase-separating side of each diagram. More complicated systems can have closed miscibility loops or multiple critical features; the two introductory diagrams are not an exhaustive classification.

At an ordinary smooth mean-field critical point, the two coexistence endpoints and two spinodal branches merge. At fixed interaction parameters other than temperature, the local conditions are $f''(\phi_c,T_c)=0$ and $f'''(\phi_c,T_c)=0$, with a stabilizing positive fourth derivative in the elementary case. Setting only the third derivative to zero does not identify a critical temperature. A different constraint, multicritical structure, or fluctuation-dominated regime can require a more careful analysis.

The phase diagram depends on how the free-energy parameters depend on temperature, pressure, and composition. We will first treat composition-independent interaction parameter $\chi$, defined from nearest-neighbor contact energies in Section 3, as a control variable at fixed temperature. A temperature diagram is then obtained only after specifying $\chi(T)$ and the model's other temperature dependences.

## 2. A Hamiltonian supplies weights; a partition function supplies free energy [L31 12:08](https://www.youtube.com/watch?v=KPmwOVaE1EI&t=728s)

The microscopic starting point is a classical Hamiltonian $H(\{\mathbf r_i,\mathbf p_i\})=\sum_i p_i^2/(2m_i)+U(\{\mathbf r_i\})$. For ordinary position-dependent short-range interactions, momenta can be integrated out of the canonical phase-space integral. The full classical partition function also needs the appropriate indistinguishability factors and phase-space measure; its configurational part still sums or integrates over an enormous number of arrangements.

A lattice model restricts positions to cells and replaces detailed molecular interactions by a smaller set of parameters. It does not literally turn a mole of particles into ten coordinates, nor prove that the liquid is a crystal. Its configuration space can remain exponentially large. Eliminated motions contribute reference free energies or effective interactions, and a valid comparison must retain their relevant thermodynamic effects. The model earns its usefulness by a checked approximation and observable agreement.

For discrete configurations $i$ with temperature-independent model energies $E_i$, define

$$Z=\sum_i e^{-\beta E_i},\qquad p_i=\frac{e^{-\beta E_i}}Z,\qquad A=-k_BT\ln Z,\qquad \beta=\frac1{k_BT}.$$

The factor $e^{-\beta E_i}$ is an unnormalized weight; dividing by $Z$ makes the probabilities sum to one. Differentiating the sum gives $-\partial_\beta\ln Z=\langle E\rangle$ and $\partial_\beta^2\ln Z=\operatorname{Var}(E)\ge0$. For a fixed temperature-independent Hamiltonian, the latter implies $C_V=\operatorname{Var}(E)/(k_BT^2)$ in the canonical setting. These are useful independent checks of numerical partition calculations.

Likewise $S=-k_B\sum_i p_i\ln p_i=k_B\ln Z+\langle E\rangle/T$, so $A=\langle E\rangle-TS$. Only when all accessible configurations are equally probable does this reduce directly to Boltzmann's counting formula $S=k_B\ln\Omega$, where $\Omega$ counts those configurations. The distinction matters when interactions make energies different.

If the model energies or integrated-out effective free energies explicitly depend on temperature, differentiating $\beta E_i(\beta)$ produces an additional term. Then $-\partial_\beta\ln Z=\langle\partial_\beta(\beta E_i)\rangle$, not automatically the average of a bare temperature-independent energy. A fitted temperature-dependent $\chi$ must therefore be differentiated consistently before assigning all of its contribution to enthalpy.

## 3. Contact counting fixes both the factors of two and the sign convention [L32 01:08](https://www.youtube.com/watch?v=YA7zF6F_UV4&t=68s)

Start with $M=N_p+N_s$ sites of common reference volume $v_0$, fully occupied by small solute $p$ or solvent $s$. Then $V=Mv_0$, $\phi=N_p/M$, and $1-\phi=N_s/M$. Both molecules occupy one cell in this first model. Let each bulk site have $z$ nearest neighbors and let an unordered pair have energies $\epsilon_{pp},\epsilon_{ps},\epsilon_{ss}$ in joules. Exclude self pairs and count each neighboring edge once. A configuration's energy is $E_i=\epsilon_{pp}C_{pp}^{(i)}+\epsilon_{ps}C_{ps}^{(i)}+\epsilon_{ss}C_{ss}^{(i)}$.

Under independent random local occupancy, the mean contact counts are

$$C_{pp}\simeq\frac{zM}{2}\phi^2,\qquad C_{ss}\simeq\frac{zM}{2}(1-\phi)^2,\qquad C_{ps}\simeq zM\phi(1-\phi).$$

They sum to $zM/2$, the total number of edges. The unlike expression includes both orders within an unordered edge, or equivalently counts only solvent neighbors of solute sites. Adding an extra one-half there would undercount it. These probabilities neglect composition correlations; in a finite fixed-composition ensemble even the uniformly random occupancies are not exactly independent.

Subtract the linear energy interpolation between pure components. The resulting random-mixing contact energy is $\Delta E_{\mathrm{mix}}=zM\Delta\epsilon\,\phi(1-\phi)$, where $\Delta\epsilon=\epsilon_{ps}-(\epsilon_{pp}+\epsilon_{ss})/2$. Define the dimensionless parameter

$$\boxed{\chi=\frac{z\Delta\epsilon}{k_BT}.}$$

Positive $\chi$ makes unlike contacts unfavorable relative to the average of like contacts. Replacing two $ps$ contacts by one $pp$ and one $ss$ contact changes energy by $\epsilon_{pp}+\epsilon_{ss}-2\epsilon_{ps}=-2\Delta\epsilon$. A negative value of this exchange energy therefore corresponds to positive $\chi$ and a tendency toward like-species association. Stating which combination is defined avoids reversing the solvent-quality convention.

The solvent is part of the comparison. For example, if $\epsilon_{ss}$ is strongly negative while the other two are near zero, disrupting favorable solvent–solvent contacts costs energy even without a direct attractive solute–solute pair energy. Whether this produces phase separation still depends on mixing entropy, composition, and temperature. No universal rule permits discarding all individual contacts smaller than $k_BT$: many contacts contribute to the extensive free energy.

## 4. Mean field replaces correlated weights by a tractable trial description [L32 18:49](https://www.youtube.com/watch?v=YA7zF6F_UV4&t=1129s)

For one-cell species, the exact number of assignments at fixed composition is $\Omega=M!/(N_p!N_s!)$. The lecture's apples-and-oranges example gives $\binom{15}{5}=3003$ assignments of five particles of one type and ten of the other. This combinatorial count is exact; assuming they all share one representative interaction energy is a separate approximation.

Let $\langle\cdot\rangle_0$ denote a uniform average over these fixed-composition assignments. Then $Z=\Omega\langle e^{-\beta E}\rangle_0$. A simple random-mixing trial replaces the exponential average by $e^{-\beta\langle E\rangle_0}$, giving $A_0=\langle E\rangle_0-k_BT\ln\Omega$. Jensen's inequality gives $\langle e^{-\beta E}\rangle_0\ge e^{-\beta\langle E\rangle_0}$, hence $A\le A_0$. The inequality makes precise why averaging an energy before exponentiating generally misses energetic correlations.

This trial average is not the unknown interacting equilibrium mean energy inserted by magic. A cumulant expansion gives $A=A_0-\operatorname{Var}_0(E)/(2k_BT)+\cdots$ when that expansion is controlled. The ordinary independent-site contact estimate introduces a further thermodynamic-limit simplification. For a finite fixed-$N_p,N_s$ lattice, an unlike edge has probability $2N_pN_s/[M(M-1)]$, so its exact uniform mean contact count is $zN_pN_s/(M-1)$ rather than $zM\phi(1-\phi)$.

The lab enumerates all 12,870 half-filled configurations of a periodic $4\times4$ square lattice, with $z=4$. Its exact uniform unlike-contact mean is 17.0667, while the independent-site estimate is 16. At $J/(k_BT)=0.3$ for unlike-contact penalty $J$, Boltzmann reweighting lowers the mean to about 15.2031. The exact $A/(k_BT)=-4.62917$ lies below the finite uniform-trial bound $-4.34265$. This tests the closure without pretending a 16-site system establishes an infinite-system critical point.

![Exact finite-lattice free energy lies below the uniform-trial upper bound, while increasing unlike-contact penalty reduces the Boltzmann-weighted number of unlike contacts.](../figures/08-exact-lattice.svg)

Computed by full enumeration, with no Markov-chain equilibration error. The finite uniform-trial bound uses the exact binomial count and finite-population contact mean; it is distinguished from an additional large-system Stirling approximation.

## 5. The symmetric liquid free energy follows from entropy and reference-subtracted contacts [L33 17:42](https://www.youtube.com/watch?v=jDE1UD5jw3Q&t=1062s)

Stirling's leading approximation, $\ln n!\simeq n\ln n-n$, gives $\ln\Omega\simeq-M[\phi\ln\phi+(1-\phi)\ln(1-\phi)]$. Its discarded logarithmic finite-size terms do not vanish identically for a small lattice; the exact enumeration above retains them. Combining the large-system counting term with the random-mixing interaction gives the reduced mixing free energy

$$g(\phi)\equiv\frac{v_0\Delta f_{\mathrm{mix}}}{k_BT}=\phi\ln\phi+(1-\phi)\ln(1-\phi)+\chi\phi(1-\phi).$$

Here $g$ is dimensionless, whereas $\Delta f_{\mathrm{mix}}$ is energy per volume. Define $x\ln x=0$ at $x=0$ by continuity. Pure endpoints then have zero mixing free energy. Dropping a constant and a term linear in composition leaves phase comparisons and curvature unchanged at fixed conserved amounts, but changes absolute species chemical potentials by reference offsets. The symmetric mixing reference is therefore a deliberate convention, not an argument that those terms never matter in thermodynamics.

This function satisfies $g(\phi)=g(1-\phi)$. Its derivatives at fixed composition-independent $\chi$ are

$$g'=\ln\frac\phi{1-\phi}+\chi(1-2\phi),\qquad g''=\frac1\phi+\frac1{1-\phi}-2\chi,\qquad g'''=-\frac1{\phi^2}+\frac1{(1-\phi)^2}.$$

The spinodal is $\chi_s(\phi)=1/[2\phi(1-\phi)]$. Symmetry makes a distinct-endpoint supporting tangent horizontal, so its binodal endpoints solve $g'=0$, yielding $\chi_b(\phi)=\ln[(1-\phi)/\phi]/(1-2\phi)$ on the corresponding branches. This shortcut uses the symmetry of this reference and model; it is not the general coexistence condition.

The ordinary critical conditions give $\phi_c=1/2$, $\chi_c=2$, and $g''''(1/2)=32>0$. The binodal expression has a removable $0/0$ at one half; its limit is also two. These are not the polymer theta values. At $\chi=2.5$, the computed coexistence compositions are approximately 0.144794 and 0.855206. The spinodal bounds the narrower locally unstable interval; between spinodal and binodal lie metastable compositions.

## 6. The polymer entropy term counts whole connected molecules [L34 17:04](https://www.youtube.com/watch?v=A0DRBZZMaGY&t=1024s)

Now let $N_p$ denote the number of polymer chains, each occupying $N$ reference cells, while $N_s$ solvent molecules each occupy one. The site count is $M=NN_p+N_s$ and polymer volume fraction is $\phi=NN_p/M$. Thus $N$ is a molecular volume ratio expressed in the chosen lattice reference volume. It is not the number of polymer molecules, and it need not equal the Kuhn-segment count or chemical degree of polymerization without an explicit mapping. Arbitrarily subdividing a chain while leaving $v_0$ and all parameters unchanged changes the physical model.

Connectivity reduces the independent translational arrangements compared with freely placing the same number of unconnected segments. It does not mean that polymers have no conformational entropy or that their entire entropy is one-$N$th of a small molecule's entropy. Internal chain configurations can be numerous. The mean-field mixing calculation assumes their reference contributions cancel suitably between the mixed solution and the disordered pure polymer.

A schematic random-placement count shows the composition dependence. Put the first segment of a chain on an available cell, then place its remaining segments on available neighboring cells. Replace local vacancy probabilities by the overall free-site fraction, multiply expected choices over successive chain placements, and divide by $N_p!$ for indistinguishable chains. After Stirling reduction the count has the form $\Omega_{\mathrm{trial}}\simeq C_N^{N_p}M^{N_s+N_p}/(N_s^{N_s}N_p^{N_p})$, where $C_N$ contains chain-local factors independent of composition at fixed $N$.

This is a mean-field placement estimate, not an exact self-avoiding-chain count. For the pure disordered polymer it gives $\Omega_{p,\mathrm{trial}}\simeq C_N^{N_p}N^{N_p}$, and the pure solvent has a single species arrangement. Taking the logarithm of their ratio cancels $C_N$ and the remaining chain reference factor, giving

$$\Delta S_{\mathrm{mix}}\simeq-k_B\left[N_p\ln\phi+N_s\ln(1-\phi)\right],\qquad -\frac{\Delta S_{\mathrm{mix}}}{Mk_B}=\frac\phi N\ln\phi+(1-\phi)\ln(1-\phi).$$

The one-$N$ coefficient follows because $N_p/M=\phi/N$: there is one independently translating polymer molecule per $N$ occupied cells. This is the counting origin of the lecture's intuitive division by chain length. [Flory's original 1942 treatment](https://doi.org/10.1063/1.1723621) explicitly develops successive-chain placement and discusses approximations that overcount some intrachain configurations. The present equal-cell specialization preserves that mean-field status; it is not promoted to an exact lattice theorem.

Keeping a composition-independent effective interaction coefficient gives the Flory–Huggins mixing model

$$\boxed{g_N(\phi)=\frac\phi N\ln\phi+(1-\phi)\ln(1-\phi)+\chi\phi(1-\phi).}$$

The basic combinatorial-plus-interaction structure is also the [IUPAC definition of Flory–Huggins theory](https://goldbook.iupac.org/terms/view/F02431). Chain bonding alters the number of independently mixed molecules, while local bond exclusions and effective coordination choices can also affect how a microscopic contact model maps onto fitted $\chi$. A fitted value should therefore be accompanied by its reference-cell convention and model assumptions.

## 7. Finite-chain criticality cannot be obtained by dropping a small entropy prefactor [L35 00:25](https://www.youtube.com/watch?v=mq_NStOdN4A&t=25s)

For polymer solution, $g_N$ is no longer invariant under the substitution $\phi\mapsto1-\phi$ when $N\ne1$. This is asymmetry, not the mathematical antisymmetry $g(1-\phi)=-g(\phi)$. The common tangent is generally not horizontal. Coexistence must solve $g_N'(\phi_a)=g_N'(\phi_b)=[g_N(\phi_b)-g_N(\phi_a)]/(\phi_b-\phi_a)$ and be checked as a supporting lower line.

The relevant derivatives are $g_N''=1/(N\phi)+1/(1-\phi)-2\chi$ and $g_N'''=-1/(N\phi^2)+1/(1-\phi)^2$. Thus

$$\chi_s(\phi)=\frac12\left[\frac1{N\phi}+\frac1{1-\phi}\right],\qquad \phi_c=\frac1{1+\sqrt N},\qquad \boxed{\chi_c=\frac12\left(1+\frac1{\sqrt N}\right)^2.}$$

The critical composition follows from the positive square root in $g_N'''=0$; the other branch is outside the physical interval for $N>1$. Substitution into the spinodal gives the critical interaction parameter. The fourth derivative is positive in the interior, consistent with the ordinary mean-field critical construction.

| Cells per polymer $N$ | Critical polymer fraction | Critical $\chi$ |
| --- | --- | --- |
| 1 | 0.5 | 2 |
| 100 | 0.090909 | 0.605 |
| 200 | 0.066041 | 0.573211 |
| 300 | 0.054584 | 0.559402 |
| 1,000 | 0.030653 | 0.532123 |
| 10,000 | 0.009901 | 0.51005 |

The limiting values are $\phi_c\to0$ and $\chi_c\to1/2$. At $N=200$ or 300, however, the critical interaction still exceeds one half by about 14.6% or 11.9% relative to that limiting value. The correction is important near a critical point. Calling a chain “long” is not enough to decide the numerical accuracy required by a phase-boundary calculation.

The prefactor $1/N$ in polymer mixing entropy looks small at fixed nonzero $\phi$, but its curvature contribution is $1/(N\phi)$. Near the critical composition $\phi\sim N^{-1/2}$ it is part of the balance defining the critical point. Dropping it before finding criticality is a nonuniform limiting approximation: it removes the finite-$N$ critical composition and loses the leading correction to $\chi_c$.

The lab solves a nonhorizontal common tangent at $N=100,\chi=0.7$, giving approximately $\phi_a=0.00150144$ and $\phi_b=0.371363$. It checks both derivative equality and that the line lies below the intermediate curve. Solvers must avoid the trivial equal-endpoint root, which satisfies slope-equality equations without describing two phases.

![Computed symmetric small-molecule and asymmetric polymer-solution binodal and spinodal curves show the reduction of critical composition and interaction parameter on increasing chain length.](../figures/08-phase-diagrams.svg)

Mean-field calculations using the same reference-cell convention. Shaded central regions are locally unstable and adjacent shaded intervals are metastable. The $N=100$ critical value is 0.605, distinct from the theta reference of one half. These are $\chi$–composition diagrams; a temperature mapping is additional input.

## 8. Theta conditions concern a leading virial cancellation, not every finite phase boundary [L35 15:58](https://www.youtube.com/watch?v=mq_NStOdN4A&t=958s)

The lattice model connects to the contact coefficients of Module 5 through a dilute expansion. Let $c=\phi/v_0$ be segment number density. After removing constant and linear reference terms, expand the solvent entropy using $(1-\phi)\ln(1-\phi)=-\phi+\phi^2/2+\phi^3/6+\cdots$. The resulting interaction-density terms are

$$\frac{\Delta f}{k_BT}=\frac{\phi}{Nv_0}\ln\phi+\frac{1-2\chi}{2}v_0c^2+\frac{v_0^2}{6}c^3+\cdots.$$

Matching the convention $f_{\mathrm{int}}/(k_BT)=vc^2/2+wc^3/6+\cdots$ gives $v=(1-2\chi)v_0$ and $w=v_0^2$ in this simple model. The units are volume for $v$ and volume squared for $w$. Thus $\chi=1/2$ cancels the leading pair coefficient and supplies the lattice theta reference. Positive or negative $v$ then corresponds to good- or poor-solvent tendencies in the stated coarse-grained convention.

That single-chain or dilute-virial criterion is distinct from a finite solution's criticality. For $N=1000$ and $\chi=0.52$, the pair coefficient is negative, $v=-0.04v_0$, but $\chi<\chi_c\simeq0.532123$. The model remains globally convex for all interior compositions and has no macroscopic two-phase region. A poor-solvent tendency does not guarantee bulk phase separation at every concentration or finite chain length.

The osmotic equation follows directly from $\Pi=\phi f'-f+f(0)$ with the same reference:

$$\frac{\Pi v_0}{k_BT}=-\ln(1-\phi)-\left(1-\frac1N\right)\phi-\chi\phi^2=\frac\phi N+\left(\frac12-\chi\right)\phi^2+\frac{\phi^3}{3}+\cdots.$$

The first term is chain number density, $\phi/(Nv_0)$, multiplied by $k_BT$. The higher coefficients match the virial free-energy convention above, including the different cubic factor in osmotic pressure. Theta does not mean that all interactions disappear, and a real polymer's measured theta condition or fitted interaction parameter may need corrections beyond this mean-field model.

## 9. Two polymer species suppress both translational entropy terms [L35 17:00](https://www.youtube.com/watch?v=mq_NStOdN4A&t=1020s)

A polymer melt contains no low-molecular-weight solvent; a melt of one polymer species also has no binary composition variable. The lecture's extension is a binary polymer blend, with volume fraction $\phi$ of chains occupying $N_A$ reference cells and fraction $1-\phi$ of chains occupying $N_B$ cells. Its model is $g=\phi\ln\phi/N_A+(1-\phi)\ln(1-\phi)/N_B+\chi_{AB}\phi(1-\phi)$. The interaction parameter describes relative $A$–$B$ compatibility, not a separate solvent.

The same derivative calculation gives

$$\chi_s=\frac12\left[\frac1{N_A\phi}+\frac1{N_B(1-\phi)}\right],\qquad \phi_c=\frac{\sqrt{N_B}}{\sqrt{N_A}+\sqrt{N_B}},\qquad \chi_c=\frac12\left(\frac1{\sqrt{N_A}}+\frac1{\sqrt{N_B}}\right)^2.$$

For equal chain sizes $N_A=N_B=N$, symmetry returns, but $\chi_c=2/N$. At $N=1000$, even $\chi_{AB}=0.003$ exceeds the mean-field critical value 0.002. The small translational entropy per occupied cell makes a polymer blend sensitive to small unfavorable contact differences. It does not imply that every real high-molecular-weight blend is immiscible or that an arbitrary fitted $\chi$ can be compared across different cell conventions.

[Higgins, Lipson, and White's perspective article on their lattice-integral-equation theory (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3263803/) compares improved mixture modeling with experimental datasets and discusses the limitations of basic Flory–Huggins predictions. It is a useful research continuation: a simple mean-field structure can organize trends while correlations and material-specific physics still matter for quantitative prediction.

## 10. Binary compatibility does not guarantee ternary stability [L35 19:31](https://www.youtube.com/watch?v=mq_NStOdN4A&t=1171s)

For three species with cell-count ratios $N_A,N_B,N_C$, the natural generalization is $g=\sum_i(\phi_i/N_i)\ln\phi_i+\chi_{AB}\phi_A\phi_B+\chi_{BC}\phi_B\phi_C+\chi_{CA}\phi_C\phi_A$, with $\phi_A+\phi_B+\phi_C=1$. There are two independent composition coordinates. Put $x=\phi_A$, $y=\phi_B$, and $z=1-x-y=\phi_C$, taking the three $\chi$ parameters as composition independent for this calculation.

The constrained Hessian is

$$\mathsf H=\begin{pmatrix}\dfrac1{N_Ax}+\dfrac1{N_Cz}-2\chi_{CA}&\dfrac1{N_Cz}+\chi_{AB}-\chi_{BC}-\chi_{CA}\\\dfrac1{N_Cz}+\chi_{AB}-\chi_{BC}-\chi_{CA}&\dfrac1{N_By}+\dfrac1{N_Cz}-2\chi_{BC}\end{pmatrix}.$$

Local stability requires positive curvature along every allowed composition direction: in the interior, positive definiteness of this $2\times2$ matrix. Equivalently, $H_{xx}>0$ and $\det\mathsf H>0$. Testing only individual diagonal entries or only the isolated binary edges misses coupled directions. At a local spinodal an eigenvalue reaches zero; coexistence instead involves a supporting tangent plane and conservation of both independent compositions.

A tested counterexample uses $N_A=N_B=N_C=1$, $\chi_{AB}=-10$, and $\chi_{BC}=\chi_{CA}=1.9$. Every isolated binary has $\chi<2$ and a strictly convex free energy at every interior binary composition. Yet at $x=y=z=1/3$, the constrained Hessian is $\begin{pmatrix}2.2&-10.8\\-10.8&2.2\end{pmatrix}$, with eigenvalues $-8.6$ and 13. The unstable direction increases $A$ and $B$ together while decreasing $C$: favorable $A$–$B$ contacts can drive a coupled segregation that no isolated binary test reveals.

The lab makes equal-volume opposite perturbations along that direction, preserving the overall composition, and verifies a negative mean free-energy change. This is a mathematical counterexample within the declared mean-field model, not a claim about a measured chemical formulation or a newly discovered physical effect. A practical multicomponent screen should inspect the full constrained Hessian and global phase equilibria rather than extrapolate a list of binary compatibility labels.

## 11. Temperature diagrams need a model of the effective interaction [L31 03:50](https://www.youtube.com/watch?v=KPmwOVaE1EI&t=230s)

With constant microscopic contact energies and fixed $z$, the elementary definition gives $\chi\propto1/T$. For unfavorable unlike contacts, heating reduces $\chi$ and favors mixing, producing the basic UCST trend. LCST behavior cannot be obtained from those same assumptions merely by relabeling the temperature axis.

A phenomenological form $\chi(T)=a+b/T$ can represent different trends over a limited range. With $b>0$ and $a<\chi_c$, crossing the critical value gives $T_c=b/(\chi_c-a)$ and a UCST-type tendency. With $b<0$ and $a>\chi_c$, the same positive-temperature crossing can give an LCST-type tendency. Nonmonotonic effective interactions can produce more complicated envelopes. These formulas require the stated material parameterization, not just the lattice entropy.

There are microscopic alternatives to imposing an arbitrary fit. [Dhamankar and Webb's Flory–Huggins–Potts model, v2 archived in 2024](https://arxiv.org/html/2312.00940v2), adds orientational states to monomer and solvent contacts. The model study obtains richer thermoresponsive phase behavior from fixed Hamiltonian parameters: temperature dependence emerges through the populations of different orientations. It also compares single-chain Monte Carlo behavior with its mean-field phase analysis. This extends the lecture's lattice idea while preserving a specified microscopic model; it does not establish one universal mechanism for every thermoresponsive polymer.

Similarly, [Dang and Nies (2024)](https://doi.org/10.3390/polym16040563) analyze end-group corrections using available aqueous-polymer cloud-point datasets and distinguish measured clouding estimates from ideal thermodynamic phase-boundary information. End groups, dispersity, association, finite chain length, and experimental protocols can matter when comparing a simple phase diagram with data. These research connections are dated examples, not claims that the current model fits those systems without further work.

If an effective $\chi$ depends on composition, its derivatives must enter stability. For interaction term $\chi(\phi)\phi(1-\phi)$, the second derivative is $-2\chi+2(1-2\phi)\chi'+\phi(1-\phi)\chi''$. Substituting a composition-dependent fitted value into a formula derived assuming constant $\chi$ can therefore produce the wrong spinodal even if the free-energy values look plausible.

## 12. Osmotic data identify curvature but leave a reference freedom [L31 12:43](https://www.youtube.com/watch?v=KPmwOVaE1EI&t=763s)

The lecture proposes obtaining $f$ experimentally through osmotic pressure. From $\Pi=\phi f'-f+f(0)$, divide by $\phi^2$ and recognize a derivative:

$$\frac{d}{d\phi}\left[\frac{f(\phi)-f(0)}\phi\right]=\frac{\Pi(\phi)}{\phi^2},\qquad f(\phi)=f(0)+\phi\left[C+\int_{\phi_{\mathrm{ref}}}^{\phi}\frac{\Pi(s)}{s^2}\,ds\right].$$

The reference composition is positive and lies within the measured branch, and $C$ is an undetermined linear-reference constant. Osmotic measurements alone do not determine both pure-component free-energy zeros. They do give local curvature through $f''=\Pi'/\phi$, subject to measurement noise and the derivative's sensitivity to it.

An equilibrium two-phase measurement samples the convexified free energy, not the inaccessible unstable homogeneous branch. Across a coexistence interval, the equilibrium density is a tangent line and osmotic pressure is constant under these assumptions. Reconstructing that data does not recover the original double-well portion; constrained homogeneous measurements, justified metastable protocols, or a physical model are additional information. This is a concrete identifiability limit for learning free-energy functions from experimental or simulated data.

## 13. Executable checks distinguish exact finite counting from mean-field extrapolation

The file [phase\_behavior.py](../labs/phase_behavior.py) enumerates the small lattice, checks partition-function derivatives against weighted energy moments, verifies the finite-population contact mean and uniform-trial free-energy bound, solves symmetric and asymmetric common tangents, checks critical derivatives, matches the dilute osmotic expansion, and tests the coupled ternary instability. It uses NumPy and SciPy; [phase\_figures.py](../scripts/phase_figures.py) additionally uses Matplotlib.

```
python labs/phase_behavior.py
python scripts/phase_figures.py
```

For the 16-site lattice the exact partition sum has no sampling uncertainty, but it is still a finite model with no claim of a thermodynamic singularity. For the continuum mean-field free-energy curves, the common-tangent solver brackets endpoints outside the spinodal branches, checks a distinct-root solution, and verifies that the supporting line lies below intermediate points. A numerical convergence flag alone would not establish those physical admissibility conditions.

All tabulated values, the enumerated count, model parameters, energy-variance check, coexistence examples, and ternary eigenvalues are retained in [the numerical receipt](../qa/phase-behavior-lab.json). To extend the work, compare larger lattices or a correlated approximation with the same Hamiltonian before using differences as evidence for a new physical interaction. Refining numerical accuracy inside one mean-field formula does not remove its physical closure.

## Worked exercises

### 1. Count the fixed-composition assignments and the finite correction

A periodic square lattice has 16 sites and eight particles of each species. Find the number of configurations and exact uniform mean number of unlike edges. Compare the independent-site estimate.

Solution

The number of assignments is $\Omega=\binom{16}{8}=12870$. There are $zM/2=32$ unordered edges with $z=4$. Under uniform fixed-composition placement, the probability that an edge is unlike is $2(8)(8)/[16(15)]=8/15$, giving $32(8/15)=256/15\simeq17.0667$. Independent occupancy would give unlike probability $2\phi(1-\phi)=1/2$, hence 16 contacts. The discrepancy is a finite fixed-population correlation, not an interaction-induced correlation. Boltzmann weighting generates an additional change when energies differ.

### 2. Prove the direction of the mean-field free-energy bound

For a finite fixed-composition configuration set, write $Z=\Omega\langle e^{-\beta E}\rangle_0$. Use Jensen's inequality to bound the exact free energy by the uniform-trial estimate. When does equality hold?

Solution

The exponential is convex, so $\langle e^{-\beta E}\rangle_0\ge e^{-\beta\langle E\rangle_0}$. Taking a logarithm and multiplying by negative $k_BT$ reverses the inequality, giving $A\le\langle E\rangle_0-k_BT\ln\Omega=A_0$. At finite nonzero temperature, equality holds when the configuration energies are all the same under the trial distribution. Otherwise energetically preferred configurations gain larger statistical weights, and the uniform-energy replacement misses that advantage. The bound here uses the exact finite $\Omega$ and trial average; an extra Stirling or independent-site approximation need not preserve that same finite numerical bound.

### 3. Translate a contact exchange into the sign of $\chi$

Take $\epsilon_{pp}=\epsilon_{ss}=0$ and $\epsilon_{ps}=J>0$. Find the energy change from replacing two unlike contacts by one contact of each like type, and find $\chi$ on a square lattice.

Solution

The exchange changes energy by $0+0-2J=-2J$, so like-species association is energetically favorable. The defined contact difference is $\Delta\epsilon=J$, and $\chi=zJ/(k_BT)=4J/(k_BT)>0$. Entropy still competes with that tendency. The symmetric mean-field critical value is $\chi_c=2$, corresponding to $J/(k_BT)=1/2$ in this approximation; this is not an exact critical coupling of every finite or infinite square-lattice model.

### 4. Recover the symmetric critical point without the apparent singularity

Show that $\chi_b(\phi)=\ln[(1-\phi)/\phi]/(1-2\phi)$ approaches two as $\phi\to1/2$. Check the result against the spinodal.

Solution

Both numerator and denominator vanish. Differentiating them gives numerator derivative $-1/(1-\phi)-1/\phi$ and denominator derivative $-2$. Their ratio at one half is $(-4)/(-2)=2$. The spinodal $1/[2\phi(1-\phi)]$ also gives two there, and $g'''=0$ at one half. The positive fourth derivative 32 provides the stabilizing ordinary critical curvature. Confusing this small-molecule value with the infinite-polymer theta reference one half changes the model by a factor of four in $\chi$.

### 5. Quantify the finite-chain distinction from theta

For $N=1000$ and $\chi=0.52$, calculate the critical parameter, the sign of the dilute pair coefficient, and whether the constant-$\chi$ Flory–Huggins curve has any negative curvature.

Solution

$\phi_c=1/(1+\sqrt{1000})\simeq0.0306534$ and $\chi_c=\tfrac12(1+1000^{-1/2})^2\simeq0.532123$. The dilute coefficient is $v/v_0=1-2\chi=-0.04$, a poor-solvent tendency. The minimum of $g''$ over composition occurs at the critical-composition formula; there $g''=2(\chi_c-\chi)\simeq0.0242456>0$. Thus the whole interior curve is convex and has no macroscopic coexistence in this model. Negative dilute pair interactions alone do not establish finite-solution phase separation.

### 6. Match the osmotic and free-energy virial conventions

Starting with the polymer-solution lattice formula, derive its dilute osmotic pressure through cubic order in segment number density $c=\phi/v_0$. Identify the ideal particle count and coefficients $v,w$ in the convention of Module 5.

Solution

Expanding $-\ln(1-\phi)$ gives $\Pi/(k_BT)=\phi/(Nv_0)+(1/2-\chi)\phi^2/v_0+\phi^3/(3v_0)+\cdots=c/N+(v/2)c^2+(w/3)c^3+\cdots$, with $v=(1-2\chi)v_0$ and $w=v_0^2$. The corresponding free-energy coefficients are $v/2$ and $w/6$, since the osmotic operation $\phi\partial_\phi-1$ multiplies a cubic term by two. The ideal translational particle density is chain density $c/N$, not segment density $c$.

### 7. Compare a blend and a polymer solution with the same chain size

Both polymers in an equal-volume-cell blend have $N=1000$. Compare its critical $\chi$ with that of a single $N=1000$ polymer in a one-cell solvent. Explain the difference physically.

Solution

The equal-size blend has $\phi_c=1/2$ and $\chi_c=2/N=0.002$. The solution has $\phi_c\simeq0.030653$ and $\chi_c\simeq0.532123$. Both blend entropy terms are suppressed by long-chain molecular counts, whereas the solution retains the solvent's one-cell entropy contribution. The parameters must refer to the same chosen reference-cell and interaction conventions for this numerical comparison. It describes model criticality, not a universal ranking of arbitrary chemically distinct materials.

### 8. Test a coupled ternary fluctuation that all binary tests miss

Use the stated ternary example at equal volume fractions. Verify its Hessian eigenvalues and evaluate the leading free-energy change for equal-volume phases at compositions $(1/3+\delta,1/3+\delta,1/3-2\delta)$ and the opposite perturbation.

Solution

The Hessian has diagonal 2.2 and off-diagonal $-10.8$. Its eigenvectors are proportional to $(1,1)$ and $(1,-1)$, with eigenvalues $-8.6$ and 13. The first direction is permitted by conservation because the third fraction changes by minus their sum. Opposite equal-volume perturbations cancel the first-order change; their mean second-order change is $\tfrac12(\delta,\delta)\mathsf H(\delta,\delta)^T=-8.6\delta^2$. For $\delta=10^{-4}$ this is about $-8.6\times10^{-8}$, matching the direct numerical result. Each binary nevertheless has minimum curvature $4-2\chi_{ij}>0$. Multicomponent stability tests a constrained matrix, not independent scalar binary criteria.

### 9. Identify what an osmotic inverse problem can recover

Given $\Pi(\phi)$ on a homogeneous branch, derive $f(\phi)$ up to its reference freedom. Can the same inversion of an equilibrium coexistence plateau identify a nonconvex homogeneous branch?

Solution

Rearrange $\Pi=\phi f'-f+f(0)$ to $d[(f-f(0))/\phi]/d\phi=\Pi/\phi^2$. Integrating from a nonzero reference composition gives the expression in Section 12, with an unknown constant term $f(0)$ and unknown coefficient of $\phi$. They are precisely the affine freedom that leaves phase comparisons and osmotic pressure unchanged. Differentiation gives $f''=\Pi'/\phi$. On a two-phase equilibrium plateau $\Pi'=0$, so inversion gives a linear convex-envelope segment, not the underlying unstable homogeneous free energy. Additional information about constrained homogeneous states is required; numerical smoothing or a larger dataset of the same plateau cannot remove that structural ambiguity.

## Source and review boundaries

The lecture spine is [31, phase diagrams and the lattice starting point](https://www.youtube.com/watch?v=KPmwOVaE1EI); [32, partition functions and contact counting](https://www.youtube.com/watch?v=YA7zF6F_UV4); [33, mixing free energy and interaction convention](https://www.youtube.com/watch?v=jDE1UD5jw3Q); [34, symmetric phase behavior and connectivity](https://www.youtube.com/watch?v=A0DRBZZMaGY); [35, polymer solutions, blends, and multicomponent extension](https://www.youtube.com/watch?v=mq_NStOdN4A). Full selected captions were read in sequence. The [source ledger](../source-map.html#module-08) records caption intervals, independent model qualifications, research access, and the exact finite checks.

The placement approximation, small-lattice enumeration, finite-chain counterexample, ternary Hessian example, osmotic reconstruction, and modern research connections are teaching extensions. A copy of the inspected original Flory paper is retained in the research sources. Review is caption-grounded assistant self-review with analytic, numerical, primary-source, and offline checks; no full audiovisual or independent specialist review is claimed. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. Ambiguous caption notation is resolved without attributing errors to the speaker.