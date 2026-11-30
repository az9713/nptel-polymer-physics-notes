# Module 11 Zimm dynamics: source and reconstruction ledger

ROOT owns this module (L46–47) and its integration until finished. The original
Polymer worker's next source is L48. All L46 and L47 selected captions were read
sequentially and in full on2026-11-30, ending at30:07 and21:10 respectively.
L47's short apparent endpoint was already resolved with an independent caption
track: remaining material is outro music/applause, not omitted teaching.
No video was downloaded. IDs evG8pIMcfpU (1847s) and4kRc0_62Kpg (1313s).

| Source interval | Actual material | Required derivation and qualification |
|---|---|---|
| L46 00:24–03:28 | Rouse failure/HI recap; velocity related to all bead forces | Free-draining regime, intrachain coupling persists on interchain dilution |
| L46 03:29–06:34 | Incompressibility, small inertia, Newtonian stress | divu=0, quasistatic Stokes; low convective Re alone does not remove arbitrary fast unsteady inertia |
| L46 06:35–09:22 | Point force density, delta functions, Fourier solution skipped | Distinguish force N from force density N/m³; transverse Fourier projector and Green inverse |
| L46 09:23–14:35 | Oseen tensor, bead advection, singularity and self mobility | Derive I+rhat rhat; separate self Stokes drag; far-field limits, no automatic positivity at overlap |
| L46 14:36–19:24 | Interacting Langevin/ideal Gaussian spring force | Mobility-matched noise, thermal drift if configuration dependent; retain endpoint handling |
| L46 19:25–24:50 | Theta chain and equilibrium preaveraging | Tensor isotropy removes Cartesian off-diagonal blocks, not bead coupling |
| L46 24:51–30:07 | Gaussian separation integral and contour kernel | Derive <1/r>=sqrt(6/pi)/(b sqrt(s)); h(s)=1/[eta b sqrt(6pi³s)] |
| L47 00:24–06:55 | Cosine projection and hpq | Preaveraging alone does not exactly diagonalize finite cosine mobility; identify modal-diagonal approximation |
| L47 06:56–10:15 | Effective mode friction and separate p0; repeated approximation qualifications | Distinguish finite exact constant-mobility spectrum and bulk/diagonal approximation |
| L47 10:16–12:17 | Theta D~N^-1/2 and tau_p~p^-3/2 | Double contour integral and bulk Fourier scaling; specify prefactor convention and its limits |
| L47 12:18–15:12 | Good solvent, additional excluded volume, changed exponent | Regularized contact energy; non-Gaussian interacting chain is not exactly independent Gaussian OU modes |
| L47 15:13–20:24 | Physical scaling versus long algebra, deGennes route | Derive drag~etaR, tau~etaR³/kBT and subchain scaling; correct exponent does not validate every assumption |
| L47 20:25–21:10 | Transition to flow/deformation and continuum mechanics | Next unitL48 is outside this module's reading claim |

## Primary sources and actual access

Original Zimm1956 paper DOI10.1063/1.1742462: further inspected original parsed
text printed270–271 (point mobility, path matrix, diagonalization of H A and
separate congruence transformations), in addition to module10's opening.
This supports the distinction between physical normal coordinates and simply
assuming the Rouse cosine basis diagonalizes every finite hydrodynamic matrix.
No full paper/local PDF claim; UC TLS download failure retained in
research/rouse-primary-downloads.json. Canonical paper year1956, not host
filename1953. New derivations and benchmark calculations are independent.

Rotne/Prager1969 DOI10.1063/1.1670977: original abstract as indexed by CiNii
inspected, reporting that the usual Kirkwood–Riseman tensor can be non-positive
when short-range contributions are neglected. Direct publisher fetch failed.
Do not claim full paper read or derive an RPY formula from unread text. The
chapter's own two-bead negative-eigenvalue calculation demonstrates the issue.

Ahlrichs/Everaers/Duenweg2001 DOI10.1103/PhysRevE.64.040501: official publisher
abstract read directly, confirming time-dependent as well as spatial screening.
No full simulation-paper reading or universal material claim.

## Mathematical blueprint

Stokes: sigma=-pI+eta(grad u+grad u^T), divsigma+f=0, divu=0;
f=sum_j F_j delta(x-r_j). FT convention e^-ikx, inverse/(2pi)^3:
u_hat=(I-kk/k²)f_hat/(eta k²).
Inverse1/k²=1/(4pi r); inverse1/k⁴=-r/(8pi), so
T_ab=[delta_ab/(4pi r)+partial_a partial_b(-r/8pi)]/eta
=(delta_ab+rhat_a rhat_b)/(8pi eta r). For r>0 incompressible.
Pressure p=F·r/(4pi r³). Self Hii=I/(6pi eta a), off H=T(r).
Two beads at r=a: longitudinal off1/(4pi eta a)>self1/(6pi eta a),
so antisymmetric mobility eigenvalue negative. This is outside the nonoverlap
far-field regime, precisely why blindly applying Oseen to overlapping
Gaussian beads is invalid. No claim of physical negative dissipation.

Thermal Itô vector SDE: dR=H Fdt+kBT(divH)dt+sqrt(2kBT)B dW, B B^T=H.
For constant H drift correction vanishes. Covariance2kBTHdt must be PSD.
The current for conservativeF=-gradU is -H(gradU p+kBT gradp).
A diagonal self entry alone does not guarantee full positive definiteness.

