# Module 8 source, approximation, and review ledger

All five complete selected caption tracks for lectures 31–35 were read sequentially
before drafting. These are uploader-provided English JSON3 tracks with unspecified
human authorship. Exact paths, source hashes, durations, normalized cues, and raw
captions remain in source-manifest.json and sources/.

| Caption interval | Lecture topic/example | Notes section | Independent derivation and qualifications |
|---|---|---|---|
| L31 00:24–03:48 | Coexistence, inflection points, unstable/metastable regions | 1 | Supporting convex envelope versus local curvature; standard convex/concave definitions retained from module7 |
| L31 03:50–08:51 | Temperature-composition diagrams, binodal/spinodal, critical point | 1,11 | Critical conditions require second AND third derivative; fourth-derivative and mean-field assumptions |
| L31 08:54–11:43 | UCST/LCST alternatives | 1,11 | State which side separates; two shapes not exhaustive; chi(T) is additional model input |
| L31 11:48–14:26 | Finding f experimentally from osmotic data versus theory/equation of state | 12 | Explicit inverse equation, affine freedom, noisy derivative and equilibrium convexification limits |
| L31 14:27–21:55 | Classical Hamiltonian, phase space, kinetic/potential terms, toy-model reduction, random-walk analogy | 2 | Statistical weights/measure needed, not Hamiltonian value alone; lattice remains combinatorially large; effective eliminated degrees of freedom |
| L31 22:13–27:44 | Fully occupied lattice, equal cell/molecule volumes, solute fraction | 3 | Fixed reference volume and count definitions; hypothetical grid not literal liquid crystal |
| L32 00:24–09:16 | Lattice recap, nearest-neighbor pp/ps/ss energies and configuration pair counts | 3 | Unordered edges, self exclusion, coordination and total-edge checks |
| L32 09:16–18:56 | Partition function, normalized Boltzmann probability, generating derivatives, Helmholtz free energy | 2 | Unnormalized weight distinguished from probability; variance derivative and Gibbs entropy; T-dependent effective Hamiltonian caveat |
| L32 18:56–24:22 | Mean-field replacement, configuration count, five apples/ten oranges example | 4 | Uniform-trial average versus unknown equilibrium average; Jensen bound; exact C(15,5)=3003 |
| L32 24:23–30:52 | Coordination number, square lattice z4, pair counting and factor2 | 3,4 | Unlike-edge multiplicity correct; finite hypergeometric correction; exact 4x4 enumeration |
| L33 00:24–07:56 | Mean-field recap, dropping affine energy terms | 5 | Pure-component mixing reference; absolute chemical offsets still matter when comparing raw potentials |
| L33 07:57–16:20 | Effective exchange energy, forming pp+ss while removing two ps; solvent-mediated association | 3 | Explicit deltaepsilon versus -2deltaepsilon sign; entropy and collectivity prevent a one-contact kBT threshold |
| L33 16:26–21:21 | Solvent-quality chi, -kBTlnZ, Boltzmann entropy and energetic term | 2,3,5 | Chi sign/units defined from final consistent interaction; general entropy uses weighted probabilities; biographical aside not treated as technical evidence |
| L33 21:28–28:20 | Factorial entropy, Stirling approximation, free energy per volume | 5 | Leading extensive approximation versus exact finite count; all logarithm arguments dimensionless |
| L33 28:21–32:32 | Adding linear term for symmetry and horizontal tangent | 5 | Reference shift invariance, symmetry shortcut only for symmetric model |
| L34 00:24–05:45 | Entropy/interaction interpretation, larger chi poorer compatibility | 3,5 | Effective free-energy parameter may contain entropic contributions beyond constant-energy model |
| L34 05:48–14:13 | Derivatives, binodal/spinodal, critical composition and chi | 5 | Independent derivation confirms phi_c=1/2, chi_c=2; removable 0/0 binodal limit, not polymer-theta1/2 |
| L34 14:13–17:02 | Symmetric phase diagram and region classification | 5,7 | Computed branch diagram and supporting-line check |
| L34 17:04–23:51 | Polymer versus small molecule, connected segments, reduced mixing entropy, 1/N intuition | 6,7 | Chain versus cell counts; reference-cell N not automatically Kuhn count; conformational entropy not absent; dropping 1/N is nonuniform near criticality |
| L35 00:25–05:31 | Equal cell/segment/solvent volumes, Np chains of N segments, polymer/solvent entropy | 6 | Schematic mean-field placement derivation, cancellation against disordered pure-chain reference |
| L35 05:38–08:49 | Loss of symmetry and general common tangent | 7 | Asymmetric does not mean mathematically antisymmetric; distinct physical root and lower support required |
| L35 08:57–13:29 | Spinodal, critical composition, finite-N critical chi and asymptotic1/2 | 7 | Full finite expression and numerical table, quantified N200/300 corrections; not dropped prematurely |
| L35 13:38–16:55 | Polymer phase diagram, theta/good/poor convention | 7,8 | Virial matching gives v=(1−2chi)v0; finite N1000 chi.52 counterexample separates poor-solvent tendency from macroscopic coexistence |
| L35 17:00–19:23 | Two-polymer melt mixture, both chain lengths, interaction parameter | 9 | Binary blend terminology; general critical formulas, equal-N chi_c=2/N |
| L35 19:23–21:16 | Three-component entropy and pair interactions, general extension | 10 | Full constrained Hessian, tangent-plane condition, explicit pairwise-miscible but ternary-unstable model |

