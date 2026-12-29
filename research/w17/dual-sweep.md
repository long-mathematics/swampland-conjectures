# A low-cost path across the shrinking circle

**29 December 2026.** There is a sharp difference between taking a [long auxiliary circle](dual-stability.md#4-a-stronger-bound-for-long-circles) and letting the circle shrink along with the abelian fibers. Use the [Ricci-flat family](dual-collapse.md) and take $\lambda\asymp\epsilon$. Write $u=[T^{-1}D-D]$ for the order-$a$ class in the mapping-torus slice $Y$. For integral four-cycles set
$$
 W_\epsilon=\inf_{\substack{[P]=u\text{ in }Y\\ C_0=P,\ C_1=0}}
                    \ \sup_{0\le s\le1}\mathbf M_Z(C_s) .
$$
Here the infimum allows all flat-continuous paths of integral cycles in $Z$. We get
$$
                        W_\epsilon\asymp\epsilon^3 .                 \tag{1}
$$
The lower bound already holds for the starting cycle. The upper bound below includes the eight bad fibers. In particular, no lower bound of order $\epsilon^2$ for all such decays can hold along this collapse. We optimize the starting representative as well as the path. The result does not determine the excess over the mass of a slice minimizer or the decay path from a specified minimizer.

## 1. Sweeping a five-chain from the base

Let $b$ denote projection to the sphere, equipped for estimates with a fixed round metric. We will construct an integral five-chain $W$ in $Z$ with $\partial W=P$ in the slice, $[P]=u$ there, and
$$
           \mathbf M(P)+\mathbf M(W)=O(\epsilon^3).
$$
We also arrange that $b_\#\|W\|$ is absolutely continuous on the sphere and that
$$
             b_\#\big(|db|_{\rm tan}\,\|W\|\big)
                  \le l\,dA,\qquad
                        \int l^2\,dA=O(\epsilon^6).                 \tag{2}
$$
Use the operator norm on the approximate tangent planes. It suffices to dominate the measures for the individual pieces before any cancellation. This weighted estimate controls the largest intermediate cut. The surface argument is related to [Balacheff and Sabourau on sweepouts by one-cycles](https://arxiv.org/pdf/2402.01554v1). Here we give the needed measure version directly.

In stereographic coordinates suppose $l$ is expressed in flat units for length, so that its squared integral is unchanged by conformal rescaling. A cut along a circle of Euclidean radius $r$ uses the slice of $W$ by distance from the center in these coordinates. In the annulus of radii $r$ to $2r$, the integral of slice masses restricted to any current base region $U$ is bounded by
$$
                 \int_{U\cap{\rm annulus}} l\,dx\,dy
                      \le \sqrt{3\pi}\,r\left(\int_U l^2\right)^{1/2}. \tag{3}
$$
Indeed the derivative of planar distance in round units is bounded by the reciprocal conformal length factor. Coarea and (2) give (3).

Use the finite measure
$$
             \mu=\epsilon^{-6}l^2\,dA+\epsilon^{-3}b_\#\|W\| ,
$$
with the density in the associated metric units. Its mass is bounded. In each region $U$ of positive mass choose a smallest-radius planar disk carrying $\mu|_U$-mass at least $\mu(U)/256$. A radius and center exist by absolute continuity and tightness. The doubled disk has mass at most $\mu(U)/4$ since 64 disks of strictly smaller than the original radius suffice to cover it. For example use squares of side half the original radius. Thus any intermediate radius splits off a definite fraction on either side. By (3) choose a good radius whose new slice has mass at most $C\epsilon^3\sqrt{\mu(U)}$. Take slicing values avoiding boundary mass, using restrictions to $U$ throughout.

Recursively split both children and order them with the inside child first. At any endpoint of this nested subdivision, take the boundary of $W$ restricted over the union of the preceding regions. These boundaries have mass at most
$$
              \mathbf M(P)+C\epsilon^3\sqrt{\mu(\mathbb P^1)}
                    \sum_{j\ge0}(255/256)^{j/2}.
$$
In fact the only interior cuts still exposed lie on a single chain of ancestors. All cuts inside a completed region cancel. Equivalently apply the restriction boundary formula at each split, keeping only the exposed part of the parent cut. The same estimate is valid for integral currents with multiplicities.

Give each subinterval length equal to its fraction of $\mu$. Endpoints become dense, and the flat distance between the cycles at two endpoints is bounded by the mass of the intervening portion of $W$. This is at most $\epsilon^3\mu(\mathbb P^1)$ times the parameter difference. The limiting cycles are integral by bounded mass and compactness, with the same mass bound. We have constructed a continuous path from zero to $P$ and can reverse it.

## 2. Constructing the chain by local interpolation

Write $S=T^{-1}$ on points. Choose a sufficiently positive divisor line $N$ of class $rD+sF$ with $r\equiv1\bmod a$. Take it sufficiently positive to separate second jets, using a large power of the ample line of class $D+F$. A common holomorphic section $v$ has smooth divisor $A_v$. First include in $W$ the sweep of $A_v$ through $0\le t\le1$. In the slice its boundary is $SA_v-A_v$.

Divide the sphere into finitely many small closed disks with piecewise smooth boundaries, meeting along edges and vertices in the regular locus. Each singular value is in a disk interior. Over a slightly larger disk the smooth complex lines $N$ and $T^*N$ are isomorphic by [local triviality of their torsion difference](dual-collapse.md#1-localization-on-the-base). Fix such identifications. For each disk interpolate by smooth sections on its preimage times $[0,1]_z$ between $v$ and the identified $T^*v$. Take the transverse zero manifold $V$ of dimension five. Project it to $Y$ by $h(y,z)=y$ and include the **negative** of its projected fundamental chain at $t=0$, restricting over the chosen disk.

The end faces cancel the entire boundary of the sweep, leaving just the signed side faces from the disk edges. These form a cycle $P$ in $Y$ homologous there to $SA_v-A_v$, hence of class $u$. No matching of the interpolations along edges is required. On these side faces the base rank is at most one. The [regular metric comparison](https://arxiv.org/pdf/1108.0967v2#page=16) gives $\mathbf M(P)=O(\epsilon^3)$ provided the side faces have uniformly bounded mass in fixed metrics. We next choose a bounded family with this property and control the interior of each $V$.

## 3. Fixed-metric projection densities

Use a smooth fixed metric on $Y\times[0,1]$. We can choose the sections and then a small open family of them so that
$$
             (b h)_\#\,d{\rm vol}_{V,0}\le C\,L(q)\,dA(q),\qquad
       L(q)=1+\sum_i\log^+\!\left(1/{\rm dist}(q,q_i)\right),        \tag{4}
$$
where $q_i$ are the singular values. The constant is uniform over the family. All intersections with the disk sides and corners are transverse, giving the fixed-metric bounds used above.

Here are details of the choices.

* At the singular fibers take the section transverse to zero on the smooth stratum and separately on the double curve, with the interpolation variable included and also on the end faces. At the double curve the fibration has [the local equation $xy$](ruling-phase.md#1-the-complete-list-of-degree-one-supports). Thus $(x,y)$ restrict to submersion coordinates on $V$ there. The density of $xy$ in a bounded coordinate box is bounded by a constant times $1+|\log|q||$ in the local base coordinate $q$. Indeed at $x\ne0$ the change $y\mapsto q$ contributes $|x|^{-2}$ and the radial integration starts at a constant times $|q|$. At the smooth stratum of a bad fiber the projection is submersive by transversality.
* Elsewhere take a generic holomorphic $v$. At regular fibers the critical points of $b|_{A_v}$ are isolated with nondegenerate complex Hessian in the two complex fiber coordinates. Vanishing of the section and its two fiber derivatives costs three complex conditions in dimension three. Degeneracy of the Hessian costs at least one more, using separation of two-jets. The same applies to $SA_v$. Choose the interpolation velocity nonzero in the line at those critical points on the two ends. The projection from $V$ there has rank one. Its transverse scalar Hessian on the four-dimensional kernel has rank four, since a nonzero real component of a nonsingular complex quadratic form has nonsingular real Hessian.
* In the interior over regular values use local real base coordinates and five remaining coordinates, including $z$. At a zero of the two real section functions, a drop in rank of the projection to the base means that the derivative in the five remaining directions has rank below two. Rank zero together with the value condition has codimension $2+10>7$. Rank one costs $2+4=6$. At rank one solve one section equation in one of the five coordinates. A remaining base coordinate can be solved from the other equation by transversality of the full section. The Hessian of this last base coordinate on the four-dimensional kernel can vary freely by the second jet. Corank at least two costs another three conditions. Thus generically every such Hessian has rank at least three. These dimension counts use ordinary smooth jet transversality with unrestricted local variations away from the end faces. Equivalently one may vary with local polynomials of degree at most two times bump functions and apply parameter transversality. Near the fixed strata the open conditions just obtained already apply.

At a rank-one point use one base coordinate as a source coordinate. For the other use the Morse lemma with parameters on three nondegenerate kernel directions. A signed sum of three squares on a bounded box has bounded density. For mixed signs integrate the two same-sign squares first, then the remaining variable. This proves the bounded part of (4). At a boundary one can use the estimate on a smooth extension before restriction. The submersion, quadratic and product-coordinate descriptions work uniformly on smaller patches for small smooth variations preserving the indicated transversality. Compactness gives a common bound on a small parameter ball.

## 4. Paying for the logarithm in the Ricci-flat metric

Write $\omega=\omega_\epsilon$ also for the metric form lifted to $Y$ and $\alpha$ for the fixed lift. Put $\omega_{\rm ref}=b^*\sigma+\epsilon^2\alpha$. We use
$$
 \omega=\omega_{\rm ref}+dd^c\varphi,\qquad \|\varphi\|_\infty\le C,
        \qquad |db|_\omega\le C,\qquad \omega^3\le C\epsilon^4\alpha^3 .
$$
These follow from [Tosatti, (2.7), Theorem 2.1 and Lemma 3.1](https://arxiv.org/pdf/0905.4718v2), with parameter $\epsilon^2$. Let $J_5$ be the largest real five-Jacobian for the change from $\alpha$ to $\omega$ on $Y$. For the three relative eigenvalues the square of $J_5$ is their product times the product of the two largest, since each eigenvalue occurs twice on real directions. Consequently
$$
                  J_5^2\,\alpha^3\le C\epsilon^4\omega^2\wedge\alpha .
$$
We claim
$$
                \int_Y L(b)\,J_5^2\,\alpha^3\le C\epsilon^6 .        \tag{5}
$$
For each logarithm use, up to bounded terms, a nonnegative Green function $G$ on the sphere with $dd^cG$ a smooth probability form minus the point mass at $q_i$, up to a fixed normalization. The integral of $G(b)\omega_{\rm ref}^2\wedge\alpha$ is $O(\epsilon^2)$ by expansion and local integrability, including the $xy$ charts. Subtract it from the integral with $\omega^2$ and integrate by parts. The difference is
$$
              \int_Y \varphi\, dd^c(G\circ b)
                          \wedge(\omega+\omega_{\rm ref})\wedge\alpha .
$$
The two contributions are bounded by a constant times $\epsilon^2$, since both the smooth pulled-back form and the central fiber current pair with the closed positive factor to that order by cohomology. The current identity follows locally by the divisor formula for the logarithm of the holomorphic base equation. This proves (5).

Vary the common holomorphic section $v$ in a small ball in its space of sections and extend these variations into the interpolations using the two end formulas with cutoffs. On the interior also use finitely many independent smooth section variations spanning the line at every point outside the end collars. Evaluation in the parameters is now surjective onto the real two-dimensional line fiber everywhere, with uniform bounds on compact patches. Near the ends this uses basepoint freeness of the holomorphic system. Keep the whole parameter ball inside the open conditions of §3.

Take a smooth probability density with compact support in this ball. For any nonnegative function $F$ on $Y$ we have
$$
              \mathbb E\int_V F(h)\,d{\rm vol}_{V,0}
                   \le C\int_Y F\,\alpha^3 .                        \tag{6}
$$
Indeed on the total incidence manifold of zeros the projection to parameters is a submersion by transversality of the sections. The projection to $(y,z)$ is a submersion by parameter evaluation. The first disintegration by parameters is bounded by a smooth fixed volume density on the incidence manifold, and integrating this over the second projection has bounded density by compact local product charts. One may do this on the enlarged disks before cutting off the sides.

Apply (6) to $F=L(b)J_5^2$ and use (5). Choose one parameter for all disks with
$$
                   \sum_V\int_V L(b h)J_5(h)^2\,d{\rm vol}_{V,0}
                         \le C\epsilon^6 .                          \tag{7}
$$
Here $J_5(h)$ means $J_5$ evaluated at $h(y,z)$. The fixed-metric derivative of $h$ is bounded, so the projected mass is at most a constant times the integral of $J_5(h)$, hence $O(\epsilon^3)$. For the density of its pushforward to the base apply Cauchy–Schwarz in the disintegration over $b h$. Its square is bounded pointwise by $C L(q)$ times the pushforward density of $J_5(h)^2\,d{\rm vol}_{V,0}$, using (4). Integration and (7) give the required $O(\epsilon^6)$ squared norm. Since $|db|_\omega$ is bounded this proves (2) for the interpolation chains.

## 5. The holomorphic sweep and the result

The remaining piece, $A_v\times[0,1]$, has mass $\lambda\int_{A_v}\omega^2/2=O(\epsilon^3)$. Its projection to the base has full rank almost everywhere. On $A_v$ the nonzero singular values of the holomorphic projection to the sphere are equal for a compatible round metric. Hence the two-Jacobian is the square of the operator norm. By coarea,
$$
      b_\#\big(|db|_{\rm tan}^2\,d{\rm vol}_{A_v}\big)
                         =\operatorname{area}_\omega((A_v)_q)\,dA(q)
                         \le C\epsilon^2\,dA(q).
$$
Here the fiber curve area at regular values is a fixed intersection number times $\epsilon^2$. Cauchy–Schwarz on each base fiber bounds the squared norm of the density in (2) for the sweep by
$$
                  C\lambda^2\epsilon^2\,\operatorname{Vol}_4(A_v)
                            =O(\epsilon^6).
$$
This finishes the construction needed in §1 and proves (1). The cut at the end has [reading $1/a$](dual-circle.md#4-the-magnetic-cap), while the zero cycle has reading zero. We impose no condition on the intermediate readings.

The calculation uses a volume model of integral currents. The initial representative may have seams, and the path need not describe a smooth classical M5 evolution. In particular it does not prove the absence of physical confinement. In the [formal conversion to the original circle units](dual-collapse.md#6-interpreting-the-powers-of-the-radius) it shows that a divergent maximum tension per original circumference is unnecessary in this variational problem. [The check](checks/dual_sweep.py) tests the Jacobian powers, rank counts, logarithmic chart and separator estimates.
