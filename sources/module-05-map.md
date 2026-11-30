# Module 5 source, derivation, and review ledger

Full selected captions for lectures 15–20 were read in sequence before drafting.
L15 uses the official NPTEL VTT; L16–20 use uploader-provided English JSON3.
Uploader provenance does not establish human authorship. Raw selected sources,
checksums, normalized files, duration, and track provenance remain in the manifest.

| Lecture span | Source topic/example | Notes section | Treatment and limits |
|---|---|---|---|
| L15 00:24–09:55 | Spatial nonbonded contacts, comparison with kBT, attractive/repulsive effects | 1,5 | Distinguish potential value from force; weak contacts accumulate; crossover derived |
| L15 09:55–18:30 | Ideal, swollen, collapsed size powers and Flory status | 4,6 | Approximate 3/5 versus verified numerical SAW exponent; no exact-error-cancellation claim |
| L15 18:30–33:19 | Water, hydrophilic/hydrophobic groups, association and solvent mediation | 1,3 | Solvent PMF includes entropy; avoid universal fixed H-bond count; single-chain versus aggregation |
| L15 33:20–34:53 | Temperature and solvent quality | 3 | Local UCST-like parameterization; not a universal improvement on heating; original PNIPAM example |
| L16 00:24–09:55 | Dimensionless potential, spatial range, Coulomb versus short-range interactions | 1,2 | Effective free energy and Mayer coefficient; range relative to coarse-grained scale |
| L16 09:55–19:55 | Delta contact, normalization, excluded-volume units/sign, theta | 2,3 | Distribution not finite point value; regularization; v=2B2 convention; theta cancellation |
| L16 19:55–28:26 | Pair counting, density sum, integral of density squared, higher terms | 2 | Remove diagonal self-contact; match bonded cutoff; dimensions checked |
| L17 00:24–09:56 | Two/three body terms, factorial factors, virial expansion | 2 | Effective higher virial coefficients do not require genuine microscopic 3-body force; short range alone does not ensure convergence at any density |
| L17 09:56–13:29 | Elastic and contact contributions, temperature/solvent parameter | 3,4 | Free-energy rather than literal enthalpy-only interpretation; stated temperature model |
| L17 13:29–25:32 | Flory size variable, Gaussian elasticity, uniform density, approximations | 4 | Representative prefactors and uncontrolled closure; R is not exact Rg |
| L17 25:32–29:45 | Integral-to-volume approximation, minimization, N^(3/5) law | 4,5 | All b dimensions retained, derivative/curvature shown; numerical exponent comparison |
| L17 29:49–32:36 | Failure for negative v, necessity of higher term, experimental checking | 6 | Negative fifth root is real but negative radius inadmissible; direct proof no positive stationary point/unbounded free energy |
| L18 00:24–12:55 | Poor-solvent free energy, pair/triple balance, compact exponent | 6 | Retain convention factors, density/curvature/stability, large-N limit; finite surface extension |
| L18 12:55–26:40 | Regime summary, statistical self-similarity, fractal mass scaling | 5,7 | Physical cutoffs; not every integer-dimension object smooth; contour multiplicity vs visited sites |
| L19 00:24–11:14 | Flory in arbitrary d, one-dimensional self-avoiding rod and 2D/3D examples | 7 | Derivation, dimensions; independent ideal-coil power count shows d=4 boundary; no extrapolation below Gaussian exponent above d=4 |
| L19 11:14–15:26 | Compact d-dimensional scaling and structure qualification | 6,7 | Large-scale mass dimension d does not determine microscopic structure |
| L19 15:31–23:06 | Multiple chains, concentration regimes, whole-coil envelopes/blob terminology | 8 | Overlap is scaling crossover, not impermeable-sphere packing or automatic entanglement |
| L19 23:06–26:53 | c*=N/R^3, exponents, dilute-solution difficulty, collapsed case | 8 | Number/segment/mass concentration distinguished; N^0 means independent of N; phase separation may intervene |
| L20 00:24–05:40 | Size versus shape versus structure; ensemble directional averages | 9,11 | Intrinsic shape separate from rotationally isotropic ensemble |
| L20 05:40–11:15 | Chain-fixed axes versus lab axes; rigid rod and cylindrical confinement | 9,11 | Keep orientation information when external symmetry is broken |
| L20 11:15–17:24 | Gyration tensor and diagonalization, squared principal spreads | 9 | Positive-semidefinite proof, free indices, nodes vs links, eigenvalue degeneracy |
| L20 17:34–21:18 | Sphere, oblate/prolate/triaxial ellipsoids, rod, unbounded axis ratios | 9,10 | Uniform-ellipsoid and rod factors derived; second moments not full shape |
| L20 21:23–30:35 | Characteristic polynomial, three invariants, asphericity algebra and d extension | 9,10,11 | Correct pair counting, normalized d formula, units, translation leaves whole centered tensor unchanged; distinguish ensemble average placements |
| L20 30:35–33:23 | Sphere/rod extremes, boundedness, structure/scattering outlook | 10,12 | Sphere0, rod1, disk1/4, collapsed point undefined; computational independent checks |

