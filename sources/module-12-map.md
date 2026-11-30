# Module 12 — continuum mechanics construction ledger

Both selected captions L48–49 read sequentially in full, 2026-11-30. Exact IDs:
L48 vXxS1N_a0qo (2108 s), L49 wjIv3eN4jkI (2144 s). Raw metadata,
hashes and selected tracks remain in source-manifest.json and normalized/.
These are caption topic intervals, not confirmation of board notation.

| Source interval | Major topic | Chapter development |
|---|---|---|
| L48 00:24–05:16 | Molecular versus continuum motion, networks, solutions, gels, rheology | Opening decision and scale section; gel has solvent/network degrees of freedom |
| L48 05:23–09:26 | Averaging window, many molecules, nanochannels | Spatial/temporal scale separation; no universal micron cutoff |
| L48 09:26–17:01 | Moving material point, body/surface force, position and velocity | Material labels, material derivative, fixed-volume flux qualification; rigid motion is not strain |
| L48 17:04–26:28 | Oriented plane, force components per area, stress | Full traction vector, force/normal indices, units, angular momentum assumptions |
| L48 26:37–27:29 | Isotropic pressure versus general tensor | Hydrostatic/deviatoric split and tension-positive sign |
| L48 27:30–33:50 | Arbitrary normal and Cauchy relation | Tensor transformation, normal/shear traction |
| L48 33:52–34:26 | Net force and stress, outlook | Closed-box counterexample; balanced nonzero stress, without attributing caption shorthand as a speaker error |
| L49 00:24–04:17 | Traction integral, divergence theorem | Component derivation and local momentum balance |
| L49 04:19–08:20 | Inertia, stress and body balance | Dimensional inertia/gravity comparisons; hydrostatics and creeping flow |
| L49 08:21–09:41 | Constitutive distinction by material/history | Balance versus closure |
| L49 09:41–17:10 | Deformation and velocity gradients, chain rule | F notation, Fdot=LF, determinant evolution, ordered histories, objective finite strain |
| L49 17:12–19:33 | Free energy and reversible work | Isothermal elastic storage versus dissipation; internal-state generalization |
| L49 19:37–25:40 | Virtual displacement, surface work, integration by parts | Include body forces consistently; symmetric stress and stress power |
| L49 25:45–31:03 | Energy derivative, index conversion | Reference-volume Piola stress and current-volume Cauchy stress with J factor |
| L49 31:03–33:02 | Incompressibility and isotropic pressure | Multiplier derivation, boundary conditions, distinction from mean pressure |
| L49 33:02–35:01 | Network modulus outlook, framework recap | Declared toy shear response and next-module connection |

## Added derivations, primary evidence and checks

Material derivative, mass balance, Green strain, noncommuting shears, Jacobi
identity, complete virtual work and volume-conjugacy derivation are teaching
extensions. No complete audiovisual or external specialist review is claimed.

- Bower's author-maintained Solid Mechanics text, sections 2.5 and 3.1:
  https://solidmechanics.org/Text/Chapter2_5/Chapter2_5.php and
  https://solidmechanics.org/Text/Chapter3_1/Chapter3_1.htm, inspected for
  virtual work, stress power, objectivity and thermodynamic restrictions.
- Official DOLFINx C++ hyperelasticity demo, inspected energy and stress formula:
  https://docs.fenicsproject.org/dolfinx/main/cpp/demos/demo_hyperelasticity.html.
  Our finite-dimensional lab independently checks its declared compressible
  neo-Hookean energy, not its finite-element implementation.
- Neff, Ghiba, Lankeit 2014, https://arxiv.org/abs/1403.3843, abstract inspected.
  Integrated solely to distinguish objectivity from rank-one convexity and to
  note dimension-dependent stability analysis; no full theorem imported.

Lab continuum.py checks objectivity, finite-difference energy derivative,
Piola/Cauchy work conjugacy, pressure power, determinant evolution, shear order,
finite rigid rotation, closed-surface force and nonlinear normal stress.
Receipt qa/continuum-lab.json. Computed figure 12-kinematics.svg/png visually
inspected: labels clear, all three maps and strain norms agree with the lab.
Seven worked exercises reconstruct traction, balance, geometry and constitutive
work. HTML/Markdown and offline/mobile checks recorded on registry integration.
