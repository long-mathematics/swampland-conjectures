# W17 · The local magnetic contact and its supersymmetry tests

27 December 2026 · [Unaveraged calculation](W17-LOCAL-RESPONSE.md) · [Wall Ward identity](W17-BOUNDARY-WARD.md) · [Tensor test](W17-TENSOR-LINK.md) · [Audit](W17-SUSY-AUDIT.md)

The leading inverse-volume term found in the [four-normal calculation](W17-LOCAL-RESPONSE.md) has a precise cancellation mechanism. At a smooth point, eliminating a **closed** magnetic four-form takes the full seven-dimensional orthogonal-coset kinetic matrix into the quadratic kinetic expression of Anderson, Barrett and Lukas (ABL) in matrix-ball coordinates. This is an exact algebraic identity for the leading normal differential operator. At second order in the plane action it fixes a positive contact that cancels the negative magnetic response. It works for all three triplet directions and independently at all six sites.

There are limits to the result. The calculation neither proves supersymmetry of a regulated eleven-dimensional action nor supplies a microscopic boundary condition. In particular, using the seven-dimensional scalar metric verbatim fails a separate flat-space test if there are no other contributions. This note explains which conclusions are invariant under changes of scalar variables.

## 1. Setup and normalization

Use [the notation of the plane calculation](W17-PLANE-ENERGY.md). The smooth background has $U=W^2$, gravitational adjoint $\psi$, $p=W\psi$, $f=p/U$, $t=f/U$. Work in a patch in the interior with the metric and gauge frames frozen in the normal directions. Let $Y$ denote four normal coordinates in the two internal tori and let $\chi_\delta(Y)$ be a nonnegative smooth compactly supported profile of mass one, rescaled by $\delta^{-4}$. Suppress the site index. Set

$$
 h^2=\lambda b A_2 c\,\chi_\delta,\qquad H=h B,\qquad X=h\Phi .
 \tag{1}
$$

Here $c$ is the positive kinetic factor for the gauge multiplet in the chosen basis, $A_2$ the coordinate spectator area and $\lambda$ a parameter counting the localized action. In this note $H$ is a **field**, not the interval length. Use an orthonormal colour basis and include magnetic weights in the fields if several colour components are retained. For each tangential two-form component let $B\in\mathbb R^m$ be the magnetic field in colour, $\beta\in\mathbb R^3$ the bulk triplet graviphoton, and $\Phi$ the $m\times3$ real matrix of adjoint scalars. One takes $m=8$ for the full seven-plane algebra. The common measure factor is $f/(bA_2)$.

