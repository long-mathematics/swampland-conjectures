# Primitive elliptic maps for nonabelian and abelian quotients

**29 December 2026.** Let $X\subset\mathbb P^7$ be a smooth complex intersection of four quadrics with a free action of a group $G$ of order at most 32. Put $Y=X/G$, let $H=\mathcal O_X(1)$ and let $m>1$ be the order of the obstruction to linearizing $H$. Give $Y$ the primitive degree for a line bundle $P$ pulling back to $mH$. No genericity assumption will be made.

**Claim.** Every integral curve of degree one on $Y$ has elliptic normalization. There are finitely many such curves and at least one. The scheme of genus-one stable maps of degree one, with no markings and summed over integral labels, is finite of length
$$
              \boxed{\displaystyle
          \frac{1}{|G|}\sum_{K}|K|\,n(K,m)} .                        \tag{1}
$$
The sum is over **subgroups**, including all conjugates. Use all two-generator abelian $K\subseteq G$ on which the obstruction still has order $m$. The table gives the possible terms. Write $C_a$ for a cyclic group of order $a$.

| $K$ | $m$ | Degree $d$ of the lift | $n(K,m)$ | General calculation on $X/K$ |
|---|---:|---:|---:|---|
| $C_4\times C_2$ | 2 | 4 | 8 | [Two determinants](projective-quadrics.md#2-two-determinants-give-all-the-primitive-curves) |
| $C_4\times C_4$ | 4 | 4 | 4 | [A quartic](four-by-four.md#1-primitive-fourth-root-commutator) |
| $C_4\times C_4$ | 2 | 8 | 16 | [Two Weil signs](four-by-four.md#2-commutator-of-order-two) |
| $C_8\times C_2$ | 2 | 8 | 16 | [Level eight](elliptic-octics.md#4-elimination-and-the-two-counts) |
| $C_8\times C_4$ | 4 | 8 | 8 | [Level eight](elliptic-octics.md#4-elimination-and-the-two-counts) |

Each closed point is the normalization map of a distinct integral curve. Its lift on each connected component of the pulled-back cover is an embedding into $X$. We allow self-intersections of the image in $Y$ and nonreduced points of the map scheme. Thus (1) counts with multiplicity. Finiteness at special parameters matters because the locus with extra group actions may be special in every family in the table.

## 1. Why some subgroup works

Lefschetz gives $\operatorname{Pic}(X)=\mathbb Z H$ and $H^3=16$. The action is projective linear by the complete system of $H$. Its scalar obstruction is in $H^2(G,\mathbb C^*)$. Equivariant descent gives precisely the multiples of $mH$ as pullbacks. The kernel on the Picard group consists of characters. Thus $P$ generates the free divisor lattice. The topological Euler characteristic is $-128$, so $G$ is a 2-group. Each nonidentity element acts freely. It preserves a holomorphic three-form by holomorphic Lefschetz applied to the structure sheaf.

For a finite group the commutator of lifts of commuting elements measures the obstruction on the subgroup they generate. Indeed on an abelian group commuting lifts of cyclic generators can be rescaled to have the prescribed orders. The joint restriction to two-generator abelian subgroups is injective here. Use [Jezernik–Moravec, pp. 1–2, Theorem 1.1 and p. 22](https://arxiv.org/pdf/1307.6533v2#page=2) on the Bogomolov multiplier, identifying $H^2(G,\mathbb C^*)$ with $H^2(G,\mathbb Q/\mathbb Z)$ by the roots of unity and averaging. For the 2-groups of orders $2,4,8,16,32$ the minimum numbers of conjugacy classes are $2,4,5,7,11$, respectively. Each is more than a quarter of the order, the strict threshold in the theorem. The [check](checks/primitive_maps.py) can verify these minima independently with GAP. Since all the orders are powers of two, the maximum commutator order equals $m$. This proves existence of a term before computing it.

Fix such a $K$. A lift of any nonidentity element has trace zero on the eight coordinates by holomorphic Lefschetz on $H$ and Kodaira vanishing. The same holds for its nonidentity powers in the group, so every element has order dividing eight, by rescaling the lift and using the regular character on the cyclic group. Write $K=C_a\times C_b$ with $b\mid a$. Normalize generator lifts $A,B$ to powers $A^a=B^b=1$ with scalar commutator a primitive $m$-th root. In particular $m\mid b$.

The irreducible modules with these relations have dimension $m$, one for each choice of the scalars of $A^m,B^m$. Indeed one eigendirection of $A$ and its $B$-translates give the standard clock and shift. The commuting powers have simultaneous eigenspaces of equal dimension by the vanishing traces. Thus each irreducible occurs with multiplicity $8m/|K|$. Put $d=|K|/m$, so $d\mid8$ and $m\mid d$. The option $d=2$ would require two anticommuting involutions. This is impossible. For any lift $D$ of a projective involution with $D^2=cI$, its trace on the space $W$ of the four equations is $4c$ by subtracting the trace on $H^0(X,2H)$ from the trace on quadratic polynomials. Hence it acts on $W$ by $cI$. Two anticommuting involutions would each act trivially while their product acts by $-I$. This leaves exactly the five rows of the table.
The coordinate representations therefore agree with those in the table after a change of basis and generators. The spaces of equations used there exhaust the possibilities. For clarity,
$$
      \operatorname{tr}(D|W)
        =\tfrac12\big((\operatorname{tr}D)^2+\operatorname{tr}(D^2)\big)
                    \qquad (D\text{ over a nonidentity element}),
$$
using substitution on polynomials. Thus the equation character is fixed. Compatible lifts may be taken inside a finite scalar extension, so equality of characters implies isomorphism. In the first row this gives two equations in each of the two indicated eigenspaces. In the second row the clock has two copies of each sign and the shift exchanges them, with shift square trivial. In the third row the four signs each occur once. In the last two rows the clock gives the four even weights once each, with the prescribed permutation by the other generator. In each case taking all quadratics in the indicated weight spaces and imposing the stated shifts gives exactly the forms in the linked calculations. Equivalently the space of equivariant inclusions of that equation module into the quadrics is open in a vector space. Its smooth free locus is connected and contains our equations. General results for these modules therefore apply on the same parameter space.

## 2. There are no higher-genus primitive supports

Take an integral primitive curve $C$ and pull the cover back to its normalization. A connected component $E$ has stabilizer $J$, is an étale $J$-cover and maps birationally onto its image in $X$ by inspection at the generic point. Put $e=\deg_H E=|J|/m$. Any power $lH$ descending on $X/J$ has degree $l/m$ on the normalization downstairs, so the restricted obstruction still has order $m$. A rational curve downstairs would lift, forcing degree divisible by $m$.

If the normalization has genus at least two, $E$ has genus at least $1+|J|=1+me$. Here $e$ is a power of two at most 16. Degrees one and two are impossible. There is no plane in $X$, since every surface has degree divisible by 16. Thus a degree-four or higher integral curve cannot be planar by the restrictions of the quadrics. In a three-space the common zero locus cannot have a surface component, again by the degree, so two general restricted quadrics bound the degree of the curve by four. For $e=4,8,16$ the minimum projective span dimensions are consequently $3,4,4$. The [Castelnuovo genus bound, (1)](https://arxiv.org/pdf/2408.03715v1#page=1) gives upper bounds $1,5,30$ respectively for the arithmetic genus of the image. All are below $1+2e$.

Thus $E$ is elliptic. Its free action is by translations, since a nonidentity linear part would give a fixed point. Hence $J$ is two-generator abelian and is one of the $K$ in (1). For each such $K$, a proper subgroup cannot retain the same commutator order. Indeed the exponents on pairs are determinants in the two cyclic coordinates modulo $m$, and an odd determinant forces generation modulo two and hence generation of $K$.

It follows in particular that every primitive curve on $X/K$ has connected inverse image after normalization. That lift embeds into $X$. For degree four this follows by the span and completeness of the system. For degree eight the invariant vector span has dimension a multiple of $m$, so its projective dimension is at least five. Castelnuovo now gives arithmetic genus at most three. Any singular point of the image would give at least $|K|$ distinct singular points by freeness, which is impossible. Thus the lifted curve is smooth, and so is its image in $X/K$.

Every unmarked stable map of genus one and degree one has smooth elliptic domain and is birational onto its image. Indeed there is only one positive component, which cannot be rational. A tree of contracted rational components without markings is unstable. Conversely each primitive curve gives exactly its normalization map up to unique isomorphism. In particular there are no stack weights from automorphisms.

## 3. Finiteness, including incomplete linear systems

Fix $K$ and work over $X/K$. The map scheme is proper by [stable-map compactness, Fulton–Pandharipande §4.2](https://arxiv.org/pdf/alg-geom/9608011v2#page=21). There is no boundary by §2. All maps here are embeddings. By pulling back the étale cover they are equivalently smooth $K$-invariant elliptics of degree $d$ in $X$ with free action. This also identifies the local schemes, since embedded maps are parametrized by the Hilbert scheme, and invariant closed subschemes descend along the torsor.

Suppose there were a positive-dimensional complete family. On an irreducible complete curve in it the $j$-invariant of the lifted elliptic is constant because it takes values in the affine line. Fix that abstract elliptic $E$ and a degree-$d$ bundle $L$. There are only finitely many relevant choices of marked translations on it. One can fix the bundle by translation of the origin, with finite remaining choices. After fixing the translations, the scalar characters matching the two projective representations can be chosen from a finite set, since the generators have prescribed powers. Thus there must be a positive-dimensional set of projective intertwiners
$$
     [F]\in\mathbb P\operatorname{Hom}_K(U,V),\qquad
     U=H^0(E,L)^*,\quad V=\mathbb C^8 ,
$$
for some such choice. Both actions here use the same lift relations, and the map on $E$ is obtained by applying $F$ to the degree-$d$ complete embedding.

The linear space of intertwiners has dimension $8d/|K|=8/m$ by the trace computation. Indeed for $U$ the nonidentity traces also vanish by the free translations. The $K$-equivariant condition that all four equations restrict to zero on $E$ cuts a **closed** set of quadrics in this projective space, by quadratic dependence on $F$. No nonzero intertwiner has a base point on $E$. A base point would force a whole orbit of $|K|>d$ points. Every solution therefore gives a map. The map on $E/K$ has degree one for the primitive bundle on $X/K$. Section 2 shows that every solution gives an embedding upstairs, even when $F$ has deficient rank.

For $m=4$ the parameter space is a projective line. For $m=2$ it is a projective three-space, and the solution set contains no surface. In detail, for $d=4$ the two inequivalent two-dimensional blocks of $U$ each map by a two-vector of multiplicities into the corresponding double block in $V$. Vanishing of either two-vector would give an image in a line. For $d=8$ there are four inequivalent two-dimensional blocks each with one scale. Vanishing of two scales would give an image in a three-space. Thus in either case the solution set misses a projective line and has dimension at most one.

Let $D$ denote the reduced union of its curve components. For $m=2$ two general quadrics from the system have no common surface, so $\deg D\le4$. For $m=4$ we have $\deg D=1$ if nonempty. Each component sweeps out a surface spanning $\mathbb P^7$.

* For $d=8$ no component in the three-space of scales can have a scale identically zero since it would meet a second coordinate hyperplane. In the line of scales the same conclusion holds directly. Hence a general $F$ on it is invertible.
* For $d=4$ and $m=2$ both two-vectors vary projectively along each component. Otherwise their fixed direction condition would put a complete curve in a plane where it must meet the line on which that two-vector vanishes. Thus the spans of the images fill both multiplicity spaces. For $d=m=4$ the single multiplicity direction varies over the full projective line.
* The images cannot all be the same curve on a positive-dimensional component. The parametrizations of a fixed image differ only by the finite automorphisms preserving $L$.

The map from $E\times D$ pulls $H$ back to $L\boxtimes\mathcal O_D(1)$. Its total intersection with two general hyperplanes is $2d\deg D$. But each general point of the swept image is counted at least $d^2/|K|=d/m$ times. Indeed in the translations $E[d]$, the subgroup orthogonal to $K$ for the commutator pairing has that order by perfectness. Its lifts commute linearly with $K$. Translating on $E$ and precomposing $F$ with the inverse lift preserves $D$ and the evaluation map, and acts freely on the product. This uses the whole union of components in case they are permuted.

Thus the degree of the reduced image is at most
$$
                    2m\deg D\le16 .                                  \tag{2}
$$
Yet on the smooth $X$ any surface of degree at most 16 must be a hyperplane section, by Lefschetz and the complete hyperplane system. This contradicts the span. Finiteness follows.

## 4. Why the length stays fixed

Vary the four equations over the smooth free parameter open for $K$ in §1. The relative degree-one map scheme for $X/K$ remains proper. One may use a relative projective embedding by a high power of the descended ample bundle and the closed condition of mapping into the indicated fiber. By §3 it is finite over the base.

The ambient Hilbert scheme of $K$-invariant smooth elliptics near each lift is smooth of dimension $8/m$. Indeed $H^1(N_{E/\mathbb P^7})=0$ by the Euler and normal sequences and positivity. Taking the finite-group fixed locus preserves smoothness in characteristic zero. Its tangent dimension is the dimension of the invariants in the normal sections. In the Euler sequence $H^0(\mathcal O_E)$ cancels $H^1(\mathcal O_E)$ in this dimension calculation, and in the normal sequence $H^0(T_E)$ cancels $H^1(T_E)$ because the action is by translations. This leaves the $8/m$ intertwiners above.

In this smooth space times the equation base the condition of lying in $X$ is the vanishing of the restriction section of a bundle of rank $8/m$. Its fibers are
$$
              \operatorname{Hom}_K(W,H^0(E,\mathcal O_E(2))) .
$$
Here the coordinate and equation actions are used consistently on sections. The projective multipliers on the two arguments agree. The rank follows from the trace at the identity, $4\cdot2d$, and zero trace on the second argument at every other group element. Formation commutes with base change by positivity and taking finite-group invariants.

Finiteness forces the expected codimension. The relative scheme is therefore a complete intersection locally and finite flat over the smooth base by the Cohen–Macaulay criterion. Explicitly a system of parameters from the base is a regular sequence in each local ring above it. The length is constant and equals the reduced general count already computed in each row. In particular no entire row can disappear on a locus with additional symmetries.

Finally each degree-one stable map to $Y$ gives a pulled-back $G$-cover of its elliptic domain. Choosing a connected component gives one lifted embedded map to $X/K$, where $K$ is the stabilizer of that component. Conversely such an embedded map pulls back to a connected cover by §2 and hence specifies just that choice on its composite to $Y$. The composite has degree one since the pullback of $P$ is primitive modulo torsion on $X/K$. The local lengths agree. A chosen lift through an étale map extends uniquely under infinitesimal deformation, and no map in question has an automorphism. Thus each point downstairs appears exactly $|G|/|K|$ times in this union of lift schemes, with equal multiplicity, including all conjugate stabilizers. Weighting by $|K|/|G|$ proves (1).

## 5. Matrix data and scope

Here are the inputs from the [Oxford CICY quotient data](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/CicyQuotients/Cicy_Quotients/Cicy_Quotients.html) for configuration 7861. Use the group identifiers there, as in [Braun, Table 1](https://arxiv.org/pdf/1003.3235v1#page=24). Columns $A,B,C,D$ count distinct subgroups giving the full order $m$ with types $C_4\times C_2,C_4\times C_4,C_8\times C_2,C_8\times C_4$ respectively.

| Group | $m$ | $A$ | $B$ | $C$ | $D$ | Length | Records |
|---|---:|---:|---:|---:|---:|---:|---:|
| (8,2) | 2 | 1 | 0 | 0 | 0 | 8 | 1 |
| (16,2) | 4 | 0 | 1 | 0 | 0 | 4 | 2 |
| (16,2) | 2 | 0 | 1 | 0 | 0 | 16 | 1 |
| (16,4) | 2 | 2 | 0 | 0 | 0 | 8 | 1 |
| (16,5) | 2 | 0 | 0 | 1 | 0 | 16 | 1 |
| (16,10) | 2 | 4 | 0 | 0 | 0 | 16 | 3 |
| (16,12) | 2 | 2 | 0 | 0 | 0 | 8 | 3 |
| (32,2) | 2 | 12 | 0 | 0 | 0 | 24 | 4 |
| (32,3) | 4 | 0 | 0 | 0 | 1 | 8 | 2 |
| (32,4) | 2 | 0 | 1 | 2 | 0 | 24 | 1 |
| (32,5) | 2 | 4 | 0 | 2 | 0 | 24 | 1 |
| (32,13) | 2 | 4 | 0 | 1 | 0 | 16 | 1 |
| (32,21) | 4 | 0 | 4 | 0 | 0 | 8 | 8 |
| (32,23) | 2 | 12 | 0 | 0 | 0 | 24 | 2 |
| (32,35) | 2 | 4 | 1 | 0 | 0 | 16 | 1 |
| (32,47) | 2 | 12 | 0 | 0 | 0 | 24 | 6 |

The [script](checks/primitive_maps.py) checks the bounds and arithmetic. Use **--gap** for the independent conjugacy-class check or **--oxford** followed by the path to the [matrix file](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/CicyQuotients/cicyquotients.m) for full enumeration. The latter checks the digest, parses the coordinates without executing the file, generates the projective monomial groups with exact eighth-root phases, and computes the obstruction order and every contributing subgroup. The 45 records give seven linear ones outside the claim and 38 with nontrivial obstruction. These are counts of records, with no assumption of pairwise distinct deformation classes. The table evaluates (1) subject to the smooth free hypothesis. The theorem itself needs no completeness claim for the data.

This rules out an empty **geometric** primitive sector in this whole range, even in the absence of primitive rational curves. Under a genus-one Gromov–Witten interpretation the finite complete intersections have their usual positive lengths. A physical conclusion still needs the relation to a one-particle space. In particular the argument does not transport the [super-rigidity and higher-rank test](projective-quadrics.md#4-the-all-degree-electric-test) from a general member for $K$ to all the special parameters for $G$.
