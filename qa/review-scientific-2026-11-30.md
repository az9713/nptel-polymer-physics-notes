# Separate scientific review: chapters 01–16

Date: 2026-11-30. Scope: Separate AI scientific editorial pass; not human expert certification or formal verification.

## Verdict

Yes, after the localized revisions recorded below. A graduate reader new to polymer physics can learn the subject from these sixteen chapters, work the 123 solved exercises and reproduce the sixteen laboratory results. The review found one wrong statement (S1), twenty major defects (S2) and four minor defects (S3). All 25 were repaired in place. The S1 defect was an intermediate step with a wrong sign and factor; the equation that followed it was correct. No displayed equation, final result, exercise answer or laboratory threshold was wrong; repair 18 corrects the third significant figure of a reported discrepancy that no later step uses. Fifteen of the 25 repairs define a symbol at or before its first use. Four repairs make a laboratory check test the property that the prose says it tests. No unresolved blocking scientific defect was identified within the review scope.

This review was done by AI agents that did not write the course. It is not independent human expert certification, a full audiovisual review or a formal proof audit. There is no separate domain-brief file for this course. The brief was assembled from HANDOFF.md, QA.md, course-plan.json and sources/module-01-map.md through module-16-map.md.

## Scope and evidence

Division of reading. Five reviewer agents each read an assigned block in full: every paragraph, displayed derivation, exercise, solution and lab, plus the module source map. Block A: chapters 01–04. Block B: 05–06. Block C: 07–08. Block D: 09–11. Block E: 12–16. The coordinating editor did not read every paragraph of every chapter. The coordinating editor checked every applied repair against a pre-review copy of each file, read the context of each repair, rederived the repaired relations, applied the chapter 01 repair and the four laboratory repairs, and ran the builds, laboratories and validators.

Independently rederived central results (each agreed with the chapter unless a repair is listed below):