Intervals are caption topic spans, not audiovisual verification of exact board
symbols. Independent algebra resolves ambiguous shorthand without attributing
technical errors to the lecturer.

## Teaching extensions and independent tests

Partition variance/entropy identities; temperature-dependent effective-energy
qualification; finite-population contact correction; exact finite 16-site lattice;
Jensen uniform-trial upper bound; random-placement entropy calculation; finite-N
critical table and poor-solvent/no-coexistence counterexample; virial convention
match; general blend criticality; coupled ternary Hessian counterexample; osmotic
inverse gauge/convexification limit; nine worked exercises; two computed figures;
reproducible exact-enumeration and root-solving lab.

## Verified primary and authoritative sources (2026-11-30)

- P.J. Flory (1942), J.Chem.Phys.10,51–61, DOI10.1063/1.1723621,
  “Thermodynamics of High Polymer Solutions.” Original PDF downloaded and text
  extracted; retained sources/research/flory-1942-high-polymer-solutions.pdf/.txt.
  PDF SHA256: 9a195c3ffdb4b50703cece64990eaac2b44eccac2302624de6576f843fbb7666.
  Inspected opening and assumptions/successive-chain-placement derivation on
  printed pp52–53, especially discussion of overcounted intrachain configurations
  and equations5–7. The notes use an equal-reference-cell specialization and
  explicitly label their schematic trial count as mean field, not exact.
- IUPAC Gold Book F02431, Flory–Huggins theory. Official indexed definition
  inspected: combinatorial mixing entropy plus reduced interaction parameter.
  Direct page returned403, so no assertion of unrestricted full-page access.
- Higgins, Lipson & White (2010), Phil.Trans.R.Soc.A368,1009–1025,
  DOI10.1098/rsta.2009.0215, original full article at PMC3263803 inspected,
  especially model definition, phase-curve discussion, lattice-integral-equation
  comparison and limitations of basic constant-parameter FH prediction.
- Dhamankar & Webb, arXiv:2312.00940v2 (archived2024-03-01), original full HTML
  inspected, Hamiltonian/occupancy/orientation equations1–8 and phase/single-chain
  results. Integrated only as a dated model extension showing richer effective
  thermoresponsiveness from fixed underlying orientation-dependent parameters.
  No claim of latest work, universal physical mechanism, or our reproduction.
- Dang & Nies (2024), Polymers16(4),563, DOI10.3390/polym16040563, original
  publisher full text inspected (abstract/introduction and applicability limits).
  Used for end-group/available cloud-point-data qualification, not a new measured
  transition temperature or our own experiment.

## Numerical and review scope

labs/phase_behavior.py: exact16-site enumeration, log-partition derivatives,
free-energy bound, symmetric/polymer binodals, finite critical derivatives,
osmotic series and derivative, blend special case, ternary Hessian/perturbation.
qa/phase-behavior-lab.json retains parameters and results. Initial development
check used exact tuple equality for a floating-point critical value and was
corrected to a tight numerical comparison; the final complete lab passed.

The finite lattice has no claim of an infinite-system critical singularity.
The binodal solver excludes diagonal roots and checks support numerically;
mean-field curves remain approximate even when their root solving is accurate.
No full audiovisual or independent specialist review claimed. Preserve captions,
original research sources, computed figures, and all QA receipts.