In these units the localized kinetic part of ABL [equations (5.11)–(5.15)](https://arxiv.org/pdf/hep-th/0602055), in an orthonormal triplet frame, is

$$
 e_2(H,\beta)=|H|^2+4H^tX\beta+2|X\beta|^2 .
 \tag{2}
$$

The extra unaffected bulk vector can be left as a spectator in this local frame. We treat the instantaneous magnetic quadratic form, holding the scalar values fixed. The noncommuting potential, scalar derivatives, fermions and the dynamical conditions at the ends are separate terms. No commutativity in colour is needed for the pointwise quadratic form.

### The factor of two from closure

In the rescaled normal frame of [the projection proof](W17-LOCAL-RESPONSE.md), let $\Omega_i$ be a basis of one duality subspace with $(\Omega_i,\Omega_j)=2\delta_{ij}$. For nonzero normal frequency $\xi$ the closed projector is $\Pi_\xi=\xi\wedge\iota_{\xi^\sharp}/|\xi|^2$. Then

$$
 (\Omega_i,\Pi_\xi\Omega_j)=\delta_{ij}.
 \tag{3}
$$

Indeed contraction by a unit vector identifies the three forms with an orthonormal basis of the perpendicular three-space. This proves the identity even with different triplet directions inserted at the two vertices. For example at $\xi=e^1$ take $e^{12}+e^{34},e^{13}-e^{24},e^{14}+e^{23}$.

The linear map from the rescaled normal two-form $K$ to the change $z$ in the projected triplet is $z_i=(K,\Omega_i)/(2\sqrt U)$, with orientation signs absorbed in the basis. The least squared norm of a closed form with those projections is $4U|z|^2$, by (3). Thus the bulk cost $t|K|^2/(2bA_2)$ becomes **$2|z|^2$** in the common units. Without closure the answer would be $|z|^2$. At frozen tangential position this compression is constant for every nonzero normal frequency. On $\mathbb R^4$ the isolated zero frequency does not affect the $L^2$ calculation, so Plancherel gives the same cost for spatially varying normal profiles. On the compact problem it is the principal normal symbol. Zero modes, tangential derivatives and ends are not covered by the exact algebra below.

## 2. An inverse problem with an exact solution

Let $M=1-X^tX$, $N=1-XX^t$ and suppose $\|X\|_{\mathrm{op}}<1$. Seek a local quadratic magnetic density $e_{\mathrm{loc}}$ such that

$$
 \min_z\{2|z|^2+e_{\mathrm{loc}}(H,\beta+z)\}=e_2(H,\beta)
 \quad\text{for every } H,\beta .
 \tag{4}
$$

This is a matching condition. It asks that the leading local relaxation leave the target couplings (2) unchanged in these coordinates. It is stronger than matching a flat four-particle amplitude.

**Solution.** Define the symmetric representative and kinetic matrix

$$
 L=\begin{pmatrix}N^{-1/2}&XM^{-1/2}\\X^tN^{-1/2}&M^{-1/2}\end{pmatrix},
 \quad \eta=\operatorname{diag}(1_m,-1_3),\qquad \mathcal H=L^t L .
$$

Then $L^t\eta L=\eta$ and $\mathcal H\eta\mathcal H=\eta$. The localized density is

$$
 \begin{aligned}
 e_{\mathrm{loc}}(H,\beta)
 &=\left(\binom H\beta\right)^{\!t}\mathcal H\binom H\beta-|\beta|^2\\
 &=e_2(H,\beta)+2\,v^t M^{-1}v,\qquad
 v=X^t(H+X\beta).
 \end{aligned}\tag{5}
$$

Here the first quadratic form uses the transpose of the whole column. A singular value decomposition of $X$ reduces $L$ to boosts with rapidities $\operatorname{artanh}x_i$. Thus (5) uses precisely the orthogonal scalar manifold of seven-dimensional supergravity coupled to vector multiplets, restricted to this block. Compare ABL [Appendix C, especially (C.16) and (C.18)–(C.26)](https://arxiv.org/pdf/hep-th/0602055). The choice of coordinates beyond the order displayed in the localized action is ours.

**Proof and uniqueness.** Multiplication gives the blocks $1+2XM^{-1}X^t$, $2XM^{-1}$ and $2M^{-1}-1$ of $\mathcal H$. Substitution yields

$$
 2|z|^2+e_{\mathrm{loc}}(H,\beta+z)
    =e_2(H,\beta)+2(z+v)^t M^{-1}(z+v).
 \tag{6}
$$

Thus $z_*=-v$. Conversely any differentiable density with a unique regular minimizing response satisfying (4) obeys $-4z_*=\nabla_\beta e_2=4v$ by the envelope equation. The map $\beta\mapsto\beta+z_*=M\beta-X^tH$ is bijective. It determines the density everywhere, proving uniqueness under (4). More generally, a finite infimum of this form minus $2|\beta|^2$ is concave in $\beta$ as an infimum of affine functions. Equation (4) therefore requires $M\ge0$ even without differentiability. At eigenvalue one, a finite density on all of triplet space cannot produce the required affine dependence in that direction, since an affine upper support with a different slope would fail globally. The open matrix ball is sharp for finite densities.

The curvature combinations in the vector and gravity multiplets are consistent with this factorization. At the optimum,

$$
 L\binom H{\beta+z_*}=
 \binom{N^{1/2}(H+X\beta)}{M^{1/2}\beta}.
$$

This tests the dressed field strengths entering the transformation laws. The indefinite invariant pairing in the seven-dimensional topological term is unchanged by $L$ as a change of frame. There is no claim that the field-dependent frame rotates gauge potentials or commutes with exterior differentiation.

## 3. Which term of the previous calculation cancels?

The difference between (5) and (2) starts with
$2h^4|\Phi^t(B+\Phi\beta)|^2$. With the normalization (1), its integral is

$$
 +2\lambda^2 b A_2 c^2 \int f\,\chi_\delta^2|\Phi^t(B+\Phi\beta)|^2 .
 \tag{7}
$$

The linear force in the old magnetic minimization was the derivative of (2). Minimizing that linear force against $2|z|^2$ gives exactly the negative of (7) at this order. At a sharp site this cancels the entire $\lambda^2\delta^{-4}$ coefficient of the frozen magnetic calculation in the matched coordinates. For a single active triplet and colour the coefficient is $+(b A_2/2)\|\chi^{(4)}\|_2^2 \delta^{-4}\int |L_i|^2/t$ in [the earlier notation](W17-LOCAL-RESPONSE.md). For separated sites the sum is over the sites before taking any spectator average. This cancels the corresponding pair-minus-isolated coefficient as well. The earlier negative term is a genuine exchange contribution. Counting it alone as a physical interaction would omit the contact.

This expansion differentiates in $\lambda$ first at fixed profile and fixed smooth data. Equation (6) resums the leading algebraic problem only while $\|X\|_{\mathrm{op}}<1$. In the pointwise prescription this requires $\lambda b A_2 c\,\chi_\delta\,\|\Phi\|_{\mathrm{op}}^2<1$. A nonzero fixed field fails the condition on narrowing the profile at fixed positive coupling. The principal Nahm pole already violates it near the end for a fixed nonzero profile. A different coordinate chart such as $X=\tanh(h\Phi)$ on singular values obeys the bound, but changes the target (2) as a function of the physical scalar. The pole limit cannot be inferred from this change of variables.

### Independent on-shell constraint

On the smooth flat interior with sixteen supercharges, the commuting Cartan four-vector-multiplet amplitude has no independent local two-derivative supervertex. At four generic momenta the supersymmetry delta function has eight supercharges, hence at least four momentum powers for the local four-point term. See Chester, Pufu, Wang and Yin (CPWY), [§2.2 and Appendix A.2](https://arxiv.org/pdf/2312.13112), especially (2.8)–(2.12), (A.11) and (A.13). The Yang–Mills poles are distinct from a new contact, and the tree structure constants vanish for identical commuting polarizations. In a scheme with the lower-point couplings matched, the analytic two-derivative four-point remainder must cancel. The $|\Phi^t B|^2$ part of (7) supplies exactly this cancellation for the magnetic exchange considered here. A term $\phi^2 F_{\mu\nu}F^{\mu\nu}$ for a single Cartan direction has a nonzero two-scalar two-vector matrix element at generic momenta. One cannot simply retain that term as an arbitrary flat on-shell parameter.

The constraint fixes the sum of contributions in this channel. It does not independently select all off-shell operators. In particular (7) contains terms with a fifth and sixth external field when $\beta$ varies. The full orthogonal block provides one prescription for them. To see why the distinction matters, keep just the zero-$\beta$ counterterm with its local metric weight. In the previous split model the uncanceled observable at one site would be

$$
 J_{\mathrm{rem}}=4c^2\int f(2\Phi^3 B\cdot\beta+\Phi^4|\beta|^2).
$$

For the matched flat solution $B=-\nabla P$, $\Phi=P$ and a distant-column variation $\dot\beta=\sigma\nabla R/2$, its subtracted derivative is

$$
 \dot J_{\mathrm{rem}}=-\sigma c^2\int\nabla(P^4)\cdot\nabla R
                 =-\sigma c^2\int P^4 D,\qquad D=-\Delta R>0.
 \tag{8}
$$

Use the mixed data for the integration by parts and the column sign lemma in [§3 of the plane note](W17-PLANE-ENERGY.md). This is generally nonzero. For an interior radius-$\epsilon$ rescaling of a smooth nonnegative unit profile it is of order $\epsilon^{-1}$ by the three-dimensional Coulomb singularity. The full prescription (7) removes this part too. Matching only the isolated static tension or the flat four-point coefficient cannot establish that the microscopic answer does so.

## 4. A direct test beyond the highest power

For one colour and one scalar on a flat site write $J=\Phi B$ on three spatial directions. Let $q$ and $k$ denote Euclidean tangential and normal momenta. Apart from the common kinetic constants, the squared projection of the linear force $(*_3 J)\wedge\Omega$ onto closed four-forms is

$$
 \frac{|k|^2|\widehat J|^2+2|q\times\widehat J|^2}{|k|^2+|q|^2}
 =|\widehat J|^2+
   \frac{|q\times\widehat J|^2-|q\cdot\widehat J|^2}{|k|^2+|q|^2}.
 \tag{9}
$$

Contract the form by $(q,k)$, use (3) and orthogonality of the two resulting bidegrees. Formula (7) cancels the first term in the exchange energy. It leaves a term with two extra tangential derivatives and the scalar propagator integrated over four normal momenta. In particular for a smooth normalized radial profile with transform $\widehat\chi$,

$$
 \int\frac{|\widehat\chi(\delta k)|^2}{|k|^2+|q|^2}\frac{d^4k}{(2\pi)^4}
 = \frac{C_\chi}{\delta^2}
   +\frac{|q|^2}{16\pi^2}\log(\delta^2|q|^2)+O(|q|^2),\qquad
 C_\chi=\frac1{8\pi^2}\int_0^\infty u|\widehat\chi(u)|^2\,du .
$$

Subtract the value at zero and integrate radially, splitting the remaining integral at $u=1$. These are the derivative orders in CPWY (2.11)–(2.12), up to the external numerators and quotient normalization. Equation (9) includes only one bosonic exchange. On a Cartan Bogomolny field, $J=-\nabla(\Phi^2)/2$ is longitudinal and the second term need not vanish. The other members of the multiplet matter.

## 5. The noncommuting boundary solution has a special polarization

Use the BPS equations of [the nonlinear slab](W17-CORE.md) with its principal pole and three-component moment condition. In this section write the triplet as $(T_1,T_2,T_3)$, the complex scalar as $X_c=T_1+iT_2$, and set $C=[X_c,X_c^\dagger]/2$. In six auxiliary Euclidean directions take

$$
 (A_1,A_2,A_3,A_4,A_5,A_6)=(A_1,A_2,A_s,T_1,T_2,T_3)
$$

independent of the last three coordinates. Use complex pairs $(1,2),(3,6),(4,5)$ and denote the resulting curvature by $\mathscr F$. The slab equations are precisely

$$
 \mathscr F^{0,2}=0,\qquad
 \Lambda\mathscr F=\mathscr F_{12}+\mathscr F_{36}+\mathscr F_{45}=0 .
 \tag{10}
$$

Indeed the second equation is $B_s+D_s T_3+C=0$. The three complex equations give the two transverse magnetic equations, $(D_1+iD_2)X_c=0$ and $D_sX_c+[T_3,X_c]=0$. This is the dimensional reduction of the Hermitian Yang–Mills equations. It is valid off the prescribed singularities for either unit winding of the slab construction.

**Quartic test.** Up to normalization the symmetric $t_8$ contraction is the polarization of

$$
 T(F)=\operatorname{tr}_{\mathbb R^6}F^4
                -\tfrac14(\operatorname{tr}_{\mathbb R^6} F^2)^2 .
$$

For a primitive real $(1,1)$ form let $a,b,c$ be its real skew block entries in a unitary basis. Then $a+b+c=0$ and
$2(a^4+b^4+c^4)=(a^2+b^2+c^2)^2$. Hence $T$ vanishes identically on this real linear space. Polarization makes the four-linear form zero for **any four** entries in that space. This applies component by component in colour. It needs no simultaneous diagonalization of the four forms or of the gauge generators. Covariant derivatives of (10) in a fixed flat frame stay in the same linear space. Kernels multiplying this symmetric kinematic contraction therefore give zero on a common such polarization, even if the four entries are taken at distinct regular points and transported in colour.

This checks the value of the dimensionally reduced $t_8$ representative of the four-field term, including on the noncommuting solution. It does not reconstruct higher-point terms from a four-point amplitude. For context CPWY [(6.1)](https://arxiv.org/pdf/2312.13112) also find zero independent analytic $F^4$ coefficients at the unbroken orbifold point. The algebraic test does not require that dynamical result. For earlier work on higher derivatives and deformed holomorphic-bundle equations see [Koerber and Sevrin](https://arxiv.org/abs/hep-th/0108169).

**Why a vanishing value does not give a solution.** The first variation at a primitive $(1,1)$ form is

$$
 DT_F(G)=8abc\,\Lambda G .
$$

In diagonal coordinates this follows from $8a^3-4a(a^2+b^2+c^2)=8abc$ and cyclic permutations. The off-diagonal first variations vanish by the trace formula. For instance $(1,1,-2)$ has nonzero variation in a trace direction. The normal equation is precisely the one involving the real moment. On a single four-dimensional self-dual block the third entry vanishes, but that extra simplification need not hold in (10). An integration by parts on punctured data also has boundary terms. Finally an oppositely wrapped pair with opposite parallel fivebrane projectors is not jointly BPS. The two central weights of the slab calculation alone do not settle which spacetime supersymmetries the physical sources preserve.

## 6. Testing a proposed lift to the full seven-dimensional action

There is an independent failure test for the simplest local lift. Suppose one also uses the bare sigma metric of the same seven-dimensional coset, with no other scalar contributions at the order in question. Restrict to one colour, two or more commuting triplet components $x$. The metric induced by the off-diagonal Maurer–Cartan form of $L$ is, up to normalization,

$$
 ds^2=\frac{dx\cdot dx}{1-|x|^2}
            +\frac{(x\cdot dx)^2}{(1-|x|^2)^2}.
$$

Indeed the general noncompact differential block is $N^{-1/2}dX M^{-1/2}$ up to sign. In polar coordinates $|x|=\tanh u$ the metric is $du^2+\sinh^2u\,d\Omega^2$. Its sectional curvature is $-1$. With $x=h\phi$ and the kinetic normalization restored in a constant patch, the curvature at the origin is $-h^2$. This cannot be removed by changing scalar coordinates. In normal coordinates the quartic two-derivative sigma term is proportional to

$$
 h^2\big(|\phi|^2 |d\phi|^2-(\phi\cdot d\phi)^2\big).
$$

It gives a nonzero on-shell amplitude for two independent scalar polarizations. For example the coefficient of $\phi_1(p_1)\phi_1(p_2)\phi_2(p_3)\phi_2(p_4)$ is proportional to $-4(p_1\cdot p_2+p_3\cdot p_4)+2(p_1+p_2)\cdot(p_3+p_4)=-6s$ for massless legs, $s=(p_1+p_2)^2$. With $B=\beta=0$ the magnetic relaxation above cannot supply its cancellation. This violates the same flat Cartan four-point test **if left uncanceled**. Seven-dimensional supergravity has its own dynamical fields. Simply inserting its coset sigma term with a local delta coefficient while omitting the rest of the completion is not justified.

This isolates a further matching condition. At this order the net smooth flat Cartan scalar metric must have zero on-shell curvature contribution after the other responses and contacts are included. The calculation does not determine a unique off-shell split among those terms. In particular ABL [around (4.7)–(4.10)](https://arxiv.org/pdf/hep-th/0602055) explicitly find a nonvanishing next-order supersymmetry variation. The magnetic identity (6) solves a local part of that problem. It cannot be used as a verification of the missing fermion variations or of the pole, wall and tensor couplings.

AI-generated research note. Internal checks only.
