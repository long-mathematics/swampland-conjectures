# A pair of internally wound arms with coincident exterior positions

**29 December 2026.** On a very general Gross–Popescu cover take any of the smooth Kähler ratios allowed by [the conifold calculation](ruling-density.md). The same elliptic family that yields [twisted electric vanishing](translation-vanishing.md) also yields stationary **individual** magnetic arms in the nonlinear five-brane probe model, with the following simultaneous properties.

* Each internal three-manifold is embedded, has homology class of order eight and can feel a prescribed order-eight flat difference by a primitive eighth.
* Two oppositely oriented arms are disjoint in the compactification while occupying the **same** axial line in external three-space. There is no external rotation or external circular current. Projected dissolved charges cancel pointwise in the middle.
* They join to give a single smooth closed spatial five-brane with fixed-size end regions. At fixed flux, winding and tension the projected magnetic end charges contain an open set in both coordinates. A single choice can pair nonintegrally with **every nonzero integral free charge**.

These are initial data for the joined nonlinear classical probe with exterior measurements in the linear bulk theory. We state the assumption on the flat shift of the tensor periods explicitly. A combined stationary solution with gravity and a microscopic quantization of its end charge are open.

## 1. An embedded annulus of rulings

Use the scroll notation $D\xleftarrow{p}\Sigma\xrightarrow{\nu}X$ of [the density calculation](ruling-density.md). The map $\nu$ only identifies the two endpoint sections by a translation through the nontorsion point $\rho\in D$. Write $D=\mathbb R^2/\mathbb Z^2$ in linear coordinates. The map taking a parameter loop to its swept cycle in $X$ induces an isomorphism
$$
              H_1(D,\mathbb Z)/8\ \simeq\ \operatorname{Tor}H_3(X,\mathbb Z)
