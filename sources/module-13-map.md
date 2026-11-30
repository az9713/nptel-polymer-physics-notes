# Module 13 — rubber networks source and construction ledger

Selected L50 WbnwMNifd2s (1944 s) and L51 CLr1OtAC7wo (1818 s) read
sequentially in full, 2026-11-30. Caption intervals below establish topics,
not displayed board notation. Raw tracks and provenance retained.

| Source interval | Source material | Developed treatment |
|---|---|---|
| L50 00:24–05:59 | Kuhn theory, physical/chemical junctions, dry networks versus gels, variable strand lengths and spans | Active strands, permanent versus transient topology, explicit assumptions |
| L50 05:59–12:22 | Gaussian strand energy, joint population, length normalization | Conditional joint law q_N P(R|N), not independent length/span marginals |
| L50 12:22–18:43 | Affine map, reference ensemble, energy difference, solvent/mixing outlook | Full conditional second-moment derivation; reference-volume convention; gel qualification |
| L50 19:00–21:58 | Free-energy derivative, pressure and G | Piola/Cauchy connection and pressure constraint |
| L50 22:06–29:48 | Simple shear geometry and G gamma | Full B tensor, shear work and modulus |
| L50 29:49–31:42 | Normal components and inference of pressure | Independent boundary-consistency check: pressure cannot remove N1; no accusation from captions |
| L51 00:24–07:48 | Gas bulk-modulus analogy, softness, cross-link concentration, chemical/physical lifetime | Different modes and number densities; defect/topology and observation-window qualifications |
| L51 07:56–16:44 | Incompressible axial map and energy | Transverse contraction and explicit W(lambda) |
| L51 16:46–19:44 | Force, changing area, reversible differential work | True versus nominal stress with specimen dimensions and lateral boundary condition |
| L51 19:44–21:40 | Contour-length bound, Gaussian limitations, equilibrium discussion | Typical sqrtN scale; finite strain is distinct from non-equilibrium; FJC partition derivation |
| L51 21:40–23:50 | Small strain and Young's modulus | Expansion, E=3G and compressibility qualification |
| L51 23:54–27:45 | Ideal elastic and Newtonian constitutive laws | Units, storage versus dissipation, general compressible/isotropic forms |
| L51 27:50–29:36 | Brownian/Rouse/Zimm models under deformation, microscopic stress outlook | State dynamics needed for viscoelasticity and terminal relaxation |

## Primary evidence actually verified

- Zhong et al., Science353,1264–1268 (2016), DOI10.1126/science.aag0184:
  original abstract through PubMed search record27634530, author list and methods
  inspected. Supports rheology/disassembly/simulation and loop-aware network
  elasticity. No quantitative RENT formula imported; full article not inspected.
  https://pubmed.ncbi.nlm.nih.gov/27634530/
- Gent1996, DOI10.5254/1.3538357: original bibliographic abstract verified via
  indexed record; publisher request403. Supports existence of two-constant
  rubber relation. The written logarithmic teaching model is explicitly declared
  and independently differentiated, not represented as a full-text verification.
- James/Guth1943 metadata surfaced but inaccessible publisher text; not used as
  a substantive verified source. PMC primary-loop paper hit browser challenge;
  no claim of reading its full text.

## Independent checks and teaching extensions

Conditional Gaussian average, affine ensemble versus marginal independence,
normal-stress difference and pressure, tensile area conversion, arbitrary
specimen work, FJC angular partition, phenomenological finite-extensibility
comparison, and seven complete worked exercises. Lab rubber.py passes all
assertions and saves qa/rubber-lab.json. Figure generated from declared models
with no fitting. HTML/Markdown/offline/mobile QA follows registry integration.
