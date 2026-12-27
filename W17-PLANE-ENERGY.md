# W17 · What the seven-plane action contributes to the interaction

26 December 2026 · [Bulk minimum](W17-MINIMUM.md) · [Six sites](W17-DEFECT.md) · [Strong-coupling boundary](W17-BOUNDARY.md) · [Audit](W17-MINIMUM-AUDIT.md)

The flat Cartan cancellation changes when the fields on the seven-plane couple to the bulk metric and four-form. We compute a **minimized first-order response** and the leading singularity in the next magnetic minimization. The result uses the published local orbifold action, one specified endpoint coupling and a spectator average. The endpoint coupling and the boundary conditions are model assumptions.

* With constant-background matching, the cross term vanishes linearly with distance from the Wilson wall. Its sign depends on the relative orientation of the magnetic source and the scalar endpoint coupling. The slope for departure from the opposite wall has the reverse sign. These are statements about coefficients in an ordered expansion.
* Reoptimizing the bulk flux at the next order generates an inverse-area dependence on the transverse regulator. Even the pair energy **minus both isolated energies** retains this dependence. A finite prediction would require matching a local interaction. The leading orbifold action does not fix its finite part.

## 1. Local fields and energy convention

Take the [smooth weak-coupling bulk minimizer](W17-MINIMUM.md) at fixed source size. On it put

$$
 U=W^2,\qquad p=W\psi,\qquad f=p/U=\psi/W,\qquad t=f/U .
$$

The three coordinates $X=(z_1,z_2,s)$ run over $M=D_R^2\times[0,H]$ on one occupied seven-plane. The internal coordinates transverse to it are the first torus coordinate $w$ and the spectator fibre. Work in one normalized Cartan direction of the $A_2$ algebra, with one real triplet component $\Phi$ along the ray and magnetic field $B=*_{3}F$ in **flat** coordinates. Use the split boundary conditions of [the matched calculation, §4](W17-DEFECT.md), with a Dirichlet side for the scalar and magnetic potential. Thus $\operatorname{div}B=\rho$ for a smooth regulated endpoint, $B_n=0$ at $s=0$, and $\Phi=0$ at $s=H$ and on the side. The other data are natural in the variational problem. For a point endpoint use mass one and absorb the square of the magnetic weight and normalization into a positive overall factor. The opposite orientation can be represented by reversing the fields or the ray coupling as appropriate.

### Reduction of the local action

