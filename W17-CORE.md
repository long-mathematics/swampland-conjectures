# W17 · A magnetic source between a principal pole and a dynamical moment map

26 December 2026 · [Boundary quiver](W17-BOUNDARY.md) · [Tensor residue](W17-TENSOR-PROBE.md) · [Charged cores](W17-CHARGED-CORE.md) · [Checks](check_w17_core.py)

## Result

For the proposed boundary model at one occupied RR site we construct a solution of the extended Bogomolny equations for **every interior height** $0<a<H$ and either minuscule centre class. The noncommuting pole and the nonlinear three-component moment boundary condition both enter the solution. Its wall field lies in the smooth fixed orbit except at one point. With the defect boundary term required by free variation of the regular scalar, the renormalized excess is zero for every $a$. The small-sphere divergence and the regular scalar term can be separated. The latter has a nonconstant, singular wall limit.

For $b=H-a\downarrow0$ the flux on the Wilson wall tends to $2\pi P$ at the origin. The limiting wall kinetic energy in the units below is

$$
 \frac{2\pi}{H}\,\mathcal I,\qquad
 \mathcal I=\int_0^1 \frac{4t}{(1+t^2)^2}
          t^{2/3}\sqrt{\frac{1+t^{2/3}}{2}}\,dt
          =0.624551774553209\ldots .
$$

This calculation gives a no-force theorem for an imposed magnetic source in the specified theory. The external source still has a Dirac singularity. Its renormalized excess excludes its microscopic rest energy and the fivebrane tension. Removal of the source at the wall is a different change of state.

**Follow-up, 27 December.** The [responding slab](W17-SCREENED-SLAB.md) changes the real moment condition using a [supersymmetric boundary response](W17-BOUNDARY-WARD.md). The wall density remains bounded in that model. The sign of the image term reverses and the contact limit retains a singular hemisphere charge. The original moment-only limit below concerns the unmodified problem.

## 1. Physical and mathematical inputs

Use the proposed $3'$ orbi-instanton Higgs cone $\mathcal X$ and the pole of the [boundary calculation](W17-BOUNDARY.md). We need the homogeneous fixed component and its regular orbit from the [quiver proof](W17-QUIVER.md), a triholomorphic compact action, R-rotations and a continuous moment map Hamiltonian on the strata. The wall sigma field is $q$. Impose $X(H)=c\mu_{\mathbb C}(q)$ and $\Phi(H)=c\mu_3(q)$ for the three-block action with $c>0$. The nine-block moment is initially ungauged. The projective seven-plane flux is assumed admissible with its compensating centre data. See [the charged-core analysis](W17-CHARGED-CORE.md) for the change on gauging the wall group.

The spatial domain is $\mathbb R^2\times(0,H)$ with coordinates $(x_1,x_2,s)$ and $z=x_1+i x_2=\rho e^{i\theta}$. Use Hermitian fields, $D_j=\partial_j-i[A_j,\cdot]$, $F=dA-iA\wedge A$, $B=*F$, the fundamental trace and the Frobenius norm. Put $X=T_1+iT_2$, $\Phi=T_3$, $C=[X,X^\dagger]/2$. In units suppressing $1/g_7^2$, use the nonnegative interval energy with the Nahm boundary derivative included,

$$
\begin{aligned}
 E_{\rm bulk}=\frac12\int\big(&|B|^2+|D_\perp\Phi|^2+
 |D_\perp X|^2\\
 &+|D_sX+[\Phi,X]|^2+|D_s\Phi+C|^2\big),\\
 E_{\partial}&=\frac c2\int_{s=H}|Dq|^2 .
\end{aligned} \tag{1}
$$

Here $\perp$ denotes directions 1 and 2. Expanding the last two squares adds $\partial_s\operatorname{tr}(\Phi C)$ to the corresponding ordinary bulk terms. This choice of boundary energy matters. The pole vacuum $X=\sqrt2(E_{12}+E_{23})/s$, $\Phi=D/s$ with $D=\operatorname{diag}(1,0,-1)$ has zero energy. No independent core potential or field-dependent correction to (1) is being assumed. The equations we solve are

$$
 B+D\Phi+C\,ds=0,\qquad (D_1+iD_2)X=0,\qquad
 D_s X+[\Phi,X]=0,\qquad D_1q+I_3D_2q=0. \tag{2}
$$

