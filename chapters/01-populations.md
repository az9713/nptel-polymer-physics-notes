Prateek Kumar Jha · IIT Roorkee

# Molecules, populations, and useful coarse graining

The object to predict is a distribution over chains and conformations, not the behavior of one representative drawing.

Source spine: lectures 1–3. Timestamp links locate the actual source discussions. Derivations, numerical examples, and the purchasing case are teaching constructions; terminology corrections and research extensions are identified beside the relevant claims.

## A purchasing decision with the wrong average

Two suppliers offer the same chemical polymer at the same number-average molar mass. One sample contains chains near a single size. The other contains equal numbers of short and long chains. Can a device designer substitute one sample for the other in a coating, a gel, or a flexible component?

A single average cannot answer the question. Chain-length distributions, molecular architecture, interactions, and relaxation all influence what the material does. The first task is to specify the population and the conformations over which an observable is averaged. Later modules will connect those objects to chain size, mixing, diffusion, and stress.

**Contents**

* [Molecules and repeat units](#molecule)
* [Flexibility and statistical states](#flexibility)
* [Synthesis creates populations](#synthesis)
* [Which average answers which question?](#averages)
* [Architecture, composition, and material state](#architecture)
* [What coarse graining preserves](#universality)
* [A checked population calculation](#lab)
* [Exercises and worked solutions](#exercises)

## 1. A molecular definition is not a microscope threshold [L1 02:50](https://www.youtube.com/watch?v=kLuD_Aw6a3c&t=170s)

A macromolecule is a molecule of high relative molecular mass built predominantly from many units derived from smaller molecules. A polymer, in the substance-level IUPAC usage, is material composed of macromolecules. It is also common to say “a polymer chain” when referring to one such molecule. Keeping the molecular and substance levels distinct prevents an average property of a sample from being assigned automatically to each molecule. See the [IUPAC macromolecule entry](https://goldbook.iupac.org/terms/view/M03667/PDF) and [polymer entry](https://goldbook.iupac.org/terms/view/P04735/pdf).

“Macro” does not impose a one-micrometer lower bound or guarantee visibility in an ordinary optical microscope. Molecular mass, contour length, and spatial size are different quantities. A long chain can fold into a coil much smaller than its fully extended length. Nor is a fixed count such as one hundred units a universal dividing line between an oligomer and a polymer. An oligomer contains a relatively small number of constituent units; the useful boundary depends on when adding a few units substantially changes the molecular properties.

A monomer is a small molecule from which a chain is formed. A constitutional repeating unit is a structural unit repeated along a regular chain. These are not interchangeable chemical structures. Ethene contains a carbon–carbon double bond; the polyethylene backbone contains carbon–carbon single bonds, and its conventional repeating unit is –CH₂–CH₂–. The atom accounting and bonding must be tracked through the reaction rather than inferred from the spelling of the polymer name.

The second recording ([L2 02:20](https://www.youtube.com/watch?v=Thrd7cE4Ds0&t=140s)) excludes proteins from “polymers” because their residue sequences need not repeat periodically. That restriction is inappropriate as a general definition. A protein's polypeptide backbone is polymeric even when its amino-acid sequence is heterogeneous and biologically specific. “Repetition of units” does not require a perfectly periodic sequence of one chemically identical unit. The distinction that will matter below is between regular homopolymers, heterogeneous copolymers, and sequence-specific macromolecules, not between biology and polymer science.

Return to the two suppliers. “Same polymer” may establish only the broad chemical identity. It does not establish the same distribution of chain lengths, the same branching, or the same end groups. These are different coordinates of a material specification. A useful purchasing document states which coordinates were measured and which remain uncontrolled.

## 2. Many conformations make an ensemble necessary [L1 05:44](https://www.youtube.com/watch?v=kLuD_Aw6a3c&t=344s) [L1 23:59](https://www.youtube.com/watch?v=kLuD_Aw6a3c&t=1439s)

A conformation is a spatial arrangement accessible through internal motions such as bond rotations, without changing the molecule's chemical connectivity. Whole-molecule translation and rotation move the molecule but do not create a new internal conformation. Polymer flexibility concerns internal arrangements: the same connected backbone can occupy many shapes.

For many saturated backbones, bond stretching and bond-angle changes are relatively stiff coordinates, whereas rotations about suitable single bonds allow appreciable conformational change. This is a model hierarchy, not a rule that all single bonds rotate freely. Conjugation, steric obstruction, local stereochemistry, and interactions can restrict rotation. A torsion angle, or dihedral angle, describes the relative orientation of two planes defined by four consecutive atoms. Changing that angle can move distant atoms while approximately preserving adjacent bond lengths and angles.

The progression from methane through short alkanes illustrates how internal possibilities proliferate. For a simple chain of $m$ carbon atoms, with integer $m\geq4$, there are $m-3$ backbone dihedral coordinates. If each coordinate is replaced by three allowed states and all choices are independent, the state count is $3^{m-3}$. Independence and the three-state discretization are assumptions. They neglect clashes, correlated neighboring torsions, and continuous motion within each state. The exponential growth is the important structural observation; the count is not an exact enumeration of real alkane conformations.

Ethane's staggered and eclipsed orientations should not be confused with the trans and two gauche minima used for the central bond of butane. In the butane description, the two terminal methyl groups are distinguished; their relative dihedral angle provides meaningful trans and gauche alternatives. The introductory captions use “gauche” more loosely for ethane and propane. Carrying that terminology into a rotational-isomeric-state model would obscure which atoms and angle the states actually describe.

Define $\Gamma$ to label a conformation, $U(\Gamma)$ to be its potential energy in joules, $T$ to be absolute temperature in kelvins, and $k_B$ to be Boltzmann's constant in joules per kelvin. For a discrete set of equilibrium states at fixed temperature, introduce $\beta=1/(k_BT)$ and the partition function $Z=\sum_\Gamma e^{-\beta U(\Gamma)}$. The normalized probability is

$$P(\Gamma)=\frac{e^{-\beta U(\Gamma)}}{Z}.$$

For an observable $A(\Gamma)$, its ensemble average is $\langle A\rangle=\sum_\Gamma P(\Gamma)A(\Gamma)$. The angle brackets therefore denote a weighted average, not the value in a particular conformation. A continuous description replaces the sum with an integral and must specify its measure. The discrete model is sufficient to expose why counting possible shapes and computing their probability are different tasks.

### A three-state torsion with unequal weights

Take one trans state at energy zero and two distinguishable gauche states at energy $\Delta=k_BT$. Its partition function is $z=1+2e^{-1}$. The trans probability is $1/z\approx0.57612$; each gauche state has probability $e^{-1}/z\approx0.21194$. The combined gauche population is about 0.42388. A state at higher energy can therefore contribute strongly when there are multiple alternatives at that energy.

For $q$ independent torsions, where $q$ is a nonnegative integer, the chain partition function becomes $Z=z^q$: expanding the product sums over every combination of torsional choices. Coupling neighboring torsions destroys this simple factorization. In the purchasing case, two chains of different lengths can have different numbers of internal states even when the local torsional energy model is identical.

The conformational entropy of discrete states is $S=-k_B\sum_\Gamma P(\Gamma)\ln P(\Gamma)$, measured in joules per kelvin. When $\Omega$ states are equally probable, substitution of $P=1/\Omega$ gives $S=k_B\ln\Omega$. If $q$ independent coordinates each have three equally weighted states, $S=qk_B\ln3$. Restricting each coordinate to two states reduces the entropy by $qk_B\ln(3/2)$. For $q=100$, that reduction is approximately $40.55k_B$. These are exact conclusions of the stated discrete model, not measured entropies of an unspecified polymer.

Finally, equilibrium weights do not determine transition speeds. A small difference between the energies of two minima permits both to have appreciable equilibrium populations. A high barrier between them can still make interchange slow. A chain may be locally flexible in its energy landscape yet fail to explore that landscape during an experiment. Later Brownian-motion and relaxation modules will supply the missing time scales.

## 3. Synthesis creates a population of chain lengths [L2 00:58](https://www.youtube.com/watch?v=Thrd7cE4Ds0&t=58s)

In a chain polymerization, monomer reacts at an active site and the growth step regenerates an active site. In step polymerization, reactive species of different sizes can combine: monomers, oligomers, and longer molecules all participate where their functional groups permit. This distinction concerns the mechanism of growth. Whether a growth step releases a small molecule is another distinction. The [2026 IUPAC classification](https://iupac.org/recommendation/basic-classification-and-definitions-of-polymerization-reactions/) explicitly separates additive and condensative subclasses within this hierarchy.

The recording's short comparison of “addition” and “condensation” is useful as an introduction to different reaction patterns, but those words should not be treated as exact synonyms for chain and step mechanisms. A polymerization model must say which species react, how reactive sites are created or destroyed, and what products accompany growth. These questions determine a chain-length distribution more reliably than a two-label mnemonic.

A reactor contains many growing molecules. Initiation, propagation, transfer, termination, functional-group conversion, and mixing can make their growth histories differ. It is therefore natural to characterize a molar-mass distribution, rather than one chain size. This does not mean that every polymerization produces a Gaussian distribution or that precise size control is impossible in principle. Distribution shape and breadth depend on mechanism and control; a Gaussian sketch is a picture to test, not a default law.

Let $N$ denote the degree of polymerization, the count of specified constituent units along a chain, and let $M$ denote molar mass in grams per mole. If every unit has molar mass $M_0$, and the combined end-group contribution is $M_e$, then the compositional bookkeeping gives $M=NM_0+M_e$. At large $N$, $M_e$ may be a small relative correction. For short chains it can be decisive. The symbol $N$ must not simultaneously mean a mass and a count, even when one is approximately proportional to the other.

The relevant population can be represented by a joint probability $P(M,\Gamma)=p(M)P(\Gamma\mid M)$: first select a chain mass from the number distribution $p(M)$, then a conformation conditional on that chain. This factorization is a probability identity, not an independence assumption. Long and short chains generally have different conditional conformational statistics. The two suppliers differ in $p(M)$, and their conformations will inherit that difference even before other chemistry is changed.

## 4. Number weighting and mass weighting answer different questions [L2 12:53](https://www.youtube.com/watch?v=Thrd7cE4Ds0&t=773s)

Index the distinct molar masses by $i$. Let $n_i$ be the number of chains of molar mass $M_i\gt0$, and let $n_{\mathrm{tot}}=\sum_i n_i\gt0$ be the total chain count. The number fraction is $p_i=n_i/n_{\mathrm{tot}}$. Selecting a chain uniformly by number gives the number-average molar mass

$$M_n=\sum_i p_iM_i=\frac{\sum_i n_iM_i}{\sum_i n_i}.$$

The mass carried by class $i$ is proportional to $n_iM_i$. Avogadro's constant converts molar masses into molecular masses, but it cancels when fractions are formed. The mass fraction is therefore $w_i=n_iM_i/\sum_jn_jM_j=p_iM_i/M_n$. A measurement weighted by material mass samples these fractions, not the number fractions. Its corresponding average is

$$M_w=\sum_iw_iM_i=\frac{\sum_i p_iM_i^2}{M_n}.$$

The subscript $w$ is the conventional notation for the mass-average, often called weight-average, molar mass. The extra factor of $M_i$ gives a large molecule greater influence twice: it already contributes more material, and it has the larger value being averaged. Both averages have units of grams per mole. Neither must equal the molar mass of an actual chain in the sample.

**Dispersity and variance.** For a positive molar-mass distribution with finite first and second moments, define dispersity as $Đ=M_w/M_n$. Then $Đ\geq1$, with equality precisely when all chains have the same molar mass, apart from zero-probability classes.

Define the number-weighted variance $\operatorname{Var}(M)=\sum_i p_i(M_i-M_n)^2$. Expanding the square and using $\sum_i p_i=1$ gives $\operatorname{Var}(M)=\sum_i p_iM_i^2-M_n^2$. Substitute the preceding expression for $M_w$ to obtain

$$Đ=\frac{\sum_i p_iM_i^2}{M_n^2}=1+\frac{\operatorname{Var}(M)}{M_n^2}.$$

Variance is nonnegative, so the inequality follows. It is zero exactly when every positive-probability class has $M_i=M_n$. The dimensionless variance ratio also shows that dispersity depends on relative breadth rather than the choice of mass units. ∎

[IUPAC's dispersity recommendation](https://publications.iupac.org/pac/81/2/0351/index.html) uses dispersity for this ratio; “polydispersity index” remains common in older sources. A larger ratio identifies a larger normalized second moment, not a complete reconstruction of the distribution. Two different distributions can have the same $M_n$ and $M_w$, and a narrow distribution is not automatically the optimum for every application.

### The suppliers are distinguishable despite equal $M_n$

Supplier A provides chains all at 50,000 g mol⁻¹. Supplier B provides equal numbers at 10,000 and 90,000 g mol⁻¹. Both have $M_n=50,000$ g mol⁻¹. For B, $M_w=(10,000^2+90,000^2)/(10,000+90,000)=82,000$ g mol⁻¹, and $Đ=1.64$. The mass fractions of the short and long chains are 0.1 and 0.9. Although only half the molecules are long, they carry ninety percent of the material mass.

This calculation does not yet predict viscosity, gel modulus, or strength. Those require additional models and experimental conditions. It proves that the specification “same number-average mass” leaves a substantial population difference undetermined. The designer should ask whether the intended property is sensitive to that part of the distribution before accepting substitution. Fig. 1 shows how number and mass weight the same two populations differently.

![Computed number fractions 0.5/0.5 compared with mass fractions 0.1/0.9 for chains of 10 and 90 kilograms per mole](../figures/01-population-weighting.svg)

Supplier B contains equal numbers of short and long chains, but long chains carry 90% of the mass. Both panels describe the same population. Data are computed from the specified two-class teaching mixture.

The recording's ants-and-elephant example makes the same weighting distinction. Treat the assigned masses as hypothetical: one thousand objects at 1 g and one object at $10^6$ g. The number average is exactly 1,000 g, while the mass-weighted average is 999,001 g. No object has the average mass. The example is a mathematical mixture, not a claim about typical ant biology. Its dispersity is 999.001, exposing how a rare massive object can dominate a mass-weighted observation.

## 5. Classification labels specify different coordinates [L2 20:14](https://www.youtube.com/watch?v=Thrd7cE4Ds0&t=1214s)

Origin, architecture, composition, and material state are separate classification axes. A naturally occurring chain can be linear or branched; a synthetic material can be a solution, melt, or network. Listing one axis does not settle the others. For the suppliers, matching chemical identity and $M_n$ still leaves multiple physically consequential coordinates open.

A linear chain has an unbranched backbone. A branched chain has side chains attached to a main structure. A star has several arms connected near a central region; a comb has many side chains along a backbone. Hyperbranched structures branch repeatedly, whereas a dendrimer is built in organized successive branching generations. Their connectivity changes the number of ends, available rearrangements, and paths through which deformation can be transmitted. The word “linear” describes connectivity, not a promise that the molecule is geometrically straight.

A network connects chains through junctions. Covalent crosslinks can persist on an experimental time scale; physical junctions may form and break. A swollen network can retain solvent because elastic constraints oppose unlimited expansion. That explanation is incomplete without mixing and, for ionic gels, electrostatic contributions. A drawing of mesh openings alone is not an adequate theory of a diaper's water uptake. Network thermodynamics will later compare those competing free-energy terms.

A homopolymer derives from one monomer species. A copolymer derives from more than one, and a terpolymer involves three. An alternating sequence regularly switches species; block sequences contain extended runs; graft structures attach chemically distinct side chains. A statistical sequence follows a statistical specification, which need not mean independent choices at every site. Correlated sequence probabilities can matter even when no simple repeating pattern is visible.

Finally, a polymer solution contains chains in a solvent; a blend combines polymer species; a melt is a polymeric fluid without a dominant added solvent; a gel has a network and fluid component. Crystallinity concerns ordered molecular packing and can coexist with disordered regions in the same specimen. These labels should not be forced into one mutually exclusive list. A sample can be a swollen, partly ordered network. Predicting it requires the coordinates that the measurement actually probes.

## 6. Coarse graining changes resolution, not the obligation to test [L3 00:54](https://www.youtube.com/watch?v=A6-_bz6d170&t=54s) [L3 11:24](https://www.youtube.com/watch?v=A6-_bz6d170&t=684s)

Coarse graining replaces a detailed description with fewer variables while attempting to preserve specified observables. A segment in a chain model may represent several chemical units. It is not necessarily a carbon–carbon bond, and its length is not automatically the monomer size. The scale and parameters must be chosen to represent the phenomenon under investigation.

The recording's circle-and-triangle chain analogy motivates universality: systems with different microscopic details can share large-scale functional forms or scaling exponents within a specified regime. It does not prove that chains with equal monomer counts have identical entropies. Local state counts, stiffness, solvent interactions, topology, and length scales must first be accounted for. Chemistry can survive in effective parameters even when a large-scale exponent is shared.

For example, define the end-to-end vector $\mathbf R=\mathbf r_N-\mathbf r_0$, where $\mathbf r_0$ and $\mathbf r_N$ are endpoint positions in meters. In an isotropic equilibrium ensemble without an applied field, symmetry gives $\langle\mathbf R\rangle=\mathbf0$. This does not mean a chain has no size. The positive quantity $\langle R^2\rangle$, with $R^2=\mathbf R\cdot\mathbf R$, measures mean-squared endpoint separation. Ideal long-chain models give a quantity proportional to the number of effective segments, with a coefficient containing a segment length. Later random-walk modules will derive that relation and its assumptions.

The phrase “distant points become uncorrelated” also needs a precise object. Local bond directions can lose directional correlation along the contour while positions remain connected by the backbone. Excluded-volume interactions, loops, and topological restrictions can produce additional correlations. A chain model should state the correlation function it approximates rather than replace every long-range dependence with independence.

Two inference routes are possible. A bottom-up route derives effective parameters from a more detailed molecular model. A top-down route adjusts parameters to reproduce selected experiments. Both need validation outside the fitted quantity. A model fitted only to mean-squared size can reproduce that number while predicting the wrong shape distribution or relaxation time. Agreement with one moment is evidence about that moment, not a certificate of transferability.

The introductory lecture motivates coarse graining partly through the difficulty of electronic-structure calculations. Its suggestion that quantum calculations are limited to roughly twenty atoms is not a defensible general computational boundary. The [2005 ONETEP paper](https://doi.org/10.1063/1.1839852) already developed linear-scaling density-functional calculations by exploiting electronic localization under appropriate conditions. This is an approximate electronic-structure method, not an exact solution of all molecular dynamics. The durable argument for polymer coarse graining is the separation of relevant length and time scales and the desire to explain collective observables, not a timeless atom-count prohibition.

The historical sequence highlights Paul Flory's statistical descriptions, Samuel Edwards's continuum formulations, and Pierre-Gilles de Gennes's scaling approach. Their approaches ask related questions at different resolutions. De Gennes's [original Nobel lecture, *Soft Matter*](https://www.nobelprize.org/uploads/2018/06/gennes-lecture.pdf), develops the connection between polymers and a broader family of soft materials. The useful lesson is methodological: retain enough structure to predict the observable, derive what follows, and test the assumptions when crossing regimes.

## 7. A checked population calculation

The function below takes nonnegative counts and positive molar masses, rejects an empty population, and returns $M_n$, $M_w$, and dispersity. It has no external effects and does not fit a distribution or predict rheology. Masses may use any consistent molar-mass unit; both returned averages use that unit and the ratio is dimensionless. The executable laboratory also checks invariance under population replication and changes of mass units.

```
def molar_mass_averages(counts, masses):
    if len(counts) != len(masses) or not counts:
        raise ValueError("matching nonempty inputs required")
    if any(n < 0 for n in counts) or any(m <= 0 for m in masses):
        raise ValueError("invalid count or molar mass")
    total = sum(counts)
    if total <= 0:
        raise ValueError("population must contain chains")
    first = sum(n * m for n, m in zip(counts, masses))
    second = sum(n * m**2 for n, m in zip(counts, masses))
    mn = first / total
    mw = second / first
    return mn, mw, mw / mn


print(molar_mass_averages([1, 1], [10000, 90000]))
```

Output: `(50000.0, 82000.0, 1.64)`. The numerical check agrees with the independently shown mixture calculation. The finite-moment formulas cannot distinguish distributions whose first two moments coincide, and a count-based list must not be replaced silently by measured mass fractions. [Complete executable and checks](../labs/populations.py).

## 8. What the introductory model captures and misses

The joint population–conformation description distinguishes chain heterogeneity from thermal shape fluctuations. It derives the interpretation and lower bound of dispersity and explains why a single average cannot identify a material. It does not specify local torsional energies, solvent quality, branching statistics, or the time required to sample conformations.

Those omissions define the next problems. Random-walk and semiflexible models connect local correlations to size. Interaction and solution theories determine when ideal statistics fail. Stochastic dynamics connects fluctuations to relaxation. Network and rheological models then ask how many-chain constraints produce macroscopic stress. The supplier decision remains open until the observable, regime, and relevant population coordinates have been specified.

## Exercises with worked solutions

### 1. Same average, different material specification

Show that equal $M_n$ does not imply equal $M_w$. Then decide whether different $M_w$ alone proves that two coatings have different viscosity.

Solution

The supplier example is a constructive counterexample: uniform 50,000 g mol⁻¹ chains and an equal-number 10,000/90,000 mixture have the same $M_n$ but $M_w=50,000$ and 82,000 g mol⁻¹ respectively. The different second moment proves different distributions. It does not by itself prove a viscosity difference of a specified magnitude, or even establish the experimental comparison: solvent, concentration, temperature, architecture, and a constitutive model are missing. A defensible decision requests those conditions and measures or models the relevant response.

### 2. Derive a coefficient of variation

Define the coefficient of variation as the number-weighted standard deviation divided by $M_n$. Express it through dispersity and calculate it for Supplier B.

Solution

The standard deviation is $\sqrt{\operatorname{Var}(M)}$, so the squared coefficient is $\operatorname{Var}(M)/M_n^2=Đ-1$. Thus the coefficient is $\sqrt{Đ-1}$. Supplier B gives $\sqrt{0.64}=0.8$. Its standard deviation is therefore 40,000 g mol⁻¹, consistent with two equal-number masses lying symmetrically 40,000 g mol⁻¹ from their mean.

### 3. Count states without confusing them with probabilities

A ten-carbon backbone is represented by independent three-state dihedrals. How many states does the model contain? If gauche states lie at $k_BT$ above trans, is every full-chain state equally likely?

Solution

There are $10-3=7$ internal dihedrals, giving $3^7=2,187$ model states. Their probabilities are products of the one-dihedral probabilities. A state with $g$ gauche dihedrals has Boltzmann weight proportional to $e^{-g}$, so full-chain states with different $g$ are not equally likely. Degeneracy further means that many states can share a total energy. The simple count determines the allowed state set, not its equilibrium weighting.

### 4. Diagnose a universality claim

Two chemically different chains have the same number of monomers. A researcher concludes that they have the same conformational entropy and relaxation time. What assumptions are missing?

Solution

The monomer-to-effective-segment mapping may differ because stiffness and local geometry differ. Allowed torsional states, their energies, excluded volume, and solvent conditions may differ, so even the equilibrium ensemble need not match. Relaxation additionally depends on friction, hydrodynamic interactions, barriers, and constraints. Shared asymptotic scaling requires a specified regime and generally allows different parameter values. Equal monomer count alone supplies none of these conditions.

### 5. Separate equilibrium from kinetics

Two conformational minima have equal energy. Can one infer that an experimental trajectory spends half its time in each during a one-second measurement?

Solution

Even equilibrium probabilities depend on the number or phase-space volume of configurations associated with each minimum, not only the energy at its bottom. Equal basin weights would still not establish rapid exchange. A large transition barrier can trap the chain in its initial basin for longer than one second. One must specify an equilibrium measure and compare transition or mixing times with the observation time before equating a time average with the ensemble average.

### 6. Count the states, then weight them

Lecture 3 links entropy to the number of conformations. Use the three-state torsion of Section 2: one trans state at energy zero and two distinguishable gauche states at energy $\Delta\geq0$. Assume $q$ independent torsions and write $x=\beta\Delta$. Derive the entropy per torsion as a function of $x$. Evaluate the chain entropy for $q=100$ at $x=0$, $1$ and $2$. Then decide whether two chains with the same number of torsions must have the same conformational entropy.

Solution

With $z=1+2e^{-x}$, the trans probability is $p_t=1/z$ and each gauche probability is $p_g=e^{-x}/z$. Substitute $\ln p_t=-\ln z$ and $\ln p_g=-x-\ln z$ into $S/k_B=-\sum p\ln p$. The two $\ln z$ terms combine because the probabilities sum to one, which gives $S_1/k_B=\ln z+2xe^{-x}/z=\ln z+\beta\langle U\rangle$. The first term is $-\beta F$ for the free energy $F=-k_BT\ln z$, so the result is the identity $TS=\langle U\rangle-F$. For independent torsions the chain probability is a product, its logarithm is a sum, and the entropy is $S=qS_1$.

At $x=0$, $z=3$ and $S_1/k_B=\ln3\approx1.098612$, so $S\approx109.86k_B$. At $x=1$, $z\approx1.735759$ and $\ln z\approx0.551445$. Because $\beta\langle U\rangle$ is $x$ times the combined gauche population, the two are equal only at $x=1$, where both are approximately $0.423883$. Then $S_1/k_B\approx0.551445+0.423883=0.975328$, so $S\approx97.53k_B$. At $x=2$, $z\approx1.270671$ and $S_1/k_B\approx0.665573$, so $S\approx66.56k_B$. All three chains have the same $3^{100}$ allowed states.

The state count therefore fixes an upper bound, not the entropy. Because the logarithm is concave, Jensen's inequality gives $\sum_\Gamma P\ln(1/P)\leq\ln\sum_\Gamma P(1/P)=\ln\Omega$, with equality only when every allowed state has probability $1/\Omega$. The lecture's statement holds in that equal-weight case, here $x=0$ or the high-temperature limit. Two chains with equal torsion counts but different gauche energies have different entropies. Note also that $\ln z$ alone, $55.14$ per hundred torsions at $x=1$, is not the entropy; it omits the energy term. At $x=1$ the entropy falls by $12.33k_B$ from $100\ln3$, less than the $40.55k_B$ lost when one state per torsion is deleted, because the gauche states are suppressed rather than removed. The conclusion depends on the independence assumption. Coupled neighboring torsions or excluded volume change both the weights and the product form.

[Course reader](../index.html) · [Markdown notes](01-populations.md) · [Lecture coverage and correction ledger](../source-map.html#module-01) · [Checks and review boundaries](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/QA.md)

All three source transcripts were read sequentially. This is an independently developed teaching treatment grounded in captions, with assistant self-review; no full audiovisual review is claimed. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. Source URLs and raw captions are preserved locally. No video download was required.