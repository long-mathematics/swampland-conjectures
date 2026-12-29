# A two-section conifold transition for the level-four photon

**Geometric result, 29 December 2026.** We construct a compact elliptic Calabi–Yau threefold with the same height matrix and multiplicities as the [six plus ten split on K3](split-photon.md). We compute the section lattice, including its saturation. Across the transition to a single section in addition to zero, the broken divisor gives a relative four-cycle. Its boundary realizes the unique relation of the 60 vanishing three-spheres. For a specified lift of an absolute cohomology class, the relative reading is a quarter modulo one.

The identification with a particular heterotic vacuum and the dynamics of a wrapped brane are separate questions. In particular the calculation singles out a candidate magnetic sector without assuming that a physical end preserves it.

## 1. Equations and the two node sets

Let $B=\mathbb P^1\times\mathbb P^1$, $H=(1,1)$, $\mathcal L=-K_B=2H$ in additive notation. Write $S_d=H^0(B,\mathcal O(dH))$. Choose general independent forms
$$
       x\in S_4,\quad u\in S_3,\quad v\in S_1,\quad w\in S_3,
       \quad z\in S_5 .
$$
Put
$$
\begin{aligned}
       t&=uv, & x_1&=x,& x_2&=x+t,\\
       && y_1&=(vz-uw)/2,& y_2&=(vz+uw)/2,\\
       f&=wz-3x^2-3xt-t^2,&&& g&=y_1^2-x^3-fx .
\end{aligned}
$$
Then $Y^2=X^3+fX+g$ has sections $P_i=(x_i,y_i)$, since $y_2^2-y_1^2=t w z$. Use the plane cubic completion $Y^2 Z=X^3+f X Z^2+g Z^3$ in the split projective bundle $W$ with coordinate classes $\xi,\xi+2\mathcal L,\xi+3\mathcal L$ for $Z,X,Y$ respectively. The zero section $O$ at infinity is in the smooth locus, disjoint from both. The cubic is anticanonical by the relative Euler sequence.

Write $C_i=3x_i^2+f$ and $Z_i=V(y_i,C_i)$ in the base. The only singularities of the total space are ordinary double points above $Z_1\cup Z_2$.

* In coordinates $R=X-x$ the equation is
  $Y^2-y_1^2-R(R^2+3xR+C_1)=0$. Its derivative with respect to the value of the independent parameter $x$ at fixed $R$ is $-3R(R-t)$. Global generation and generic smoothness therefore suffice away from the two graphs $R=0,t$. On either graph the only possible singular points have $Y=y_i=C_i=0$, and there the base partials in $R_i=X-x_i$ coordinates vanish as well.
* With $t\ne0$ the evaluations of $y_i,C_i$ vary independently, using $z$ and $x$. This gives transversality for general parameters. We can also avoid $x_i=0$ there. Indeed after setting $x_i=0$, the equation for $C_i$ becomes $wz=t^2$ for either graph. This and $y_i=0$ have codimension two for fixed nonzero $u,v$. Both graphs cannot be singular over the same point with $t\ne0$, since a monic cubic cannot have two different multiple roots.
* With $t=0$ the conditions reduce to the disjoint sets $V(u,z)$ and $V(v,w)$, of lengths 30 and 6. Generality excludes triple intersections among $u,v,w,z$. In the first set take $u,z$ as parameters. The linear parts of $2y_i$ are $v z\mp w u$, and those of $C_i$ are $w z\mp3xv u$ in the same order. In the second set take $v,w$ as parameters, with linear parts $zv\mp uw$ and $zw\mp3xu v$. The determinants are nonzero for general $x$, and $x$ avoids zero at these finitely many points.
* At each point use $Y,y_i,R_i,D_i=R_i^2+3x_iR_i+C_i$ as coordinates. The equation becomes $(Y-y_i)(Y+y_i)=R_iD_i$.

Each $Z_i$ thus has $6H\cdot8H=96$ points. There are $96+96-36=156$ nodes.

## 2. Small resolutions, signs and heights

Blow up the ideal of $P_1$ and then that of the proper transform of $P_2$. At an unresolved node on a section this is the small resolution given by blowing up the plane $(Y-y_i,R_i)$. In the two ratio charts the other row of the two-by-two matrix defining the determinant is proportional with the same ratio, giving smooth charts and a single exceptional $\mathbb P^1$. Elsewhere the ideal is Cartier wherever the ambient threefold is smooth. The resulting projective small resolution $M$ is crepant. The cubic fibers are irreducible before the resolution, and only finitely many change.

