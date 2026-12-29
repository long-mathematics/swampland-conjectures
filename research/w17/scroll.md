# A missing connected curve restored by two smooth fibers

**29 December 2026.** Consider the Gross–Popescu abelian surface fibration of type $(1,8)$ and take **any** order-sixteen quotient by its projective translation group. On a general member the class $(1,1)$ in the integral degree coordinates below is a candidate for a failure of the single-particle lattice test. It lies on the edge of the dual black-hole cone. Every section has even first degree, and simply adding a section to a degree-one curve in the singular locus of a fiber gives disconnected support.

**Result.** Each of the seven quotients has exactly two smooth fibers on which the descended polarization has an elliptic curve of degree one. A translate passes through every prescribed point in either fiber. In particular the class $(1,1)$ has a connected representative. More generally, for **all** integral degrees $m\ge n\ge0$, $m>0$, there is a pure sheaf of Euler characteristic one stable for every ample polarization. Thus the proposed obstruction by disconnected support fails. The calculation uses a nodal tangent cone to distinguish special fibers in the pencil. It does not use a nonzero Gromov–Witten index or infer a physical particle from an effective cycle.

## 1. Degrees and the test charge

Use [Gross and Popescu, Theorems 6.5, 6.7, 6.9 and Remark 6.10](https://arxiv.org/pdf/math/0001089v1) and [Gross and Pavanelli, Theorem 1.1, Lemma 1.2 and Proposition 1.3](https://arxiv.org/pdf/math/0512182v1). We keep the small resolution $X$ with the 64 exceptional curves as sections of $\pi:X\to\mathbb P^1$. Let $H$ be the pullback of the hyperplane class in $\mathbb P^7$, and $A$ the fiber. The free divisor lattice has basis $H,A$ and
$$
                H^3=H^2 A=16,\qquad A^2=0 .
$$
The free projective translation group $G=\langle\sigma,\tau\rangle\simeq(\mathbb Z/8)^2$ preserves the base pointwise. On a smooth fiber it acts by the kernel of the polarization. On each of the eight singular fibers, translation scrolls over elliptic normal curves of degree eight, it acts by the eight-torsion of the elliptic curve. For the coordinates, actions and full quotient see also [Hosono and Takagi §§2, 3, 6.2](https://arxiv.org/pdf/2103.08150v2).

Let $K\subset G$ have order 16, $Y=X/K$ and $p:X\to Y$. The Heisenberg commutator of lifts to $H$ is a primitive eighth root raised to the determinant of the two vectors, up to sign. On $K$ the determinants have values $0,4$ modulo eight, both occurring. Thus $2H$ descends. Indeed the lifts on the square commute and one can rescale lifts of cyclic generators to have the right orders. Write $D,F$ for classes with $p^*D=2H,\ p^*F=A$, the latter from the base. We can twist a descent by a character without changing the real class.

Record curve degrees as $(D\cdot C,F\cdot C)$. The four exceptional section orbits give degree $(0,1)$. A singular elliptic locus descends to degree $(1,0)$ since $2\cdot8/16=1$. The rank is two by finite pullback, so these simultaneous pairings prove that both displayed bases are integral modulo torsion. The class $(1,1)$ is effective. But a horizontal irreducible component of base degree one maps isomorphically to the base. It lifts to sections by étaleness and simple connectivity, so its first degree is even. In a cycle of degree $(1,1)$ such a component must be an exceptional section since $H$ is nef and contracts just the exceptional curves. A section cannot meet a singular locus of a fiber because the derivative of $\pi$ is surjective there along the section. This accounts for the apparent obstruction.

The chamber calculation uses the usual large-volume interpretation of [Alim et al. §§3–5](https://arxiv.org/pdf/2108.08309v1). The cubic for $uD+vF$ is $8u^3+12u^2v$. Flopping the four exceptional sections changes it by $-4v^3$. In the basis $D,F'=D-F$ the new cubic again has the first form. These two chambers follow by pullback from the two cones in [Gross and Popescu, Remark 6.10 and Proposition 6.14](https://arxiv.org/pdf/math/0001089v1). Only the ray of the second fibration is used, since the actual fiber in their description has class $4H-2A$. In the first chamber the ratio of the two gradient components is $2+2v/u$, covering ratios from two to infinity in closure. In the second the degrees become $(m,m-n)$ for original degrees $(m,n)$. Together the dual-coordinate image in closure is
$$
                          m\ge n\ge0 .                             \tag{1}
$$
In particular the unit diagonal charge is a boundary direction. We need no assumption on resolving a zero-area horizon for the geometric statement. In §5 the same construction gives stable sheaves at **every** nonzero lattice point of (1).

## 2. Two equations at a section

Use the node
$$
          y=(0,a,b,c,0,-c,-b,-a)
$$
for general $[a:b:c]\in\mathbb P^2_-$. In coordinates $x_0,\dots,x_7$ with cyclic suffixes the four defining quadrics, for $i=0,1,2,3$, are
$$
 f_i=ac(x_i^2+x_{i+4}^2)-b^2(x_{i-1}x_{i+1}+x_{i+3}x_{i+5})
                         +(a^2+c^2)x_{i-2}x_{i+2}.
$$
The action on coordinates is generated by a cyclic shift and $x_j\mapsto\xi^{-j}x_j$ with $\xi$ a primitive eighth root. There are two types of subgroup, with representatives and pairs of quadrics as follows.

| $K$ | $P$ | $Q$ |
|---|---|---|
| $\langle\sigma^2,\tau^2\rangle$ | $(x_0-x_4)(x_2-x_6)$ | $x_1^2-x_3^2+x_5^2-x_7^2$ |
| $\langle\sigma^4,\tau\rangle$ | $x_1x_3-x_5x_7$ | $x_2^2-x_6^2$ |

The first subgroup is characteristic. The other six form one orbit under the shear and quarter-turn in $\mathrm{SL}_2(\mathbb Z/8)$. These are realized by the normalizer on the family by [Hosono and Takagi, (3.1) and Proposition 3.3](https://arxiv.org/pdf/2103.08150v2). They take the pencil of invariant polarized surfaces to the corresponding pencil and preserve the choice of resolution with exceptional sections. Working at a general parameter permits all these finitely many changes of parameter at once.

In each row $P,Q$ vanish at $y$, and have the same character under the indicated lifts on quadrics. Both generators act with sign minus. Use that character in the descent, so these are two sections of the same bundle $D$ downstairs, vanishing along the image of the exceptional curve over $y$. They are independent modulo the defining quadrics, also seen from the differential check below. They remain independent on **every** fiber. In fact $H^0(X,2H-A)=0$. Otherwise a nonzero quadric section on $X$ could vanish on a general fiber, by multiplying by its equation as a member of $|A|$. All sections of $2H$ come from ambient quadrics by normality and the complete intersection resolution. The general embedded surface is projectively normal by [Gross and Popescu, Theorem 6.13](https://arxiv.org/pdf/math/0001089v1), so its quadrics have dimension $36-32=4$ by Riemann–Roch, already accounted for by the four $f_i$. This proves the vanishing and hence independence on each fiber by linear equivalence. On a smooth quotient fiber $T$, $D_T^2=4$ and $D_T$ is ample. Hence the two sections give its whole pencil.

Along the section over $y$ take the differentials of $P,Q$ in the two fiber directions. Their determinant has degree two on the section since its normal bundle is $\mathcal O(-1)^{\oplus2}$ and $2H$ restricts trivially. This statement is the same upstairs and downstairs by étaleness.

In fact this determinant has **two distinct zeros**. The projective tangent cone to the threefold at $y$ is a smooth quadric surface in the projectivized four-dimensional tangent space. In either small resolution the images of the normal spaces along the exceptional curve are exactly the planes of one ruling, parametrized once. For example for a matrix of size two and determinant zero, recording a kernel line leaves the two-dimensional space of matrices killing that line. The images of the fiber tangents are the same planes since the exceptional curve is a section and is contracted. The determinant vanishes when the ruling line meets the projective common kernel of $dP,dQ$. If that kernel is a line cutting the quadric at two distinct points, the two points belong to different lines of either ruling. Otherwise their joining line would lie on the quadric. This proves the assertion on a nonempty open set by the following exact check.

Take $(a,b,c)=(1,2,3)$ and fix the affine chart $x_1=1$. The Jacobian has rank three and its row relation is $(-3/2,1,-5/2,1)$. The Hessian of the corresponding combination of the $f_i$ restricted to the tangent space is nonsingular. On the common differential kernel, dimension two in the affine tangent space, the determinants in the free-variable bases of [the check](checks/scroll.py) are $3824,-30600$ respectively. Both are nonzero. The sample tests polynomial open conditions on the tangent data only. It need not certify every global property of a general member.

## 3. The zeros avoid the singular fibers

One must exclude a rank defect coming just from the degeneration of the surface. We use the incidence calculation in [Gross and Pavanelli, proof of Proposition 1.3, pp. 4–5](https://arxiv.org/pdf/math/0512182v1). Over general $y\in\mathbb P^2_-$ the eight singular fibers correspond to the eight choices of elliptic normal curve $E_p$ indexed by $p\in X(8)$ with $y\in\operatorname{Sec}(E_p)$. This incidence has just one irreducible component dominating $\mathbb P^2_-$.

Indeed over the modular curve the general incidence fiber is the conic
$$
        2\ell ac - j b^2 + k(a^2+c^2)=0,\qquad
                    j^4=8\ell k(\ell^2+k^2),
$$
where $[\ell:j:k]$ varies over the indicated plane quartic. Its matrix has determinant $-j(k^2-\ell^2)$, generically nonzero. Thus the generic conic is geometrically integral over the irreducible base $X(8)$. Passing to the closure of this incidence suffices over general $y$ by the eight-point calculation. For general such pairs the secant line through $y$ is unique. A degree-eight elliptic normal embedding separates schemes of length four by Riemann–Roch, ruling out two distinct secants through a general point of the secant variety. The translation parameter of the scroll is given by the difference of the two points up to sign. This also shows directly that the marked scroll is determined algebraically on the general incidence.

The test in §2 at a marked scroll is algebraic on this irreducible cover. It can be performed on the tangent plane of the scroll at $y$ in the projective model. The point is a general secant point off its singular elliptic locus, and the fiber maps isomorphically there. For the latter observation, the resolution restricted to the fiber has finite fibers since the contracted curves are sections, and is birational over the smooth scroll locus. Thus any such test holding on even one sheet over general $y$ would hold generically on the whole incidence and hence on all eight sheets over general $y$. A proper closed subset cannot dominate the parameter plane. But the determinant has only two zeros, while these are eight different fibers. This proves the exclusion for each of the two tests, and hence for all seven subgroups.


## 4. What the rank defect produces

At a zero on a smooth $T$ the pencil has a nonsimple base point at the section, or else has a common curve there. The polarization kernel on $T$ has order four, acts freely by translation and preserves the complete pencil. A zero-dimensional base scheme would have length $D_T^2=4$ and hence would be a single reduced orbit. Consequently there must be a fixed divisor.

Write $D_T=M+C$ for moving and fixed parts, $C\ne0$. Effective divisors on an abelian surface are nef, by translating to intersect properly. If $M^2>0$, then $M$ is ample and $M^2=2h^0(M)=4$ by Riemann–Roch and vanishing. This leaves no room for the positive cross term with $C$. Thus $M^2=0$. Every component of $M$ has zero square and is a smooth elliptic curve by adjunction and absence of rational curves. Distinct elliptic directions have positive intersection, so these are parallel fibers of a map to an elliptic curve. Write $M\equiv rE$ for the common fiber class. Since the fibers are connected, $h^0(M)=r$ by pullback from that base. Thus $r=2$. Now
$$
             4=4 E\cdot C+C^2,\qquad E\cdot C=D_T\cdot E>0,
$$
so $D_T\cdot E=1$.

Conversely any elliptic curve of degree one forces a fixed part. On every translate the restricted bundle has just one section, hence any two sections have proportional restrictions. If the pencil had no fixed part it would have a finite base scheme. A general translate would avoid that scheme, impossible since either both restrictions vanish or their common zero is a base point. With a fixed part the moving part is the pullback of a degree-two bundle on the quotient elliptic curve as above, so is free of base points. All base points therefore lie on the fixed divisor and the two differentials are dependent there. In particular the determinant in §2 vanishes. This proves the exact count of two smooth fibers. Translating the elliptic curve on either of them gives one through the point of any desired section.

## 5. Stable sheaves throughout the two-chamber cone

Let $R$ be an exceptional section downstairs and $E$ a degree-one elliptic curve of §4 through its point $z$ on one special fiber. They meet only at $z$, with distinct tangent lines since $R$ is a section. For **all** integers $m\ge n\ge0$, $m>0$, we construct a stable pure one-dimensional sheaf with cycle $m[E]+n[R]$ and Euler characteristic one.

First take a stable bundle $V$ of rank $m$ and degree one on $E$. For example push forward a line bundle of degree one from a connected étale cyclic cover of degree $m$. The pushforward has Euler characteristic one. On pulling back it splits as the sum of the $m$ translates of the line bundle. For a subsheaf of rank $0<r<m$, taking the determinant after pullback gives $m\deg V'\le r$, since some component in the exterior power is nonzero. Thus $\deg V'\le0$. A proper full-rank subsheaf has degree at most zero as well.

Choose a surjection $\alpha:V_z\to\mathbb C^n$ on the fiber. With the inclusions of the two curves understood, use the sheaf
$$
 \mathcal U=\ker\left(
     V\oplus\mathcal O_R^n\xrightarrow{\ (v,s)\mapsto\alpha(v(z))-s(z)\ }
                   \mathbb C_z^n\right).
$$
For $n=0$ simply take $V$. This is pure as a subsheaf of a pure sheaf. It has the prescribed cycle and $\chi=1+n-n=1$. There is an exact sequence
$$
           0\longrightarrow\mathcal O_R(-z)^n
             \longrightarrow\mathcal U\longrightarrow V\longrightarrow0 .
$$
For a proper nonzero subsheaf the Euler characteristic of its intersection with the kernel is at most zero since there are no global sections there. If the image in $V$ is proper its Euler characteristic is at most zero by the degree bound, including the zero image. If the image is all of $V$, the image in $\mathcal O_R^n$ spans the fiber at $z$ by surjectivity of $\alpha$. It has full generic rank on $R$, so the original subsheaf has full ranks on both curves. The proper quotient then has positive finite length, again giving Euler characteristic at most zero. This proves strict stability for every ample polarization by the reduced Hilbert polynomial. No coprimality of $m,n$ is needed.

For the sheaf approach to BPS invariants see [Maulik and Toda](https://arxiv.org/abs/1610.07303). The construction proves nonemptiness of the indicated stable sheaf spaces in the free charge lattice. It gives neither their vanishing-cycle cohomology nor the unsigned physical spectrum. A torsion refinement of the charge is also a different problem. In particular we cannot infer W17, or decide which magnetic phases exist, from this geometric calculation.

The [checks](checks/scroll.py) cover the subgroup orbits, the two characters, the two tangent determinants and the intersection arithmetic.