Spans partition the topic spine; boundaries are caption timestamps, not audiovisual
verification of exact board transitions. Corrections resolve ambiguous caption-derived
expressions mathematically; they do not establish an error by the lecturer.

## Teaching extensions and independent checks

Running solvent-switching experiment; Mayer coefficient and hard-core square-well
integral; contact self-term/cutoff; explicit free-energy prefactors; stationary-point
stability; thermal-blob crossover; upper-critical-dimension power count; semidilute
correlation-blob elimination; concentration unit conversion; gyration PSD and
invariant proofs; general-d anisotropy bounds; covariance identity comparing shape
averages; exact finite-node ideal size check; seeded independent-chain shape sample;
two computed figures; eight fully worked exercises.

## Primary research and access boundaries (verified 2026-11-30)

- Edwards (1965), Proceedings of the Physical Society 85, 613–624,
  DOI 10.1088/0370-1328/85/4/301. Publisher indexed abstract/author publication list
  verified; direct IOP full-text request restricted. Used for historical continuum
  contact-model connection, not a numerical precision claim.
- Clisby (2010), PRL104,055702, arXiv:1002.0494. Abstract and original PDF inspected:
  numerical nu=0.587597(7); samples up to about33 million steps; asymptotic numerical
  result explicitly distinguished from Flory3/5.
- Clisby & Dünweg, PRE94,052102(2016), arXiv:2001.03138(2020 archive): original full
  HTML introduction/results inspected; nu=0.58759700(40), finite-chain correction
  discussion and averaging definitions. Publication and archive years distinguished.
  No claim this is the latest estimate as of2026.
- Aronovitz & Nelson(1986), Journal de Physique47,1445–1456,
  DOI10.1051/jphys:019860047090144500. Author's Harvard publication record verified;
  publisher HTML/PDF returned403. Historical reading connection only; the notes'
  normalization is proved independently, and no inaccessible numerical constant
  is attributed to it.
- Blavatska, von Ferber & Holovatch(2010), Physics Letters A374,2861–2864,
  DOI10.1016/j.physleta.2010.03.037. Original PDF at authors' institute inspected,
  especially equation3 and following paragraph distinguishing ratio of averages
  from average of a ratio. This directly supports the observation-model warning.
- “Solution Properties of Poly(N-isopropylacrylamide) in Water”(1990),
  https://www.nature.com/articles/pj19903 : publisher indexed abstract inspected,
  chain parameters/light scattering and temperature range. Direct page returned
  inaccessible authorization redirect. Used only as dated original experimental
  example of temperature-dependent solution properties; no exact cloud point
  imported. Heskins/Guillet1968 direct publisher retrieval returned403 and was
  not relied upon for a numerical claim.

## Calibration and validation

The existing four modules remain the style/depth calibration. Module5 spans six
lectures and is correspondingly longer, with definitions and explicit derivations
rather than repeated templates. It preserves major examples and narrows models
where the caption shorthand would overgeneralize.

Numerical lab receipt: qa/solvent-scaling-lab.json. Flory minimization validates
the declared interpolation only, not interacting-chain statistics. The FJC shape
sample consists of20000 independent100-link chains (seed15020); it is checked
against the exact finite-node Rg² formula. No full audiovisual or independent
specialist review is claimed. Browser/static/TeX evidence is in QA.md and qa/.
