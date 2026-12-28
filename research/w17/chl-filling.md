# A spin filling for a fractional CHL circle rotation

**Geometric result.** For the order-five and order-seven K3 mapping tori, a meridian with one quotient turn of the internal circle admits a smooth spin core. The core has nonnegative scalar curvature, positive in its interior up to a flat radial collar, with a smooth square root of scalar curvature. The exterior circle radius must be sufficiently large in this construction. The opening angle can be any fixed $2\pi a$ with $0<a<1/p$. A flat deck class cannot extend over this core. Requiring its extension would exclude precisely the topology used here.

Use $X$ a Ricci-flat K3 with an isometric symplectic automorphism $h$ of prime order $p=5$ or $7$. Let
$$
 B_y=(X\times\mathbb R)/((x,y)\sim(hx,y+2\pi)).
$$
The subscript records the circle coordinate. The continuous translation has period $2\pi p$, since after one turn there is still an action on $X$. The spin lift on $X$ has order $p$, and we take the periodic lift relative to it along $y$. These are the geometric backgrounds of [Chaudhuri and Lowe §§2.4, 2.6](https://arxiv.org/pdf/hep-th/9508144v2#page=5). Their proposed heterotic duality is additional physical input. We use radians in metrics and write $\widehat{dy}=dy/(2\pi)$ for a form of period one.

## 1. What fails if the deck class is preserved

For any smooth compact oriented six-manifold $W$ with boundary $B_y$, the mod-$p$ class of $\widehat{dy}$ cannot extend over $W$. Otherwise its cup product with the first Pontryagin class would extend, whereas
$$
                  \int_{B_y}\widehat{dy}\,p_1=-48
$$
is nonzero modulo $p$. Here the fiber is Poincaré dual to the circle class, and $\int_Xp_1=3\,{\rm sign}(X)=-48$. Compare the K3 bordism test in [McNamara and Vafa §4.2](https://arxiv.org/pdf/1909.10355v2).

On $B_y\times S^1_\phi$ at most a line of the two-dimensional $H^1(-,\mathbb F_p)$ can extend over a compact oriented seven-dimensional filling. Indeed the pairing obtained by cupping two classes with $p_1$ is nonsingular alternating by the same integral. In particular the usual product disk cannot collapse the horizontal $(y,\phi)$ cycle $(1,1)$ while retaining the deck class. Its evaluation on this cycle is one. These are restrictions on particular extensions. They do not prove the nonexistence of magnetic defects.

## 2. Change the filling slope

Use the boundary diffeomorphism
$$
               y=u,\qquad \phi=u+v .
$$
We fill $B_u$ by $W$ and leave $S^1_v$ intact. On an outer collar with $r$ increasing outward, prescribe
$$
 g_X+dr^2+a^2(r+c)^2d\phi^2+Y^2(dy-d\phi)^2 .
 \tag{1}
$$
Thus horizontal transport around a meridian shifts $y$ by $2\pi$, a fraction $1/p$ of a full translation. Relative to the frame in which the exterior compactification is a product, this is the Kaluza–Klein reading. The form $\widehat{dv}$ extends, $\widehat{dy}$ does not extend even mod $p$, and the two statements are compatible with §1.

Start from the orbifold $(X\times D^2)/\mu_p$ with generator $(h,e^{2\pi i/p})$. On the punctured disk let $u$ equal $p$ times the polar angle on the cover. On this orbifold times $S^1_v$ choose the metric
$$
 g_X+dr^2+f(r)^2(du+H(r)dv)^2+Y^2dv^2 .
 \tag{2}
$$
Fix $r_0>0$. Let $f(0)=0$, $f'(0)=1/p$, $f''=-j$ with $j>0$ on $(0,r_0)$, equal to a positive multiple of $r$ near zero, equal to a positive multiple of $\exp(-1/(r_0-r))$ just below $r_0$ and zero beyond. Normalize its integral to $1/p-a$. Then $f'>0$, $f=a(r+c)$ at and above $r_0$, $ac=\int rj(r)\,dr>0$, and $pf$ has the odd smooth polar expansion with unit slope. Take $H=0$ up to $r_0/3$ and $H=1$ from $2r_0/3$ on, with a smooth interpolation. The outer metric is (1). The scalar curvature on the regular locus is
$$
                {\cal R}=2j/f-f^2(H')^2/(2Y^2).
$$
This follows by using the circle $u$ over $dr^2+Y^2dv^2$ or by the curvature formula for the flat two-torus slices. It is positive for $r<r_0$ if $Y$ is large enough, including the smooth limit on the cover at zero. Its square root is smooth at the outer edge by the specified tail.

At a fixed point the symplectic tangent action has weights $(q,-q)$ modulo $p$ with $q$ a unit. A fixed tangent direction would make the derivative the identity and hence the isometry the identity. Thus the singularities on the six-dimensional factor are isolated with links $L^5(p;1,q,-q)$, where $L^5(m;\mathbf w)$ denotes the round sphere in $\mathbb C^3$ divided by the cyclic group with weights $\mathbf w$. They lie in an exact product with $S^1_v$. We replace each of them below.

The disk rotation has an order-$p$ lift given by the negative of the small-angle lift, because the latter has $p$th power $-1$. Use its product with the order-$p$ lift on K3. In the polar frame the $u$ circle is antiperiodic relative to $h$. Give $v$ the bounding spin structure. A $\phi$ circle at fixed $y$ runs along $v$ and is bounding. A $y$ circle at fixed $\phi$ runs along $u-v$ and has two minus signs, so it has the required periodic lift. The frame changes at fixed $r$ in (2) are constant in the two angles and introduce no further sign.

## 3. Round lens boundaries with spin fillings

Permuting coordinates, conjugating individual coordinates and changing the cyclic generator turn each round link isometrically into
$$
                   L^5(m;1,1,r),\qquad m=p,
$$
where $r$ represents one of $\pm q^{-1}$, chosen odd and strictly between zero and $m$. The orientation of a filling can be reversed to match. For odd $m$ the link has a unique spin structure. Indeed the action has a unique order-$m$ spin lift and $H^1(L^5,\mathbb Z/2)=0$.

For odd coprime $m>r>0$ with $r$ odd, form
$$
 (S^5\times D^2)/S^1,\qquad
 t(z_1,z_2,z_3,w)=(tz_1,tz_2,t^rz_3,t^{-m}w).
$$
The boundary is $L^5(m;1,1,r)$ by setting the argument of $w$ to zero. There is at most one singular orbit, at $z_1=z_2=w=0$. Its slice has weights $(1,1,-m)$ modulo $r$. If $r=1$ the quotient is smooth. Otherwise choose the odd representative of $\pm m\bmod r$ between 0 and $r$. This reduces the problem to a strictly smaller odd order. Spin descends on the free part. Adding the radial normal of the sphere to the upstairs tangent bundle gives the restriction of the complex representation with weights $(1,1,r,-m)$. The weights sum to an even integer, so the circle action lifts to spin. Removal of the normal and the oriented vertical tangent gives the spin structure on the quotient. The same local lift works on the orbifold chart.

Take the unit round sphere and a rotationally symmetric disk of nonnegative curvature with a constant circumference near its boundary. One may integrate a smooth decreasing radial slope from one near the center to zero on the boundary collar. The quotient has positive scalar curvature, by the submersion formula for sectional curvature. All product curvatures are nonnegative and the horizontal subspace contains at least four independent pure sphere directions. The boundary collar is a product. To see the metric on it, let $K$ generate the weighted sphere action, let $\eta$ be its round dual and let $D$ be the disk radius in the circle direction there. Minimizing the norm of a lift modulo the orbit direction gives
$$
        g_{\rm rd}-\frac{t\,\eta\otimes\eta}{1+t|K|^2},\qquad
        t=(mD)^{-2}.
$$
This entire path to $t=0$ has positive scalar curvature, by the same quotient argument on the sphere times a circle for $t>0$ and by roundness at zero. It descends to the lens space. Traverse the path in a cylinder with a smooth parameter constant near its ends. Making the cylinder sufficiently long keeps scalar curvature positive since the two derivatives in the length direction are uniformly small. Rescaling gives any desired round boundary radius.

## 4. Turning the local metric into a product near a cut

Here is a direct local neck estimate, to include the finite isotropy action. Use normal polar coordinates $dr^2+g_r$ about a positive-scalar-curvature point of a six-dimensional local cover. The metrics $r^{-2}g_r$ converge smoothly on the unit sphere to the round metric, with error $O(r^2)$. The mean curvature $H_r$ with normal $\partial_r$ equals $5/r+O(r)$, and $R(g_r)=20/r^2+O(1)$. On replacing the radial coordinate by a profile in the metric $dt^2+g_{r(t)}$, the scalar curvature becomes
$$
     (r')^2 R_{\rm old}+(1-(r')^2)R(g_r)-2r'' H_r .
 \tag{3}
$$
This follows by scaling the second fundamental form of each slice by $r'$ in the Gauss formula.

On a sufficiently small ball of radius $R$, set $1-(r')^2=\delta^2\chi(r)/r^2$ with $\chi=1$ up to $R/2$ and zero from $3R/4$ on, increasing $r$ outward. Take $0<\delta\ll R$. In the transition the loss tends uniformly to zero as $\delta\to0$ while $R_{\rm old}$ has a fixed positive minimum. Inside, the new terms in (3) sum to $(10+O(r^2))\delta^2/r^4$. The local profile is $r(t)=\sqrt{\delta^2+t^2}$.

For $0\le t\le\delta/10$ flatten this last profile. Replace $r''$ on this interval by a smooth nonnegative function equal to the old one near the right end, zero near zero, with the same integral and at most $1.2/\delta$. Such a replacement follows by cutting off on a sufficiently short initial interval and returning the lost integral in a fixed interior bump in the scaled coordinate. Integrate back from the unchanged data at $\delta/10$. Then $r'=0$ near zero, $0\le r'<0.1$ and $0.99\delta<r<1.01\delta$. Formula (3) is strictly positive since $20(1-0.1^2)>10\cdot1.2\cdot1.01$. On the resulting product collar the rescaled cross section is $C^2$ close to round. A smooth cutoff interpolation to the round product over unit rescaled length preserves positivity by openness. The construction commutes with the linear action on the normal sphere.

Apply this cut first in the recursive fillings at each smaller singularity and then in the K3 quotient. On quotient collars glue the round spin fillings of §3, using the uniqueness of the boundary spin structure. All modifications are in regions with strict positivity. In (2) they take place with $H=0$, leaving the spectator $v$ exactly a product. This proves the metric and spin assertions for a smooth manifold $W\times S^1_v$ with $\partial W=B_u$.

## 5. Classes at the boundary

Every invariant real cohomology class of degree two on $X$ has a closed representative extending over $W$, with the original invariant form unchanged on the outer collar. Pull the form back over the cover of the disk. In a ball around each singular point choose an invariant primitive by averaging and subtract its differential with a cutoff on the primitive to make the form vanish near the cut. Extend by zero. This can be done linearly on a fixed space of invariant harmonic forms. By the mapping torus exact sequence these restrictions span $H^2(B_u;\mathbb R)$. The image of $H^3(W;\mathbb R)$ on $B_u$ is therefore zero, by the boundary pairing and Poincaré duality. This distinguishes the boundary large gauge transformations studied in [the period calculation](chl-periods.md) from gauge transformations available everywhere on the core.

The [finite checks](checks/chl_filling.py) test the reductions of all weights, the spin and bordism arithmetic, the curvature formula and the neck margin. The construction produces spatial geometry. Whether changing the deck topology is allowed in a microscopic sector of quantum gravity, and whether such a tube can end physically, are separate questions.
