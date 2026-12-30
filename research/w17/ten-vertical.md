# Vertical electric support for the degree-25 threefold

**30 December 2026.** Use the very general [first Gross–Popescu pencil of type $(1,10)$](ten-geometry.md), with $\Gamma=\mathbb Z/5\oplus\mathbb Z/10$ and $\Gamma_5=\Gamma[5]$. The involution $\iota$ has fixed quintics and $\Gamma_5$ acts freely. There are seven nontrivial free subgroups of $\Gamma$.

Consider stable pure one-dimensional sheaves of Euler characteristic one, summing over torsion refinements at each free vertical degree $m>0$. Use the perverse sheaf of vanishing cycles with an algebraic orientation datum on coherent sheaves compatible with exact sequences and trivial on moving points, and the [flat swept-cycle line](translation-vanishing.md#5-a-coefficient-system-over-all-supports) of $\chi\in H^3(Y,\mathbb R/\mathbb Z)$ or of a flat class on the quotient in question. We call a degree supported when the resulting hypercohomology is nonzero. This sign assumption is automatic upstairs by simple connectivity. Downstairs it is attainable by [the spin splitting](spin-k-split.md) and in fact automatic here since the free groups have odd order.

On the cover let $g\in\Gamma$ be the point determined by $\chi$ on a smooth fiber and $\alpha\in\Gamma[2]$ the point determined by the sign on the Picard variety. Set $r=\operatorname{ord}(g+\alpha)$, with zero of order one. Changing the convention for the sign of $g$ leaves $r$ unchanged.

| Space | Condition | Supported positive degrees proved here | Vanishing proved here | Degree of $\operatorname{PD}(-p_1/4)$ |
|---|---|---|---|---:|
| Cover | $5\mid r$ | $5\mid m$ | $5\nmid m$ | 35 |
| Cover | $r=1$ | all | none | 35 |
| Cover | $r=2$ | all except 1 and 3 | $m=1,3$ | 35 |
| Six cyclic order-five quotients | any shift | all | none | 7 |
| Full order-25 quotient | any shift | all | none | 7 |

The third row includes the [conic-chain calculation](conic-chains.md), needed beyond the tests below. In particular **every positive multiple of the characteristic charge is supported**. A nonzero order-five part of the shift gives an exact index five on the cover even without fixing the residual order-two sign. The order-five vanishing holds for arbitrary orientations on the individual moduli spaces.

## 1. The free quotient lattice and constant supports

Write $p:Y\to Y/K$ for the quotient, including the identity, and $s=|K|$. Define $d=1$ for $s=1,5$ and $d=5$ for $s=25$. The free divisor basis on the quotient pulls back to $dH,F$. Indeed the fiber divisor comes from the base. A cyclic subgroup admits a linearization of $H$ by rescaling a generator. The two lifts for the full subgroup have commutator a primitive fifth root by the shift and clock matrices. Lifts to the line differ by scalars since $Y$ is connected projective. The obstruction disappears exactly on multiples of five, where commuting lifts may again be scaled to have order five. This proves the basis assertion by [the integral rank calculation](ten-geometry.md#3-rank-from-the-smoothing-directions) and transfer for the kernel of pullback. The quotients are smooth Calabi–Yau since translations on smooth fibers preserve the volume and act trivially on the base.

Both fixed quintics are invariant as sets under $K$. Their images have degree
$$
                            e_* =5d/s .
$$
This is five upstairs and one on **every** nontrivial free quotient. The characteristic charge has degree $35d/s=7e_*$ by (3) of [the same calculation](ten-geometry.md#3-rank-from-the-smoothing-directions) and étaleness. Both have zero pairing with the fiber divisor.

For $e_*\mid m$, use the bundles of rank $m/e_*$ and degree one on either curve. They are stable on the threefold after pushforward, since subsheaves come from the curve. By [the normal calculation](ten-geometry.md#4-the-normal-calculation) the normal term of the tangent sequence is zero and the bundle moduli are smooth elliptic curves by determinant. These are full smooth components since the tangent dimension is one all along the proper injective families. The support cycles are constant, and the [orientation sign on each Picard component](point-orientation.md#1-a-sign-determined-by-the-points) is trivial by the point sign. The normal calculation suffices for that argument, which uses only the determinant of the normal bundle in the alternating $K$-class on the curve. These two components give at least eight dimensions. This proves both quotient rows and covers all multiples of five upstairs.

## 2. Which shift acts on the cover

The section group is exactly $\Gamma$ by [the translation argument](ten-fibers.md#1-translation-at-the-boundary-of-the-pencil). On the smooth base write $\Lambda$ for the local system of integral first homology. Its invariant real vectors vanish, since a nonzero invariant would give a primitive integral one by rationality, hence torsion sections of unbounded order by division. Indeed each fixed torsion point gives a degree-one piece of a finite étale torsion scheme and the resulting section extends by properness over a smooth curve. The fixed space of the real torus modulo its lattice is therefore finite. In a basis it is the common kernel of integral torus homomorphisms $T_i-I$ with zero Lie algebra. Each of these fixed points gives a torsion section, hence belongs to $\Gamma$.

Fiberwise Poincaré duality identifies the restriction of $\chi$ with just such a point $g$. Every $g$ occurs. The section difference $[gR]-[R]$ is torsion by the two free coordinates. Choose a flat difference with integral Bockstein dual to that class. The [path calculation of the edge class](section-torsion.md#2-an-integral-detection-argument-on-the-smooth-locus) identifies its edge on the smooth base with the connecting class of $g$, up to sign, by transporting paths between the sections. The restriction of the flat difference has that same connecting class by taking differences of real lifts. The connecting map is injective by the absence of real invariants. No surjectivity statement about section differences onto the entire torsion group is needed.

The [Picard sign argument](vertical-orientations.md#3-line-bundles-on-a-smooth-abelian-fiber) gives an invariant two-torsion section $\alpha$. On a singular fiber with elliptic double curve $C$, write $p_C:\Gamma\to C$ for the action by translations. The combined flat and sign character on the elliptic parameter of its rulings is dual to $p_C(g+\alpha)$, up to overall sign. Here are the hypotheses of the two specialization calculations.

* The normalized ruled surface has two labeled sections identified by translation. A class pulled back from $H^1(C,\mathbb Z)$ descends to the fiber and extends over a small neighborhood. Pairing with $\chi$ specializes by the fundamental cycle, and paths to $g$ multiplied by ten close in the smooth group on all fibers. This gives the [flat specialization](ruling-phase.md#3-the-loop-of-rulings).
* The sections have opposite nontorsion normal lines and the translation step has infinite order by [the fiber classification](ten-fibers.md). Hence the normalization determinant, the two off-diagonal graphs, the unit calculation on the Picard extension and the line-bundle loop of [the sign specialization, §§2–4](scroll-sign.md#2-a-determinant-on-the-normalization) apply unchanged. They use a rational ruling, independently of its degree in the embedding. A single ruling here is a smooth elliptic family in the sheaf space by the same local endpoint calculation as for a line. The doubled path to $\alpha$ computes the sign on it.

The kernel of $p_C$ is trivial for $e=10$ and is $\langle\iota\rangle$ for $e=5$. In particular it never contains a nontrivial element of $\Gamma_5$.

## 3. The vanishing tests

A stable sheaf here lies scheme-theoretically in a single fiber, with a map of the full moduli scheme to the base as in [the scalar parameter argument](translation-vanishing.md#4-the-moduli-scheme-over-the-base). We find a single translation loop per fiber giving a nontrivial character on every sheaf in the cases of asserted vanishing. The translation group on each fiber has only constant regular functions by [the fiber calculation](ten-fibers.md#6-counting-the-fibers). Thus the [orbit sign and additivity argument](vertical-orientations.md#1-the-sign-as-an-additive-function-of-a-sheaf) applies. A loop with nontrivial combined character kills all the cohomology over that base point by [the circle comparison](translation-vanishing.md#2-a-loop-suffices). If the flat character alone has order divisible by five, even a sign chosen separately on a moduli space cannot cancel it.

On a smooth fiber take integral polarization planes of degrees $1,10$. Both $g$ and $\alpha$ belong to the polarization kernel, so are in the second real plane modulo its lattice. For a cycle with two pure-plane coefficients $j_1,j_2$ we have $m=j_1+10j_2$. Mixed terms do not contribute to the degree. Choose a loop in the second plane with determinant against $g+\alpha$ of order $r$. The combined phase has order $r/\gcd(r,j_1)$ by [the torus sweep and sign formula](quotient-vertical.md#3-vanishing-on-every-fiber). Indeed only the first pure-plane term survives wedging with that loop and the point in the second plane. Thus there is vanishing for $5\mid r$, $5\nmid m$, and also for $r=2$ and odd $m$. For the first test alone one can take the loop against $g$ instead and use just the flat part.

On a singular fiber lift each cycle to the normalization, using a marked section for a component on the double curve. Its numerical class is $j$ times a marked section plus $k$ times a ruling, with $j,k\ge0$ since both generators are nef. Thus
$$
                              m=ej+qk.
$$
The character is the $k$-th power of the ruling character on a lifted parameter loop. For the sweep this follows by homology of the normalization and the constant double curve. For the sign it follows by the [projective bundle calculation modulo points](vertical-orientations.md#2-signs-on-a-scroll). The smooth group maps onto the elliptic parameter with connected kernel, hence surjects on fundamental groups. For $5\mid r$ we can use a loop giving order divisible by five, since $p_C$ is injective on $\Gamma_5$. As $5\mid e$ and $5\nmid q$, the phase stays nontrivial for $5\nmid m$, even with an arbitrary sign.

For $r=2$ the six degree-ten double curves likewise give vanishing in odd degree, since $q=1$ and $k$ is odd. The two degree-five double curves have $q=2$, so neither $m=1$ nor $m=3$ can occur. Applying proper base change over the base proves all asserted vanishings, including vanishing of the derived direct image in these cases.

## 4. The line chains and the boundary of the argument

On each of the six degree-ten scrolls, the structure sheaves of chains of $m$ successive lines give a full smooth elliptic component for each $m\ge1$. Indeed the only identifications in the normalization are the two sections related by the nontorsion step. The [tree stability and tangent calculation](ruling-chains.md#3-smoothness-of-these-components) uses exactly this condition and the two unused endpoints. On a translation loop the character on that component is the $m$-th power of the line character, since the node terms contribute no sign. These loops detect the full character by surjectivity onto the elliptic parameter. Thus $r\mid m$ gives at least 24 dimensions from the six components, proving the remaining support assertions.

For $r=2$ and odd $m\ge5$ the only possible contributions are over the two conic scrolls. The translation test is silent there, since $p_C(\iota)=0$. Degrees divisible by five are already settled by the fixed quintics. For the remaining odd degrees even a class with $j=1$ and $k=(m-5)/2$ is possible numerically. The [attached conic chains](conic-chains.md) realize this numerical possibility and have nonzero twisted cohomology by localization. Thus these degrees are supported even though the line-chain character is nontrivial.

This is a calculation of twisted sheaf cohomology. W17 would additionally require control of the actual qualifying particles, the sublattice hypothesis and the physical magnetic readings at the same vacuum. The [finite checks](checks/ten_vertical.py) verify the quotient lattice arithmetic and the common-loop choices.
