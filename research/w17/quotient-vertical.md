# Exact vertical support on all translation quotients

**29 December 2026.** There is an apparent counterexample to the joint electric and spin-filling tests. On a cyclic order-eight quotient the flat shift can have order eight while the free charge dual to $-p_1/4$ has vertical degree **four**. The twisted ruling families can disappear at that charge. We prove that the full twisted sheaf space still contributes there, and compute its exact support in all vertical degrees on all 37 quotients.

Use the very general Gross–Popescu cover $X$ and $Y=X/K$, $K\subseteq G=(\mathbb Z/8)^2$. Include $K=0$. Write $s=|K|$, $\overline G=G/K$ and
$$
           d=\max(1,s/8),\qquad e=8d/s,\qquad
                      p^*D=dH,\quad p^*F=A
$$
as in [the degree calculation](elliptic-degrees.md#1-the-degrees). Thus $d$ is the degree of a ruling and $e$ the degree of an elliptic double curve. Write $M_m$ for the proper moduli of pure stable one-dimensional sheaves on $Y$ of Euler characteristic one and free degree $(m,0)$, summing over torsion refinements.

Use one orientation datum on the stack of coherent sheaves compatible with exact sequences with **trivial sign on points**. Write $\mathcal P$ for the oriented perverse sheaf of vanishing cycles. For any flat difference $\chi\in H^3(Y;\mathbb R/\mathbb Z)$ let $\mathcal L_\chi$ be the [swept-cycle line](translation-vanishing.md#5-a-coefficient-system-over-all-supports). Define two points of $\overline G$.

* $g$ is the section obtained by identifying $\chi$ on a smooth fiber with a point by Poincaré duality. In terms of the Bockstein it is, up to sign, the section component in [the torsion decomposition](section-torsion.md). The other cyclic factor gives zero here.
* $\alpha\in\overline G[2]$ is the orientation point on the Picard variety of a smooth fiber as in [the sign calculation](scroll-sign.md). One can choose it arbitrarily while retaining the trivial point sign.

Put $r=\operatorname{ord}(g+\alpha)$ with order one for zero. The choice of overall sign on $g$ has no effect on $r$. Then for every $m>0$,
$$
        \boxed{\quad\mathbb H^*(M_m,\mathcal P\otimes\mathcal L_\chi)
                    \ne0\quad\Longleftrightarrow\quad
                                \gcd(r,e)\mid m .\quad}              \tag{1}
$$
In the nonzero cases the total dimension is at least 32. In the zero cases the derived direct image to the fibration base vanishes. If $g$ has order four or eight then $r$ is its order for every allowed orientation. Here are the resulting extreme cases.

| $s$ | Number of subgroups | $d$ | $e$ | Largest support index as $\chi$ varies | Degree of $\operatorname{PD}(-p_1/4)$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 8 | 8 | 32 |
| 2 | 3 | 1 | 4 | 4 | 16 |
| 4 | 7 | 1 | 2 | 2 | 8 |
| 8 | 15 | 1 | 1 | 1 | 4 |
| 16 | 7 | 2 | 1 | 1 | 4 |
| 32 | 3 | 4 | 1 | 1 | 4 |
| 64 | 1 | 8 | 1 | 1 | 4 |

Thus at order eight and above **every** positive vertical degree has support. At each order the last column and all its positive multiples have support independently of the flat difference. This is a statement about the cohomological sheaf model. It supplies neither the exhaustive physical electric spectrum nor a physical realization of spin fillings.

## 1. Reading an arbitrary shift

On the smooth-fiber base, $\chi$ restricts to a flat section of the local system of real first homology modulo integral homology. Its connecting class is the edge of the integral Bockstein under fiberwise duality. This follows by taking differences of real lifts over a graph spine as in [the cover argument](ruling-phase.md#2-restricting-a-flat-shift-to-a-smooth-fiber). There are no real invariant vectors by [the quotient calculation](section-torsion.md#2-an-integral-detection-argument-on-the-smooth-locus). On the base with one additional smooth value deleted, the extra vertical torsion in $H_2(Y)$ can be represented by cycles supported in the deleted fibers. Its dual restricts to zero. The differences of exceptional sections have edge exactly the connecting classes of the points of $\overline G$, by that calculation. Injectivity therefore proves the assertion about $g$, also for continuous changes of $\chi$. Every $g$ occurs by surjectivity onto the torsion of $H^4(Y)$.

On any of the eight scrolls write $B$ for the elliptic double curve, with $B$ also the base of its ruled normalization. The character of the family of rulings is dual to the projection of $g$ to $B$. Indeed the neighborhood and specialization proof with $w\in H^1(B,\mathbb Z)$ in [the ruling calculation](ruling-phase.md#3-the-loop-of-rulings) applies verbatim to the quotient scroll. The smooth group is the fiberwise translation group modulo $K$, with connected central smooth locus, and the sections still have order dividing eight. On $B$ the residual action is by the injection $G/K\hookrightarrow B$, since the upstairs action on the double curve is by all its eight-torsion. Thus, after including the orientation sign from [the specialization proof](scroll-sign.md#4-passing-across-the-singular-fiber), the ruling character has order **exactly** $r$ on every scroll.

## 2. Two sources of nonvanishing

First take $e\mid m$. On each double curve $B$, the two branch directions give the normal splitting
$$
                       N_{B/Y}\simeq L\oplus L^{-1}
$$
with $L$ a nontorsion degree-zero line. Indeed the two branches intersect transversely and are globally distinguished in the normalization. Their normal directions to the sections are inverse up to pullback by translation, which preserves every line of degree zero. Pullback to the cover detects infinite order by [the secant parameter calculation](scroll-index.md#1-the-possible-supports). The splitting persists through the quotient because both labeled branches are preserved.

The stable bundles on $B$ of rank $m/e$ and degree one give a smooth elliptic component by [the super-rigid curve argument](projective-quadrics.md#4-the-all-degree-electric-test). Briefly, tensoring by either normal line cannot fix a stable bundle, by determinants. Thus there are no additional tangent directions to the pushed-forward family. The Picard parametrization by determinant is proper and injective and the moduli is smooth of dimension one along it. The support cycle is constant, so the swept-cycle line is trivial. The [orientation on this component](point-orientation.md#1-a-sign-determined-by-the-points) is trivial by the point hypothesis. Each of the eight components contributes four dimensions.

Next take $d=1$ and $r\mid m$. Use the eight elliptic families of chains of $m$ successive rulings. The step on the elliptic base still has infinite order after quotient by $K$, so there are no extra identifications. The [smooth component and stability proof](ruling-chains.md#3-smoothness-of-these-components) is local at each junction and the unused endpoints and applies to these chains on $Y$. The structure sheaf is stable by the constant-section test on the connected nodal tree. The normalization sequence expresses its orbit sign as the sum of the $m$ ruling signs, since translated node points have trivial sign. Here one can pull back to the translation group, where the signs are additive by [the orbit determinant argument](vertical-orientations.md#1-the-sign-as-an-additive-function-of-a-sheaf). Projection to $B$ is surjective on fundamental groups, so this detects the sign on the chain component. The sweep also sums over the $m$ rulings. The combined character is trivial since $r\mid m$, yielding another family of contributions of total dimension 32.

If $e=1$ the first test suffices universally. Otherwise $d=1$, and $e,r$ are powers of two, so divisibility by their gcd means divisibility by at least one of them. This proves the nonvanishing direction of (1).

## 3. Vanishing on every fiber

Suppose $\gcd(r,e)\nmid m$. Then $e>1$ and $d=1$. Use [the translation argument](translation-vanishing.md#1-an-action-lemma) with the group scheme of the cover divided by $K$. Its action descends from the action upstairs. Each fiber of the quotient group has only constant regular functions by finite surjective pullback. Stability and the map from the full moduli scheme to the supporting base point work as [on the cover](translation-vanishing.md#4-the-moduli-scheme-over-the-base). In particular a family on a translation orbit is supported scheme-theoretically on its fiber. The sign of the smooth pullback comparison of vanishing cycles is computed by the orientation on this orbit. The determinant, excision and additive sign argument of [§1 of the orientation proof](vertical-orientations.md#1-the-sign-as-an-additive-function-of-a-sheaf) requires only the smooth group action and constant regular functions, with trivial point sign now imposed directly. The following loops are chosen separately at each fiber, with the **same loop** for all sheaves in a given fiber.

On a singular fiber a lifted cycle in the normalization has numerical class $j$ times a section plus $k$ times a ruling, with
$$
                             m=ej+k .
$$
This follows by lifting off the double locus and using either section for that locus itself. In the orientation calculation one may work modulo point sheaves by the assumption on their sign. The same relation holds in that calculation by the projective bundle formula and dévissage as in [the scroll argument](vertical-orientations.md#2-signs-on-a-scroll). For clarity, the structure sheaf of the double curve has constant translation orbit. The cycle also sweeps inside that curve, giving zero three-cycle. A ruling has the combined character of §1. Take a translation loop on which the latter has order $r$, possible by the connected multiplicative-group fiber over $B$. Thus the combined phase for the whole sheaf is the $k$-th power of this value. It cannot be trivial since $r\mid k$ would imply $\gcd(r,e)\mid m$.

On a smooth surface $T$, choose a symplectic basis upstairs with polarization blocks $1,8$. The quotient enlarges only the lattice in the second plane, by index $s$, since $K$ is in the upstairs polarization kernel. Using a positively oriented basis of the new second lattice gives blocks $1,e$. The whole residual $\overline G$ is still in this second real plane modulo its new lattice. The sign calculation for a sheaf of cycle $\sigma\in\bigwedge^2 H_1(T,\mathbb Z)$ gives the effective character
$$
       \lambda\longmapsto
          \operatorname{PD}_T(\sigma)(\lambda,g+\alpha)\pmod1        \tag{2}
$$
up to overall sign. Indeed the [line bundle and Abel-map argument](vertical-orientations.md#3-line-bundles-on-a-smooth-abelian-fiber) uses only the trivial point sign up to its final identification of sections, which here is (1) of [the sign calculation](scroll-sign.md). It proves independence of the Picard sign from the initial line, giving evaluation on $\alpha$ for the mixed class of a translated line bundle. Taking the difference for a curve and using dévissage gives the sign for $\sigma$. The ordinary flat sweep is evaluation on $g$ by addition of torus cycles.

Write $\sigma$ with coefficients $j_1,j_2$ on the fundamental classes of the two planes, and allow arbitrary mixed terms. Then $m=j_1+e j_2$. Choose an integral loop $\lambda$ in the second plane whose determinant there against $g+\alpha$ has order $r$, by Bézout in that lattice. In (2) only $j_1$ contributes, since the two arguments lie in the second plane. We cannot have $r\mid j_1$, proving nontriviality on every orbit. This argument does **not** assume that $g+\alpha$ lies in the new polarization kernel.

For either type of fiber, pull back along the circle action map on the product of the loop with the moduli fiber. The complex on each circle slice is constant up to a nontrivial rank-one character, hence acyclic. Proper base change and the homeomorphism given by translation at the loop parameter imply that the original fiber cohomology vanishes, as in [the single-loop argument](translation-vanishing.md#2-a-loop-suffices). Proper base change to the fibration base gives the asserted derived vanishing. This also covers nonreduced supports and singular moduli.

## 4. The charge left by smooth spin fillings

By finite étale pullback and [the Chern numbers on the cover](flat-meridian.md#5-the-grosspopescu-cover),
$$
           \operatorname{PD}_Y(-p_1/4)=(32d/s,0)=(4e,0).
$$
It is four times the free class of any double curve. Thus the constant-support components alone already preclude a gap at any positive multiple, even where all ruling chains have nontrivial shift. The maximal index in the table is attained because $\exp(\overline G)$ is a multiple of $e$ by [the subgroup calculation](section-torsion.md#3-the-remaining-cyclic-factor), and every section component is available for fixed sign. For example, on a cyclic order-eight quotient with primitive $g$, at $m=4$ the chain phase has order two, while the rank-four bundles on each degree-one double curve give the untwisted Picard component.

Consequently, with these orientations, the common kernel of the [smooth spin-filling characters](flat-meridian.md) is populated away from the origin in this model, taking charge conjugates for the opposite ray. This removes a candidate counterexample within the two tests. To apply it to W17 one needs sufficient physical magnetic realizations and a qualifying particle from each required electric sector at the same parameters. No inference is made from an index with cancellations.

[Checks](checks/quotient_vertical.py) enumerate the 37 subgroups, residual orders and point corrections, smooth and singular loop tests, support indices and characteristic degrees.
