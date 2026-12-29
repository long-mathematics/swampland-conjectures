# No simple sheaf at the primitive degree (1,2)

**29 December 2026.** Work in the [Gross–Popescu chamber with the exceptional sections](scroll.md) over $\mathbb C$, at a very general parameter. Take $X$ itself or its quotient by **any subgroup of order two** in the translation group $G=(\mathbb Z/8)^2$. Measure curve degrees by the hyperplane class and the fiber, descended in the quotient case.

**Claim.** At every free degree $(1,n)$ with $n\ge2$ there is no simple pure one-dimensional coherent sheaf, for any Euler characteristic or torsion refinement. In particular all the stable sheaf spaces are empty for every ample polarization. The degree $(1,2)$ lies on the second edge of the [closed two-chamber dual cone](elliptic-degrees.md#1-the-degrees). This is a potential electric obstruction in W17. Two independent questions are whether this sheaf description exhausts the required particles and whether a physical magnetic end detects the charge.

The zero entries for the cover at $(1,2)$ in genera zero through two in [Hosono and Takagi, Table 1](https://arxiv.org/pdf/2103.08150v2) motivate the test. An index can vanish by cancellation. Here one can exclude the sheaves themselves, including those with a generically thickened section.

## 1. Every projective line is vertical

Let $\mu:X\to V\subset\mathbb P^7$ be the small resolution and $\pi:X\to\mathbb P^1$ the surface fibration. Write $H$ for the hyperplane pullback and $A$ for the fiber. Use [Gross and Pavanelli, Theorem 1.1, proof of Lemma 1.2 and Proposition 1.3](https://arxiv.org/pdf/math/0512182v1). In particular the general abelian fiber has Picard number one for the very general choice here, and $H$ gives the $(1,8)$ embedding on such a fiber. This also follows by varying the marked polarized surface in [Gross and Popescu, §6](https://arxiv.org/pdf/math/0001089v1). The general marked surface occurs in the pencil through its marked point, and a very general polarized surface has Néron–Severi rank one.

Every section of $\pi$ is exceptional. Indeed choose one exceptional section as origin. Translation by a section extends to an automorphism over the base by the proof of the cited lemma. It fixes $A$ and pulls back $H$ to $H+cA$ numerically, by restriction to the general fiber and rank two. The cube is $16+48c$, so $c=0$. The automorphism therefore sends the origin to a contracted section.

Let $l$ be a line in $V$. Its strict transform has normalization $\mathbb P^1$. If it is horizontal, its degree over the base cannot be one by the section argument. Thus it cuts a very general smooth fiber $S$ at two distinct points $x,x+b$ with $b\ne0$. We now exclude this configuration.

Write $L=H|_S$ and $M=L\otimes t_b^*L$, with $t_b$ translation by $b$. Polarize the [four defining quadrics](scroll.md#2-two-equations-at-a-section) to bilinear forms $B_i$, $0\le i<4$. Evaluate them at
$$
                     (u,u+b),\qquad u\in S .
$$
These evaluations are four sections of $M$. They are independent or all zero. In fact the space of relations is invariant under simultaneous translation by each generator of $G$, since these commute on $S$ with $t_b$. Equivalently the map $S\to\mathbb P^7\times\mathbb P^7$ given by the pair is equivariant for the diagonal action, and we are restricting sections of $\mathcal O(1,1)$. On the four forms a lift of the clock has distinct eigenvalues $\xi^{-2i}$ for a primitive eighth root $\xi$, and a lift of the shift cycles them. This gives irreducibility.

If all four sections vanish identically, every chord from $u$ to $u+b$ lies in $V$. The chords are the image of a $\mathbb P^1$-bundle over $S$, obtained by spanning the two distinct tautological lines. The irreducible image contains $S$ and is larger since an abelian variety contains no rational curves. Hence it dominates $V$. This would give a dominant generically finite rational map from the bundle to the smooth Calabi–Yau $X$. Pulling back the holomorphic volume form in characteristic zero gives a nonzero holomorphic three-form on the bundle, impossible by restriction of its canonical bundle to a ruling. For the extension of the form one may use properness of $X$ at all codimension-one points and smoothness of the source.

So the four sections are independent. Their common divisorial part $B$, if nonzero, is $G$-invariant. It descends to the étale quotient $S/G$, so $B^2$ is a multiple of $2|G|=128$ by evenness on the quotient abelian surface. But $L$ is primitive by type $(1,8)$, and $B$ is numerically $kL$ with $1\le k\le2$. Its square would be $16$ or $64$.

Consequently two general linear combinations cut a zero-dimensional complete intersection $Z$ of length $M^2=64$. A common zero of the four sections would give a free orbit of 64 distinct common zeros, necessarily all of $Z$ with its reduced scheme structure. All four would therefore belong to $H^0(S,I_Z M)$. Yet the twisted Koszul resolution
$$
                 0\longrightarrow M^{-1}\longrightarrow
                 \mathcal O_S^2\longrightarrow I_Z M\longrightarrow0
$$
gives dimension two, using $H^1(M^{-1})=0$ by duality and ample vanishing. The chord lying in $V$ gives exactly such a common zero at $x$. This proves verticality.

## 2. Connected supports

A vertical line is a ruling on one of the eight singular scrolls. Indeed a smooth abelian fiber contains no rational curve and a line in the scroll lifts to the ruled normalization and maps constantly to the elliptic base. The singular locus itself is elliptic. See [the normalization and section calculation](scroll-index.md#1-the-possible-supports). Every ruling meets at most one exceptional section. All the section points on that fiber form a single $G$-orbit in the smooth locus and each lies on just one ruling. No nonidentity element can stabilize a ruling since it would have a fixed point on $\mathbb P^1$.

For a quotient of order two the hyperplane class descends. An integral curve of first degree one lifts either to a pair of curves of hyperplane degree one or to an integral invariant curve of degree two. In the latter case the image by $\mu$ is an integral conic, since the map on a noncontracted curve is birational. The deck involution on its normalization would have a fixed point, impossible by freeness on $X$. In the first case either lift is the strict transform of a line by the same birationality. Two distinct rulings in the same orbit cannot meet. In the elliptic base of the scroll their parameters would differ by the scroll translation up to sign, excluded by [the generality condition](scroll-index.md#1-the-possible-supports). The ruling therefore embeds in the quotient and meets at most one descended exceptional section.

A simple sheaf has connected support. First degree one forces a unique noncontracted component $T$, a ruling with multiplicity one. All components of first degree zero are among the disjoint exceptional sections or their images. Thus the only possible connected cycle for $n>0$ is
$$
                             [T]+n[R],
$$
where $R$ is a single section meeting $T$ transversally in the sense of distinct tangent lines at a single point $z$. In particular the scheme intersection has length one, and $N_{R/X}=\mathcal O_R(-1)^{\oplus2}$ with the same formula downstairs by étaleness.


## 3. The endomorphism obstruction

This step works in any smooth threefold with two such smooth curves $T,R$ and $R\simeq\mathbb P^1$. Let $U$ be pure with this cycle, and $I,J$ the ideals of $R,T$ respectively. Set $W=(U/IU)/\mathrm{torsion}$ on $R$. It is a vector bundle of positive rank with a quotient map from $U$. Write $b$ for the smallest degree in its splitting on $\mathbb P^1$. We construct a nonzero map $\mathcal O_R(b)\to U$. Composing with the quotient $U\to W\to\mathcal O_R(b)$ gives a nonzero endomorphism zero at the generic point of $T$, as required.

**Thickening at the generic point of $R$.** Let $h$ be the least power such that $I^h U$ vanishes at this generic point. Suppose $h\ge2$. Then $I^h J U=0$ by purity since it vanishes generically on both curves, while $P=I^{h-1}JU$ is nonzero and killed by $I$. It is a torsion-free sheaf on $R$. Multiplication gives a generically nonzero map
$$
       \operatorname{Sym}^{h-1}(I/I^2)\otimes\mathcal O_R(-z)\otimes W
                       \longrightarrow P\subset U .
$$
Indeed start with the factors $I^{h-1},J,U$ and reduce each modulo $I$. The resulting first factor is the indicated symmetric power by regular embedding. The second factor $J/IJ$ maps onto the ideal of $z$ on $R$ with torsion kernel. Torsion in either of the last two factors contributes zero since $P$ is torsion-free. The source is a sum of line bundles of degrees at least $b+h-2\ge b$. Any nonzero component gives the desired map after precomposing with a nonzero section of the degree difference.

**Reduced at both generic points.** For $h=1$ the ideal of the reduced union kills $U$ by purity. The bundle $W$ has rank $n$. With $V$ the analogous restriction to $T$ modulo torsion, a line bundle, the map $U\to W\oplus V$ is injective by purity and surjects onto each factor separately. Its image contains $W(-z)\oplus V(-z)$ by multiplication by $J,I$ respectively. Modulo this sum, it is a subspace of the two fibers projecting onto each. Its intersection with the first fiber has codimension at most one there.

If the largest summand degree $a$ of $W$ exceeds $b$, we can map $\mathcal O_R(b)$ nontrivially into $\mathcal O_R(a-1)\subset W(-z)$. Otherwise $W=\mathcal O_R(b)^n$. Since $n\ge2$, take a nonzero constant direction whose fiber belongs to the intersection just described. The corresponding line subbundle together with zero in $V$ lies in $U$. This finishes the proof. The argument also shows where it fails for $n=1$, which [does admit stable sheaves](elliptic-degrees.md#1-the-degrees).


## 4. An independent numerical test of the line scheme

The [check](checks/lines.py) generates the 70 Plücker relations and 144 pairings of columns of a rank-two skew matrix by the four polar forms. On the Grassmannian its columns span the line, so these equations cut out lines on the complete intersection. The optional invocation of the check with `--singular` computes the Hilbert series at $(a,b,c)=(7,11,13)$ over $\mathbb F_{32003}$ in Singular. Its numerator over $(1-t)^2$ is
$$
            1+26t+143t^2+140t^3-233t^4-22t^5+73t^6 .
$$
This gives Hilbert polynomial $128j$ in degree $j$, consistent with eight elliptic families of Plücker degree sixteen each. The latter degree comes from the tensor product of the two degree-eight endpoint line bundles. The specialization is only a check. The characteristic-zero proof in §1 does not use a transfer of dimensions or reducedness from that fiber.
