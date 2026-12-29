# Necessary flow and disturbance bounds for the internally wound pair

**29 December 2026.** In the full classical probe theory consider the [two coincident arms](wound-rulings.md) and their connected cap. We show that a stationary completion of the neutral pair is impossible even if the fields and shapes in the cap are left arbitrary, as long as the ruling spheres agree in worldvolume homology and the brane tensor is sourceless. For the unboosted data a disturbance must reach at least a linearly growing length of the arms. There is an additional lower bound if the brane stays near its winding annulus.

This does not exclude a physical magnetic charge of an accelerating end. The [boosted construction](boosted-ends.md) has inward flow near each tip and an initial region of modified arms allowed to grow as fast as required by the prescribed measurement time.

## 1. Static period obstruction

In fixed time coordinates write the worldvolume three-form as $B+dt\wedge E$. Assume its Bianchi identity has no sources, including from the bulk. If the embedding as a spatial submanifold and the field are time independent in these coordinates, then $d_{\rm sp}E=0$. This applies also to steady momentum flow on a static embedding.

On the two legs allow **independent** constant axial velocities $v_i$ obtained by Lorentz transformation of stationary straight solutions, signs $b_i$, and positive constants $c_i$. Use the oriented curve spheres in their complex orientations. With $\Gamma_i=(1-v_i^2)^{-1/2}$, the period of $E$ on such a sphere is
$$
                          b_i\Gamma_i A_C .                          \tag{1}
$$
Indeed it is the transform of the $dt'\wedge b_i J$ term. There is no contribution on that sphere with a single time leg from the spatial three-form of the rest solution. The signs $\epsilon_i$ of the axial tangent do not enter (1).

If the two spheres agree in real homology of the spatial brane, then (1) must be equal on them. The required equality holds in the topology of the joined pair for the **homology classes**, so the period constraint forces $b_1=b_2$ and $|v_1|=|v_2|$. But the projected wrapped electric densities are proportional to $b_i\Gamma_i c_i[C]$ per unit axial length. The sign of the leg orientation cancels the sign of $d\ell/du$ in the flux term. These densities cannot cancel with $b_1=b_2$. Neither a different cap flux nor an arbitrary stationary cap shape alters the obstruction.

More generally if the periods are unequal, a fixed material three-chain joining the two spheres in stationary legs has an integral of $B$ changing linearly in time with slope the period difference, by $\partial_t B=d_{\rm sp}E$. This precludes a periodic return of that whole material field with the same marked chain and the stationary boundary data. For a different topology, extra arms, incoming tensor sources or a bulk four-form on the brane there can be different constraints.

## 2. Independent stress test

Work per unit $z$, in units of $T_5$. Write
$$
                P_i=\int_{P_{\gamma_i}}\beta_i>0,\qquad
                M_i=2\pi c_i A_C>0 .
$$
In rest coordinates the integrated axial stress components of an arm are
$$
             T^{00}=P_i+M_i,\quad T^{0u}=0,\quad T^{uu}=-P_i .
