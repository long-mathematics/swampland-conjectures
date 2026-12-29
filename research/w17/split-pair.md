# Two smooth magnetic ends with the selected meridian

**Eleven-dimensional constraint data, 29 December 2026.** Fix the smooth threefold $N$, the calibrated spheres and their oriented cap $C$ from [the nodal calculation](split-spheres.md). Fix a sufficiently small finite surgery radius $\epsilon$ outside the exceptional set in [the magnetic energy calculation](split-surgery.md#4-one-finite-width-for-all-the-indicated-charges). Use period units for the spatial four-form. Denote the selected meridian by $h=h_\epsilon$.

There are smooth source-free initial data of the two-derivative bosonic theory with one flat spatial spectator $\xi$ and the following properties.

* The nine-dimensional transverse space has one asymptotic $\mathbb R^3\times N$ end. The two magnetic end regions are compact. Away from a tube of bounded width the internal space is the same $N$. Each end has measuring links with a disk removed in the external two-sphere. The signed exterior fluxes on these surfaces times any integral two-cycle $Q$ are $\mp h(Q)$. For $D_1\cdot Q\notin4\mathbb Z$ they are nonintegral.
* The middle segment has fixed transverse geometry and can have arbitrarily large length. Its field agrees with the cross-section energy prescription, allowing a collar adjustment of arbitrarily small energy cost which keeps the same relative class. The asymptotic moduli are fixed while the length tends to infinity. The geometrized ADM energy per spectator length grows linearly, up to bounded error.
* A timelike comparison of two paths in the exterior of the middle, multiplied by $Q$, gives $h(Q)$ modulo one with the orientation of the positive meridian. The measurement can be made in a domain of dependence avoiding the initial core. We use field-strength holonomy in the classical period convention, without an assertion about quantum membrane phases.

In the small-radius comparison $-h$ tends to $-D_1/4$. The radius is held fixed in the length experiment. The shift in four-form quantization is integral on the constructed spin space. There are no singular brane currents or prescribed interior walls. The velocity of the metric is an important freedom in this construction.

**Evolution warning.** The product join in this construction has nonzero null shear at zero expansion. The [focusing calculation](split-focus.md) proves null incompleteness in both time directions. This limits what can be inferred from a smooth initial slice and an exterior probe.

## 1. A three-dimensional exterior with a regular axis

We give details of the adaptation of [the two CHL caps](chl-pair.md) because here the axis is an ordinary rotation axis with an untwisted internal space. All spatial metrics are initially in reference units. Choose $0<a<1/3$. On $\mathbb R_z$ times a two-sphere with one conical pole use
$$
 \begin{aligned}
    h_3&=dz^2+d\theta^2+F(\theta)^2d\phi^2,\qquad
    0\le\theta\le\pi/2,\quad \phi\sim\phi+2\pi,\\
    \Lambda&=a^2\sin^2\theta+\cos^2\theta,\qquad
    F=a\sin\theta\cos\theta/\sqrt\Lambda .
 \end{aligned}
$$
Let $P=(0,\pi/2)$ be on the regular axis. Take the decaying rotational Green function $G$ of $-\Delta_{h_3}+1/4$ with leading term inverse distance at $P$. At $\theta=0$ use the smooth even branch. As in [the cylinder argument](chl-handle.md#2-size-estimates), this scalar problem for invariant functions is smooth in regular polar charts with a positive smooth density ratio. At either large end
$$
        G=b_0 e^{-|z|/2}\big(1+O(e^{-\delta |z|})\big),
         \qquad b_0,\delta>0 ,
$$
with differentiated estimates by the positive gap above the constant angular mode. Write $G=1/d+D_0+O(d)$ at $P$, where $d$ is normal-coordinate distance.

Fix large $T$ and take $S=\log(L b_0^2/T)$ as $L\to\infty$. On $|z|\le S$ use $g_3=u^4h_3$ where $u=\sqrt L G$ up to $|z|=S-3$ and $u=\sqrt L b_0 e^{-|z|/2}$ from $S-2$ on, interpolated over the unit strips. The scalar curvature is
$$
         {\cal R}(g_3)=2(-F''/F-1)u^{-4}=6a^2\Lambda^{-2}u^{-4}
$$
outside the strips and at least $3a^2u^{-4}$ on them for large $L$. This follows by the conformal scalar formula and the relative $C^2$ error in the leading mode. Near either end put $\rho=u^2$, $R=\rho\sin\theta$, $q=\rho\cos\theta$. The metric there is exactly
$$
       dR^2+dq^2+\frac{a^2R^2 q^2}{a^2R^2+q^2}d\phi^2 .               \tag{1}
$$

Choose a smooth radial function $f$ with $f(0)=0$, $f'(0)=1$, $f''=-j$, $j>0$ on $(0,r_0)$, $f=a(r+c)$ for $r\ge r_0$. Use an odd analytic profile near zero with $j/f$ positive there and an exponentially flat decreasing tail for $j$ at $r_0$. One obtains this by taking $j$ positive linear near zero with total integral $1-a$. Then $c>0$. At each end, change (1) by setting $R=r+c$ on the outer collar and replacing $aR$ everywhere by $f(r)$ in the angular coefficient. Continue by
$$
              dr^2+dq^2+\frac{f^2 q^2}{f^2+q^2}d\phi^2,\qquad r,q\ge0. \tag{2}
$$
One can extend $R$ smoothly to the inner interval, increasing from zero and equal to $r+c$ on the overlap, to define the cut $\sqrt{R^2+q^2}=T$. The continuation inside this cut is a ball after smoothing the common tip of the two axes. Indeed the orbit space is a quadrant with the same circle collapsing on both sides. The scalar curvature off the tip is
$$
              \frac{2j q^2}{f(f^2+q^2)}
                       +6\frac{q^2(f')^2+f^2}{(f^2+q^2)^2}>0          \tag{3}
$$
by $-2$ times the flat Laplacian of the circle radius divided by that radius. The axes away from the tip are smooth by oddness in the collapsing radius.

Close to the tip change $f$ to $r$ with a cutoff in $\sqrt{r^2+q^2}$, equal to the new choice in a smaller ball. On the transition annulus of scale $\delta_0$ the scaled metric differs from the one with $f=r$ by $O(\delta_0^2)$ through two derivatives, also in smooth axis charts, since $f/r=1+O(r^2)$ is smooth even. The model has scalar $6/(r^2+q^2)$. Thus the change preserves positivity for small fixed $\delta_0$. The model is the round cone $d\rho'^2+(\rho'/2)^2 g_{S^2}$, using twice the angle in the quadrant. Replace its vertex by a smooth radial metric $dt^2+b(t)^2g_{S^2}$ with $b$ initially a scaled sine, concave, and derivative decreasing to $1/2$ then constant. Such a function follows by prescribing the nonnegative $-b''$ with integral $1/2$. Match on the linear part by a translation of the radial variable. The curvature $2(1-b'^2)/b^2-4b''/b$ stays strictly positive. This fills the tip equivariantly.

## 2. An exact long product for the surgery

Write $\lambda(z)=u(z,0)^2$, $d\tau=\lambda dz$, $w=u^2/\lambda$. On the bounded north collar $R=\lambda\sin\theta$ let $q=(\lambda^2-R^2)^{1/2}$. The first two metric terms there are
$$
        g_2=w^2\left(d\tau^2+
             \frac{(dR-R\dot\lambda\,d\tau/\lambda)^2}{1-R^2/\lambda^2}\right)
$$
where dot means $d/d\tau$. The angular coefficient is $w^2(aR)^2q^2/((aR)^2+q^2)$. In the latter expression replace $aR$ by $f(r)$ as above and use $R=r+c$ on this collar. This agrees with (2) in the exact end region. It also preserves positivity. Indeed $w=1+O(\lambda^{-2})$, $\dot\lambda=O(1)$, $\ddot\lambda=O(\lambda^{-1})$, and $g_2$ is within $O(\lambda^{-1})$ of the flat product in fixed $C^2$ norms. The curvature change from altering $aR$ is
$$
       2j/f + O(\lambda^{-1})
                  \big(|f-aR|+|f'-a|+|f''|\big) .
$$
This is the smooth two-jet comparison of [the earlier collar calculation](chl-pair.md#2-a-uniform-seam-along-the-full-tube), here with no other varying circle. The three differences are bounded by $Cj$ below $r_0$ on the collar by integration from the exponentially flat tail. Use $\lambda\gtrsim T$.

Inside a smaller collar with $j>0$ pass by a fixed radial cutoff to
$$
                         d\tau^2+dr^2+f(r)^2d\phi^2 .                 \tag{4}
$$
Continue this to the axis in the central region. Near $|z|=S$ instead continue to (2), with $q=\sqrt{\lambda^2-R(r)^2}$, using the smooth inner extension of $R$ that is linear near zero. For clarity one may first continue the collar formula to the inside by interpolating to $dr^2+dq^2+(1-\dot\lambda^2)d\tau^2+f^2 q^2/(f^2+q^2)d\phi^2$ within $j>0$. This last formula agrees exactly with (2) on the end strips. Both formulas on the overlap are $O(T^{-1})$ close through two derivatives to (4), since $dq=(\lambda\dot\lambda\,d\tau-R\,dR)/q$. Then use a longitudinal cutoff in $S-2<|z|<S-1$ on the inside to switch from (4) to that continuation, with the radial interpolation to the outer collar retained. These interpolations take place where the product has a uniform positive curvature margin. The resulting metric is positive in scalar curvature and exactly (4) on a fixed disk for $|z|\le S-2$. The ends outside $|z|=S-2$ are fixed up to translation in $\tau$.

Denote the resulting three-manifold by $Y_L$. Before removing $P$ the two ball closures and the intervening sphere cylinder give a three-sphere. Thus $Y_L$ has one asymptotically Euclidean end and a long regular axis segment. Take its product with $N$. Outside a fixed radial collar the old exterior $u^4h_3$ is untouched.

## 3. A global replacement with the correct spin shift

Use the fixed disk of (4) for [the cross-section construction](split-surgery.md). In the product of the axis segment with $N$ take $W$ to be the interval times $C$, rounding its corners. Its ends are in the exact product region at fixed longitudinal distances from the ends of that region. Choose those distances large enough to allow the fixed transition collars below. The boundary $M=\partial W$ is the double of $C$ with the long cylinder on the 60 spheres. It is connected. Work in $Y=Y_L\times N$. Let $F_W$ be the rank-four normal bundle of $W$ in $Y$, including the two rotation directions.

Perform [the same replacement](split-surgery.md#1-replacement-and-metric) on the whole closed codimension-five submanifold $M$, using $S(\mathbb R\oplus F_W)\to W$. The line at the seam is the inward normal to $M$ in $W$. This leaves a complete nine-manifold $\widetilde Y$ with just the original asymptotic end. All operations are equivariant under the external $O(2)$. The bent metric, product connection collar and new sphere bundle can be chosen real products with the longitudinal line throughout the long straight middle, since all their inputs are products there. Their cross-section is precisely $\Sigma_\epsilon$. On the end pieces the positive curvature estimates are uniform, since only a pair of fixed compact geometries are involved. In choosing $\epsilon$ we impose the resulting upper bound as well. The longitudinally repeated geometry is fixed once chosen. Outside the replacement the original conical exterior remains unchanged.

Here the normal bundle need not be trivial and $C$ itself need not be spin. The whole space has a stable tangent identification
$$
                  T\widetilde Y\oplus\mathbb R
                           \simeq p^*(TY\oplus\mathbb R)             \tag{5}
$$
for a map $p$ homotopic to the identity inclusion on the unmodified exterior. To see this, form the trace from $Y\times[0,1]$ by attaching the disk bundle of $\mathbb R\oplus F_W$ over $W$ along its part over $M$ at the top. Its other boundary, after rounding, is the new space. Retract the handle to $W$ for the map to $Y$, interpolating on the attaching collar to evaluation in the original tubular neighborhood. There is no extension obstruction since the evaluation contracts along the disk fibers to $M$. On the handle the tangent bundle is pulled back from $TW\oplus\mathbb R\oplus F_W$, which is $TY|_W$ plus a line. On the attaching disks compare at their centers by radial contraction. The only interchange in this identification is between the inward direction of $W$ and the extra trace line. Choosing the sign on that extra line makes the comparison a quarter rotation of a trivial two-plane, homotopic to the identity. Thus the bundle identifications glue up to homotopy, giving (5) on the new boundary.

The original space is spin. Its $w_4$ is zero, since it is pulled back from a closed spin six-manifold where $w_4$ is the fourth Wu class, zero by instability on degree two and Poincaré duality. Consequently the constructed space is spin with $w_4=0$. Its integral spin class $p_1/2$ reduces to $w_4$ and is therefore twice an integral class. This also holds after adding the flat spectator and a time line. Ordinary integral four-form periods meet [Witten's shifted condition (1.2)](https://arxiv.org/pdf/hep-th/9609122v2). This is the cohomological test, without any choice of a quantum refinement.

## 4. The extension of the magnetic field

As in the cross-section, make a closed oriented five-manifold $\widetilde W$ out of the truncated $W$ and the pole section on the inserted side. Use radial straightening along $M$, commuting with the rotation and agreeing with the cross-section choices in the middle. Take a compactly supported Thom form $G_0$ about $\widetilde W$, product along the long segment and equal there to $G_P$ of [the magnetic class](split-surgery.md#2-the-magnetic-class-and-its-free-meridian). Choose the orientation consistently by the cross-section. Average with the determinant character of $O(2)$, preserving this class. The form is now rotation invariant and reflection odd. Use a small enough tubular support that it lies strictly inside the core, with no support near the outer disk wall. Its class is integral, with unit flux on each inserted fiber up to orientation.

Choose a closed representative $H$ of $h$ on $N$. Let $A(\theta)$ be smooth, one near the north axis, zero near the south axis and decreasing on an intervening band. Use the one-form
$$
             b=\chi_{\rm ax}(r) A(\theta)\,d\phi/(2\pi)
$$
with $\chi_{\rm ax}$ zero in a fixed neighborhood of the replacement and one before the disk wall. This cutoff transitions entirely inside the exact product disk. Interpret $A$ as one on the core and $\chi_{\rm ax}$ as one outside the disk in the exterior. For $T$ large the two plateaus overlap. Cut $b$ off to zero longitudinally in a fixed end strip beyond the segment of interest and before the ball closures. All terms vanish near the axes where the angle is singular. The expression $b\wedge H$ extends by zero through the new part, without requiring a projection from the latter to $N$. Start with
$$
                      G_{\rm ref}=G_0+d(b\wedge H).                 \tag{6}
$$

On the central disk cross-section this form and the [collar-adjusted minimizer](split-surgery.md#5-smooth-gluing-and-the-field-square-constraint) vanish near the wall, have the same absolute class and have meridian $h$. Their difference has a compactly supported primitive. Indeed first take any primitive, then average to the reflection-odd rotation-invariant part. Its boundary class on $S^1\times N$ has no $H^3(N)$ part by oddness, and its other part is zero by equality of meridians. It is therefore exact on the boundary collar. Subtract an exact form supported near the collar to make the primitive vanish there. Denote the result, with sign chosen to pass from (6) to the adjusted minimizer, by $B$. Add $d(\chi_{\rm mid} B)$ to (6), with the axial cutoff equal to one on the long middle and tapering over fixed lengths before the product terminates. Extend by zero where the product primitive is no longer used. This gives a smooth global $G_4$.

All additions are exact and preserve the two symmetries. In particular
$$
           dG_4=0,\qquad G_4\wedge G_4=0,\qquad [G_4]\ {\rm integral}.
                                                                         \tag{7}
$$
The square vanishes by the one-dimensional reflected direction at each free orbit, as in the cross-section argument. In the unchanged exterior outside the north disk, away from the end cutoffs, the field is exactly
$$
                     A'(\theta)d\theta\wedge\frac{d\phi}{2\pi}
                                              \wedge H.              \tag{8}
$$
We can take a measuring link at any fixed nonzero $z$ in the long product range. On one side it bounds a compact region containing the corresponding end. Its portion outside the north disk is an ordinary punctured sphere times $N$. Its inner circle can be at fixed bounded radius beyond the field on the core and within $A=1$. Integrating (8) there against $Q$ gives $-h(Q)$ for increasing $\theta$ and positive meridian orientation, reversed on the opposite link. For a hierarchy of intermediate sizes take $1\ll|z|\ll S$ with $L e^{-|z|}$ large. The cap geometries and transition strips at the two ends stay bounded. The exterior field has support only on the angular band of each such link.

The assumption of an energy prescription has a direct control. Choose any other fixed $h'$ in (6) and omit the correction to the minimizing representative or adapt it to any form with that relative lift. The same topology allows these other readings. In particular a zero exterior reading is possible. Equation (7) alone does not select $h$.

## 5. The constraints with one spectator and the ADM energy

Use the conventions of [Gabella et al., (2.1)–(2.2)](https://arxiv.org/pdf/1207.3082v2#page=5) with $q_0=(2\pi\ell_{\rm P})^3$. The physical magnetic form is $q_0 G_4$. Set the electric field to zero. The Bianchi and Gauss constraints follow from (7), and the matter momentum is zero. In the scalar constraint the source is
$$
                          {\cal E}=\tfrac12 q_0^2 |G_4|^2
$$
in the form norm including the factorial, as in [the eleven-dimensional normalization](chl-handle.md#1-the-exterior-seed).

Give the whole spatial metric, including the flat spectator, a single large fixed rescaling of lengths by $H_0$. We can ensure $\mathcal E<\mathcal R$ throughout the finite spatial region, uniformly in $L$. On the product core, the compact ends and the fixed collars this follows from positive scalar margins, bounded fields and scaling as $H_0^{-8}$ against $H_0^{-2}$. On the outer part where only (8) can contribute the reference squared field is $O(u^{-8})$, whereas the scalar lower bound is of order $u^{-4}$, with $u^2\gtrsim T$. The field vanishes near the asymptotic pole. The choice of scale may depend on the fixed radius, the cap, the adjusted representative and the polarization. It can be common to any finite set of the controls of §4.

Let $e$ be the parallel unit covector along the spectator, and $g_\perp$ the scaled transverse metric. Choose the covariant second fundamental form
$$
          K=k(g_\perp-8 e^2),\qquad
          k=\sqrt{({\cal R}-{\cal E})/72}.
$$
The trace is $k$ and $K-({\rm tr}K)g=-9k e^2$ is divergence free by spectator invariance. The norm squared is $73k^2$. Therefore the momentum constraint holds and
$$
                  {\cal R}+({\rm tr}K)^2-|K|^2={\cal E}.
$$
The extrinsic curvature is smooth and decays as inverse external radius squared at infinity. In particular it need not be zero in the empty exterior. It gives no ADM spatial momentum because the asymptotic radial normal is orthogonal to $e$.

In the exact middle the metric on an axial line is $H_0^2d\tau^2$. The length between the two fixed transition regions is
$$
        {\mathfrak l}=H_0 L\int_\mathbb R G(z,0)^2\,dz+O(1).
$$
Indeed each omitted tail costs $O(T)$ before the fixed rescaling. This is a length along the core. Near $P$ the metric is unchanged by the construction, so the same inversion and regular Green coefficient as in [the mass calculation](chl-pair.md#4-length-and-mass) give
$$
                  G_5\,E_{\rm ADM}/{\rm spectator\ length}
                      =2H_0 L D_0 .
$$
Here $G_5$ uses the physical internal volume. For positivity, with $\zeta=z+i(\pi/2-\theta)$, use the same map $x+i\rho_*=-\coth\zeta$ to the axisymmetric half-plane as in that calculation. The angular metric and $G$ are identical, so its estimate $2D_0\ge\tfrac12\log(1/a)>0$ applies. The energy comparison describes a family of initial conditions. The controls with different fixed meridians can have the same metric and ADM energy, compensating by $K$. It does not give a minimum ADM energy theorem.

## 6. A timelike product test in the central vacuum region

Consider a positive meridian near $z=0$ in the annulus outside the entire core where $A=1$. To evaluate the classical three-form period on the meridian times $Q$, move the circle on the annulus to a nearby nonzero $z$ to avoid $P$ in the spanning surface. Span on the **south** side, with orientation opposite to the increasing-$\theta$ orientation in §4. By (8) the period is $h(Q)$ modulo one. The product bounds in the exterior, so no additional flat shift changes this result.

We explain why a time comparison gives the same answer. The [two-chord argument](chl-probe.md) needs one modification. The internal metric here has nonzero initial velocity, because $K$ acts on it by $k$. In the empty region its coefficient is independent of the point of $N$. Develop the angle $\psi=a\phi$ about the north axis and for the moment give $\psi$ period $2\pi$. There is a smooth extension of the empty-region initial data over an auxiliary axis using $F/a$ and the even Green function. We require this extension only near $z=\theta=0$.

Use external length unit $H_0 L$, rescale $\xi$ accordingly, and temporarily use fixed unit internal lengths in the auxiliary problem. The dimensionless external metric on the initial slice is
$$
      d\bar\xi^2+G^4\big(dz^2+d\theta^2+(F/a)^2d\psi^2\big).
$$
The dimensionless eigenvalues of the second fundamental form in external and internal directions are obtained by multiplying the physical ones by $H_0 L$. In particular the common transverse eigenvalue is $\sqrt{6a^2/\Lambda^2}/(\sqrt{72}G^2)$. These are smooth data independent of $L$ satisfying the vacuum constraints, since an internal Ricci-flat metric has zero scalar curvature at any constant scale.

Their local vacuum evolution can be taken of the form
$$
                         g_{\rm ext}+v^2 g_N
$$
where the five-dimensional exterior is Lorentzian and $v$ is an external scalar. In fact the equations are $\operatorname{Ric}_{\rm ext}=6v^{-1}\nabla^2 v$ and $v\Box v+5|dv|^2=0$. The rescaled metric $v^4 g_{\rm ext}$ obeys the five-dimensional Einstein equation with a massless scalar proportional to $\log v$, as follows by the conformal Ricci formula. This gives the local wave-coordinate Cauchy problem, with uniqueness and domain of dependence as in [Choquet-Bruhat §§4, 7](https://arxiv.org/pdf/1410.3490v1). One can also first evolve with a flat six-torus in place of $N$. Translations, sign changes and permutations force precisely this warped form, and the warped Ricci equations allow the replacement by any fixed Ricci-flat $g_N$. Crucially the equations allow independent constant length rescalings of the external and internal metrics. Restore $H_0 L$ and $H_0$, respectively. Thus we have a common local vacuum development on a fixed dimensionless slab. The zero four-form is consistent there and is fixed by local uniqueness for the form equations. The angular identification can be restored on the unwrapped punctured region.

In local developed coordinates $X=G(0,0)^2\theta(\cos\psi,\sin\psi)$ and $Z_0=G(0,0)^2 z$ use external Gaussian time. Take dimensionless initial radius $\delta=L^{-1/2}$ and a receiver at the opposite value of $\phi$ at time $\eta\delta$, with
$$
                         2\sin(\pi a/2)<\eta<1.
$$
Both events have $Z_0=0$ and the same spectator coordinate and transverse radius. The two image chords are timelike in the flat comparison. Smooth local convergence after zooming by $\delta$ and the nonsingular flat endpoint map give two external timelike geodesics by the implicit function theorem. They have equal proper time by reflection. Their comparison loop winds once, and the backward cone stays at radius at least $\delta(1-(1+O(\delta))\eta)$ down to the initial slice. Internal motion cannot enlarge this cone by the warped product formula. The initial core has dimensionless radius $O(1/L)$ here. Thus the comparison is made entirely in the common vacuum development. Its physical size and duration grow on the order of $H_0\sqrt L$.

Take the product of the two paths with a fixed representative of $Q$, using a sum of chains if needed. Sliding their difference down to the initial slice and to the meridian costs zero four-form flux. The period computed above is therefore the phase in turns for a probe coupling only by this field-strength holonomy. This does not prove the existence of a coherent quantum probe of every degree or access from infinity.

## 7. What this tests

At fixed finite width, all charges with photon degree outside $4\mathbb Z$ are detected by this one family of classical data. The inner magnetic class closes through the new sphere bundle. Both end regions remain bounded while the exterior flux is read at unbounded scales. These statements use a chosen magnetic-energy prescription on a given section. They do not establish dynamical selection in a quantum vacuum, a static or metastable solution of the coupled equations, a lower bound under all dressings, or persistence under a six-dimensional decompactification. In particular the [volume barrier](split-barrier.md) is for a separate five-brane volume model. It cannot simply be assigned to the present smooth gravitational data.

The [surgery checks](checks/split_surgery.py) test the bending signs, norm powers, field square and a finite projection model. The [pair checks](checks/split_pair.py) test the scalar identities, stable rotation, one-spectator constraints and link orientations.
