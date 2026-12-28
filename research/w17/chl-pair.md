# Two separate CHL ends with a long smooth core

**Initial-data theorem.** Choose $p=5$ or $7$, the [spin core](chl-filling.md), any fixed $0<a<1/p$, and finitely many shifts from [the relative period calculation](chl-periods.md). After a single sufficiently large choice of compactification scales there are smooth source-free bosonic eleven-dimensional supergravity data with the following properties.

* The eight-dimensional space transverse to two flat spectators is simply connected with one asymptotic $\mathbb R^3\times B_y$ end. Each of two oppositely oriented measuring links bounds its own compact spin region. There is no nonseparating bridge.
* The central tube has fixed transverse size. Its length tends to infinity. On all sufficiently large intermediate scales around either end, removing a fixed-radius core leaves the same exterior KK, four-form and dual periods, up to the opposite orientations. One spatial metric works for the whole finite family.
* The two end caps, including their field profiles, can be kept exactly fixed. The ADM mass per spectator area is a positive constant times the length along the core up to a bounded error. There are no distributional sources.

The theorem uses nonzero gravitational initial velocities. It gives no lifetime, force law for prescribed particles, or identification of quantum states. The distinction is important in view of [the pulse control](pulse.md). The unbounded parameter below is $L$, and all constants may depend on the finite family.

## 1. A positive exterior margin

