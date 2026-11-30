# Continuum kinematics and material response

Conservation laws describe every material. Kinematics describes its motion. A constitutive law supplies the particular material's stress, storage, and dissipation.

## A rotating sample and a stressed sample at rest

A polymer specimen is rigidly rotated, then sheared. A second specimen is stationary under balanced tensile forces. Which has strain, which has stress, and can the stress be obtained by differentiating a free energy? The answers depend on more than whether a material point moved or its net force vanished.

The common language will be a material motion, a deformation gradient, a traction tensor, and work per clearly identified volume. This prepares the network calculation without assuming that a reversible elastic energy also describes viscous flow or every gel.

**Contents**

* [Continuum averaging and material motion](#scale)
* [Traction and Cauchy stress](#traction)
* [Momentum and mass balance](#balance)
* [Gradients, strain, and history](#kinematics)
* [Virtual work and dissipation](#work)
* [Energy-conjugate stress measures](#energy)
* [Incompressibility](#constraint)
* [Computational checks](#lab)
* [Worked exercises](#exercises)

## 1. A material point is an averaged label carried by the material [L48 05:23](https://www.youtube.com/watch?v=vXxS1N_a0qo&t=323s)

A continuum field averages microscopic motion over a region large enough to define reliable density and velocity, but small enough to resolve the spatial variation of interest. Symbolically one seeks a window $\ell_{\mathrm{micro}}\ll\ell_{\mathrm{avg}}\ll L_{\mathrm{variation}}$, with corresponding temporal separation where necessary. Relevant microstructure includes correlations and polymer structures, not merely one atom's diameter. There is no universal minimum molecule count or universal micron cutoff that validates every continuum observable.

A nanometer channel may lack such a window and display layering, slip, or nonlocal response. A macroscopic channel often admits a continuum description, but its boundary condition and constitutive law still need checking. A polymer gel also contains network and solvent degrees of freedom; its behavior is not completely specified by calling it halfway between liquid and solid.

Let $\mathbf X$ label a material point in a reference configuration. Its current position is $\mathbf x=\boldsymbol\chi(\mathbf X,t)$. The label is carried with the material; its coordinates and its distances to other material points can change during deformation. Define the velocity field by $\mathbf v(\boldsymbol\chi(\mathbf X,t),t)=\partial_t\boldsymbol\chi|_{\mathbf X}$. Following a point therefore uses the material derivative $D_t=\partial_t+\mathbf v\cdot\nabla_{\mathbf x}$, not only a time derivative at a fixed laboratory position.

A material volume follows the same particles. A fixed spatial control volume instead has mass and momentum crossing its boundary and requires the corresponding flux terms. The material-volume balance below is particularly convenient for deriving the local equations. Neither a uniform translation nor a rigid rotation changes interpoint distances: motion by itself is not shape deformation.

## 2. Stress maps an oriented surface normal to a force per current area [L48 17:04](https://www.youtube.com/watch?v=vXxS1N_a0qo&t=1024s)

Imagine cutting a surface through a small neighborhood. The material on one side exerts a contact force on the other. With unit normal $\mathbf n$, its traction is $\mathbf t(\mathbf n)=\boldsymbol\sigma\mathbf n$, so $d\mathbf F=\boldsymbol\sigma\mathbf n\,dS$. Here $dS$ is current surface area and $\boldsymbol\sigma$ is Cauchy stress, in pascals or newtons per square meter. It describes a transmitted force across the oriented cut, not the sum of both sides' action and reaction on that same cut.

Our component convention is $t_\alpha=\sigma_{\alpha\beta}n_\beta$: the first index gives force direction and the second the surface-normal direction. Thus the traction on a plane normal to $\mathbf e_z$ is the entire third column of $\boldsymbol\sigma$, rather than just its $zz$ entry. The normal stress is $\sigma_n=\mathbf n\cdot\boldsymbol\sigma\mathbf n$, and the shear traction is $\mathbf t-\sigma_n\mathbf n$. Reversing the cut normal reverses traction.

In an ordinary continuum without couple stresses or independent microscopic angular momentum, angular-momentum balance makes Cauchy stress symmetric. More general micropolar descriptions require additional fields and balances. Under a change of orthonormal spatial axes or a superposed rigid rotation $Q$, stress transforms as $\boldsymbol\sigma^*=Q\boldsymbol\sigma Q^T$; it is a tensor, not a list of unrelated directional pressures.

Hydrostatic compression is $\boldsymbol\sigma=-p\mathbf I$ in the tension-positive convention. General stress also has a deviatoric part: $\boldsymbol\sigma=-p_{\mathrm{mech}}\mathbf I+\mathbf s$, where $p_{\mathrm{mech}}=-\operatorname{tr}\boldsymbol\sigma/3$ and $\operatorname{tr}\mathbf s=0$. A stationary object can carry a nonzero uniform stress while opposing boundary forces balance. Zero net force or zero acceleration therefore does not imply a stress-free state.

## 3. The balance law is shared by solids and fluids [L49 01:57](https://www.youtube.com/watch?v=wjIv3eN4jkI&t=117s)

For any material volume $V(t)$, momentum balance equates the rate of its momentum with surface traction plus body force. Let $\rho$ be current mass density and $\mathbf b$ body force per unit mass, in meters per second squared. Applying the divergence theorem component by component gives $\int_{\partial V}\sigma_{\alpha\beta}n_\beta dS=\int_V\partial_\beta\sigma_{\alpha\beta}dV$. Because the balance holds for arbitrary suitable material subvolumes, the local form is

$$\boxed{\rho D_t\mathbf v=\nabla\cdot\boldsymbol\sigma+\rho\mathbf b,\qquad (\nabla\cdot\boldsymbol\sigma)_\alpha=\partial_\beta\sigma_{\alpha\beta}.}$$

Every term has force-per-volume units. Conservation of mass gives $D_t\rho+\rho\nabla\cdot\mathbf v=0$. These equations alone do not say whether a polymer is a flowing liquid, an elastic solid, or a material with memory. The closure relating stress to deformation, rate, internal variables, and temperature supplies that distinction.

Neglecting inertia and body force gives $\nabla\cdot\boldsymbol\sigma=0$. The justification is a scale comparison, not a universal property of polymers. For a Newtonian flow with speed scale $U$, length scale $L$ and viscosity $\eta$ in Pa s, inertial-to-viscous scale is Reynolds number $\rho UL/\eta$; for an elastic deformation of shear modulus $G$ in Pa over time $t_d$, an inertial scale is $\rho L^2/(Gt_d^2)$. With gravitational acceleration $g$ and characteristic stress $\sigma_*$, a gravitational-to-stress scale is $\rho gL/\sigma_*$. Their smallness depends on the specimen, motion, and experiment.

Static balance with gravity instead requires $\nabla\cdot\boldsymbol\sigma+\rho\mathbf b=0$. A hydrostatic fluid with upward coordinate $z$ has $dp/dz=-\rho g$. Omitting gravity would erase the pressure gradient being measured. Conversely, creeping viscous flow can obey the negligible-inertia balance while continuing to move and dissipate; that balance does not establish complete thermodynamic equilibrium.

## 4. A gradient of motion contains stretch and rotation [L49 09:41](https://www.youtube.com/watch?v=wjIv3eN4jkI&t=581s)

Define $\mathbf F=\partial\mathbf x/\partial\mathbf X$, so an infinitesimal material line transforms as $d\mathbf x=\mathbf F\,d\mathbf X$. We use $F$ for the deformation gradient, called $E$ in the lecture, and reserve $\mathbf E$ below for a strain measure. The determinant $J=\det\mathbf F>0$ is the local ratio of current to reference volume; mass conservation is $\rho J=\rho_0$ along the motion, with $\rho_0$ the reference mass density.

The velocity gradient is $\mathbf L=\nabla_{\mathbf x}\mathbf v$, with components $L_{\alpha\beta}=\partial v_\alpha/\partial x_\beta$ and units inverse time. Its symmetric part $\mathbf D=(\mathbf L+\mathbf L^T)/2$ is the rate of deformation; its antisymmetric part describes local spin. Differentiating the material motion and applying the chain rule gives

$$\boxed{D_t\mathbf F=\mathbf L\mathbf F,\qquad \mathbf L=\dot{\mathbf F}\mathbf F^{-1},\qquad \dot J=J\operatorname{tr}\mathbf L.}$$

The dot follows a material point. At fixed laboratory coordinates, the equation includes the material advection term. With $\mathbf F(t_0,t_0)=\mathbf I$, a prescribed constant spatially homogeneous $\mathbf L$ gives $\mathbf F(t,t_0)=e^{(t-t_0)\mathbf L}$. For a changing noncommuting velocity gradient, the ordered history matters; replacing the history by the exponential of its time integral is generally invalid.

For example, apply shear $A=\mathbf I+a\mathbf e_x\otimes\mathbf e_y$ followed by $B=\mathbf I+b\mathbf e_y\otimes\mathbf e_x$. The total gradient is $BA$, while reversing the order gives $AB$. They differ by diagonal terms of magnitude $ab$, although each has determinant one. The instantaneous velocity gradient is therefore not a substitute for the accumulated configuration of an elastic network.

Distances are encoded by $\mathbf C=\mathbf F^T\mathbf F$. The Green strain $\mathbf E=(\mathbf C-\mathbf I)/2$ vanishes for every rigid rotation $\mathbf F=Q$, since $Q^TQ=I$. By contrast, the infinitesimal expression $\boldsymbol\epsilon=\tfrac12(\nabla\mathbf u+\nabla\mathbf u^T)$ with $\mathbf u=\mathbf x-\mathbf X$ approximates it only for small displacement gradients. At a finite 60-degree rotation, the lab finds zero Green strain but a nonzero linearized-strain norm of about 0.7071. Using small-strain formulas through a large rigid rotation is an invalid approximation.

![A computed material grid is unchanged, sheared, and rigidly rotated; the rotated grid has zero Green strain even though its points move.](../figures/12-kinematics.svg)

Three declared homogeneous maps of one grid. Both shear and rotation preserve volume here; only shear changes interpoint distances. The displayed norm is the Frobenius norm of Green strain, not a fitted material parameter.

## 5. Stress power separates storage from dissipation [L49 19:37](https://www.youtube.com/watch?v=wjIv3eN4jkI&t=1177s)

Apply a virtual displacement $\delta\mathbf u$ to a balanced current configuration. The external virtual work is surface-traction work plus body-force work. Integrate the surface term by parts and use $\nabla\cdot\boldsymbol\sigma+\rho\mathbf b=0$ to obtain

$$\delta W_{\mathrm{ext}}=\int_{\partial V}(\boldsymbol\sigma\mathbf n)\cdot\delta\mathbf u\,dS+\int_V\rho\mathbf b\cdot\delta\mathbf u\,dV=\int_V\boldsymbol\sigma:\nabla\delta\mathbf u\,dV.$$

The double contraction is $A:B=\sum_{\alpha\beta}A_{\alpha\beta}B_{\alpha\beta}$. It is a scalar in energy-per-volume units after multiplication by a dimensionless virtual displacement gradient. For symmetric stress only the symmetric part of that gradient contributes. Replacing the virtual displacement by velocity gives stress power density $\boldsymbol\sigma:\mathbf D$ in watts per cubic meter. The virtual increment is infinitesimal, but the configuration about which it is taken may be finitely deformed.

Equating all that work with a free-energy change additionally assumes reversible isothermal elastic storage, with the relevant internal state fixed or equilibrated. It does not follow solely from force balance. A viscous fluid can be in negligible-inertia force balance and continuously dissipate work as heat. An incompressible Newtonian example is $\boldsymbol\sigma=-pI+2\eta D$, with viscosity $\eta>0$ in Pa s and dissipation $2\eta D:D\ge0$. Its viscous stress is not obtained by differentiating an ordinary stored energy of the current shape alone.

A hyperelastic solid instead has a reversible stored free energy of deformation. A viscoelastic polymer needs relaxation history or evolving internal variables to account for storage and dissipation together. A small-strain elastic law, a Newtonian law, and a memory-dependent law are different constitutive closures of the same balance equations. A macroscopic free energy with internal-state variables can be useful away from strict equilibrium; its use must respect a thermodynamic dissipation inequality rather than an unsupported claim that free energies have no meaning whenever flow occurs.

[Bower's author-maintained virtual-work treatment](https://solidmechanics.org/Text/Chapter2_5/Chapter2_5.php) distinguishes current- and reference-configuration stress work. The derivation here makes explicit the body-force contribution, so setting gravity to zero is a convenience rather than a requirement for the properly written virtual-work identity.

## 6. A derivative of reference-volume energy gives Piola stress first [L49 25:45](https://www.youtube.com/watch?v=wjIv3eN4jkI&t=1545s)

Let $W(\mathbf F,T)$ be stored Helmholtz free energy per reference volume, in J/m$^3$ of the reference state. Define first Piola stress $\mathbf P=\partial W/\partial\mathbf F$. It is conjugate to $\delta\mathbf F$ per reference volume. To express the same variation per current volume, let $\mathbf h=\nabla_{\mathbf x}\delta\mathbf u$. The chain rule gives $\delta\mathbf F=\mathbf h\mathbf F$, hence

$$\delta W=\mathbf P:(\mathbf h\mathbf F)=(\mathbf P\mathbf F^T):\mathbf h=J\boldsymbol\sigma:\mathbf h,\qquad \boxed{\boldsymbol\sigma=\frac1J\frac{\partial W}{\partial\mathbf F}\mathbf F^T.}$$

This is the unconstrained hyperelastic Cauchy stress. The factor $1/J$ converts volume measures; multiplying by $\mathbf F^T$ converts the work-conjugate gradient. Simply calling $\partial W/\partial\mathbf F$ the Cauchy stress omits both distinctions. If an energy is instead specified per current volume or per unit mass, convert it to the chosen reference convention before differentiating, or derive the appropriate formula consistently.

Objectivity requires $W(QF)=W(F)$ for a superposed rigid rotation. A representation through $C=F^TF$ guarantees this left-rotation invariance. It does not alone imply material isotropy, which also concerns rotation of reference material directions. Nor does it alone guarantee constitutive stability. The [original analysis by Neff, Ghiba, and Lankeit (2014)](https://arxiv.org/abs/1403.3843) illustrates that frame-invariant strain energies still require separate rank-one-convexity analysis, with dimension-dependent conclusions for their particular family.

For a concrete derivative check, the [official DOLFINx hyperelasticity example](https://docs.fenicsproject.org/dolfinx/main/cpp/demos/demo_hyperelasticity.html) specifies a compressible neo-Hookean energy $W=\mu[\operatorname{tr}(F^TF)-3]/2-\mu\ln J+\lambda_L(\ln J)^2/2$. Here $\mu$ and $\lambda_L$ are Lamé parameters in pressure units, with the second subscript preventing confusion with a stretch ratio. Direct differentiation gives $P=\mu(F-F^{-T})+\lambda_L\ln J\,F^{-T}$. Our lab checks that expression against finite differences, and tests both scalar-energy invariance and the tensor transformation of Cauchy stress. It does not run a finite-element specimen simulation.

## 7. Incompressibility introduces a pressure multiplier [L49 31:03](https://www.youtube.com/watch?v=wjIv3eN4jkI&t=1863s)

Exact incompressibility imposes $J=1$, equivalently $\operatorname{tr}D=0$ along an admissible motion. Write $W_F\equiv\partial W/\partial F$ and introduce multiplier $p$ through $W-p(J-1)$. Jacobi's identity $\partial J/\partial F=JF^{-T}$ gives

$$P=W_F-pJF^{-T},\qquad \boxed{\sigma=J^{-1}W_FF^T-pI,\quad J=1.}$$

The multiplier is determined together with displacement or velocity by constraints and boundary conditions. The elastic energy alone cannot determine it because hydrostatic constraint forces do no work on admissible incompressible variations: $(-pI):D=-p\operatorname{tr}D=0$. This explains the additional isotropic stress term; it is not a substitute for including an external loading term or a general correction for every material model.

When $W_FF^T$ has an isotropic part, the multiplier $p$ need not equal the mechanical mean pressure $-\operatorname{tr}\sigma/3$. One may absorb an isotropic elastic reference into a redefined multiplier without changing physical stress. State the full constitutive tensor and boundary conditions before interpreting a reported pressure value.

As a toy stored energy, take $W=G[\operatorname{tr}(F^TF)-3]/2$ with $G>0$. For simple shear $F=I+\gamma\mathbf e_x\otimes\mathbf e_y$, $J=1$ and $\sigma=GFF^T-pI$. Choosing $p=G$ makes the $yy$ and $zz$ stresses zero, while $\sigma_{xy}=G\gamma$ and $\sigma_{xx}-\sigma_{yy}=G\gamma^2$. The nonzero normal-stress difference follows from a finite elastic tensor, even though the shear stress is linear in $\gamma$. The next module derives the molecular meaning and limitations of $G$ for a network.

## 8. Reproducible frame and work-conjugacy checks

[continuum.py](../labs/continuum.py) checks finite rotation versus small-strain approximation, the energy gradient and stress transformation, equality of reference/current virtual work, ordered noncommuting shear histories, nonzero stress with zero closed-surface net force, determinant evolution, pressure's zero incompressible power, and the declared simple-shear example. It needs NumPy and SciPy; the figure script uses Matplotlib.

```
python labs/continuum.py
python scripts/continuum_figures.py
```

The stored-energy derivative's maximum finite-difference error is about $2.51\times10^{-10}$ in the declared units. At the tested deformation $J=1.134$, reference and current virtual-power calculations agree at approximately 0.156663 after the volume conversion. Two reversed shear sequences give different deformation gradients. A constant nonzero stress gives zero closed-box net force to roundoff. These independent identities test different conceptual failure modes; agreement with only one scalar would not validate them all. Parameters and results are in [the lab receipt](../qa/continuum-lab.json).

## Worked exercises

### 1. Resolve an oriented traction

In Pa, take $\sigma=\begin{pmatrix}2&1&0\\1&-1&0\\0&0&0\end{pmatrix}$ and $n=(1,1,0)/\sqrt2$. Find traction, normal stress, and shear traction.

Solution

$t=\sigma n=(3,0,0)/\sqrt2$ Pa. The normal stress is $n\cdot t=3/2$ Pa. Therefore the normal traction vector is $(1.5,1.5,0)/\sqrt2$ Pa, and the shear vector is $(1.5,-1.5,0)/\sqrt2$ Pa, perpendicular to $n$. The tensor's diagonal entries alone do not determine traction on an oblique plane. On the reversed plane the whole traction changes sign.

### 2. Show why zero net force does not mean zero stress

A cube has constant nonzero stress $\sigma$ and no body force. Show that its total surface force is zero. Is a hydrostatically compressed fluid stress-free?

Solution

Opposite cube faces have equal areas and opposite normals, so each traction force $\sigma nA$ cancels that on the opposite face. Equivalently, $\int_{\partial V}\sigma n\,dS=\int_V\nabla\cdot\sigma\,dV=0$ for constant stress. The local stress tensor remains nonzero. A fluid under pressure has $\sigma=-pI$ and compressive tractions on every outward face, even at rest. Balance is not a zero-stress condition.

### 3. Recover the hydrostatic pressure gradient

Use upward coordinate $z$, constant density, body force $b=-g\mathbf e_z$, and hydrostatic stress $-pI$. Find the static pressure profile relative to pressure $p_0$ at $z=0$.

Solution

Static momentum balance is $-\nabla p-\rho g\mathbf e_z=0$. Thus $dp/dz=-\rho g$, and $p(z)=p_0-\rho gz$. Pressure rises at negative $z$, meaning greater depth. Setting body forces to zero would predict constant pressure and solve a different physical problem. The correct smallness comparison depends on the pressure or stress variation being measured.

### 4. Distinguish a finite rotation from strain

For a rotation of angle $\theta$ about $z$, calculate Green strain and the linearized strain obtained by treating $Q-I$ as the displacement gradient. Evaluate their norms at 60 degrees.

Solution

Since $Q^TQ=I$, Green strain is exactly zero. The symmetric part of $Q-I$ is $\operatorname{diag}(\cos\theta-1,\cos\theta-1,0)$, whose Frobenius norm is $\sqrt2|1-\cos\theta|$. At 60 degrees this is $1/\sqrt2\simeq0.707107$. The nonzero approximation is not a real strain in the rotating material; it shows that the infinitesimal-gradient formula is being used outside its regime.

### 5. Apply the two shear histories in the correct order

Use shears $A=I+0.8\mathbf e_x\otimes\mathbf e_y$ and $B=I+0.6\mathbf e_y\otimes\mathbf e_x$. Compute the two accumulated gradients and their determinants.

Solution

The $xy$ blocks are $BA=\begin{pmatrix}1&0.8\\0.6&1.48\end{pmatrix}$ and $AB=\begin{pmatrix}1.48&0.8\\0.6&1\end{pmatrix}$. Their determinants are both $1.48-0.48=1$, but they are different tensors. A common accumulated integral of the two velocity-gradient pulses does not remove their order dependence. Their actual stored energies can happen to agree for some isotropic models while stress orientations differ; tensor history is richer than a single scalar energy.

### 6. Check the reference-volume factor

Let reference-volume energy variation be $\delta W=P:\delta F$ and a spatial virtual increment have gradient $h$. Derive the Cauchy relation and explain the error in setting $\sigma=P$ at arbitrary finite deformation.

Solution

The increment is $\delta F=hF$, so $P:\delta F=(PF^T):h$. Current stress work on the same material element is $J\sigma:h$ per reference volume. Equality for all admissible unconstrained $h$ gives $\sigma=J^{-1}PF^T$. Piola stress is conjugate to a reference-gradient variation and is not generally symmetric, whereas the ordinary Cauchy stress is symmetric. Their equality is only an appropriate limiting approximation near an unstressed reference with small deformation, not a general definition.

### 7. Derive finite simple-shear elastic stresses

For $W=G[\operatorname{tr}(F^TF)-3]/2$, exact incompressibility, and shear $\gamma=1.2$, find shear stress and first normal-stress difference. Take $G=2$ Pa for the numerical example and choose pressure to make $\sigma_{yy}=\sigma_{zz}=0$.

Solution

$W_F=GF$ and $FF^T=\begin{pmatrix}1+\gamma^2&\gamma&0\\\gamma&1&0\\0&0&1\end{pmatrix}$. Choosing $p=G$ gives $\sigma_{xy}=G\gamma=2.4$ Pa and $N_1=\sigma_{xx}-\sigma_{yy}=G\gamma^2=2.88$ Pa, with the other stated normal stresses zero. The pressure multiplier does not alter either shear stress or a normal-stress difference. This is a declared hyperelastic result, not a Newtonian liquid's steady-shear response.

## Source and review boundaries

Source spine: [L48, continuum averaging, material motion, and stress](https://www.youtube.com/watch?v=vXxS1N_a0qo); [L49, balance laws, deformation gradients, virtual work, and incompressible constitutive response](https://www.youtube.com/watch?v=wjIv3eN4jkI). Both full selected captions were read. The [source ledger](../source-map.html#module-12) distinguishes actual topic intervals from the added material derivative, objective strain, volume-conjugacy derivation, finite tests, and research context.

Review is caption-grounded assistant self-review with independent analytic/numerical checks. A separate AI scientific review of this chapter followed on 30 November 2026 ([review report](https://github.com/az9713/nptel-polymer-physics-notes/blob/main/qa/review-scientific-2026-11-30.md)); it is not human expert certification or a full audiovisual review. It does not identify ambiguous caption shorthand with exact spoken or board notation. No complete audiovisual or independent specialist review is claimed. The numerical examples are declared mathematical models; a molecular network model follows.