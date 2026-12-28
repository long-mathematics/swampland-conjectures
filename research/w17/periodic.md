# A static magnetic array with a prescribed fractional phase

**Result in classical Einstein–Maxwell theory.** Let $e>0$ be a probe charge, so that $e\int F/(2\pi)$ is integral on closed surfaces. For every $0<f<1/2$ there are static, axisymmetric, periodically repeated four-dimensional exteriors with these properties.

* In one period there are three disjoint nondegenerate spherical horizons, with magnetic numbers $+1,-1,0$ up to order and orientation. All axis intervals are regular. There is no strut, material current or background magnetic field at infinity.
* The meridian Wilson phase of the probe tends to $\exp(2\pi i f)$ with exponentially small error in Weyl radius. The total magnetic charge per period is zero. The field energy weighted by the static lapse is finite per period.
* The end is asymptotically Kasner. The exponent of the lapse can be chosen arbitrarily small and positive. The period can be made arbitrarily large in units of the elementary magnetic charge.

Reversing the field gives the opposite sign. This is a local perturbation theorem about a family of **infinite** arrays. It uses positive horizon sizes fixed before perturbing and two adjustable parameters. It does not produce ends of a finite tube, an asymptotically flat spacetime, or a quantum sector. No stability assertion is made. In particular a continuum of phases here cannot be inserted into W17's magnetic lattice without a physical endability argument.