$$
by [the ruling transgression](ruling-phase.md#3-the-loop-of-rulings). Fix an ordinary flat difference $\chi$ with Bockstein of order eight. Choose a primitive slope $\lambda$ on which the ruling character $\theta_D(\chi)$ is a primitive eighth. There are infinitely many such directions. For example one basis vector has odd numerator and one can add to it any multiple of eight of the other.

Write $\sigma_r$ for the positive two-form of [the metric calculation](ruling-density.md) and $f=\rho_{10}/\sigma_r$. This is a smooth nonconstant function. Choose a point with nonzero differential and choose $\lambda$ as above avoiding the direction in its kernel. Also require that the circle subgroup of slope $\lambda$ not contain $\rho$. At most one unoriented direction is thereby forbidden, since distinct rational circle subgroups intersect in a finite group. Take the straight loop through the chosen point and a small closed annular neighborhood $U$ disjoint from $U+\rho$. Then $\nu$ embeds $p^{-1}U$ into $X$. In particular each loop $\gamma$ parallel to the core in this annulus gives an embedded three-manifold
$$
                       P_\gamma=\nu(p^{-1}\gamma).
$$
It is an oriented sphere bundle over a circle with trivialization available over the full annulus, for example by trivializing the defining complex rank-two bundle. The swept class of each oriented loop has order eight.

## 2. Area control with the winding fixed

Take oriented coordinates $(s,y)$ on $U$ with $s$ of period $2\pi$ along the core and $y=0$ there. Use the core $\gamma_1$ and a disjoint graph $\gamma_2$ at
$$
                  y=\delta+t_1 b_1(s)+t_2 b_2(s) .
$$
Take $\delta>0$ small and $b_i$ smooth nonnegative bump functions near two points with different values of $f$ on the core. All parameters near zero keep the graph strictly above the core and in $U$. For the strip $V$ between them put
$$
               P(V)=\left(\int_V \rho_{10},\int_V\rho_{01}\right).    \tag{1}
$$
Its derivative with respect to $t_i$ is the integral of the vector of densities on the upper graph against $b_i(s)ds$ in these coordinates. The two vectors are independent for small $\delta$ and suitably narrow bumps. In fact the density vector relative to $\sigma_r$ equals
$$
                        \left(f,\frac1{16}-(1+2r)f\right)
$$
and the determinant of two such vectors is $(f_1-f_2)/16$. Thus (1) has open image by the inverse function theorem. One can take a point there avoiding $m P_1+n P_2\in\mathbb Z$ simultaneously for every nonzero integer pair $(m,n)$ by the countable union of lines argument. For a specified vertical charge one could equally prescribe a sufficiently small nonintegral reading within the attained interval.

## 3. Common flux without an external circle

Keep a fixed metric on $X$. Let $g$ be the integrated normal metric of the rulings, so $\int |V_{\rm nor}|^2 J\,ds=\int|\gamma'|_g^2 ds$ in terms of the normal velocity along a parametrized loop and the physical Kähler form $J$. It is positive by immersivity. Choose a common real number $I$ greater than the squares of the two $g$-lengths divided by $2\pi$, uniformly for the small parameter box. Reparametrize both loops with positive speed so that each has this same integral $I$. For example with the normalized arclength angle $\theta$ and length $l$, set
$$
     ds=(1+\epsilon\cos\theta)d\theta,\qquad
              I=\frac{l^2}{2\pi\sqrt{1-\epsilon^2}} .
$$
The parametrizations vary smoothly. The changes from geometric to field angles extend over the annulus, since increasing degree-one circle maps have increasing degree-one interpolations between their lifts.

On each straight arm take $(z,\ell)$ external longitudinal directions at fixed transverse position $x=y_{\rm ext}=0$ and $d\ell=\pm du$ for axial coordinate $u$. Take the entire transverse three-manifold to be $P_{\gamma_i}$, with $s$ its field angle. In [the stationary solution](moving-curves.md#2-a-profile-with-variable-normal-speed) take external radius **zero**, signs $a=1$ and $b_i=+1,-1$ respectively. This is regular because $h=|V_{\rm nor}|$ is everywhere positive by immersivity and the nonzero speed of the loop. The proof of the closed calibration bound there applies directly. In particular
$$
 B_i=\beta_i+b_i c\,dz\wedge d\ell\wedge ds,\qquad
 \beta_i=\frac{h^2}{c}J\wedge ds,\qquad
 E_i=dz\wedge d\ell+b_iJ .                                          \tag{2}
$$
The two skew entries have product $b_i$ and $\int\beta_i=I/c$.

Adopt the period rule that on this spatial brane the class of $B/\mu$ modulo integral periods is the pullback of an ordinary flat background difference $\chi$, with the possible opposite convention absorbed into $\chi$. Here $\mu$ denotes the tensor period unit. This is the shift of an unshifted reference model. In particular we do not infer an absolute choice of self-dual partition function from it. Write $\vartheta$ for a real lift of $\theta_D(\chi)(\lambda)$, choose $N\in\mathbb Z$ with $N+\vartheta>0$, and put
$$
                      c=I/(\mu(N+\vartheta)).
$$
For the unshifted rule simply take $\vartheta=0$. The energy of each arm per unit longitudinal area is $T_5(\mu(N+\vartheta)+2\pi c A_C)$ with $A_C$ the ruling area. This is independent of (1). The external dissolved M2 charges cancel by the opposite axial orientations, and the wrapped charges cancel by the opposite $b_i$, equal $c$ and common curve class. Each arm has no external angular momentum. There is internal momentum around a loop of curves.

## 4. Embedded closure in the product

Use coordinates $(q,s)\in[0,1]\times S^1$ on the strip $V$ adapted to the two parametrizations, with lower and upper loops at $q=0,1$. In the auxiliary $(u,q)$ plane draw a smooth closed stadium. Its straight portions run along $q=0,1$ in opposite directions for $-L/2\le u\le L/2$. Join them outside by fixed smooth turns, monotone in $q$ on the part crossing the strip. Take arclength $\ell$ in this auxiliary plane. Map the brane to
$$
        \left(z,u(\ell),0,0,\nu\big(p^{-1}(q(\ell),s)\big)\right),
$$
with the last entry traversing the entire ruling. The stadium is embedded and the map into $X$ over the annulus is embedded. Thus this is a smooth embedding even at a tip with $u'=0$, since then $q'\ne0$. Repeated exterior positions on opposite arms have disjoint internal images. The spatial manifold is diffeomorphic to $\mathbb R_z\times S^1_\ell\times S^1_s\times S^2$.

Identify the two $\beta_i$ in (2) on $S^1_s\times S^2$ and choose a two-form $\tau$ there with $d\tau=\beta_2-\beta_1$ by equality of integrals. On the stadium use a cutoff $k(\ell)$ equal to zero and one on the two respective legs, and a smooth $b(\ell)$ equal to their signs, constant on straight collars. Set
$$
           B=\beta_1+d(k\tau)+b(\ell)c\,dz\wedge d\ell\wedge ds .
$$
As in [the cap extension](moving-caps.md#2-extension-of-flux-without-membrane-endpoints) this is closed, the last term exact, and the electric law is regular at zero initial embedding velocity. The projection to $X$ factors through the annulus bundle over $(q,s)$, homotopy equivalent to $S^1_s\times S^2$. Its pullback of $\chi$ therefore matches the class of $B/\mu$ on **all** compact periods modulo integers. Equivalently the transverse three-period sees $\vartheta$ and the three-period along $\ell$ times the ruling sphere sees zero. The torsion characteristic class pulls back to zero. The calculation uses ordinary differences of backgrounds and a trivialization in real forms after restriction, with zero local background curvature.

The end energy per unit $z$ is bounded independently of $L$ by compactness of the two fixed smooth turns. The left projected Bianchi charge is exactly (1), up to common orientation, by fiber integration over the strip covered once. The right charge is the negative. This is a change in the projection of the magnetic source itself, without a solenoid contribution to the reading.

At fixed parameters the intrinsic geometry and the ambient normal graph neighborhoods have uniform bounds as $L$ grows. Indeed the two compact internal arm manifolds are disjoint with positive distance, and only repetitions of straight pieces are inserted in the fixed embeddings. [The probe evolution](moving-evolution.md) thus gives a common positive lifetime of the whole closed initial brane and an exactly stationary middle in its local domain of dependence. We do not assume global regularity of the accelerating ends.

## 5. The exterior measurement in the linear theory

Use [the initial bulk prescription](moving-signal.md#2-linear-bulk-data), per unit $z$. The projected charge density of the electric source is zero in the middle. Both terms from the legs are on the same axis and have opposite weights. The corresponding electric spatial current vanishes there even separately. The $dz$ component of the worldvolume electric form is $dz\wedge d\ell$ and a further external spatial one-form pulls back along $d\ell$ or to zero. The projected magnetic source also vanishes there by rank.

On the two turns all these sources have bounded total variation with axial support of bounded length. The projected electric spatial current in the vector sector can have only an axial component. Its initial magnetic field has the form $dF\wedge du$ with $F$ axisymmetric by the decaying Green function. This term has zero pullback to surfaces of revolution about the axis, including spheres and transverse disks. The other magnetic field is that of the Bianchi source, with total left flux $P(V)$. Thus a sphere of growing radius $S\ll L$ about the left tip, missing a patch of transverse radius $r_h=o(S)$ around the piercing line, has projected flux
$$
                     P(V)+O(r_h^2/S^2)
$$
at time zero. For the gradient field this follows by Gauss and distance from both compact sources. The axial current term vanishes on the punctured sphere by the symmetry just proved. This can first be checked with transverse mollification preserving rotations.

For the phase choose a meridian at $u=0$ of radius $R=L^{1/3}$, distinct from the zero external radius of the sources. Fill it on the outside to the left with a cylinder of this radius and a disk at $u=-L$. On the initial slice the projected magnetic flux of the filling is $P(V)+O(R^2/L^2)$ up to sign, since closing with the middle disk captures that charge. Use the same axial-current observation. A fixed closed internal test surface and the positive internal modes incur an error $O_Q(L^3e^{-\varepsilon R})$ by [the Green estimate](moving-signal.md#4-size-of-the-errors). Advance the two reflected halves together along equal-duration timelike paths as in that calculation. Projected electric contributions cancel by rotational and reflection symmetry in the stationary middle comparison, which here has zero projected field. The difference is $O_Q(L^{-2})$ there for times $O(R)$ by the compact end sources and finite propagation. On the measurement strips of area $O(R^2)$ this again costs $O_Q(R^2/L^2)$. The positive-mode comparison is exponential, since all stationary sources lie on the axis and the differences at the distant turns are exponentially suppressed. This last timelike calculation uses the local stationary continuation in the middle, without a claim that the full closed probe remains smooth through these times.

Consequently the effect on a doubled ruling can occur with a **nonzero winding in torsion**, no external revolving current, coincident external axes, fixed cap size, and the ordinary shifted tensor periods in this classical model. The value of the phase can still be changed by a deformation at fixed winding. The combined winding vanishes, and neither quantum persistence nor resistance to annihilation of the two arms has been shown. In particular the result is not a derivation of the physical magnetic group of W17.

The [checks](checks/wound_rulings.py) test the winding choices, separated strips with full-rank derivative, matching by speed, and the field of an axial current.