- 01: three-state torsion weights at $\Delta=k_BT$ (z = 1.735759; trans 0.576117); $M_n$, $M_w$ and Đ for supplier B (50,000; 82,000; 1.64) and the ants-and-elephant mixture (Đ = 999.001); Đ = 1 + Var/$M_n^2$; exercise 6 entropies 1.098612/0.975328/0.665573 per torsion and the Jensen bound.
- 02: $\langle R^2\rangle=mb^2$; the biased walk value 496 $b^2$; the finite-chain correlated sum and its limits $c=0,1,-1$; Kuhn matching $b_K=bC_\infty$ (exercise 4: 500 nm², 707.1 nm).
- 03: worm-like-chain $\langle R^2\rangle$ and its series; ratios 0.996675/0.735759; radial mode/mean/rms 8.165/9.2132/10 for B = 100; spring constant $3k_BT/(mb^2)$ = 0.12425841 pN nm⁻¹.
- 04: Langevin relation and inverse values 0.301817/1.796756/4.997721; bead covariance; uniform-θ bias (1/2 and 1/4); contour diffusion $b^2/6$; gyration identities; scattering-weighted size 89.02439; finite-node $m(m+2)/[6(m+1)]$; rod, sphere and ring.
- 05: $v=2B_2$ and the square-well zero $\beta\epsilon$ = 0.3513979; Flory balance and its curvature; thermal and semidilute blobs; globule size; $\nu_F=3/(d+2)$ and $d_c=4$; overlap example 0.66107 g/L; asphericity identity and $\kappa^2$ values.
- 06: $q=4\pi\sin\theta/\lambda$ and Bragg (exercise 1, d = 0.297505 nm); $S(q)$ normalization; finite Gaussian Guinier coefficient 1700$b^2$/101; Debye series and tail; sphere $3a^2/5$; LJ minimum and tail −0.428346ε; Hastings acceptance (exercise 4); block error ratio 7.0711; homometric distance multisets.
- 07: velocity-Verlet matrix (det 1, stable for 0 < h < 2); error ratio 4.000; fixed-shell versus canonical fourth moments; Maxwell and Gibbs–Duhem relations; $\Pi=\phi f'-f+f(0)$; $\mu_p$, $\mu_s$ by an independent chain rule; common tangent and lever rule; Cahn–Hilliard growth $q_*=\sqrt{12}$.
- 08: contact counting and $\chi=z\Delta\epsilon/k_BT$; Jensen bound; exact 4×4 enumeration (12,870 states, ln Z = 4.62917 at βJ = 0.3); Flory placement count; $\phi_c=1/(1+\sqrt N)$ and $\chi_c=\tfrac12(1+N^{-1/2})^2$ (also derived symbolically by the coordinating editor); polymer binodal 0.00150144/0.371363; dilute virial series; ternary Hessian eigenvalues −8.6 and 13.
- 09: thermal speeds; rotating-process covariance and current; parity relation; $A_R=2\zeta k_BT$; MSD $2D[t-\tau_v(1-e^{-t/\tau_v})]$ and the 0.9000045 ratio at $10\tau_v$; sphere example ($\tau_v$ = 55.56 ns, D = 0.43947 µm²/s); trap values (9.4248 ms, 64.358 nm); exact sampler covariances.
- 10: finite Rouse eigenvalues $4\sin^2(p\pi/2B)$; modal friction and noise; $\tau_1=\zeta N^2b^2/(3\pi^2k_BT)$; end-to-end correlation; $D_{\rm cm}\tau_1/R_g^2\to2/\pi^2$ = 0.2026424.
- 11: Oseen tensor by Fourier inversion; antisymmetric eigenvalue −1/(12πηa); preaveraged $h(s)$; 32-bead diffusivity difference 1.1412 %; Zimm $\tau_p$ (325.735 at N = 100, p = 1).
- 12: $\dot F=LF$, $\dot J=J\,\mathrm{tr}L$; objectivity of Green strain; $\sigma=J^{-1}PF^T$ (virtual power 0.15666268 in both frames); neo-Hookean $P$ by finite differences; exercises 1, 3 and 7.
- 13: network $W=\frac G2(\mathrm{tr}C-3)$ with $G=n_sk_BT$; simple shear $N_1=G\gamma^2$, $N_2=0$; uniaxial stress (1.75 and 3.5 at λ = 2); $E_Y=3G$; Gent stiffening factor.
- 14: cut-plane virial (plane average agrees with the virial z column to about 5×10⁻⁶ at grid resolution); dumbbell $\lambda=\zeta/(4H)$; upper-convected Maxwell identity; startup and steady values $A_{xx}$ = 14.52, $A_{xy}$ = 2.6.
- 15: Rouse viscosity $n_c\zeta b^2(B^2-1)/36$; $L=Nb^2/a$, $Z=Nb^2/a^2$; $\tau_d\sim\zeta b^2N^3/(k_BTN_e)$; $D_{\rm cm}\sim k_BTN_e/(\zeta N^2)$; survival normalization and mean $\pi^2\tau_d/12$.
- 16: plate torque 0.00150796 N m; power-law rim stress 45.7305 Pa versus Newtonian conversion 50.8117 Pa; cone and Couette formulas; $G'$ = 109.459459 Pa, $G''$ = 57.156757 Pa; cycle dissipation 0.0179563 J/m³ = $\pi\gamma_0^2G''$; Maxwell step, startup and creep.

Reviewer C stated that every exercise solution in chapters 07–08 shows its reasoning. Reviewers A, B, D and E were instructed to check each solution for reasoning and reported no solution gap. No solution was repaired.

### Caption spans checked

Caption checking was selective, not complete. Captions are uploader or automatic text; they do not establish exact board notation. Where a chapter differs from a caption, the module map was read first; every such difference below is a correction recorded in the map, not a defect.