$$
For instance stretch its axial coordinate by factor $\lambda$ at fixed spatial tensor. In an orthonormal slice frame use $p=h/c_i$, $|q|=1/p$. The energy per rest slice volume becomes $\sqrt{(1+p^2)(\lambda^2+q^2)}$, with derivative $p$ at one, giving exactly $P_i$ upon integration. The shift momentum at rest is around the internal loop only, as in [the kinetic calculation](profile-form.md#2-pullback-of-the-kinetic-one-form).

In laboratory coordinates these three entries become
$$
         P_i+M_i\Gamma_i^2,\qquad
         M_i\Gamma_i^2 v_i,\qquad -P_i+M_i\Gamma_i^2v_i^2.           \tag{2}
$$
A stationary spatial component compact after dividing out $z$ must have zero **total** energy flux and zero total axial momentum flux across a complete axial cut. This follows by integrating the conserved translation currents on the part to the left of the cut. If the only crossings of that component are the two legs, the last two entries of (2) must therefore sum separately to zero. This already excludes the unboosted pair even without comparing the electric signs. For equal $P_i=P$, $M_i=M$ the two velocities would have to be opposite with
$$
                           v_i^2=P/(P+M).
$$
This balance of stress alone cannot restore the neutral pair in §1. It is a necessary condition for a different charged pair without extra crossings.

## 3. What must change on the unboosted brane

Use the initial data of [the unboosted joined construction](wound-rulings.md#4-embedded-closure-in-the-product) with fixed caps and $P_i=P$, $M_i=M$. Consider a pair of material cuts of the left legs, at common distance $D$ along the initial straight portions from their start. Suppose the cuts and surrounding legs stay in the same stationary straight state up to time $t$ in a smooth evolution. Then
$$
                              D\ge\frac{P}{P+M}\,t-O(1) .            \tag{3}
$$
The constant is independent of the initial length. The statement concerns how far unmodified cuts can persist, without tracking a particular crest of a disturbance.

To prove it, take the end region bounded by the two cuts. Its initial energy $E_0$ equals $2(P+M)D+O(1)$ and its axial momentum $K_0$ is $O(1)$. Integrate the two conserved currents at the cuts. The energy remains $E_0$ and axial momentum becomes $K_0+2Pt$ by (2) with $v_i=0$. The local energy dominates the magnitude of the momentum, proving (3).

Here and below one may see the local bound directly in time gauge, using [the determinant and shift terms](profile-form.md#2-pullback-of-the-kinetic-one-form). In spatial volume units put $D_B=*B$ in an orthonormal frame and let $p_{\rm tan}$ be the shift momentum vector. Its norm is $|D_B\wedge D_B/2|$, by the two skew blocks. The rest determinant squared is $1+|B|^2+|p_{\rm tan}|^2$. For general timelike evolution the lapse is $\sqrt{1-|v_\perp|^2}$ in ambient time, with $v_\perp$ the normal velocity. The tangential velocity only enters the linear shift term. The Legendre transform in the normal directions gives energy and full momentum density satisfying
$$
                    \mathcal E^2=1+|B|^2+|p_{\rm full}|^2 .         \tag{4}
$$
Indeed the normal momentum is the rest determinant times $v_\perp$ divided by the lapse, and is orthogonal to the shift momentum. In (4) the norm on spatial forms and the volume unit refer to the actual time slice.

## 4. A simultaneous bound from the winding

Assume in addition that the internal map of this region stays in a fixed neighborhood carrying a smooth closed one-form $\alpha$ of bounded norm $C$ with period $2\pi$ on each oriented parameter loop. Such a neighborhood exists initially by extending the angle form of the embedded annulus bundle using a tubular retraction, first extending the annulus slightly across both boundaries. The bound $C$ is in the fixed ambient metric. Since the three-class is torsion in $X$, one should not assume the angle forms of the construction extend over arbitrary excursions throughout $X$.

On the end region after removing $z$ define
$$
                              Z(t)=\int B\wedge\alpha ,
$$
taking the spatial three-form with no $dz$ and pulling back $\alpha$ by the evolving map. The initial value is $O(1)$ because on each stationary leg the four-form factors through a three-manifold. The spacetime form $(B+dt\wedge E)\wedge\alpha$ is closed with the full spacetime pullback of $\alpha$. On the stationary cuts its time component integrates to $2\pi b_i A_C$ in the intrinsic cross-section orientation, since $\alpha$ has this angle period and $J$ has sphere period $A_C$. The opposite orientations of the two cuts and the opposite $b_i$ give
$$
                        |Z(t)-Z(0)|=4\pi A_C t .
$$
As the tangent projection of $\alpha$ has norm at most $C$, integration of (4) and the Euclidean triangle inequality give
$$
                      E_0^2\ \ge\ (K_0+2Pt)^2+|Z(t)|^2/C^2.
$$
In particular
$$
                  D\ge \frac{\sqrt{P^2+(2\pi A_C/C)^2}}{P+M}\,t
                               -O(1).                               \tag{5}
$$
The angle is normalized in radians. There is no factor of the flat holonomy in its period. The flat shift enters the chosen $P$.

As a normalization check, if $h$ is constant and an extension with $C=1/h$ is available, then $P=2\pi A_C h^2/c$, $M=2\pi A_C c$ and the coefficient in (5) equals $h/\sqrt{h^2+c^2}$, the maximal axial characteristic speed from [the tilted cone](boosted-ends.md#2-uniform-evolution-from-tilted-data). We do not assume either simplification on the actual scroll.

The [checks](checks/end_stress.py) cover the stress transform, the two balances, the determinant identity and the limiting speed comparison.