Use Anderson, Barrett and Lukas (ABL), [Phys. Rev. D 73, 106011](https://doi.org/10.1103/PhysRevD.73.106011), [equations (2.2), (3.2), (5.11)–(5.22), Appendix B](https://arxiv.org/pdf/hep-th/0602055). For converting the matter action to a density choose the auxiliary lapse $U^{-1/6}$. This choice just defines a coordinate energy density. The gravitational adjoint below fixes the weight with which it contributes to the side energy. The induced metric and transverse determinant give

$$
 g_7=U^{-1/3}dx_{3,1}^2+U^{2/3}dX^2,\qquad
 \sqrt{-g_7}=e^\tau=U^{1/3}.
$$

Two inverse three-metrics give the magnetic weight $U^{-1}$. The scalar weight $\sqrt{-g_7}\,e^\tau U^{-2/3}$ is one. Use the complex frame in which the two orbifold coordinates have equal rotation phases, conjugating the spectator coordinate if needed. With $w$ first, the determinant-one inverse frame is $\operatorname{diag}(U^{-1/4},U^{1/4})$. Thus the noncompact coset component along the third triplet direction has squared norm

$$
 P_U=\tfrac14|\nabla_X\log U|^2 ,
$$

and the compact connection vanishes. Indeed the $3,4$ block is a single boost with entries $\cosh(\frac12\log U)$ and $-\sinh(\frac12\log U)$, and the unit triplet matrix is $\sigma_3/\sqrt2$. The projected graviphoton is

$$
 \beta=*_{3}(\ell_I^{\,3}F^I)=\frac{\varsigma}{2\sqrt U}\,j_X,\qquad \varsigma=\pm1 .
 \tag{1}
$$

Here $j_X$ denotes the tangential components at the site, with the sign absorbing the orientation and choice of ray. To see the magnitude, in unit complex coordinates $w=(y_1+i y_2)/\sqrt2$ the four-form $-*_{5}j$ has a two-orbifold-index component proportional to $i(*_3j_X)\operatorname{diag}(1,0)$ up to sign. ABL (5.21) gives equal third and fourth projections of magnitude $|*_3 j_X|/2$. The sum of the entries in the third column of the boost is $U^{-1/2}$. There is no $F\wedge F$ contribution for fields supported in three directions and the commuting scalar potential vanishes.

ABL (5.12)–(5.15) therefore give the following local density in units of the common kinetic coefficient $1/(2g_7^2)$, with a separately specified endpoint work term,

$$
 e=U^{-1}\big(|B|^2+4\Phi B\cdot\beta+2\Phi^2|\beta|^2\big)
       +|\nabla_X\Phi|^2+P_U\Phi^2-2 d(U)\rho\Phi .
 \tag{2}
$$

In particular one cannot covariantize just the magnetic and scalar gradient squares and ignore the mixing. The two numbers 4 and 2 come from the mixed and purely projected kinetic blocks, respectively. We assume no additional endpoint or boundary functional in (2).

### Why the multiplier is $p$

Let a bookkeeping parameter $\lambda$ multiply the localized sector. Absorb the ratio of plane kinetic coefficient to wrapped tension, the spectator average and any weight factors into positive constants $c_i$ for the sites. Smear a site at $w_i$ by a normalized smooth radial $\chi_\delta(w-w_i)=\delta^{-2}\chi((w-w_i)/\delta)$ in the first torus. The scalar constraint model adds

$$
 \lambda\frac{bW}{2}\sum_i c_i\chi_\delta(w-w_i)e_i
 \tag{3}
$$

to $-\Delta W$ on the right of the bulk equation. Indeed the density per proper plane volume is proportional to $e/\sqrt{-g_7}$ and its transverse proper delta contributes a further $U^{-1/3}$. From $R(h)=-2U^{-2/3}\Delta W/W$ the conversion factor on a proper density is proportional to $W U^{2/3}$, giving (3). As a separate normalization test the same factor on $U^{-5/3}r$ gives $r/W$ for the original wrapped source. This keeps only the spectator-independent component of the constraint. A fully localized metric would have additional components. The end work in (2) is assigned the same conversion by definition.

At $\lambda=0$ the adjoint of the bulk equation gives for the first derivative of the side energy

$$
 I_\delta=\sum_i c_i\int_N\chi_\delta(w-w_i)p e_i .
 \tag{4}
$$

At a fixed smooth background one can take $\delta\downarrow0$ in this coefficient by restriction. The first derivative from changing the optimizing bulk $j$ is zero by stationarity. An independent check is the single-sign solution $U=1+bGr$, where $\psi=1/W$ solves the adjoint exactly. Thus $p=1$, as expected from the static isolated lapse. For these first-order statements we minimize the coefficient in the localized sector, or equivalently calculate along a regular stationary branch issuing from the smooth bulk minimum. We do not assume uniform perturbation theory for unrestricted concentrated competitors at nonzero $\lambda$.

### Endpoint matching

Choose $d(U)=U^{-1/2}$. This is the unique positive multiplicative coupling in (2) which preserves zero minimum for all constant $U,p$ with $\beta=P_U=0$ and the matched boundary conditions. In that case $e$ integrates to the square of $U^{-1/2}B+\nabla_X\Phi$. More generally the integrated minimum divided by $p$ is $(U^{-1}-d^2)\langle\rho,(-\Delta_M)^{-1}\rho\rangle$. Constant-background matching tests one normalization of the endpoint. It leaves room for gradient, pole, tensor and boundary couplings. ABL does not prescribe this endpoint.

## 2. Minimizing all split plane fields

At a sharp site with smooth background define $D=\operatorname{div}_X$ acting on fields with the prescribed zero normal trace at the bottom. Its adjoint is $D^*=-\nabla_X$ with zero potential at the top and side. Define the positive mixed inverse $K=(Df^{-1}D^*)^{-1}$ and $C\Phi=D(2\beta\Phi)$ in the weak sense. Here $\beta_n=0$ at the bottom. Use the scalar quadratic form

$$
 A=-\operatorname{div}_X(p\nabla_X)+pP_U-2f|\beta|^2 .
$$

Completing the magnetic square gives $f|B+2\Phi\beta|^2-2f|\beta|^2\Phi^2$. For fixed $\Phi$ the optimal shifted field is $f^{-1}D^*K(\rho+C\Phi)$, since it has the required divergence and is weighted-orthogonal to the free fields. Thus with $L=A+C^*KC$ and $l=pd\rho-C^*K\rho$, the exact minimum of $\int_M p e$ is

$$
 \boxed{\ \langle\rho,K\rho\rangle-\langle l,L^{-1}l\rangle\ },\qquad
 \Phi=L^{-1}l,\quad B=f^{-1}D^*K(\rho+C\Phi)-2\Phi\beta .
 \tag{5}
$$

It suffices that $L$ be coercive. This holds for sufficiently small $b$ at fixed smooth profiles by the mixed Poincaré inequality and $\beta=O(b)$. At finite smearing one averages the coefficients of each quadratic and linear monomial before completing the squares. Uniform coercivity and convergence of the smooth coefficients imply convergence of the minimizing fields in $L^2\times H^1$. A negative direction for $L$ would make this truncated quadratic problem unbounded below. In the presence of a kernel, minimizing requires the linear term to annihilate the kernel.

## 3. A finite pair interaction and its sign

At $b=0$ write $P=(-\Delta_M)^{-1}\rho$ with the mixed data above. The minimizer is $B=-\nabla P,\ \Phi=P$ and the value is zero. Subtract each isolated column evaluated with its own bulk field. At first order in $b$ only the other column's contribution remains on each plane. Put

$$
 R(X)=G\big((X,w_i),P_{\rm other}\big),\qquad
 \dot U=R,\quad \dot p=0,\quad \dot f=-R,\quad \dot t=-2R,\quad
 \dot\beta=\tfrac{\sigma}2\nabla_X R .
$$

Dots denote the other column's coefficient at $b=0$, after subtraction. For smooth bulk sources first convolve $G$ with the other profile. The sign $\sigma$ includes its charge and (1). The other column stays away from this plane, so these coefficients have smooth point limits. This order of operations avoids differentiating a singular self-field.

By stationarity we differentiate (4) at the flat minimizer. Dropping $c_i$, and writing $d'(1)=-\gamma$, the result is

$$
 \begin{aligned}
 \mathcal I_i
 &=\int_M -R|\nabla P|^2+2\gamma R\rho P
                       -2\sigma P\nabla P\cdot\nabla R\\
 &=(2\gamma-1)\int_M R\rho P+
            (1-2\sigma)\int_M P\nabla P\cdot\nabla R .
 \end{aligned} \tag{6}
$$

The second equality uses $-\Delta_M P=\rho$. Here $\dot p=0$ because the linear warp and adjoint factors cancel. The derivative of $P_U$ also vanishes at the flat background. For $\gamma=1/2$ integration by parts and bulk harmonicity off the other column give

$$
 \boxed{\quad\mathcal I_i=\frac{1-2\sigma}{2}\int_M P^2 D_i,\qquad
 D_i=-\Delta_X R=\Delta_w G\big((X,w_i),P_{\rm other}\big)>0 .\quad}
 \tag{7}
$$

The boundary term vanishes since $P=0$ on the side and top and $\partial_n R=0$ at the bottom. The strict sign is for the interior with the other source at the RR column. The point limit of (7) exists since a three-dimensional Green pole is locally square integrable. The first term of (6) for unmatched $\gamma$ would generally diverge like the inverse endpoint radius.

**Sign proof.** Write the mixed kernel as the positive time integral of the product of the disk, Neumann interval and torus heat kernels. At the column difference $d_0=(1+2\omega)/3$ the torus heat kernel has strictly positive time derivative. For $0<t\le1/12$ use the Gaussian sum, since every squared distance is at least $1/3$ and the sign on each image is that of $|d_0+\ell|^2-4t$. For $t\ge1/12$ use the reciprocal lattice with $x=16\pi^2t/3$ and squared norms indexed by $n=k^2+kl+l^2$. The first shell has six phases with real part $-1/2$, giving $3e^{-x}$ in the derivative up to a positive factor. Shell $n$ has at most $(2\sqrt{2n}+1)^2\le16n$ points. The rest divided by $e^{-x}$ is bounded by $16\sum_{n\ge2} n^2 e^{-x(n-1)}<1$ since $e^{-x}<1/80$. This proves (7) by the heat equation. See also [Faulhuber's discussion of Baernstein's heat-kernel minimum](https://doi.org/10.1007/s11139-019-00224-2) for the hexagonal torus.

For fixed regularizations the terms computed so far in the interaction are the bulk minimum of [equation (8)](W17-MINIMUM.md) and the localized term $\lambda b\sum_i c_i\mathcal I_i$ to first order in both couplings. For the point coefficients the former starts at $-2bG(P_+,P_-)$. The sum is over six **plane** contributions. The bulk tension only counts the two fibre sources. These coefficients have different normalizations. The factor $1-2\sigma$ equals $-1$ or $3$. Reversing both the magnetic and scalar descriptions consistently leaves their relative sign unchanged. A sign choice for this split model does not establish the microscopic coupling.

## 4. The two wall slopes

Move the unit endpoints together at height $a$ and write $P_a$ for the mixed three-dimensional Green pole at $(0,a)$. Write $D_a$ for the factor $D_i$ in (7) with the other column at the same height. Let

$$
 D_* = D_0(0,0)=D_H(0,H)>0,\qquad
 F(a)=\int_M P_a^2 D_a .
$$

Here $D_*$ is the internal Laplacian $\alpha+\mathcal L$ in [the second-moment calculation](W17-CORE-MOMENTS.md). For $h\downarrow0$,

$$
 F(H-h)=\frac{D_*}{4\pi}h+o(h),\qquad
 F(h)=F(0)-\frac{D_*}{4\pi}h+o(h).
 \tag{8}
$$

In particular the per-site coefficient of distance from the first (Wilson) wall in (7) is $(1-2\sigma)D_* /(8\pi)$. The coefficient for motion away from the trivial wall has opposite sign. The pure smooth bulk term at this order is quadratic at both ends. In the large-disk limit at $H=1$, $D_*\simeq11.2442722693$. The two slopes before multiplying by the site weight are $-0.4473953783$ and $1.3421861349$. For sites with identical depth and kernel, the total slope is positive exactly when the weight fraction with $\sigma=+1$ is less than $3/4$.

**Proof.** The other pole is separated in $w$. Neumann reflection in its height gives $D_{H-h}=D_H+O(h^2)$ and $D_h=D_0+O(h^2)$ uniformly. Near each end use $Y$ centred at the limiting point with inward normal $e$. Write $\Gamma(Y)=1/(4\pi|Y|)$, $\Gamma_\pm=\Gamma(Y\mp he)$. The singular parts are $\Gamma_+-\Gamma_-$ at the top and $\Gamma_++\Gamma_-$ at the bottom. The remainders are smooth locally, odd and even in $h$ respectively by reflection and a local Green parametrix.

On the half-space the integral of $(\Gamma_+-\Gamma_-)^2$ is $h/(4\pi)$. Indeed in the full space Plancherel gives twice the difference of the biharmonic kernel $-|Y|/(8\pi)$ at 0 and $2he$. At the bottom the half-space integral of $(\Gamma_++\Gamma_-)^2-4\Gamma^2$ is $-h/(4\pi)$. Use the sum of the two squares and translation of the individual squared poles on a large ball. The boundary error is $O(h^2/R_{\rm ball})$ by symmetry and the second derivative bound on the distant sphere.

Cutting these differences off at a fixed small radius costs $O(h^2)$. Multiplication by the variation $O(|Y|)$ of $D$ costs $O(h^2(1+|\log h|))$ by scaling inside $2h$ and the $O(h^2|Y|^{-4})$ squared-kernel difference farther out. Cross terms with regular remainders are of this order or smaller, using $O(h|Y|^{-2})$ for the odd difference and $O(h^2|Y|^{-3})$ for the even second difference outside $2h$. Away from the pole reflection gives an $O(h^2)$ change in the squared kernel. This proves (8).

**Implication for the rigid path.** In the coefficient model $-2G(P_+,P_-)+\lambda\sum_i c_i\mathcal I_i$, if $\sum_i c_i(1-2\sigma_i)>0$, any sufficiently small fixed $\lambda>0$ gives an initial descent from $a=0$, yet the midpoint is still higher than the starting value by continuity in $\lambda$ and the [strict bulk gap](W17-CONVERSION.md). Hence on the first half of this one-parameter path there is an interior minimum below both endpoint values. There is descent to the Wilson wall in the sense that all sufficiently close interior values exceed the wall limit. If the weighted sign is negative the two endpoint comparisons reverse, and if it is zero these localized terms cancel. These are conclusions about a truncated interaction along a rigid path. At fixed nonzero core radius the reflection expansion can be smooth, and neither this cusp nor a metastable state in the full configuration space follows. In particular these slopes cannot be added to an uncomputed isolated endpoint self-force.

## 5. What happens when the bulk flux readjusts?

We now calculate an obstruction to removing $\delta$ from the next coefficient. Keep the bulk and endpoint profiles smooth and fixed, with $b>0$ sufficiently small. In (3)–(4) use the same smearing for all sites over each column. The following is a statement about the **minimized Taylor coefficient** at $\lambda=0$. All derivatives are taken before removing the regulator. The problem at order $\lambda^2$ is meaningful as a test of what iterating the leading action would require. ABL explicitly encounter products of delta functions at the next order [around (4.7) and in §6](https://arxiv.org/pdf/hep-th/0602055). This calculation does not supply the missing higher-order action.

For each site evaluate (5) on the bulk minimum. Define the vector along the plane and its column sum by

$$
 L_i=4 c_i f\,\frac{\varsigma_i}{2\sqrt U}
               (\Phi_i B_i+\Phi_i^2\beta_i),\qquad
 L_p=\sum_{w_i=p} L_i .
$$

The sum precedes squaring because the allowed bulk fields here are spectator independent. In expressions indexed by a column, the subscript $p$ denotes its location and is unrelated to the multiplier $W\psi$. The energy change from magnetic readjustment at order $\lambda^2$ is

$$
 \begin{aligned}
 \mathcal R_\delta
 &=\inf_{k\in\mathcal S}\left\{\tfrac12 E''(j_0)[k,k]+I_\delta'(j_0)[k]\right\}\\
 &=-\frac{b\|\chi\|_{L^2(\mathbb R^2)}^2}{2\delta^2}
       \sum_p\int_M\frac{|L_p|^2}{t}\ +o(\delta^{-2}).
 \end{aligned} \tag{9}
$$

Here $\mathcal S$ consists of solenoidal variations tangent to the ends, with free side. The prime on $I_\delta$ includes the response of $W$ and $\psi$. The plane fields are held at their minimizers for this derivative by stationarity. At fixed $\delta$ their first change costs only at order $\lambda^3$ in $\lambda I_\delta$ after the first-order optimum is chosen. Formula (9) permits cancellation within a column, for example if its projected currents sum to zero.

**Proof.** On $\mathcal S$ the bilinear Hessian is the compression of multiplication by $t/b$ plus a compact operator on $L^2$. Indeed $E'(j)[k]=b^{-1}\int tj\cdot k$ and the linear responses of $W,\psi$ to $k$ solve mixed Poisson equations with bounded coefficients and $L^2$ forcing. They map bounded sets into bounded $H^2$ sets, compact in $H^1$. The Hessian is coercive for small $b$, since $t=1+O(b)$ uniformly and $j_0=O(b)$ in smooth norms. Equivalently expand the positive identity (7) of the bulk note.

The explicit $j$ derivative of (2) in (4) is the pairing against $\sum_p\chi_\delta(w-p)L_p(X)$ up to $o(\delta^{-1})$ in $L^2$. Smooth background coefficients may be frozen at the site for this estimate. For fixed smooth sources the minimizing fields converge also in the norms needed for their products. One way to justify this is to use the two scalar potential equations from §2. Their diagonal principal parts are uniformly elliptic scalar operators with mixed data and the coupling is lower order. Reflection at the flat ends reduces the corner to a smooth side. At the bottom the potentials are even and at the top odd, with the scalar and magnetic sources supported away from the ends. The tangential components of $\beta$ are even and its normal component odd for the reflected bulk solution. Standard elliptic estimates then give bounded and converging first derivatives for the potentials. The normalized profiles $\delta\chi_\delta$ times fixed square-integrable tangential coefficients are bounded and weakly zero in $L^2(N)$ by shrinking support. Consequently all terms involving $\dot W,\nabla\dot W,\dot\psi$ in $\delta I_\delta'$ converge to zero in operator norm by compactness. This proves the leading linear functional.

For clarity, projection onto $\mathcal S$ does not reduce its leading norm. Given a smooth compactly supported tangential vector $v(X)$ use the trial $\delta\chi_\delta(w-p)v(X)$. Replace $\chi_\delta$ by $\chi_\delta-\chi_0$, with $\chi_0$ a fixed radial bump of mass one in the same interior chart. A radial two-dimensional field $Z$ with $\operatorname{div}_w Z=\chi_\delta-\chi_0$ has $\|Z\|_2=O(\sqrt{1+|\log\delta|})$ by enclosed mass divided by circumference. Adding the normal component $-\delta Z\operatorname{div}_X v$ restores divergence zero with $o(1)$ error in $L^2$. Approximate arbitrary $v$ in $L^2(M)$ by such compact tests. This argument respects the order-three rotation and permits reflection copies for symmetric data.

Apply this approximation to $v=-bL_p/t$ at each column. The resulting vectors differ by $o(1)$ from the unconstrained optimizers for the multiplication operator and the normalized force. They tend weakly to zero. The compact Hessian part thus has action $o(1)$ on them. The residual of the projected linear optimality equation tends to zero in the dual norm, and coercivity gives $o(1)$ error in the normalized minimizing vector. Completing the square and undoing the normalization proves (9).

In the scalar model (3) the pure second-order response at fixed $j$ is only $O(1+|\log\delta|)$ for fixed smooth profiles. The first change of $W$ solves the adjoint-type scalar operator with forcing bounded by $C\sum\chi_\delta$. Its supremum is $O(1+|\log\delta|)$ from integrating the five-dimensional Green singularity over three tangential coordinates and the normalized transverse disk. Its $H^1$ norm squared obeys the same bound by testing the equation. In the second variation the pure bulk quadratic term is bounded by that $H^1$ estimate. In the localized term the derivative on the first change of $W$ is only tangential, from $P_U$. Integrate by parts in $X$ against the smooth coefficients. The boundary term vanishes by the side condition and $\partial_s U=0$ at the ends. This yields the stated bound. Thus the leading power in (9) cannot be canceled by iterating the scalar constraint alone.

## 6. Subtracting isolated energies does not in general cancel the leading power

Consider identical split sources and ray signs within each column, with possibly opposite signs between columns. Put $c=\sum_{w_i=p}c_i$. For each column define $J_p=\int_M |L_p|^2/t$. Then

$$
 J_p=4c^2\int_M\frac{f^2}{Ut}|\Phi B+\Phi^2\beta|^2 .
$$

In the flat limit $J_p^0=4c^2\int P^2|\nabla P|^2=(4c^2/3)\int\rho P^3$. Fix a pole $X_0$ strictly inside the slab, and take $\rho=\epsilon^{-3}\rho_0((X-X_0)/\epsilon)$ with a smooth compact nonnegative unit profile. The flat expression is of order $\epsilon^{-3}$ by the Coulomb singularity. The other-column field $R$ is smooth and positive here. For constant-background matching,

$$
 \left.\partial_b(J_p^{\rm pair}-J_p^{\rm isolated})\right|_{0}
 =-2 R(X_0)J_p^0+o(\epsilon^{-3}) .
 \tag{10}
$$

In particular the second-order negative magnetic relaxation of the **total** energy has a positive pair-minus-isolated correction at the first nonzero order in $b$. For fixed sufficiently small endpoint radius this gives a nonzero regulator dependence in the interaction for all sufficiently small positive $b$.

**Verification.** Use dots for the other column's derivative as in §3. If $\Pi$ projects off gradients with the mixed magnetic conditions, differentiation of the minimizing equations gives

$$
 \dot B=\Pi(R B_0-2P\dot\beta),\qquad
 -\Delta_X\dot\Phi=-\tfrac12 R\rho+
                      2\dot\beta\cdot\nabla P .
$$

Here $B_0=-\nabla P$ and $\Pi B_0=0$. Write $R_c=R(X_0)$. Then $\|\dot B\|_2+\|\dot\Phi+R_cP/2\|_{H^1}=O(1)$ uniformly as $\epsilon\downarrow0$. Indeed $(R-R_c)\nabla P$ and $P$ have bounded $L^2$ norms, while $(R-R_c)\rho$ and $\nabla P$ have bounded $L^{6/5}$ norms. Apply the mixed energy estimate and $H^1\subset L^6$. The derivative of $f^2/(Ut)=f$ gives $-R_c$ to leading order and the two scalar factors supply $-R_c$ more. To bound the errors use $|P|\le C/(r+\epsilon)$ and $|\nabla P|\le C/(r+\epsilon)^2$, $r=|X-X_0|$. Pair the two bounded responses with $P^2|\nabla P|$ in $L^2$ and $|P||\nabla P|^2$ in $L^{6/5}$, both $O(\epsilon^{-5/2})$. The explicit $\dot\beta$ term and variation of $R$ from $R_c$ contribute $O(\epsilon^{-2})$. This proves (10).

One possible subtraction of the leading divergence in this restricted model is a local functional proportional to $+\lambda^2 b\|\chi\|_2^2\sum J_p/(2\delta^2)$. Its finite coefficient would multiply the same configuration-dependent observable. A constant tension subtraction cannot do this. The example identifies a matching observable. It does not prove that a particular counterterm, finite coefficient, or spectator average is dictated by M-theory.

## 7. Failure of unrestricted minimization of the linear truncation

There is a second way to diagnose nonuniformity, without inferring the behaviour at finite $\lambda$ from the sign of (9). Suppose one treats $E(j)+\lambda I_\delta(j,B,\Phi)$ itself as the full energy, evaluating the bulk solution and its adjoint at the current $j$ and allowing arbitrary plane fields with the required divergence. **This extrapolated functional has infimum $-\infty$ for every $\lambda>0$ and all sufficiently small fixed $\delta$.** Even $E(j)$ can be kept arbitrarily close to its smooth minimum. This statement concerns the additive truncation only.

Here is the negative direction. Choose a nonzero solenoidal field $H$ compactly supported in the $X$ interior away from the endpoint, and a compactly supported scalar $v$ equal to one near its support. Take one site, freeze the base value $U_0(X)$ there, and choose a large fixed number $M_0$. Change the bulk flux in a transverse disk of radius $O(\delta)$ by the tangential component

$$
 k_X=M_0\sqrt{U_0(X)}\,H(X)\,\zeta((w-w_i)/\delta),
$$

where $\zeta$ is radial, equal to 1 on the support of $\chi$ and of integral zero. Add a compact normal component of size $O(M_0\delta)$ to cancel the divergence, by the radial construction of §5. This preserves the source, end and side traces. Such a compact change has zero real relative class. One can copy it at symmetry-related sites.

For fixed $M_0$ the resulting $W,\psi$ converge uniformly to their base values, with $\nabla_X W$ converging uniformly on the support of $v$. Indeed the additional magnetic square is bounded by a fixed constant on a transverse $O(\delta)$ disk. The mixed Green potential there is $O_{M_0}(\delta^2(1+|\log\delta|))$ by the five-dimensional singularity and comparison for the difference equation. The adjoint has the same bound on the difference by its positive potential. Integrating the first Green derivative, bounded locally by a constant times distance to power $-4$, gives $O_{M_0}(\delta)$ for the localized forcing, and the remaining bounded-coefficient term tends uniformly to zero. The integrated bulk energy converges by (2) of the bulk note.

Now vary $(\Phi,B)$ on this site along $(v,-\varsigma_i M_0 H)$, preserving the magnetic divergence. On the transverse support of the averaging profile $\beta=\beta_0+\varsigma_i M_0 H/2+o(1)$ as $\delta\downarrow0$. In the limit the quadratic coefficient in the plane energy along this variation is

$$
 -\tfrac12 c_i M_0^2\int_M f_0 |H|^2+O(M_0+1).
$$

Indeed the three magnetic terms in (2) give $1-2+1/2$ times the indicated square. All scalar gradient and shape terms are bounded independently of $M_0$ after the limit. Choose $M_0$ first so the result is negative, then $\delta$ small. Scaling the variation proves the assertion. This test leaves the small-field regime. It rules out promoting a first derivative to an unrestricted Hamiltonian, without providing a physical instability of the completed theory.

## 8. Physical interpretation

The calculation establishes the response of the minimal split Cartan model, including the graviphoton mixing and the gravitational weight. Even a finite first-order interaction and the exact bulk minimum do not define a fully minimized microscopic energy. In this calculation two different obstructions are visible.

1. At fixed smooth sources the magnetic response to localization in the reduced problem requires matching at the next order. The true fixed plane has four transverse coordinates. The power in (9) is for **two** after averaging. [Restoring all four transverse directions](W17-LOCAL-RESPONSE.md) yields a fourth-power dependence from six distinct sites in an enlarged conformal constraint model. At that order additional bulk modes, local vertices, the two ends and any modified constraints must be treated together.
2. The [proposed strongly coupled boundary](W17-BOUNDARY.md) has a noncommuting Nahm pole and a singular or charged wall core. Neither is described by the mixed free fields in (5). The intrinsic tensor state, the allowed projective magnetic bundle, the renormalized endpoint action and the transition to a wall instanton are independent inputs to a claim about physical confinement.

In particular a physical proof would need a finite tension and admissible finite-energy endpoints with the specified magnetic characters. A disproof would have to exclude alternative realizations as well. No such inference follows from a singular limit of this action.

AI-generated research note. Internal checks only.