For context, [Korotkin and Nicolai](https://arxiv.org/abs/gr-qc/9403029v1) construct a periodic Schwarzschild array. See also [Reiris and Peraza, §1](https://arxiv.org/abs/1904.12167v1) on the vacuum family. [Jones, Maloney and Strominger, §4](https://arxiv.org/abs/hep-th/0403050v1) give an alternating extremal array with a half-unit effect. In the construction below a neutral third horizon allows the fraction to be tuned while the two magnetic numbers stay fixed. The calculation is an internal derivation with algebraic checks. Priority and external review are open.

## 1. Equations and boundary conditions

Use unit period in $z$ until the final rescaling, Weyl radius $\rho>0$ and $\varphi$ of period $2\pi$. Write

$$
 ds^2=-e^{2U}dt^2+e^{-2U}\left[e^{2k}(d\rho^2+dz^2)+\rho^2d\varphi^2\right],
 \qquad F=da\wedge d\varphi .
$$

The local potentials on the axes use additive constants in $a$. Use the normalization $R_{ij}=2F_{i\ell}F_j{}^\ell-g_{ij}F^2/2$. Put $p=e^{2U}/\rho$. In the flat $(\rho,z)$ half-cylinder the field equations reduce to

$$
 \operatorname{div}(\rho\nabla U)=p|\nabla a|^2,\qquad
 \operatorname{div}(p\nabla a)=0,                                      \tag{1}
$$
$$
 dk=\rho\,Q(U)+p\,Q(a),\qquad
 Q(w)=(w_\rho^2-w_z^2)\,d\rho+2w_\rho w_z\,dz .                       \tag{2}
$$

The first pair makes the right side of (2) closed. The [symbolic check](checks/weyl_chain.py) evaluates all the spacetime Ricci components directly. At infinity take
$$
 U=\kappa\log\rho+O(e^{-\delta\rho}),\qquad a=a_\infty+O(e^{-\delta\rho})
$$
with derivative control through order two, some $\delta>0$ and $0<\kappa<1$. The additive normalization of $U$ is fixed in this prescription. The period of the closed form (2) vanishes by taking $\rho$ to infinity. Thus $k$ exists up to one constant, and $k=\kappa^2\log\rho+k_\infty$ up to exponential errors, reducing $\delta$ if needed.

Designate disjoint closed intervals on $\rho=0$ as horizon rods. The open intervals left over are gaps. The local boundary conditions away from their junctions are

| Place | $U$ | $a$ |
|---|---|---|
| gap $i$ | smooth even in $\rho$ | $a=b_i+\rho^2 w$ for smooth even $w$ |
| rod | $\log\rho$ plus a smooth even function | smooth even in $\rho$ |

At a rod end take $\rho=xy$, $z-z_*= (x^2-y^2)/2$ with $x,y\geq0$, reflecting $z$ if needed, so $y=0$ is the gap and $x=0$ the rod. The conditions are
$$
 U=\log x+H,\qquad a=b_i+y^2 W,
$$
with $H,W$ smooth even in each variable. Section 4 checks when these give regular geometry.

Two integrals will control the phase. Let $\kappa_0$ be the total coordinate length of the rods and $\ell_i$ the gap lengths. Integrating the first equation in (1) gives
$$
 \kappa=\kappa_0+\int p|\nabla a|^2\,d\rho\,dz.                         \tag{3}
$$
Set $h=\rho^2e^{-2U}$. Then $p\nabla h=2\hat\rho-2\rho\nabla U$, so
$$
 \operatorname{div}\left[p(h\nabla a-a\nabla h)\right]=2ap|\nabla a|^2.
$$
At infinity the radial flux of the bracket tends to $-2(1-\kappa)a_\infty$. At the lower boundary its outgoing flux density is $2b_i$ on each gap and zero on each rod. The small arcs at the junctions contribute zero in the limit by the corner expansions. Thus
$$
 (1-\kappa)a_\infty=\sum_i b_i\ell_i-\int ap|\nabla a|^2\,d\rho\,dz.   \tag{4}
$$
All cylinder integrals here and below cover one period. At linear order the reading is the **length-weighted average on the gaps**. Higher orders involve the magnetic field itself.

## 2. Small magnetic data at fixed rods

Start with the vacuum potential $U_0$ obtained by periodically summing the rod potentials
$$
 -\frac12\int_\alpha^\beta
      \frac{ds}{\sqrt{\rho^2+(z-s)^2}}.
$$
Subtract the constant leading terms of the distant images and choose the constant at infinity to be zero. The differentiated series converge locally off the rods. The integral of each rod has the stated logarithmic behavior and even remainders in the corner charts, by integrating the elementary kernel. Its periodic sum has log coefficient $\kappa_0$ by flux. The nonzero Fourier modes outside a fixed cylinder are multiples of $K_0(2\pi |j|\rho)$, since the sum has at most logarithmic growth. Thus the remainder and its derivatives decay at any exponential rate below $2\pi$. The same local smooth dependence holds under small rod motions after identifying the corners by translations.

**Local assertion.** For these rods with positive gaps and $0<\kappa_0<1$, small constants $b_i$ give a solution of (1) in the stated class, locally unique near $U_0,0$. The solution, its asymptotic coefficients and integrals of (2) along fixed interior paths depend smoothly on the constants and the nearby rod parameters. Axis regularity is imposed later.

Here are details of the elliptic argument. Let $p_0=e^{2U_0}/\rho$, $h_0=\rho^2e^{-2U_0}$. Choose a smooth lift $a_*$ of the constants, linear in the data, constant near each closed gap including its two rod ends, interpolating only over rod interiors on the axis, even across rods and zero far out. Write
$$
 U=U_0+u,\qquad a=a_*+h_0 v .
$$
In particular $h_0$ is $y^2$ times a smooth positive function at a corner. Since $\operatorname{div}(p_0\nabla h_0)=0$, the linearization at zero data with respect to $(u,v)$ is diagonal. After dividing the first residual by $\rho$ and the Maxwell residual by $p h_0$, the operators are
$$
 L_P w=P^{-1}\operatorname{div}(P\nabla w),
 \qquad P=\rho\quad\text{or}\quad P=\rho h_0.                          \tag{5}
$$

Multiply both residuals by a positive interior function $J$ equal to $x^2+y^2$ at each corner and one outside the corner neighborhoods, using smooth even transitions. In the two-dimensional conformal coordinates of a corner, $J L_P$ has precisely the form (5) with derivatives in $x,y$. For the two operators the weights there are $xy$ and $xy^3$ times a smooth positive even function, respectively. On open gaps their radial powers in $\rho$ are 1 and 3. On rods both powers are 1. Such operators are ordinary elliptic operators on invariant functions after replacing a radial coordinate of weight $s^k$ by the radius in $\mathbb R^{k+1}$. At a corner do this for each coordinate.

Use $C^{2,\alpha}$ on compact sets in these lifted charts, $0<\alpha<1$, with the invariant norms. Equivalently use even extensions in each radial variable. The norm equivalence at this order follows from the radial Hessian formula and $w_s/s=\int_0^1 w_{ss}(\theta s)\,d\theta$. The target uses $C^{0,\alpha}$. In the end charts require
$$
 w=c\,l_\beta(\rho)+w_d,\qquad
 l_1=\log\rho,\quad l_\beta=\rho^{1-\beta}\ \ (\beta>1),
 \quad
 \beta=1\ \text{or}\ 3-2\kappa_0 ,
$$
respectively. The remainder is exponentially decaying in $C^{2,\alpha}$ on unit slabs. The target there decays at the same rate in $C^{0,\alpha}$. More precisely use the norm of the scalar coefficient plus the supremum of the slab norms multiplied by $e^{\delta\rho}$ and the compact chart norms. Fix $0<\delta<2\pi$. For $v$ this is equivalent to $h_0 v$ tending to a constant with remainder $\rho^{\beta-1}$ times such an exponentially small function. Polynomial factors can always be absorbed by a slight loss of rate in the final asymptotics.

In these spaces the residuals are smooth maps. For instance the corner source in the first equation after multiplication by $J$ is
$$
 e^{2H}\left[y^2 W_x^2+(2W+yW_y)^2\right].
$$
The additional first-derivative coupling in the Maxwell equation is $2\nabla u\cdot\nabla a/h_0$ in the local corner chart. The apparent singularity only requires $u_y/y$, controlled above. The same calculation uses $\rho$ on a gap. At infinity $h_0 l_\beta$ differs from one by a faster exponential for the second operator. In the first equation any powers of $\rho$ and $\log\rho$ from varying the log coefficient of $U$ multiply a product of two exponentially decaying derivatives of $a$. In the second equation $\nabla u$ multiplies $\nabla a/h_0$, which keeps the specified weight. Rod motions can be identified by a smooth periodic change of $z$ agreeing with translations near the ends, independent of $\rho$ close to the axis and the identity far out. Use $h_0$ for the moving rods and identify the scalar coefficient and remainder separately with a cutoff on the end. This also treats variations of $\beta$. Section 3 gives the bounded inverses for (5), proving the local assertion by the implicit function theorem. Raising the regularity first in the $u$ equation and then in the $v$ equation bootstraps both to smoothness. In the second step the radial quotient costs at most two derivatives of the already improved $u$.

## 3. Invertibility on the half-cylinder

We spell out the treatment of the zero mode. Let $T=J L_P$ and solve $Tw=g$ with target as in §2. At infinity $P=\rho^\beta e^s$ with $s$ and its first derivatives exponentially small at any rate below $2\pi$. Use the energy and forcing pairing
$$
 \int P|\nabla w|^2\,d\rho\,dz,\qquad
 \int P J^{-1} g\,w\,d\rho\,dz .
$$
In a corner the energy measure for derivatives becomes $P\,dx\,dy$ by conformality, and $J^{-1}$ exactly cancels the area Jacobian in the forcing pairing. Both expressions are the ordinary local weighted ones in the smooth radial lifts. In particular the finite-chart Poincaré and trace estimates extend to the compact core. To see this directly, control deviations from each patch mean by ordinary Poincaré on its lifted ball or product of balls, and compare neighboring means on a fixed interior overlap of positive measure. Trace at a fixed large cylinder is in a nonsingular chart.

For $\beta>1$ take the gradient-norm completion of functions smooth in the lifted sense and compactly supported at infinity. On the end the trace inequality
$$
 \|w(r,\cdot)\|_{L^2_z}^2\ \leq\
 C\left(\int_r^\infty t^{-\beta}\,dt\right)
 \int_{\rho\geq r}P|\partial_\rho w|^2\,d\rho\,dz
$$
holds by integration out from $r$. This controls the core mean and bounds the forcing functional. For $\beta=1$, first subtract a multiple $c$ of a cutoff log, zero in the core and $\log\rho$ far out. Its $T$ image has integral one against $P/J$ by the period-one flux rule. Take $c=\int (P/J)g$. The remaining forcing has integral zero. Work modulo constants in the finite-energy space with, for example, mean zero on a fixed interior patch for the representative. Local control now comes from the same Poincaré estimate. Outward integration from a fixed circle bounds the $L^2_z$ trace at radius $r$ by $C(1+\sqrt{\log r})$ times the energy norm. This suffices for the exponentially decaying forcing. These estimates also give completeness by local convergence of energy-Cauchy sequences. For $\beta=1$ testing modulo constants loses no equation since the remaining forcing kills constants.

Riesz representation with the negative of the remaining forcing functional solves the weak divergence equation. Invariant tests suffice in each radial lift since arbitrary tests can be averaged over the rotation groups. Thus there is no puncture condition at a rod end. Ordinary local elliptic regularity gives the required $C^{2,\alpha}$ bounds on compact sets and at most polynomial growth in unit slabs at infinity, using the trace bounds. Restore the log if applicable.

On the end the equation can now be written as
$$
 w_{\rho\rho}+\beta\rho^{-1}w_\rho+w_{zz}=G,\qquad
 G=g-\nabla s\cdot\nabla w .
$$
Here $G=O(e^{-\delta\rho})$ in the target norm, by taking a faster rate for $s$. The mean satisfies $(\rho^\beta\bar w')'=\rho^\beta\bar G$. Two integrations give a constant plus the specified $c\,l_\beta$ and an exponentially decaying error with two derivatives. Indeed the tail of $\int_\rho^\infty t^\beta\bar G(t)\,dt$ is $O(\rho^\beta e^{-\delta\rho})$. For $\beta=1$ finite energy of the log-subtracted solution fixes $c$, and the additive constant is set to zero. For $\beta>1$ the constant vanishes by the trace inequality.

For the oscillating part put $L(\rho)=\|w-\bar w\|_{L^2_z}$. Differentiating this norm where positive and integrating by parts in $z$ gives
$$
 L''+\frac\beta\rho L'-(2\pi)^2 L\geq-\|G-\bar G\|_{L^2_z}.
$$
The missing derivative term is nonnegative by Cauchy–Schwarz. On a sufficiently late half-line compare with $C e^{-\delta\rho}+\epsilon e^{\delta\rho}$, using $\delta<2\pi$. The second term dominates at infinity by polynomial growth and is a supersolution there with the same sign as the first. A positive interior maximum of the difference would have $L>0$, where the displayed inequality applies. Let $\epsilon\downarrow0$ and apply interior estimates on slabs to obtain the full decaying $C^{2,\alpha}$ bound on $w-\bar w$.

For uniqueness a homogeneous solution at $\beta=1$ has zero log coefficient by integrating the equation. In both cases integration by parts against the solution gives zero energy, since the outer flux times the value tends to zero. Constants are excluded by the end conditions. This proves bijectivity and hence bounded invertibility. All estimates concern fixed separated rods. No inverse bound uniform down to zero rod length was used.

## 4. Recovering the metric, including the corners

On each gap (2) gives constant $k$. Smooth axes require all these constants to be the same, after which normalize them to zero. On a rod write $U=\log\rho+V$. The equations give $k=\log\rho+2V+c_j+O(\rho^2)$ with $c_j$ constant along it and the remainder smooth even. In particular the surface gravity in these coordinates is $e^{-c_j}$.

Here is a check across the endpoints. In a corner put $D=x^2+y^2$, $K=k-\log(x/\sqrt D)$. For a function $w$, the pullback of $Q(w)$ in (2), with the reflected $z$ chart allowed, is
$$
 D^{-1}\left\{\left[y(w_x^2-w_y^2)+2xw_xw_y\right]dx
 +\left[-x(w_x^2-w_y^2)+2yw_xw_y\right]dy\right\}.
$$
The term $\rho Q(\log x)$ is $d\log(x/\sqrt D)$. After removing it, $dK$ is a closed form $(P_1\,dx+P_2\,dy)/D$ with smooth numerators vanishing through order two. For example the terms linear in $H$ in the first numerator are $2y^2 H_x+2xy H_y$. In the magnetic part $p=x e^{2H}/y$, and the derivatives of $a-b_i=y^2W$ cancel the extra denominator. The parity is odd in the differential's coordinate and even in the other one.

The division by $D$ is smooth in this case. For homogeneous Taylor terms $P_i^{(m)}$ of degree $m\geq3$ the corresponding form is closed by collecting degrees. Its primitive by radial contraction is
$$
 \frac{xP_1^{(m)}+yP_2^{(m)}}{(m-1)D}.
$$
Differentiating and comparing with the form shows $D$ divides the numerator, since $D$ is coprime to $D_x=2x$. Hence the primitive and both coefficients are polynomial. Taylor expansion to arbitrary order gives smooth extension of the original form. Explicitly the remainder after order $m$ divided by $D$ has derivatives of order $j$ bounded by $O((x^2+y^2)^{(m-1-j)/2})$ for $j<m-1$. Thus $K$ is smooth even. The local metric is
$$
 -x^2e^{2H}dt^2+e^{2K-2H}(dx^2+dy^2)+y^2e^{-2H}d\varphi^2 .
$$
At $y=0$ the gap condition gives $K=0$. At $x=0$ one has $K-2H=c_j$. These are exactly the regular polar and Rindler conditions. The magnetic two-form is smooth since $(a-b_i)d\varphi=y^2 W\,d\varphi$ is smooth.

More explicitly, on replacing $t$ by Euclidean time of local period $2\pi e^{c_j}$ the $(x,t_{\rm E})$ coordinates become regular polar coordinates. The even remainder in the ratio of the two polar coefficients is divisible by $x^2$, and similarly in the other plane. This continuation is local to each rod and does not require equal temperatures. Equivalently the doubled spatial slice across $x=0$ is smooth, with vanishing extrinsic curvature and electric field. Its local Lorentzian development agrees with the static exterior by uniqueness, extending the bifurcation surface. The lapse extends oddly, with nonzero normal derivative and the static Killing initial data on both sides. The horizons have spherical cross sections since the azimuthal circles contract at both ends of a rod.

At a balanced end of the half-cylinder, $g_{\rho\rho}\sim C\rho^{2\kappa^2-2\kappa}$, $g_{\varphi\varphi}\sim\rho^{2-2\kappa}$ and $-g_{tt}\sim\rho^{2\kappa}$. The radial proper distance is infinite. The lapse-weighted Maxwell energy per period is $\frac14\int p|\nabla a|^2$ in units $G=1$, by the spatial volume form. The Komar integral of the lapse per period at large radius is $\frac12\int_0^1\rho U_\rho dz\to\kappa/2$. Neither computes the ADM mass of a finite string in flat space.

## 5. Simultaneous balance and phase prescription

Fix the target $0<f<1/2$. Put two rods of half-length $\tau$ at $-d/2,+d/2$ and a third of half-length $M\tau$ at $1/2$ modulo one. Set $a=\epsilon$ on the gap between the pair and $a=0$ on the other two. The fields $U,a$ are even under reflection about zero by local uniqueness. The form (2) is invariant under this reflection, so $k$ is also even. The two outer gaps have the same constant. Normalize it to zero. Write $\mathcal B$ for the inner-gap value of $k$. We must solve
$$
 \mathcal B=0,\qquad a_\infty/\epsilon=f .                            \tag{6}
$$
The second left side extends smoothly across $\epsilon=0$ by the local assertion and $a_\infty=0$ at zero data. In fact (3)–(4) give its value there as
$$
 \frac{d-2\tau}{1-2\tau(2+M)}.                                       \tag{7}
$$

We first solve exactly at zero magnetic data, where the vacuum interaction has an explicit formula. For a rod of half-length $r$, the jump of $k$ from its left gap to its right gap equals twice the difference of the *other* rod potentials at its right and left endpoints. For a derivation, split $U_0$ into this rod's potential and the regular remainder. The self part has equal constants on both sides by reflection. The regular part has no jump. In the cross term of $k_z$ the factor $\rho\partial_\rho U_{\rm self}$ tends to one on the rod and zero outside. The term $\rho\partial_z U_{\rm self}$ is bounded at its ends and tends to zero almost everywhere. Integration along a line just off the axis gives the difference stated above. A second rod of half-length $s$ to the right at center distance $D>r+s$ contributes
$$
 J(D;r,s)=\log\frac{D^2-(r+s)^2}{D^2-(r-s)^2},
$$
from the elementary potential integral. A rod to the left contributes the negative. Thus, writing
$$
 T(d;r,s)=\sum_{j\in\mathbb Z}\operatorname{sgn}(d+j) J(|d+j|;r,s),
$$
the condition for the left member of the pair is
$$
 \mathcal B_0=T(d;\tau,\tau)-T((1-d)/2;\tau,M\tau)=0.                 \tag{8}
$$
Its own translated copies cancel. The sums converge absolutely and locally with derivatives for separated rods.

For $0<x<1/2$ put
$$
 P(x)=\sum_{j\geq0}\left((j+x)^{-2}-(j+1-x)^{-2}\right)>0 .
$$
After dividing (8) by $-4\tau^2$, the result extends smoothly at $\tau=0$ with value $P(d)-M P((1-d)/2)$. This follows by expanding each log, uniformly on compact subsets of the parameter range. Equation (7) tends to $d$. At $\tau=0$ the two equations therefore have the solution
$$
 d=f,\qquad M=P(f)/P((1-f)/2).
$$
The derivative of the first normalized equation with respect to $M$ is $-P((1-f)/2)\ne0$ while the derivative of (7) in $(d,M)$ is $(1,0)$. The finite-dimensional implicit function theorem gives exact neutral parameters for every sufficiently small **positive** $\tau$, with positive gaps, positive $M$ and an invertible Jacobian.

Now fix such a $\tau$. By §§2–3 the two left sides of (6) have smooth extensions in $(\epsilon,d,M)$. Gap values of $k$ are obtained by integrating (2) along curves meeting the axis strictly inside the gaps, where the integrands are regular. At $\epsilon=0$ the Jacobian just proved invertible remains invertible before the fixed nonzero normalization of (8). The implicit function theorem gives $d(\epsilon),M(\epsilon)$ solving (6) exactly for all sufficiently small positive $\epsilon$. This last step retains the nonlinear contribution in (4). Equations (2) and (6) remove all axial conical defects. By (3), $\kappa$ can be made arbitrarily small by first taking $\tau$ small and then choosing $\epsilon$ sufficiently small at that $\tau$.

Finally multiply all lengths by $L$ and the magnetic two-form by $L$, the Einstein–Maxwell scaling of the metric by $L^2$. The three horizon integrals are the jumps of $2\pi L a$ along the axis up to the common orientation. Taking
$$
 L=(e\epsilon)^{-1}
$$
gives magnetic numbers of absolute values $1,1,0$. The local potentials $L(a-b_i)\,d\varphi$ differ by allowed integral gauge transitions on overlaps. A meridian in the chart based at a zero outer gap has limiting phase $\exp(2\pi i e L a_\infty)=\exp(2\pi i f)$. This proves the result.

## 6. What has and has not been tested

The geometry has a nontrivial vacuum potential along the far azimuthal circle while its Maxwell curvature there is exponentially small. The phase persists for arbitrarily long static time. Its magnetic numbers are those of ordinary horizons. The magnetic field and metric solve the bulk equations, including on the regular axis in local gauges. Thus the dispersal of a [source-free pulse](pulse.md) is avoided. Zero net magnetic charge and local force balance do not quantize this asymptotic phase to a half turn.

Two different obstacles stand between this result and W17. There is no endpoint in the periodic problem, and there is no asymptotically flat transverse end. The [finite segment construction](segment.md) treats the separate problem of cutting off the chain while preserving the Einstein constraints and its phase on the initial slice. Also an array of ordinary black holes need not have a rule binding its collective end charge to a tube. The phase can vary with the horizon parameters. No conclusion about a quantized physical superlattice, string-theory states or the electric inequality follows. In particular the result does not use the spectrum of massless nonabelian vectors assumed in the [one-loop calculation](current.md).

## Reproduction and tests of the argument

Run the companion script in the repository's W17 environment.

~~~sh
python3 research/w17/checks/weyl_chain.py
~~~

It evaluates the Ricci tensor and the Maxwell equation, checks the closed quadrature and the flux identity, and changes variables at the corners. The numerical checks solve the neutral starting equations at $f=1/3,1/5,1/7,1/13,1/31$ using log gamma functions, then compare the jumps with direct rod sums with a tail bound. They do not solve the nonlinear PDE numerically. The two implicit function arguments give no explicit allowable upper bound on the magnetic perturbation. Limits of coinciding rods or fixed physical cell period with arbitrarily small lapse exponent would require additional estimates.