These are the extended Bogomolny system and covariant Cauchy–Riemann equation in our conventions. Compare [He–Walpuski](https://arxiv.org/abs/1812.08994) on interior Hecke singularities and [He–Mazzeo](https://arxiv.org/abs/1806.06314) on Nahm poles. Their boundary problems differ from the finite slab with dynamical moment condition solved here.

## 2. The full real moment along a two-link chain

Write $N=\mu_{\mathbb C}=xE_{12}+yE_{23}$ with $x,y>0$, allowing phases by compact conjugation. The weighted diagonal circle rotates both links, so $R=\mu_3$ is diagonal by moment injectivity on the fixed orbit, as in the vacuum proof. Write $R=(u,v-u,-v)$ in diagonal notation. Both $u,v$ are positive. For example along the complex flow scaling $x$ alone, the derivative of $u$ in logarithmic scale is the squared norm of the circle generator. At $x=0$ that circle fixes the limit, so its moment pairing vanishes by dilation along the fixed ray. The argument for $v$ uses the other circle.

The rotated matrix $N+2\zeta R-\zeta^2 N^\dagger$ is nilpotent. Its second trace and determinant give

$$
 x^2+y^2=4(u^2-uv+v^2),\qquad
 v x^2-u y^2=4uv(u-v).
$$

Thus $x^2=4u^3/(u+v)$ and $y^2=4v^3/(u+v)$. Equivalently

$$
 K(x,y)=\tfrac12(x^{2/3}+y^{2/3})^{3/2},
 \qquad (u,v)=(x\partial_x K,y\partial_y K). \tag{3}
$$

This includes the unequal-link response. Substituting the vacuum ratio at all radii would change the wall problem.

## 3. Reduction to a convex boundary problem

Let $\alpha_1=(1,-1,0)$, $\alpha_2=(0,1,-1)$ and write $\alpha h=\langle\alpha,h\rangle$ on the real trace-zero plane. Take $P=(2,-1,-1)/3$ or $(1,1,-2)/3$. Then $(\alpha_1 P,\alpha_2 P)$ is $(1,0)$ or $(0,1)$ respectively. Let $h$ be radial in the external plane. In the upper frame put

$$
\begin{aligned}
 X&=\frac{\sqrt2}{s}\sum_{j=1}^2 e^{\alpha_j h+i(\alpha_jP)\theta} E_{j,j+1},\\
 A&=P\,d\theta-*_2d_\perp h,\qquad \Phi=D/s-h_s,\qquad A_s=0 .
\end{aligned} \tag{4}
$$

The lower frame omits both the phases and $P\,d\theta$. Use the upper frame off the downward ray, the lower off the upward ray, with transition $\exp(iP\theta)$ in the projective group. The source is at $(0,a)$. In particular there is no delta curvature on a gauge cut. The wall field is the fixed-orbit lift of $X(H)/c$, extended at its rank-one limit. By equivariance it solves the last equation of (2) wherever the lift is regular.

Away from the axis $B_s=-\Delta_\perp h$, $B_\perp=\nabla_\perp h_s$. Substitution in (2) leaves

$$
 \Delta h=\nabla_h V_s(h),\qquad h_s(H)+\nabla_h W(h(H))=0, \tag{5}
$$

where

$$
\begin{aligned}
 V_s(h)&=\frac1{2s^2}\sum_{j=1}^2\big(e^{2\alpha_j h}-1-2\alpha_j h\big),\\
 W(h)&=c\,K\big(\tfrac{\sqrt2}{cH}e^{\alpha_1 h},\tfrac{\sqrt2}{cH}e^{\alpha_2 h}\big)
       -\langle D,h\rangle/H-2/H .
\end{aligned}
$$

Both functions are convex with minimum zero at zero. For $W$ use positivity and convexity of the sum of exponentials and the increasing convex power $3/2$. Its gradient is $cR-D/H$. This sign gives a monotone boundary condition. At $s=0$ we take zero trace for $h$.

### Removing the Dirac datum

Put $R_d=\sqrt{\rho^2+(d-s)^2}$. Take a smooth radial cutoff $\chi$ equal to one near the closed upper ray from $a$ to $H$, zero near $s=0$ and outside a compact cylinder, with $\chi_s=0$ at $H$. Use

$$
 F_0=\frac{\chi P}{2}
       \log\frac{R_a+a-s}{R_{2H-a}+2H-a-s},\qquad h=F_0+w . \tag{6}
$$

The scalar multiplier of $P$ is nonpositive for $0\le\chi\le1$. The two logarithms are harmonic off their strings. The second is smooth on the slab, and $(F_0)_s(H)=0$ off the axis. Let $f$ be the ordinary Laplacian of (6) off the upper ray, extended by zero where $\chi=1$ near that ray. It is smooth and compactly supported up to the wall. Distributionally the omitted piece is $2\pi P\,{\bf1}_{s>a}\delta_{z=0}$ in the logarithmic variable only. Near $H$ on the wall where $\chi=1$,

$$
 F_0=P\log\frac{\rho}{\sqrt{\rho^2+b^2}+b},\qquad b=H-a.
$$

Minimize on trace-zero-plane-valued $H^1$ functions with bottom trace zero the auxiliary functional

$$
 \int\left(\tfrac12|\nabla w|^2+V_s(F_0+w)-\langle f,w\rangle\right)
             +\int_{s=H} W(F_0+w). \tag{7}
$$

This is an equation-solving functional, distinct from (1). Its value at zero is finite since the logarithms are integrable and their active exponential is bounded. Vertical Poincaré and the trace bound give coercivity. Weak compactness, local compactness of traces, Fatou and strict convexity give a unique minimizer, necessarily radial. Bounded compact variations away from the bottom give the weak equation by domination of shifted exponentials by a constant times the original ones plus locally integrable terms.

### Bounds and regularity

Here are details to address the singular potential and the noncompact plane. By convexity and the scalar Kato inequality,

$$
 -\Delta|w|\le |f-\nabla V_s(F_0)|,\qquad
 \partial_s |w|(H)\le|\nabla W(F_0)| .
$$

Test first with $w/\sqrt{|w|^2+\delta^2}$ times a nonnegative compact test function and then pass to the limit. The right sides are bounded and supported in a fixed cylinder for each $a$. Compare with the scalar mixed Poisson solution with these data and zero bottom trace. The positive part of the difference is an admissible comparison test by cutoff and approximation: at the bottom use the one-dimensional Hardy bound for zero trace and at infinity use $H^1$. The comparison function is bounded by local Poisson and Neumann estimates, and is $O(s)$ near the bottom by odd reflection. Outside a large cylinder it is bounded by a multiple of $e^{-\kappa\rho}\sin(\pi s/(2H))$ for $0<\kappa<\pi/(2H)$, a positive supersolution with zero top derivative. Thus $w$ is bounded, $O(s)$ at zero and exponentially small at large radius.

Near zero, $F_0=f=0$ and the least eigenvalue of $s^2\nabla^2 V_s(0)$ is two. For sufficiently small $s$, $\Delta |w|\ge(3/2)|w|/s^2$. Comparison with $s^{7/4}$ improves the bound to $O(s^{7/4})$. An exponential radial factor with smaller exponent may be retained by using $e^{-\kappa'\sqrt{1+\rho^2}}s^{7/4}$ on a sufficiently thin strip, since $(7/4)(3/4)<3/2$. Rescaled interior estimates on balls of radius proportional to $s$ lose at most one power per derivative through order two. These bounds suffice for square integrability in (1) at the pole.

At the source the sole vanishing exponential $e^{2\alpha_j F_0}$ is a Lipschitz function proportional to $R_a+a-s$ times a smooth positive factor. The remaining one is constant there. Thus $w$ is locally $C^{2,\gamma}$ for $0<\gamma<1$ there by interior estimates. At the top the Neumann data are bounded. Local half-space estimates give $C^{0,\gamma}$ for every $\gamma<1$ for $w$ there, for example by the Newton potential and a single layer with bounded density. Formula (3) then gives $C^{0,\gamma}$ Neumann data and $C^{1,\gamma}$ regularity for $w$ for $\gamma<2/3$, since the singular factor at the boundary is $\rho^{2/3}$ times a regular function. Off the axis ordinary bootstrap applies. Derivatives at infinity inherit exponential decay away from the bottom by these same local estimates with smooth coefficients near the vacuum.

Consequently (4) is smooth across the strings away from the source and the top endpoint, using the appropriate frame. The winding link at the wall vanishes linearly, and the other link stays nonzero. The wall field reaches the singular stratum just at zero. In the open slab the flux through a small positively oriented sphere tends to $2\pi P$. On the Wilson wall the integral of $B_s$ is $2\pi P$ by the angular connection in the regular upper frame.

## 4. The energy including the defect

With a sphere of radius $\epsilon$ deleted, define the sphere term with normal pointing **away from the source** by

$$
 S_\epsilon=\int_{S_\epsilon^2}\operatorname{tr}(\Phi B_n).
$$

The square completion of (1), with $\Phi(H)=c\mu_3(q)$, gives

$$
\begin{aligned}
 E_{\rm ren}
 &=\lim_{\epsilon\to0}\big(E_{\rm bulk}^{(\epsilon)}+E_{\partial}-S_\epsilon\big)\\
 &=\tfrac12\int\big(|B+D\Phi+C\,ds|^2+|(D_1+iD_2)X|^2+
                        |D_sX+[\Phi,X]|^2\big)\\
 &\qquad+\tfrac c2\int_{s=H}|D_1q+I_3D_2q|^2 . \tag{8}
\end{aligned}
$$

In (8) take fields with the stated moment constraints, ordinary Dirac leading behaviour and vanishing extra boundary currents as verified below. This is a bound on the full squares, not a second variation confined to radial perturbations. An additional dynamical flavour field modifies (8) as described in the [charged-core note](W17-CHARGED-CORE.md).

For the signs, half the transverse $X$ kinetic norm equals half the complex square plus $\operatorname{tr}(B_s C)$ plus the planar curl of $\tfrac12\operatorname{Im}\operatorname{tr}(X^\dagger D_\perp X)$. The magnetic square contributes the opposite mixed term and $-\operatorname{div}\operatorname{tr}(\Phi B)$ by the Bianchi identity. At the top the sigma kinetic term is its complex square plus $c\,\omega_3(D_1q,D_2q)$. With $\iota_{\xi_A}\omega_3=-d\langle\mu_3,A\rangle$ this last two-form before multiplication by $c$ is

$$
 d(\lambda(Dq))+\langle\mu_3,F_{12}\rangle\,dx_1\wedge dx_2 ,
$$

where $\lambda$ is the homogeneous primitive obtained by contracting the Kähler form with half the cone Euler field. Indeed $\lambda(\xi_A)=\langle\mu_3,A\rangle$. Thus the top curvature term cancels, leaving the positively oriented sphere term.

For (4) the wall primitive on an angular circle is the pairing with $P-A_\theta$. It vanishes at infinity and in the limit at zero, since the limiting point is fixed by $P$ and $A_\theta\to0$ in the upper frame. The wall curvature pairing is integrable in the weak integration-by-parts sense: the explicit logarithm contributes a bounded density for fixed $b$, while $\nabla_\perp\mu_3=O(1+\rho^{-1/3})$ pairs with the regular gradient. Equivalently integrate on annuli and pass to the limit. This proves finite wall kinetic energy directly from holomorphicity. At the bottom take the plane integral first. The $D/s$ term pairs to zero by zero net flux below the source. The remainder is $O(s^{2(7/4)-3})$ in the integral by §3. At the small sphere $X$ is bounded and the winding component is $O(R_a^{1/2})$ with covariant derivatives $O(R_a^{-1/2})$ by (4)–(6), so the extra curl integral vanishes. All outer planar terms vanish by decay. These checks justify (8) without assigning a smooth metric to the singular vertex.

Near the source,

$$
 \Phi=\frac P{2R_a}+\Phi_{\rm reg}+O(R_a),\qquad
 \Phi_{\rm reg}=\frac Da-\frac P{4b}-w_s(0,a).
$$

The magnetic field is the radial Dirac field plus a bounded remainder by (2). Hence

$$
 S_\epsilon=\frac{\pi\|P\|^2}{\epsilon}
       +2\pi\langle P,\Phi_{\rm reg}\rangle+o(1),\qquad \|P\|^2=2/3. \tag{9}
$$

The finite term has a variational reason. For fixed magnetic charge and arbitrary regular scalar variation the inner surface term of (1) is $+2\pi\langle P,\delta\Phi_{\rm reg}\rangle$ at leading finite order. Subtraction of just the pole fails to cancel it. The full subtraction in (8) does cancel it. Compare the singular-monopole boundary action in [Moore–Royston–Van den Bleeken, (2.10)–(2.11)](https://arxiv.org/abs/1404.5616). A field-independent position potential is not determined by scalar variation. In (1) and (8) there is none.

The solutions of §3 saturate (8) at zero. Thus the isolated seven-plane contribution is flat in height in this prescription, even with a noncommuting pole. This result does not calculate additional rest, binding or conversion energies of a microscopic defect.

## 5. Quantitative approach to wall one

Take $b=H-a\downarrow0$ with $H$ fixed, using a common cutoff equal to one near the top origin. The two forcing functions of the comparison estimate in §3 converge to zero in every finite $L^p$, by bounded convergence on a fixed compact set. The cutoff derivatives in $f$ stay away from the shrinking ray. Testing the subtracted equation with $w$ and using monotonicity, Poincaré and trace gives $\|w\|_{H^1}\to0$. The same comparison with the linear mixed solution gives uniform convergence to zero by local potential estimates (take $p>3$). In a fixed top strip disjoint from the bottom, $\Delta w\to0$ locally in each finite $L^p$ and $w_s(H)\to0$ in $L^2$ on the plane. The former follows from (5) after removing the string distribution as in §3. The latter uses the uniformly bounded derivative of $\nabla W$ with respect to $w$ along these bounded perturbations of $F_0$, even as a link vanishes.

**Flux.** Away from the cutoff transition the top field is

$$
 B_s(H)=P\frac b{(\rho^2+b^2)^{3/2}}-\Delta_\perp w(H).
$$

The logarithmic delta in the second derivative of the scalar coefficient of $P$ has already been cancelled by the upper-frame angular term. Cutoff errors tend to zero on a fixed annulus. Thus $B_s(H)\to 2\pi P\delta_0$ distributionally. On scaling distances by $b$, the limiting density of $b^2 B_s(b\,\cdot,H)$ is $P(1+|\cdot|^2)^{-3/2}$ in distributions, since $w\to0$ uniformly.

**Scalar.** Let $t(y)=y/(\sqrt{1+y^2}+1)$ and $U(t)=t^{2/3}\sqrt{(1+t^{2/3})/2}$. For either charge (3) gives

$$
 \langle P,c\mu_3(q(by))\rangle\longrightarrow U(t(y))/H
$$

on the wall. At depth $b$ the normal derivative $w_s(0,H-b)$ is the Poisson average of $w_s(H)$ plus $o(1)$. To check this, localize $w$ in a fixed half-ball by a cutoff constant near the evaluation point, with zero normal derivative at the wall. The even Newton potential of the resulting volume forcing has gradient $o(1)$ by the $L^p$ estimate with $p>3$ (cutoff derivatives are away from the origin and can also be estimated there by $H^1$). The remaining harmonic function has normal derivative given by the half-space Poisson kernel. Its omitted tail tends to zero. Since $w_s(H)=D/H-c\mu_3(q)$, bounded convergence yields

$$
 \langle P,\Phi_{\rm reg}\rangle=
 -\frac{\|P\|^2}{4b}+\frac{\mathcal I}{H}+o(1),\qquad
 \mathcal I=\int_0^\infty \frac{y\,U(t(y))}{(1+y^2)^{3/2}}\,dy . \tag{10}
$$

Substitute $y=2t/(1-t^2)$ to obtain the integral at the start of the note. In particular keeping the finite term of (9) in the energy would give a spurious leading attraction $-\pi/(3b)$ relative to the free-scalar variational prescription.

**Kinetic term.** The sigma energy on (2) equals $\int\langle c\mu_3,B_s\rangle$ by §4. The explicit flux gives $2\pi\mathcal I/H+o(1)$ by the same change of variables. To justify neglecting the remaining distribution, one has $\|\nabla_\perp w(H)\|_2=o(1)$. Indeed cut the function off below a fixed top strip. The bulk Laplacian of the cut-off function tends to zero in $L^2$ by the bounds above, with the tail controlled by $H^1$ and bounded coefficients. For tangential frequency $k>0$ the absolute value of $k$ times the boundary trace is bounded by the absolute Neumann transform plus the integral of the absolute transformed bulk forcing against $e^{-kd}$ at depth $d$. This follows by one integration of the Fourier ODE. Apply Cauchy–Schwarz on the fixed strip and Plancherel. On the other hand $\|\nabla_\perp(c\mu_3)\|_2=O(1)$: the derivative involving $w$ is bounded by a constant times $|\nabla_\perp w|$, and the explicit radial part is bounded near zero by a constant times

$$
 t(\rho/b)^{2/3}\,\frac b{\rho\sqrt{\rho^2+b^2}},
$$

whose planar squared integral is scale independent and finite. Integration by parts proves the claim. Independently the limiting angular covariant winding factor is $(1-t^2)/(1+t^2)$, and integrating $U'(t)(1-t^2)/(1+t^2)$ from zero to one gives the same $\mathcal I$.

The order of limits here is removal of the small sphere for fixed $b>0$, then $b\downarrow0$. No uniform extrapolation through a core of fixed microscopic radius follows.

## 6. What this says about absorption

In this slab the scalar and magnetic self-interactions with the wall have no net position energy in (8). Even though the flux localizes at the wall, the unit centre class persists for every interior height. There is no positive single-site migration barrier in this model. This is distinct from the barrier to moving a complete pair of wrapped sheets.

For example, add six independent copies of the nonnegative excess (8) to the volume-plus-exchange energy in [the transfer theorem](W17-TRANSFER.md). Use the same path topology, volume and exchange hypotheses as there. At a fixed initial small interior height the rigid copies saturate the squares. Initial heights tending to zero in shape units also work provided the small-sphere limit is taken for each fixed configuration first. Then the initial geometric measures and the initial exchange converge to those of the original theorem. Adding nonnegative terms cannot lower its lower bound. The leading normalized peak excess for loss of one sheet is therefore at least

$$
 C_{\rm pair}\,[g(0)-g(H)]>0
$$

in that model. A rigid path of interior solutions reaches arbitrarily near the wall with this limiting peak. For continuity on compact subintervals of $a$, choose common cutoffs in (6) and subtract the two weak equations. Monotonicity bounds the $H^1$ difference by the changes of the volume and boundary data evaluated at the fixed solution, tending to zero by dominated convergence. The local estimates give convergence away from the moving source. A full upper bound for discharge additionally requires an allowed conversion path at the wall with no higher peak. A physical energy release at a core or a coupling between sites could change the lower bound as well.

**Open physical issue.** A prescribed Dirac defect with a scalar boundary action does not construct a finite-rest-energy dynamical endpoint for the compact string. Nor does it prove that the microscopic theory chooses (1), permits the vertex of the fixed cone, or lacks extra position and contact terms. For the independent tests of the charged resolution and the tensor class see [charged cores](W17-CHARGED-CORE.md) and [rotation probe](W17-TENSOR-PROBE.md).

## Checks, failure tests and provenance

The [algebra and quadrature checks](check_w17_core.py) test the two-link moment, the image solution, the square with noncommuting matrices, the cohomology presentation and the sign obstruction's weights. The two evaluations of $\mathcal I$ use the regular scalar Poisson kernel and the sigma kinetic integral independently.

The [radial solver](check_w17_toda.py) instead discretizes (5) after subtracting the uncut logarithm, imposing zero total $h$ at the bottom and an artificial outer cylinder. It uses a cell-centred radial Laplacian, a reflected ghost value with the nonlinear wall derivative, and a sparse Newton solve. It uses neither the claimed value of $\mathcal I$ nor the variational minimizer as input. For $H=1$ the adjusted field means $\langle P,\Phi_{\rm reg}\rangle+\|P\|^2/(4b)$, the wall column is $E_\partial/(2\pi)$, and flux is the pairing of $\int B_s/(2\pi)$ with $P$. The expected flux at infinite radius is $2/3$.

| Wall distance | Cells per unit | Radius | Adjusted field | Wall | Flux |
|---:|---:|---:|---:|---:|---:|
| 1/4 | 128 | 3 | 1.122009 | 0.727005 | 0.666490 |
| 1/8 | 128 | 3 | 0.876551 | 0.704298 | 0.666581 |
| 1/16 | 64 | 3 | 0.759071 | 0.681390 | 0.666627 |
| 1/16 | 64 | 4 | 0.759070 | 0.681467 | 0.666665 |
| 1/16 | 128 | 3 | 0.761602 | 0.681697 | 0.666626 |
| 1/32 | 128 | 3 | 0.698932 | 0.662823 | 0.666647 |
| 1/64 | 128 | 3 | 0.657757 | 0.648055 | 0.666657 |

The last row resolves the wall distance by only two mesh spacings. These numbers illustrate the approach to the limit and sensitivity to the radius and mesh. The small algebraic Newton residual does not bound the continuum error. The limiting value is derived analytically in §5.

Three failure tests affect interpretation. Removing the regular scalar coupling leaves the divergent attraction in (10). Allowing a defect-dependent constant in the energy changes the force without affecting the fixed-height equations. Coupling the nine-block to a dynamical gauge field adds a square whose zero is obstructed in the minuscule class. Thus the no-force statement, the bare self-energy and attainment of the coupled minimum are logically separate.

The antecedents above supply singular monopole subtraction, extended Bogomolny equations and Nahm pole methods. The specific calculation here concerns their combination with a finite-interval nonlinear quiver boundary, its wall limit and the test with charged modes. The literature check is targeted, with no exhaustive priority claim.

AI-generated research note. Internal adversarial checks only.