The degree of the plane class on the new curve is a unit up to sign by the tautological ideal of the blowup. At a common node consider the tangent planes of the sections on the quadratic cone. On its projectivized quadric two distinct lines meeting in a point are in opposite rulings. Disjoint lines are in the same ruling. These give opposite, respectively equal, local divisor classes. For example, on the blowup of the vertex restrict to the quadric and take the difference of degrees in the two rulings. The ambiguity from the exceptional divisor has bidegree $(-1,-1)$ and disappears, and a plane gives a unit. Contracting one ruling gives this difference up to sign as the intersection with the exceptional curve of a small resolution.

At $u=z=0$, equality of the section tangents requires just $du=0$ since the differences of coordinates are $uv,uw$. At $v=w=0$ it requires $dv=dw=0$. Consequently the degrees of the two section divisors, up to simultaneous sign on each curve, are

| Base set | Number | Degrees |
|---|---:|---:|
| $Z_1\setminus Z_2$ | 60 | $(1,0)$ |
| $Z_2\setminus Z_1$ | 60 | $(0,1)$ |
| $V(v,w)$ | 6 | $(1,1)$ |
| $V(u,z)$ | 30 | $(1,-1)$ |

Use the [Shioda and height conventions of Cvetič, Klevers and Piragua §2.2, §5](https://arxiv.org/pdf/1303.6970v3). With $\pi:M\to B$ the two classes and their height are
$$
       D_i=P_i-O-\pi^*\mathcal L,\qquad
       -\pi_*(D_i D_j)=H
             \begin{pmatrix}4&-1\\-1&4\end{pmatrix}_{ij}.             \tag{1}
$$
Indeed $\pi_*P_i^2=\pi_*O^2=-\mathcal L$ by adjunction away from finitely many fibers. In codimension one $P_1$ and $P_2$ meet simply over $u=0$, of degree $3H$. The subtracted terms have zero degrees on the exceptional curves. Thus the multiplicities and heights agree with the two gauge calculations. We next check that there are no further independent directions.

## 3. Rank of the smoothing map

First allow arbitrary variations of $f,g$. The space at a node which records the first-order smoothing is one-dimensional. In local trivializations the map is evaluation of $\delta g+x_i\delta f$ at the corresponding base point, with a harmless choice of sign. The values coincide at the 36 common points. Set
$$
       A_i=y_i S_6+C_i S_4\subset S_{12}.
$$
The complete intersection sequence with twist $12H$ shows that $A_i$ is exactly the kernel of evaluation on $Z_i$. The leftmost term is $\mathcal O(-2H)$ with $H^0=H^1=0$. In particular $\dim A_i=49+25=74$, and the image for each set separately has dimension $169-74=95$.

Write $p=\delta g+x_1\delta f$. The joint map in the two quotients is
$$
        (p,\delta f)\longmapsto
          (p\bmod A_1,\ p+t\delta f\bmod A_2).
$$
Its cokernel is $S_{12}/(A_1+A_2+tS_8)$ by taking differences. The subspace in this denominator is the degree-twelve component of
$$
             (vz,uw,wz,uv)=(u,z)(v,w).
$$
It cuts out the 36 common points. To see that it gives the full ideal in this degree, tensor the two length-one Koszul resolutions of the ideal sheaves of $V(u,z)$ and $V(v,w)$. This is exact at every stalk because the supports of the two quotients are disjoint. After twisting by $12H$ the leftmost term has degree $12-(3+5+1+3)=0$ and every term has vanishing higher cohomology. Thus the global generators give exactly the subspace asserted, and the quotient dimension is 36. The joint rank is
$$
                         95+95-36=154 .                               \tag{2}
$$

To preserve $P_1$ let its coordinates $x_1,y_1$ and $f$ vary freely and impose $g=y_1^2-x_1^3-fx_1$. Now $p=2y_1\delta y_1-C_1\delta x_1$ runs over $A_1$. This is the kernel of the first projection on the parameter space of (2), hence the smoothing rank on the other set is $154-95=59$. Even with $x_1,y_1$ fixed, varying $f$ smooths each of the 60 other nodes to first order for a general direction, since $t$ is nonzero there.

For general independent $x_1,y_1,f$ the one-section model has exactly 96 ordinary double points with the single-set rank 95. Use the derivative in $f$ at fixed $R$, equal to $-R$, and transversality of $y_1,C_1$ on the base. Blowing up $P_1$ in the family resolves these 96 points simultaneously near the original parameters. Locally this follows from the same two-by-two determinant charts with the parameters retained. This leaves precisely the 60 other nodes to smooth on the central partial resolution.

## 4. Topology and the whole section lattice

We spell out why the differentials above give upper bounds on the number of new divisor classes. For a projective small resolution and a smoothing, let $n$ be the number of nodes and $r$ the rank of the exceptional curves in rational homology. On the common exterior $U$ each boundary link is $S^2\times S^3$. The resolution fills it with a disk bundle over $S^2$, inducing an isomorphism on $H_2$ from the link. The smoothing fills it with a disk bundle over $S^3$, inducing an isomorphism on $H_3$ from the link. Mayer–Vietoris identifies $H_2$ of the resolution with $H_2(U)$ and $H_2$ of the smoothing with its quotient by the exceptional curves. The classes of the vanishing spheres have rank $n-r$. Indeed the relations are the image of
$$
        H_4(\text{resolution},\mathbb Z)
          \longrightarrow \mathbb Z^n,\qquad
               D\longmapsto (D\cdot E_i)_i ,                        \tag{3}
$$
where $E_i$ are the exceptional curves. Use the pair of the resolution and $U$, excision and the Thom isomorphism for the normal disks. The map $H_3(U)\to H_3(\text{smoothing})$ is injective by the link isomorphism on $H_3$ on the filling side. This proves the integral relation statement with consistent orientations. Compare [Lee, Lin and Wang §1.3](https://arxiv.org/pdf/1502.03277v3).

The first-order smoothing rank is at most $n-r$. Here is a period argument in these families. Choose the anticanonical residue volume form, extended over any simultaneous small resolutions in use. Near a node the holomorphic Morse lemma with parameters puts the family in the form $\sum_{j=1}^4 z_j^2=s_i$. The residue is the standard residue times a holomorphic unit. Its integral over the local vanishing sphere is $s_i$ times a holomorphic function nonzero at the central parameter. This follows by scaling the unit sphere by $\sqrt{s_i}$, with odd terms integrating to zero and the constant term giving a nonzero multiple of its volume. The differential of $s_i$ is the local smoothing map up to a unit. Any relation (3) holds over the whole small smooth locus with the chosen link orientations, since the exterior is locally a product over the parameter ball, including its center. It therefore annihilates the derivatives of the periods as well. This gives the bound.

For clarity, the unrestricted smooth Weierstrass model has Hodge numbers $(3,243)$ as in [Taylor, discussion of Figure 2](https://arxiv.org/pdf/1205.0952v3). Here is a direct check.

* The anticanonical exact sequence on $W$ and its rationality give $h^{1,0}=h^{2,0}=0$. In the ambient tangent sequence restricted to the hypersurface the correction $T_W\otimes K_W=\Omega_W^3$ has $H^0,H^1,H^2$ zero by the projective bundle formula for Hodge groups. The relative Euler and tangent sequences give $h^1(T_W)=0$, $h^0(T_W)=6+2+9+25+49=91$, using $H^1(B,\mathcal O(dH))=0$ for every integer $d$. Counting cubic monomials gives $h^0(-K_W)=169+81+49+25+9+1+1=335$. The normal sequence and contraction with the volume form give $h^{2,1}=335-1-91=243$.
* For general $f,g$ the discriminant of degree $24H$ has only the $8H\cdot12H=192$ ordinary cusps at $f=g=0$ by transversality. Its normalization has genus $(24-1)^2-192=337$. A nodal fiber has Euler number one, a cuspidal fiber two. Thus the threefold has Euler number $2-2\cdot337+192=-480$, giving $h^{1,1}=3$.

The Calabi–Yau vanishings persist here. In degree one use the exterior comparison above, and in degree two the new cohomology is accounted for entirely by divisors once the bounds on $r$ are attained. Indeed the base and zero classes stay independent by restriction to the generic fiber and the zero section. For $M$ the two exclusive sets give $r\ge2$, and (2) gives $r\le156-154=2$. For the one-section resolution $N$ the bounds are $1\le r\le96-95=1$. Each replacement of a vanishing sphere by an exceptional curve increases the Euler number by two. We obtain
$$
    (h^{1,1},h^{2,1})(M)=(5,89),\qquad
    (h^{1,1},h^{2,1})(N)=(4,148).
$$
In six-dimensional F-theory the neutral hypermultiplet counts $90,149$ also agree with the [bundle calculations](split-photon.md#3-matter-and-anomaly-check).

In fact the indicated classes form an integral basis modulo torsion. Pair first with the exclusive curves to remove the coefficients of the $D_i$, then with the generic fiber to remove $O$, then with the two base rulings on $O$ to remove the pullbacks. All pivots are units. The exponential sequence identifies $H^2$ with the Picard group. Restriction to the generic elliptic curve modulo the degree gives its rational point group, since sections extend by closure to divisors and the only vertical divisors are pullbacks. Each nonzero section $S$ has self-height $2\mathcal L+2\pi_*(S\cdot O)$, nonzero since the second term is effective. For this formula adjunction applies away from codimension two in the base, where a rational section is defined. The Shioda projection is additive there, since the group law holds modulo vertical classes and the degree. Hence no nonzero torsion section can occur. The section ranks are exactly two and one and the displayed generators are saturated.

## 5. The relative four-cycle and all its cup products

Now compare $M$ directly with $N$, using only the last 60 nodes of §3. Orient the vanishing spheres $V_a$ so that the image of $D_2$ under (3) has all entries $+1$. All the other basis elements have degree zero on these curves. Thus the unique integral relation up to multiples is
$$
                          \sum_{a=1}^{60}[V_a]=0 .
$$
Write $V$ for the disjoint union. The cycle class dual to $D_2$ on $M$ gives a chain $\Xi$ in $N$ with this boundary. Intersect a representative with the exterior and replace its missing normal disks by chains going to the vanishing spheres. More formally, let $T_M,T_N$ be the unions of the closed local fillings. Map to $H_4(M,T_M)$, identify this with $H_4(U,\partial U)=H_4(N,T_N)$, then use the deformation retraction $T_N\to V$ to identify the last group with $H_4(N,V)$. The link orientation convention is exactly that of (3).

A degree-two class $A$ on $N$ has a **unique** relative lift $A^r$ in $H^2(N,V)$, since $H^1(V)=H^2(V)=0$. The lift corresponds by the same exterior construction to a class $\widetilde A$ on $M$ having degree zero on the 60 exceptional curves. This identifies the degree-two lattice of $N$ with the span of $D_1,O$ and the base divisors in $M$, since these classes extend in the partial resolution family. In particular, for two such classes,
$$
      \langle A^r\smile B^r,\Xi\rangle
                      =\int_M D_2\,\widetilde A\,\widetilde B .       \tag{4}
$$
One can take representatives supported off the fillings on both sides. This fixes the lift of a product even though lifting an arbitrary degree-four class directly need not be unique.

**Claim.** For every such pair the value of (4) is
$$
                         -\tfrac14\int_N D_1\,A\,B.                    \tag{5}
$$
It suffices to show that $4D_2+D_1$ pairs to zero with all products of the surviving classes on $M$, since their triple intersections agree across the transition. For two base factors this is zero by the fiber degrees. Products involving $O$ vanish because $D_i|_O=0$. For $D_1$ and a base factor the claim is precisely (1).

The remaining product $D_1^2$ needs the **cubic intersections**. Write $P=P_1$ on $M$. It is the blowup of $B$ at $Z_1$, as the ratio charts of the first resolution give the blowup of $(y_1,C_1)$ on the section. The second blowup changes nothing along $P$, being nontrivial only at the 60 points off $P$. Thus $P^3=K_P^2=8-96=-88$. On $P$ the second section has divisor class
$$
      P_2|_P=3H-\sum_{V(u,z)} E_a+\sum_{V(v,w)} E_a .
$$
Indeed its pushforward is the curve $u=0$ and the degrees on the exceptional curves follow from §2, with $P\cdot E_a=K_P\cdot E_a=-1$. Consequently
$$
          P^2P_2=K_P\cdot(P_2|_P)=-12+30-6=12 .
$$
Using $P_i O=0$, $O^3=8$, $\pi_*P_i^2=\pi_*O^2=-2H$ and $\pi_*P_1P_2=3H$ now gives
$$
                      D_1^3=-48,\qquad D_1^2D_2=12 .
$$
This proves (5). In particular an ordinary integral four-cycle added to $\Xi$ changes the right-hand charge vector by an integral vector. The order of the fractional part is exactly four since $D_1$ is primitive.

## 6. An exact harmonic reading at finite smoothing

Let $\omega$ be a Kähler form on $N$ for which the chosen vanishing spheres are Lagrangian, meaning $\omega|_{V_a}=0$ as a form. Then **for every real harmonic four-form** $\eta$ in this metric,
$$
                 \int_\Xi\eta=-\tfrac14\int_N D_1\wedge\eta .        \tag{6}
$$
Indeed hard Lefschetz and the Kähler identities on this threefold imply $\eta=\omega\wedge\alpha$ as forms for a harmonic two-form $\alpha$. The equality follows by taking the harmonic representative of the inverse Lefschetz class and using that wedging by $\omega$ preserves harmonicity. The form $\omega$ is already a relative representative, so $\eta$ represents the relative product $[\omega]^r\smile[\alpha]^r$. Here the second factor can equivalently be absolute. Equations (4) and (5) apply. This argument would not follow just from the periods of $\omega$ on the three-spheres being zero.

Such Lagrangian representatives exist for the compact smoothing used here. For example, choose an ambient projective Kähler form for the partial resolution family. Take a transverse one-parameter smoothing of the remaining nodes. The total space is smooth there with local holomorphic coordinates in which the parameter is $\sum z_j^2$. Modify the form by an exact real $(1,1)$-form near each critical point to make it standard in a smaller coordinate ball. Here are details of the local modification. Write a local potential as a positive Hermitian quadratic plus terms of order at least three, subtracting pluriharmonic terms. Replace it in the inner ball by the standard positive quadratic. Interpolate the two potentials with a radial cutoff varying over a long interval in $\log |z|$, with first and second log derivatives $O(1/T)$ for interval length $T$. Errors from differentiating the cutoff in the complex Hessian are $O(1/T)$, since the potential difference is $O(|z|^2)$ with derivative $O(|z|)$. The convex combination of Hessians has a fixed positive lower bound on a sufficiently small outer ball. Thus positivity persists. Use disjoint balls.

On a small positive real fiber the real round spheres $\sum z_j^2=s$, $z_j\in\mathbb R$, are Lagrangian for this modified form. They are the zero sections of the local disk bundle models. To pass to any cohomologous Kähler form on that fiber, interpolate linearly and use Moser's argument, integrating the vector field obtained by contracting the running form with a primitive of the negative derivative. The resulting isotopy transports the spheres **and** $\Xi$, preserving (4). In particular the conclusion holds for the Ricci-flat metric in this polarization with the transported representatives. Compare [Smith, Thomas and Yau §2](https://arxiv.org/pdf/math/0209319v2) for symplectic conifold surgery. This construction asserts neither special Lagrangian calibration nor joint stability.

For the harmonic projection, take the harmonic four-forms dual to the basis $D_1,O$ and the two rulings by the integral pairing. Equivalently one takes Hodge stars of harmonic two-forms and applies the inverse of their full Gram matrix. Equation (6) gives the vector $(-1/4,0,0,0)$. This also accounts for mixing with the other harmonic directions. Modulo ordinary integral shifts the image from $H_4(N,V;\mathbb Z)$ is cyclic of order four, by the exact sequence of the pair and the single relation above. No shrinking limit of a Hodge star is needed.

## 7. Scope for W17

The construction gives a candidate for a magnetic end in the circle reduction. A five-brane on the four-chain and its outgoing sheets on the 60 three-spheres have cancelling internal boundaries. In the harmonic projection its charge detects all $Q\notin4\mathbb Z$, just as in the [fixed-source variational calculation](split-photon.md#4-the-fixed-source-confinement-problem). The quarter is forced here by the cubic identity as well as by the height ratio.

This is a result about a class of representatives and a specified field projection. It leaves open whether the required sheets and their junction occur as a physical state, how an energy-minimizing configuration chooses the representatives, whether the external reading includes a dressing, and which configurations persist in the six-dimensional limit. A chain with an arbitrary moved boundary need not have the harmonic reading (6). The particle test in the same vacuum is also essential. Agreement of heights, charges and neutral counts alone does not establish a vacuum identification.

The [finite checks](checks/split_nodes.py) project the two complete intersections to the line by independent resultants, test squarefreeness, common factors and the differential ranks modulo 1009, and verify the intersection and Hodge arithmetic. The proofs of the generic ranks and harmonic identity are separate from these tests.