Use $\xi_1,\xi_2$ for the spectators. First work at a reference scale. With the angular functions of [the separate cap](chl-end.md#2-circle-deformation-of-the-end), put
$$
 h=ds^2+d\theta^2+F(\theta)^2d\phi^2,\quad
 F=\frac{a\sin\theta\cos\theta}{\sqrt\Lambda},\quad
 \Lambda=a^2\sin^2\theta+\cos^2\theta,\qquad 0\le\theta\le\pi/2 .
$$
Initially $s\in\mathbb R$. Let $P=(0,\pi/2)$, a point on the regular axis. Let $G$ be the positive decaying axisymmetric Green function for $-\Delta_h+1/4$ with leading singularity $1/r$ at $P$. Use the smooth even branch at the conical north axis. The density argument of [the handle](chl-handle.md#2-size-estimates) applies since $F/\theta$ and $F/(\pi/2-\theta)$ are smooth even and positive at the respective poles. At the regular pole $G=1/r+D_0+O(r)$ with the usual differentiated bounds in smooth normal coordinates. The constant angular mode is now the ground state, so uniformly with any fixed number of derivatives at large $|s|$,
$$
          G=b_0 e^{-|s|/2}(1+O(e^{-\sigma |s|})),
                      \qquad b_0,\sigma>0 .
$$
The gap is strictly positive by compactness of the angular problem.

Fix a large $T$ and let $S=\log(L b_0^2/T)$. Work on $|s|\le S$, with $L$ sufficiently large compared with $T$. Take $u=\sqrt L G$ up to $|s|=S-3$, interpolating by a fixed smooth cutoff to $\sqrt L b_0 e^{-|s|/2}$ from $S-2$ on. Thus in the last two units $u^2=\rho=L b_0^2 e^{-|s|}$ and $u^4 h=d\rho^2+\rho^2(d\theta^2+F^2d\phi^2)$. Define $g_3=u^4 h$. Where $u=\sqrt L G$ or exactly the leading mode,
$$
 {\cal R}(g_3)=2(-F''/F-1)u^{-4}
                 =6a^2\Lambda^{-2} u^{-4}.
$$
On the transition the relative $C^2$ error in $u$ compared with the leading mode tends to zero. The estimate includes regular polar derivatives by evenness, so the scalar curvature there stays at least $3a^2 u^{-4}$.

For $|s|\le S-2$ take the internal block
$$
                g_X+Y^2(dy-A_C(\theta)d\phi)^2 ,
$$
where $A_C$ is the fixed smooth angular profile, one near the north pole and zero near the south pole. In $S-2<|s|<S-1$ interpolate to the exact outside of the cap. With a cutoff $\chi$ running from zero to one in this interval, use
$$
 \begin{split}
   g_X+\mu^2(dy-A_Kd\phi)^2,\qquad
   A_K&=(1-\chi)A_C+\chi\cos^2\theta/\Lambda,\\
   \mu^2&=Y^2\left(1-\chi\frac{Y^2}{Y^2+u^4\Lambda}\right).
 \end{split} \tag{1}
$$
Set $\chi=0$ before and $\chi=1$ after. These expressions match (3) of [the cap](chl-end.md) for $f=aR$, $R=\rho\sin\theta$, $q=\rho\cos\theta$. The two connection profiles agree to order zero and have derivatives vanishing at the axes. Near zero use $y-\phi$ locally. Thus $d(A_Kd\phi)$ has uniformly bounded $h$ norm, including the $s$ derivatives in the transition. The scalar reduction terms are
$$
        -\tfrac12\mu^2 |d(A_Kd\phi)|_{g_3}^2
                          -2\mu^{-1}\Delta_{g_3}\mu .
$$
Their absolute values are bounded by $C_Y u^{-8}$, since $\mu$ varies only on the conical end strips where $u^2=\rho$ and all the angular coefficients are smooth and even. Increase fixed $T$ until this leaves a uniform positive multiple of $u^{-4}$. The exterior potentials continue to use $A_C$, independently of the metric interpolation.

## 2. A uniform seam along the full tube

Let $\lambda(s)=u(s,0)^2$, $d\tau=\lambda(s)ds$, and use a dot for $d/d\tau$. In a fixed bounded radial collar of the north core put
$$
       R=\lambda\sin\theta,\qquad q=\sqrt{\lambda^2-R^2},\qquad
       w=u(s,\theta)^2/\lambda .
$$
By the Green estimates $\lambda\asymp L e^{-|s|}\gtrsim T$, with all fixed-order $s$ derivatives bounded by constants times $\lambda$. In particular $\dot\lambda$ is bounded and $\ddot\lambda=O(\lambda^{-1})$. The exterior two-dimensional metric is
$$
 g_2=w^2\left[d\tau^2+
   \frac{(dR-R\dot\lambda\,d\tau/\lambda)^2}{1-R^2/\lambda^2}\right].
$$
On the fixed collar, $w=1+O(\lambda^{-2})$ and $g_2=d\tau^2+dR^2+O(\lambda^{-1})$ through two derivatives. These estimates follow by smooth even expansion at $\theta=0$. Take $T$ large enough that $A_C=1$ throughout.

Choose a radial interval extending from a compact subinterval where $j>0$ to slightly beyond $r_0$, with $R=r+c$ as in [the cap](chl-end.md). On this collar the following prescription agrees exactly with §1 when $f=aR$. Replace that linear function by the actual $f(r)$ from the core in the entire expression
$$
 \begin{split}
 g_{\rm col}={}&g_X+g_2+w^2\frac{f^2 q^2}{f^2+q^2}d\phi^2\\
 &+Y^2\left(1-\chi\frac{Y^2}{Y^2+w^2(f^2+q^2)}\right)
           \left(dy-\left(1-\chi\frac{f^2}{f^2+q^2}\right)d\phi\right)^2 .
 \end{split} \tag{2}
$$
The spectators remain flat and are suppressed in this formula. At $|s|\ge S-1$, $w=1$, $\lambda=\rho$, $\dot\lambda^2=1$ and $g_2=dR^2+dq^2$. Thus (2) is the **exact** cap metric there, also in the nonlinear part of the profile.

To verify the scalar sign up to the edge $j=0$, take the difference of the scalar curvatures of (2) for $f$ and for $aR$. Uniformly on the collar this difference is
$$
           2j/f+O(\lambda^{-1})\big(|f-aR|+|f'-a|+|f''|\big).
 \tag{3}
$$
Indeed the coefficient functions can be written smoothly using $q^{-2}$, with positive metric determinant uniformly bounded away from zero in a fixed collar chart. The map from the two-jet of $f$ to the scalar curvature converges with its first jet-variable derivatives, at rate $O(\lambda^{-1})$, to that for $g_X+d\tau^2+dR^2+f^2d\phi^2+Y^2(dy-d\phi)^2$. For this last metric the value is $-2f''/f$. Apply the mean value theorem to the error on the compact convex family of interpolating jets with $f$ bounded below. On the part below $r_0$ all three differences in parentheses are bounded by $Cj$. This follows by integration from $r_0$ using monotonicity of the exponential tail there and positivity on the remaining compact subinterval. Above $r_0$ the differences vanish. This proves (3) with nonnegative right hand side for sufficiently large $T$, in addition to the positive exterior margin.

On the inner compact truncation of $W_\infty$ use the smooth extended $R$ of [the cap](chl-end.md#3-the-link-bounds-and-gauss-law-fixes-a-relative-period), again $q=\sqrt{\lambda^2-R^2}$. On this piece use
$$
   g_{\rm in}=g_W+dq^2+(1-\dot\lambda^2)d\tau^2+q^2dv^2
                 -\frac{(\kappa-q^2dv)^2}{Y^2+|K|^2+q^2}.
 \tag{4}
$$
The possibly negative individual coefficient $1-\dot\lambda^2$ causes no loss of definiteness. The first two longitudinal contributions combine to $d\tau^2+O(\lambda^{-1})$ because $dq=(\lambda\dot\lambda\,d\tau-R\,dR)/q$. The full metric converges through two derivatives on this piece to
$$
        d\tau^2+g_W+2\kappa\,dv+(|K|^2+Y^2)dv^2 .
$$
The last expression is locally the pullback of the product by the flow of $K$ for time $v$, hence has the positive scalar curvature of $g_W$ on the compact inner piece. Smooth convergence follows by combining the $dv^2$ coefficients before expanding in $q^{-2}$. On a fixed overlap with $j>0$, the limit agrees with that of (2) since $y=u_{\rm ang}$ and $\phi=u_{\rm ang}+v$, writing $u_{\rm ang}$ for the angular coordinate of $W$ to distinguish it from the conformal factor. Interpolating the two metrics by a fixed smooth radial cutoff on this overlap preserves strict positivity. At $|s|\ge S-1$ both prescriptions are the same exact metric (1) of the cap. Consequently one can attach a copy of $V_T$ at each boundary with no derivative mismatch.

## 3. Topology, charges and constraints

Before taking out the asymptotic locus the transverse eight-manifold is a double of $V_T$ with a lengthened collar. The collar identifications are the ones used in §§1–2 at both ends. Its central link is $Z=\partial V_T$. Remove the copy of $B_y$ at $P$ to obtain one transverse asymptotic region. Each $s\ne0$ section separates, bounding a compact side containing just one cap. Both copies of $V_T$ are simply connected by [the cap argument](chl-end.md#1-an-equivariant-version-of-the-six-dimensional-filling), and their common boundary is connected. The double is simply connected by van Kampen. Deleting a closed codimension-three submanifold preserves this fact by transversality of disks.

The spin structure is the double spin structure with the periodic CHL lift at infinity. The tangent bundle of the double is stably the restriction from $V_T\times[-1,1]$ after rounding. The latter tangent bundle is stably pulled back from $W_\infty$ since $V_T$ is a full-dimensional region of $W_\infty\times\mathbb R^2$. On a compact truncation of $W_\infty$ the spin class $p_1/2$ is even, by doubling the truncation and applying the [Wu argument](chl-periods.md#2-a-large-gauge-transformation-at-infinity) in dimension six. Thus the exact four-forms below meet the cohomological spin shift. This is not a check of all differential or quantum constraints.

Use (5) of [the cap](chl-end.md#3-the-link-bounds-and-gauss-law-fixes-a-relative-period) on both ends. On the cylinder take the [relative potentials](chl-periods.md#2-a-large-gauge-transformation-at-infinity) with $A=A_C$. They are independent of the seam position on its collar and agree on open strips with the cap expressions. In particular in the central core $c_b=\widehat{dv}\wedge\widetilde b$, with zero field strengths. The globally defined $c_b$ gives the exact $F_b=dc_b$ and $G_{7,b}=-c_b\wedge F_b/2$. The exterior asymptotic $c_b=-\widehat{dy}\wedge b$ is a large gauge shift, so the asymptotic vacuum value is common. The Bianchi, Gauss and momentum sources obey the identities of the cap. On sections with $0<|s|\le S-2$ the metric circle and three-form have the same angular profile $A_C$. A meridian at fixed $R$ outside the seam is in its unit plateau. The opposite oriented readings follow exactly as in [the period computation](chl-periods.md#3-the-secondary-period). Near each end one may choose $1\ll |s|\le S-3$ with $T\ll L e^{-|s|}\ll L$. These sections have intermediate transverse scales and the whole angular flux lies outside the fixed core.

To impose the scalar constraint, first compare curvature and field energies at the reference scale. On the exterior the scalar curvature is at least $c_0 u^{-4}$ with $c_0>0$, and both squared form norms are at most $C u^{-8}$ there. These bounds are independent of $L$ since $Y$ and all angular profiles are fixed and $\mu$ stays bounded below. There are no field strengths on the north seam or the interior of the central core. On the two compact ends the scalar curvature has a positive minimum and the form norms are bounded independently of $L$. Thus one constant rescaling by $H^2$ of the full spatial metric, with $H$ sufficiently large, makes $\mathcal R>\mathcal E_b$ pointwise for every member of the family. The two squared form norms acquire factors $H^{-8}$ and $H^{-14}$, while curvature acquires $H^{-2}$. Use the same forms in integral units. In orthonormal flat spectator covectors $e^1,e^2$ use
$$
     {\cal K}_b=\sqrt{({\cal R}-{\cal E}_b)/2}
                    \left((e^1)^2-(e^2)^2\right).
$$
As in [the handle constraints](chl-handle.md#4-the-remaining-constraints), this is smooth, trace free and divergence free. It solves the scalar constraint and has vanishing momentum source. It decays as inverse radius squared at infinity. The scale $H$ is fixed before sending $L$ to infinity. The endpoint geometry and fields up to the gluing section are then independent of $L$.

## 4. Length and mass

For a line at fixed point of the compact inner part and fixed $v$, the squared length element in (4) is $(1+\dot\lambda^2 R^2/q^2)d\tau^2$. Its length over the cylinder satisfies
$$
     {\mathfrak l}=H L C_G+O(1),\qquad
     C_G=\int_{\mathbb R}G(s,0)^2ds>0 .
$$
The correction to $H\int\lambda\,ds$ is bounded by a constant times $\int_{-S}^S\lambda^{-1}ds=O(1/T)$. The omitted tails of the full Green integral and the fixed-width interpolation strips cost $O(T)$, a fixed constant. Thus the bounded remainder is with respect to an actual length on the core.

Near the asymptotic pole the conformal factor is exactly $\sqrt L G$. Inversion as in [the mass computation](chl-handle.md#5-a-positive-coefficient-for-a-large-deficit) gives
$$
         {\cal M}=2H L D_0=\frac{2D_0}{C_G}{\mathfrak l}+O(1).
$$
Here $\mathcal M$ is the six-dimensional Newton constant times ADM mass per physical spectator area. In normal coordinates the reference metric errors of order $r^2$ at $P$ do not contribute to the mass. For strict positivity use the same strip argument with $\zeta=s+i(\pi/2-\theta)$, $z+i\rho_*=-\coth\zeta$. This time the interval is $(-1,1)$, the function $\alpha$ is $\log(\sqrt\Lambda/a)$ and the regular three-dimensional scalar curvature of $G^4h$ is positive. With $U=\log(\rho_*/(G^2 F))$ the formula becomes
$$
  2D_0=\tfrac12\log(1/a)+\frac1{8\pi}\int|\nabla U|^2dV
        +\frac1{16\pi}\int {\cal R}(G^4h)e^{2\alpha-2U}dV .
$$
At the two missing points $U=(1-1/2)\log d+O(1)$ where $d$ is the Euclidean distance to the point, with gradients $O(1/d)$ as in the handle argument. The curvature integrand is $O(d^{-2})$ there and $O(|z+i\rho_*|^{-4})$ at infinity. Thus all terms are integrable and $2D_0\ge\tfrac12\log(1/a)>0$.

The [checks](checks/chl_pair.py) test the radial overlap, all collar identities, the mass map and the scaling estimates. Even with disjoint fixed ends, linear ADM cost for this family does not establish a lower bound among other initial data or prove that a tube persists in time. Whether an allowed probe reads the quantum phase and whether the configuration belongs to the target vacuum are essential independent questions.