Theta separation s=|i-j|: P_s(r)=(3/(2pi b²s))^1.5 exp[-3r²/(2b²s)].
Radial integration gives <1/r>=sqrt(6/pi)/(b sqrt(s)).
Isotropy <rhat rhat/r>=(I/3)<1/r>. Thus <T>=h(s)I with
C=1/(eta b sqrt(6pi³)), h(s)=C s^-1/2, s>0; self=h0=1/zeta.
Full BxB bead matrix remains off-diagonal although each Cartesian block
is scalarI. Cosine-mode matrix U^T H U is not exactly diagonal at finite
free ends; position preaveraging, mode diagonalization and bulk extension
are separate approximations.

Constant positive H finite model: dr=-kHLr dt+sqrt(2kBT)B dW.
With r=H^1/2 y the relaxation matrix k H^1/2 L H^1/2 is symmetric PSD.
Its eigenvectors give exact finite normal coordinates. Do not call
eigvalsh(HL) on a nonsymmetric product. Translation remains zero.

Arithmetic-center instantaneous diffusivity D_short=(kBT/B²)1^T H1.
Define c=H^-1 1/(1^T H^-1 1); c^T1=1 and c^T H L=0.
Hydrodynamic center c^Tr diffuses freely with
D_long=kBT/(1^T H^-1 1). Arithmetic center differs by a bounded
internal coordinate, so it has the same long-time coefficient.
CauchySchwarz gives D_long<=D_short, equality if H1 is constant.
This is an original teaching derivation within constant preaveraged H,
not an asserted exact formula for fully configuration-dependent mobility.

Bulk/diagonal classroom approximation:
int_0^N int_0^N C|n-m|^-1/2 dn dm=(8C/3)N^1.5.
D_projected~(8C kBT/3)N^-1/2, zeta0~3sqrtN/(8C).
Fourier integral wholeline |s|^-1/2 ->sqrt(2pi)|q|^-1/2.
Elastic q² times mobility q^-1/2 ->rate~q^1.5, tau_p~(N/p)^1.5.
With source cosine-conjugate convention bulk h_pp~C/sqrt(2Np),
zeta_p~sqrt(2Np)/C; kp=6pi²kBTp²/(Nb²).
Nominal bulk tau_p~eta b³ N^1.5/[sqrt(3pi)kBT p^1.5].
Do not present this prefactor as exact finite-end p1 result.
General swollen subchain R_s~b s^nu has drag~etaR_s and
tau_s~etaR_s³/kBT; D~N^-nu,tau_p~(N/p)^(3nu).
nu=3/5 is a Flory approximation in3D, not an exact self-avoiding exponent.
Good-solvent excluded-volume nonlinearities invalidate an exact independent
Gaussian-mode solution obtained solely by changing a friction parameter.
Regularize contact kernel w_eps normalized1/volume:
U_EV=(kBT v/2)sum_i!=j w_eps(ri-rj), v has volume units.

## Exploratory values (not yet final lab receipt)

Dimensionless eta=b=k=kBT=1,a=.2, Gaussian preaverage:
B8: minHeig.17776346, cosine-offdiag Frobenius fraction.055954,
Dshort.07592234,Dlong.07545715,tau1~21.9510.
B32: minHeig.17664202, offdiag.0683103,Dshort.03618681,
Dlong.03577384 (1.1412% lower),tau1~194.6448.
B128: minHeig.17656578,offdiag.0690371,Dshort.01768197,
Dlong.01743171,tau1~1647.04.

## Planned outputs and status

chapters/11-zimm.html/.md, labs/zimm_hydrodynamics.py,
scripts/zimm_figures.py, two computed figures. Test Oseen incompressibility,
isotropic/radial quadrature, close-pair indefiniteness, finite preaverage
positivity and noncommutation, symmetric relaxation, mobility/noise FDT,
long/short center coefficients via independent matrix propagator or
stationary internal covariance, and continuum scaling integral.
Completed: chapter11 has3,230 final extracted words, eight reasoned exercises,
two computed SVG/PNG figures, and labs/zimm_hydrodynamics.py. The final lab
uses k=3kBT/b², so its Gaussian spring distribution matches the preaverage;
the exploratory k=1 times above were diagnostic and are superseded by the
physical-consistency choice in qa/zimm-hydrodynamics-lab.json.

Tests passed: finite-difference Stokeslet divergence and force balance, angular
and radial quadratures, explicit invalid overlapping-pair eigenvalue, five
positive finite preaverages, canonical internal covariance, exact symmetric
relaxation, short- and long-time center slopes, independent direct matrix
exponential quadrature, and regularized double-contour integrals. No full
configuration-dependent hydrodynamic simulation or experimental fit is claimed.

Seven scoped static/four offline cases and two responsive-math cases passed;
168 formulas per viewport, zero errors/overflow. Both computed figures and a
mobile code viewport were visually inspected. Figure captions clarify the
solid-angle measure, hidden heatmap diagonal and approximate projected bulk
reference. Seven actual heading timestamp links span both lectures.
qa/module-11-content-receipt.json records the content/layout scope.

An editorial pass spaces prose/math boundaries without changing any TeX string.
Final root-modules-09-11-final.json then passed21 static checks/eight offline
cases, including all copy and solution interactions. Final extracted words
for09/10/11 are4,494/3,892/3,230. Global93-pair TeX/control-byte check passed.
All tool sessions finished, no video files downloaded, no publication.
L46–47 can enter reviewed coverage; the worker resumes48 onward.