- 01: L1 17:36–18:42 (butane trans/gauche); L1 19:28–22:28 (conformation count; chapter's $m-3$ is a recorded correction); L2 02:14–02:38 (protein exclusion; led to repair 1); L2 16:06–19:12 (ants and elephant); L3 03:52–05:12 (entropy and conformation count); L3 09:46–10:16 (quantum-chemistry size limit).
- 02: L5 10:21–13:02 (no folding back); L5 22:07–26:44 (factor $z/(z-2)$); L6 06:45–09:17 (freely rotating cone); L6 12:11–14:41 ($(1+\cos\theta)/(1-\cos\theta)$); L6 23:52–24:46 (persistence length half the Kuhn length).
- 03: L7 29:03–33:11 (worm-like-chain integral); L8 14:47–15:33 (simulation size limit); L10 08:10–11:53 (factor two; chapter's lattice-spacing explanation is a recorded correction); L10 25:04–30:27 (entropic spring constant).
- 04: L11 01:06–02:32 (heating); L11 04:52–07:52 (finite extension); L11 23:43–24:56 (sphere sampling; "bias, not inefficiency" is recorded); L12 30:18–33:54 (contour diffusion); L13 19:51–21:39 (pair-form efficiency claim, corrected in the map); L14 19:02–24:20 (rod gyration).
- 05: L17 25:32–29:25 (Flory balance); L17 29:49–30:57 (poor solvent, recorded change); L18 04:29–10:58 (globule); L20 23:56–29:31 (asphericity).
- 06: L22 08:49–11:48 (Bragg); L22 30:04–31:00 (inverse problem, recorded change); L24 15:13–20:29 (Metropolis acceptance; detailed-balance wording is a recorded change); L24 22:54–25:23 (trial move; supports repair 7); L25 13:46–19:10 (cutoff and neighbor lists).
- 07: L26 05:50–07:52 (MD time step); L28 25:06–33:09 (osmotic chain rule; sign recorded in map); L29 05:03–12:15 (chemical potentials); L30 05:40–12:53 (common tangent).
- 08: L32 18:56–24:22 (mean field and 15!/(5!10!)); L32 24:23–30:52 (contact counting); L35 00:25–05:31 (polymer entropy per segment); L35 08:57–13:29 (finite-N critical point).
- 09: L36 09:07–12:19 (cube speeds; $10^{-15}$ kg is a recorded correction); L39 11:40–13:38 (noise amplitude); L40 03:58–09:31 (long-time MSD); L40 24:16–25:39 (harmonic trap sign).
- 10: L43 19:25–21:21 (modal friction); L44 25:29–30:28 (end-to-end vector); L45 12:12–14:54 (static and dynamic exponents; qualification recorded; repair 10 keeps that qualification unambiguous).
- 11: L46 09:23–11:22 (Oseen tensor); L46 13:25–14:21 (self term); L46 29:21–29:53 (preaveraged matrix, recorded qualification); L47 10:40–11:46 (Zimm scaling).
- 12: L48 22:15–25:53 (stress index meaning); L49 31:03–32:58 (incompressible pressure).
- 13: L50 22:06–29:48 (simple shear modulus); L50 30:17–31:28 (pressure from $\sigma_{xx}=0$, recorded check); L51 16:46–18:38 (tensile force); L51 22:07–23:50 ($E_Y=3G$).
- 14: L52 19:52–23:09 (height integration); L52 23:54–29:58 (pair relabeling); L53 25:31–26:51 (factor 2 in mode covariance).
- 15: L54 06:52–07:50 (Rouse viscosity); L55 16:00–18:50 (primitive path); L55 20:05–20:24 (diffusivity, recorded correction).
- 16: L57 16:00–21:25 (superposition); L58 17:35–26:46 (convergence factor); L59 06:04–06:46 (stress sum, recorded correction); L59 17:04–21:38 (Maxwell step strain); L60 13:23–15:30 (viscosity integral).

### Primary references opened

Local files: `sources/research/kubo-1966-fdt-page-21.txt` (printed p. 275, eq. 9.18 parity relation; supports chapter 09); Einstein 1905 translation images pages 6 and 9 (printed pp. 10–11 and 16–17: osmotic/drift balance, $D=(RT/N)/(6\pi kP)$, $\lambda_x=\sqrt{2Dt}$; supports chapter 09); `flory-1942-high-polymer-solutions.txt` pp. 52–53 (assumptions 3–4 and eq. 6; supports chapter 08); `onetep-2005.pdf` p. 1 abstract (supports chapter 01).

Web sources opened: IUPAC 2026 polymerization classification page; Yakovchuk et al. 2006 NAR abstract; DLMF §5.11; NIST value of $k$; SasView Guinier, `mono_gauss_coil` and `sphere` documentation; arXiv:1002.0494 and arXiv:2001.03138 (ν = 0.587597(7) and 0.58759700(40)); Blavatska–von Ferber–Holovatch PDF (ratio of averages versus mean asphericity); Hastings 1970 pp. 98–99 (eqs. 2, 4–6); IUCr Bragg pamphlet; LAMMPS fix_nve, Howto_thermostat and compute stress/atom pages; PMC3263803 (led to repair 9); arXiv:2312.00940 abstract; Dang and Nies 2024 MDPI page; Rouse 1953, Zimm 1956, Kremer–Grest 1990 and Rotne–Prager 1969 abstracts; DOLFINx hyperelasticity demo; arXiv:1403.3843 abstract; Bower §2.5; Europe PMC record for PMID 27634530; arXiv:2306.16901 abstract; arXiv:1111.4895 abstract; York Pure record for Likhtman–McLeish 2002; arXiv:1810.02292 abstract.

Not opened (HTTP 403, login redirect, timeout or not attempted), therefore unverified by this review: IUPAC Gold Book pages (12192, M03667, P04735, F02517, P04515, F02431) and PAC 81/2/0351; de Gennes Nobel lecture PDF; Birkhoff PNAS; Kuhn 1934; Kratky–Porod 1949; Marko–Siggia; Aronovitz–Nelson; Nature pj19903; Edwards 1965 content; Metropolis 1953 content; Cahn–Hilliard 1958 content (bibliographic data only); Verlet 1967; Hoover 1985; Ahlrichs–Everaers–Dünweg 2001; Gent 1996; TA Instruments TB112; OUP pages for Doi and Rubinstein–Colby; Cornell de Gennes page; Edwards publication-list PDF. These checks establish support for the specific associated points only, not a full audit of each reference.

## Located scientific and pedagogical repairs

Severity scale. S1: a statement that is false as written. S2: a missing hypothesis, a symbol used before its definition, or an unsupported factual claim (including a lab check that the prose says verifies a property but that cannot fail). S3: an ambiguity or mismatch with a scientific consequence (attribution, a rounded number, a missing input value). Line numbers are for the final HTML; each chapter has one paragraph per line. Markdown mirrors were rebuilt from the HTML.

### 1. Chapter 01: attribution of the protein exclusion (S3)

Location: `chapters/01-populations.html:24`. Original: “The introductory recording excludes proteins from “polymers” …”. Section 1 links to L1 02:50, but the protein statement is in L2 02:20–02:38; the L1 caption has no protein statement. Applied: “The second recording (<a class="time" href="https://www.youtube.com/watch?v=Thrd7cE4Ds0&amp;t=140s">L2 02:20</a>) excludes proteins from “polymers” …”.

### 2. Chapter 04: gyration cross term (S1)

Location: `chapters/04-elasticity-size.html:53`. Original: “The cross terms reduce to$|\mathbf r_{\mathrm{cm}}|^2$, giving $R_g^2=\sum_iw_i r_i^2-|\sum_iw_i\mathbf r_i|^2$.” With $\sum_iw_i=1$, the cross term is $-2|\mathbf r_{\rm cm}|^2$, not $+|\mathbf r_{\rm cm}|^2$; the stated intermediate step contradicted the result. Applied: “The cross term is $-2|\mathbf r_{\mathrm{cm}}|^2$ and the last term is $+|\mathbf r_{\mathrm{cm}}|^2$, giving $R_g^2=\sum_iw_i r_i^2-|\sum_iw_i\mathbf r_i|^2$.”

### 3. Chapter 04: Cartesian direction components (S2)

Location: `chapters/04-elasticity-size.html:34`. The previous paragraph defines the scalar $u=\cos\theta$; this sentence then used $u_\alpha$ undefined. Original: “For a correct isotropic unit direction, $\langle u_\alpha u_\beta\rangle=\delta_{\alpha\beta}/3$.” Applied: “For a correct isotropic unit direction with Cartesian components $u_\alpha$ (so $u_z=u$), $\langle u_\alpha u_\beta\rangle=\delta_{\alpha\beta}/3$.”

### 4. Chapter 04: population symbols in the scattering average (S2)

Location: `chapters/04-elasticity-size.html:64`. In this section $i$ indexes scattering points; $n_i$ and $M_i$ were defined only in Module 1. Original: “class $i$ contributes a forward intensity proportional to $n_iM_i^2$.” Applied: “class $i$, with $n_i$ chains of molar mass $M_i$ and squared gyration radius $R_{g,i}^2$, contributes a forward intensity proportional to $n_iM_i^2$.”

### 5. Chapter 05: definition of the exponent ν (S2)

Location: `chapters/05-solvent-scaling.html:41`, the first use of $\nu$ in the course; lines 47, 62, 67–68 and 72 depend on it. Original: “estimated the three-dimensional self-avoiding-walk exponent as $\nu=0.587597(7)$, rather than $3/5$.” Applied: “estimated the three-dimensional self-avoiding-walk exponent $\nu$, defined by $R\sim N^\nu$ as $N\to\infty$, as $\nu=0.587597(7)$, rather than $3/5$.”

### 6. Chapter 06: lattice spacing (S2)

Location: `chapters/06-structure-monte-carlo.html:10`. Original: “while a simple cubic lattice illustrates long-range positional correlations: axial neighbor distances include $a,2a,\ldots$”. Applied: “while a simple cubic lattice of spacing $a$ illustrates long-range positional correlations: axial neighbor distances include $a,2a,\ldots$”.

### 7. Chapter 06: hypotheses for a symmetric proposal (S2)

Location: `chapters/06-structure-monte-carlo.html:73`. $\Delta_\alpha$ and $u_\alpha$ were undefined, and the proposal is symmetric only if each $u_\alpha$ is uniform on (0, 1) and each width is fixed. Original: “adding independent Cartesian increments $\Delta_\alpha(u_\alpha-1/2)$ is a convenient symmetric proposal.” Applied: “adding independent Cartesian increments $\Delta_\alpha(u_\alpha-1/2)$, with fixed widths $\Delta_\alpha&gt;0$ and independent $u_\alpha$ uniform on $(0,1)$, is a convenient symmetric proposal.” L24 22:54–25:23 describes the same uniform increment.

### 8. Chapter 08: forward use of χ (S2)

Location: `chapters/08-phase-behavior.html:11`. χ is used in Section 1 and defined at line 28 in Section 3. Original: “We will first treat composition-independent interaction parameter $\chi$ as a control variable at fixed temperature.” Applied: “We will first treat composition-independent interaction parameter $\chi$, defined from nearest-neighbor contact energies in Section 3, as a control variable at fixed temperature.”

### 9. Chapter 08: description of the 2010 reference (S2)

Location: `chapters/08-phase-behavior.html:84`. PMC3263803 (Phil. Trans. R. Soc. A 368:1009–1025, 2010) is a perspective article in a theme issue that summarizes the authors' earlier theory; it is not the original study. Original link text: “Higgins, Lipson, and White's original lattice-integral-equation study (2010)”. Applied: “Higgins, Lipson, and White's perspective article on their lattice-integral-equation theory (2010)”.

### 10. Chapter 10: causal ambiguity (S3)

Location: `chapters/10-rouse.html:105`. Read literally, the original said that equilibrium measurement is the reason that exponents differ. Original: “Static and dynamic exponents need not agree because both observables are measured at equilibrium.” Applied: “Static and dynamic exponents need not agree merely because both observables are measured at equilibrium.”

### 11. Chapter 12: scale symbols (S2)

Location: `chapters/12-continuum.html:23`. $U$, $L$, $\eta$, $G$, $g$ and $\sigma_*$ were undefined. Original: “For a Newtonian flow, inertial-to-viscous scale is Reynolds number $\rho UL/\eta$; for an elastic deformation over time $t_d$, … A gravitational-to-stress scale is $\rho gL/\sigma_*$.” Applied: “For a Newtonian flow with speed scale $U$, length scale $L$ and viscosity $\eta$ in Pa s, inertial-to-viscous scale is Reynolds number $\rho UL/\eta$; for an elastic deformation of shear modulus $G$ in Pa over time $t_d$, an inertial scale is $\rho L^2/(Gt_d^2)$. With gravitational acceleration $g$ and characteristic stress $\sigma_*$, a gravitational-to-stress scale is $\rho gL/\sigma_*$.”

### 12. Chapter 12: reference density (S2)

Location: `chapters/12-continuum.html:27`. Original: “mass conservation is $\rho J=\rho_0$ along the motion.” Applied: “mass conservation is $\rho J=\rho_0$ along the motion, with $\rho_0$ the reference mass density.”

### 13. Chapter 12: stored-energy derivative (S2)

Location: `chapters/12-continuum.html:51`. $W_F$ appears in the next display without definition. Original: “Introduce multiplier $p$ through $W-p(J-1)$.” Applied: “Write $W_F\equiv\partial W/\partial F$ and introduce multiplier $p$ through $W-p(J-1)$.”

### 14. Chapter 13: Poisson ratio and bulk modulus (S2)

Location: `chapters/13-rubber-networks.html:30`. Original: “More generally an isotropic linearly elastic solid has $E_Y=2G(1+\nu)$”. Applied: “More generally an isotropic linearly elastic solid with Poisson ratio $\nu$ and bulk modulus $K$ has $E_Y=2G(1+\nu)$”. In this chapter $\nu$ is the Poisson ratio, not the size exponent of chapter 05; the local definition removes the collision.

### 15. Chapter 14: segment count (S2)

Location: `chapters/14-microscopic-stress.html:49`. This chapter counts beads with $B$; $N$ was undefined. Original: “A segment density $c$ gives chain density approximately $c/N$ only under the corresponding count convention.” Applied: “… approximately $c/N$, with $N$ segments per chain, only under the corresponding count convention.”

### 16. Chapter 15: molecular weight (S2)

Location: `chapters/15-entanglements.html:19`. $M$ was used before its definition at line 30. Original: “The empirical rise often summarized as $\eta_0\sim M^{3.4}$ is”. Applied: “The empirical rise of zero-shear viscosity with molecular weight $M$, often summarized as $\eta_0\sim M^{3.4}$, is”.

### 17. Chapter 15: symbols in the reptation display (S2)

Location: `chapters/15-entanglements.html:34`; the display at line 35 used $\tau_R$, $R$ and $D_{\rm cm}$ undefined. Original: “… gives at fixed $N_e,b,\zeta,T$”. Applied: “… gives at fixed $N_e,b,\zeta,T$, with Rouse longest time $\tau_R\sim\zeta b^2N^2/(k_BT)$, end-to-end span $R\simeq bN^{1/2}$ and center-of-mass spatial diffusivity $D_{\mathrm{cm}}$,”. With $a^2=N_eb^2$, $L=Nb/\sqrt{N_e}$ and $D_c=k_BT/(N\zeta)$, $\tau_d=\zeta b^2N^3/(\pi^2k_BTN_e)$, $\tau_d/\tau_R\sim N/N_e$ and $R^2/\tau_d\sim k_BTN_e/(\zeta N^2)$, as displayed.

### 18. Chapter 15: survival discrepancy value (S3)

Location: `chapters/15-entanglements.html:50` and `sources/module-15-map.md:47`. The lab receipt gives 4.8924914×10⁻⁵, which rounds to 4.89×10⁻⁵. Original: “$4.90\times10^{-5}$”. Applied: “$4.89\times10^{-5}$” in both files.

### 19. Chapter 16: plate angular velocity (S2)

Location: `chapters/16-rheology.html:15`. Original: “For parallel circular plates of radius $R$ and gap $h\ll R$, no slip”. Applied: “For parallel circular plates of radius $R$ and gap $h\ll R$, with the upper plate rotating at angular velocity $\Omega$ in rad/s, no slip”.

### 20. Chapter 16: cone angle (S2)

Location: `chapters/16-rheology.html:18`. Original: “A small-angle cone over a plate has local gap approximately $r\alpha$”. Applied: “A cone of small angle $\alpha$ over a plate has local gap approximately $r\alpha$”.

### 21. Chapter 16: power-law consistency (S3)

Location: `chapters/16-rheology.html:64`. The rim stresses 45.7305 Pa and 50.8117 Pa cannot be reproduced without the consistency $K$; `labs/rheology.py:19` uses 5. Check: $K(\Omega R/h)^n=5\times40^{0.6}$ = 45.7305 Pa. Original: “For the declared $n=0.6$ power law, using a Newtonian conversion”. Applied: “For the declared $n=0.6$ power law with $K=5$ Pa s$^{0.6}$ in the same geometry, using a Newtonian conversion”.

### 22–25. Laboratory checks that restated their own definitions (S2)

The prose of chapters 05, 06, 07 and 15 says that the lab verifies a property. Four checks only restated a definition or formula, so they could not fail. Each check was replaced by an independent computation. No model, parameter, threshold or reported value changed; all twelve lab receipts in `qa/*-lab.json` are byte-identical after the reruns.

- 22, `labs/solvent_scaling.py:72–74`. Chapter 05 exercise 1 says the θ-depth zero 0.351398 was “checked by direct radial quadrature”; the lab ran quadrature only at depth 0.3. Added: radial quadrature at `theta_depth`, asserting |v| < 10⁻¹².
- 23, `labs/structure_monte_carlo.py:143–147`. Chapter 06 line 101 says the lab verifies the rejected-state counterexample; the accepted-only vector [.5, .5] was a literal. Added: the jump chain (off-diagonal of the two-state kernel, row-normalized), its stationary eigenvector, and an assertion that it equals [0.5, 0.5]; the receipt now writes the computed vector.
- 24, `labs/thermodynamics.py:72–75` and `:116–118`. Chapter 07 line 88 lists Gibbs–Duhem and the gradient-model growth rate. The Gibbs–Duhem assertion was algebraically zero and never called `chemical()`; the growth-rate check reused the closed form. Added: central differences of `chemical()` with $N_p\,d\mu_p+N_s\,d\mu_s=0$ at fixed T and p (and $|d\mu_p|$ > 10⁻³ so the test is not trivial); a 200,001-point grid maximization of $\sigma(q)=-q^2(f''+\kappa q^2)$ whose argmax agrees with $\sqrt{12}$ within 10⁻⁴.
- 25, `labs/entanglements.py:46–49`. Chapter 15 line 50 says the lab verifies cubic-time and inverse-square diffusion scaling; the lab defined `tau_d = length**3/ne`. Replaced by construction from its parts: $a^2=N_e$, $L=N/a$, $D_c=1/N$, $\tau_d=L^2/(\pi^2D_c)$; the existing ratio assertions (8 and 0.25) now test the derivation.

Counts: S1 1 (repair 2); S2 20 (repairs 3–9, 11–17, 19, 20 and 22–25); S3 4 (repairs 1, 10, 18 and 21). No repair was needed in chapters 02, 03, 07 (prose), 09 and 11.

## Numerical and rendering validation

- All 16 labs ran in separate fresh Python processes after all edits: exit 0 for each. The twelve labs that write receipts reproduced their previous `qa/*-lab.json` byte for byte.
- `python scripts/build_reader.py` rebuilt the Markdown mirrors; eleven `.md` files changed, matching the eleven edited chapters. `index.html` (22,157 bytes), `status.json` before its edit (1,527 bytes) and `source-manifest.json` (84,733 bytes) have the sizes they had before the review, and a second build was byte-identical. HTML/Markdown TeX sequences match in all 16 chapters (formula counts 140/200/153/195/307/270/261/270/244/193/168/168/145/118/134/193 = 3,159; the previous total was 3,127).
- `python scripts/validate.py` with `--chapter` for the eleven changed chapters (01, 04, 05, 06, 08, 10, 12, 13, 14, 15, 16) and `--report review-scientific-2026-11-30-validation.json`: exit 0. All 77 static checks (7 per chapter) exit 0, with 0 prose advisories. Offline Edge at 1440 and 390 px for the index and the eleven chapters: 0 math errors, no page overflow, no broken images, page errors, failed or remote requests; solution and copy controls work; every wide figure pans. Formula counts per chapter are the same at both widths. The run replaced the index and eleven chapter screenshots in `qa/`.
- `check_math_layout.py` (installed Chrome) on the same eleven chapters: 22 desktop and mobile checks pass, with 0 math errors, 0 unhidden inline scrollers, 0 blocked overflow and no page overflow (`qa/review-scientific-2026-11-30-math-layout.txt`).
- Chapters 02, 03, 07, 09 and 11 have no HTML change and were not revalidated; their earlier receipts stand. The lab change for chapter 07 does not change its page.

## Remaining limits

- Reported, not repaired: `labs/microscopic_stress.py:67–69` builds the cessation curve from $e^{-t/\lambda}$ and then asserts the same formula; its receipt `checks` string mentions “cessation factor2”. Chapter 14 prose does not claim this check, so no prose defect follows. `labs/entanglements.py:53–58` asserts `old+new == population` with `new` defined as the difference; chapter 15 says only that the lab “demonstrates” the memory loss.
- Notation reuse that each chapter defines locally and that was left unchanged: $x$ and $a$ in chapter 03; $a$ (lattice spacing, contrast amplitude, sphere radius) in chapter 06; $a$ and $w$ in chapter 05; $H$ (Hamiltonian, enthalpy) and $m$ (mass, tangent slope) in chapter 07; $\nu$ (size exponent in 05, Poisson ratio in 13).
- Not inspected in this review: figure SVG content beyond captions and alt text; full audio, boards or slides; the full text of references listed above as not opened.
- `scripts/build_reader.py` now carries `review_type` and `limitations` over from the existing `status.json` once all 60 lectures are reviewed, so a rebuild keeps this review record. Before this change, every build reset `review_type` to `assistant_self_review`.
- The generated `index.html` still labels each module “Self-reviewed”; the builder template was not changed.
- `scripts/validate.py:31` hard-codes `review_type: assistant_self_review`, so `qa/review-scientific-2026-11-30-validation.json` carries that label; the validator was not changed.
- The pre-review copies of `index.html` and `status.json` in the shared scratch folder were overwritten by another agent's files, so a byte comparison with them was not possible. The evidence that the build did not change them is equal file sizes (22,157 and 1,527 bytes) and a byte-identical second build. The pre-review chapter, lab, `source-manifest.json` and lab-receipt copies were intact and were compared byte for byte.
- `qa/final-course-receipt.json` and `qa/final-source-content-audit.json` are dated receipts and were not regenerated.
