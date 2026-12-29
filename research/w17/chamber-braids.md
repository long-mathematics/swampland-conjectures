# What has to match across a collision wall?

**29 December 2026.** In the [fixed disk problem](collision-test.md#1-the-family-and-the-local-equations), a collision wall may separate two regions of the regular locus. We give a sufficient matching condition across such walls and a counterexample if one matches only conjugacy classes. Both statements are about affine transport. The second is **not** a counterexample to W17.

Retain the cyclic positions on $S^3$, flat equivariant transport off the graphs, the initial regular tuple $H_i=g^i H g^{-i}$ in boundary order, and the assumption that the positions never all coincide. Assume the regular locus is dense. Use parallel transport at the fixed boundary basepoint to identify frames over $S^3$.

## 1. A local condition with no connectedness requirement

Ask for the following comparison property. At each parameter $s$, for any disjoint small open disks about its distinct position values, take all sufficiently nearby regular parameters. Any two of them should admit a braid of their labelled points within these disks that identifies their represented meridians **simultaneously**. The labels are followed to their specified endpoints. The braid can be any motion of distinct points in those disks. It need not be induced by a path of regular parameters.

**Claim.** Under this condition the [missing-label conclusion](missing-label.md) still holds,
$$
              P_{(5)}=[m]+\lambda[v],\qquad
              v=(0,0,3,1)^t,\quad \lambda\in\mathbb F_5 .
$$
In particular $P$ has finite order divisible by five. The condition follows automatically if sufficiently small neighborhoods have connected regular parts as in the earlier argument, by moving along paths in those parts.

Here is a finite-chain proof. Write $\delta>0$ for the minimum, over $S^3$, of the diameter of the five positions. Fix $0<\epsilon<\delta/40$. Choose neighborhoods as in the comparison property with all the disks of radius less than $\epsilon$. Take a finite subcover and include its translates. The disks can be chosen inside the external disk. Use a sufficiently fine equivariant triangulation of $S^3$ such that every closed vertex star is inside a member of this cover and the oscillation of each position on any simplex is less than $\epsilon$. For instance start with the join of two pentagons with the simultaneous shift and subdivide. Take one vertex at the initial regular parameter, using a unitary change of coordinates first.

At each vertex choose an arbitrarily close regular sample, equivariantly and keeping the initial sample fixed. Make the change in each position less than $\epsilon$ and keep the samples of each closed star inside the chosen open set for that star. On each edge choose a comparison braid using one of the endpoint stars. Make the choices on edge orbits, using inverse braids on reversed orientations. Equivariance is possible because the action is free, even on unordered simplices, and the transport is equivariant.

All the braid motions on the edges of a single tetrahedron admit a **common proper partition** of the labels such that pair windings between parts vanish on every face. Indeed use the positions at one vertex of the tetrahedron as reference. Each label on each motion stays within $4\epsilon$ of its reference, by the oscillation, sampling and disk bounds. Join reference positions at distance at most $8\epsilon$ and take components. A shortest chain in one component has at most four edges, hence diameter at most $32\epsilon<\delta$ for the component. Thus the partition is proper. For different components the difference stays in a ball missing zero. This proves the winding assertion, including for an isolated face by taking an incident tetrahedron.

For each oriented face $f$, let $w(f)\in\mathbb F_5^{10}$ be the pair windings around its three edges. These are equivariant and sum to zero with boundary signs on a tetrahedron. For example, sum the argument changes of each difference along its edges. The changes on an edge cancel with those on its reverse even though an individual change need not be a whole turn.

Each face circuit stabilizes the represented tuple. Every vertex tuple is transported from the initial one along edges, so the pair commutators are the initial ones in the given labels. Suppose the claim fails. Then [the row calculation](missing-label.md#1-what-a-stabilizing-braid-can-do) puts the winding of **every** pure stabilizer in the space
$$
                   l_{ij}=a+b(i+j)+cij \pmod5 .
$$
In particular its cyclic norm vanishes. By the [proper partition test](missing-label.md#2-the-remaining-possibility) every nonzero $w(f)$ has to be a multiple of $r_e$, where
$$
                   (r_e)_{ij}=(i-e)(j-e)
$$
and the partition contains the four labels different from $e$ together. Lift such a multiple to the same multiple of the coordinate vector $\mathbf e_e$ in $\mathbb F_5^5$, and lift zero to zero. On a tetrahedron the common partition forces the same $e$ for all nonzero faces. Consequently the lift is an equivariant **cocycle** $\widetilde w$.

Join the initial vertex to its deck translate by an edge path. Following this with its four translates gives an invariant 1-cycle $c_0$. Fill it by a simplicial 2-chain $A$ over $\mathbb F_5$. The value $\widetilde w(A)$ is independent of the filling since $H_2(S^3,\mathbb F_5)=0$, and existence uses $H_1(S^3,\mathbb F_5)=0$. Thus that value is invariant. Its five entries coincide, so its image $w(A)$ vanishes because $\sum_e r_e=0$. On the other hand $w(A)$ is the winding on $c_0$, by cancellation of edge contributions. The braid from the initial vertex to its translate implements the imposed cyclic action by the comparison property and equivariance. As in the [outside circuit calculation](missing-label.md#3-the-circuit-computed-from-outside), it differs from the ordinary cyclic braid by a pure stabilizer. On raising to the fifth power the latter contributes its zero cyclic norm. The former gives a full twist. Thus $w(A)$ has all entries $1$ or all entries $-1$, a contradiction.

This proof needs only the edge motions, equivariance and simultaneous transport of the tuples there. It requires no prescribed paths or higher coherence on faces.

## 2. An explicit family which screens

In the unit disk put the points on its real diameter at
$$
        p_i(s)=\tfrac14\operatorname{Re}(\zeta^i s_1+\zeta^{2i}s_2^2),
        \qquad |s_1|^2+|s_2|^2=1,\qquad \zeta=\exp(2\pi i/5).
$$
They have the required cyclic permutation. The two complex Fourier coefficients and their conjugates give the four nonconstant modes of a real vector of sum zero. In particular the five points cannot all agree. Every direction of such a vector occurs. For prescribed coefficients $(a,b)\ne(0,0)$ take $s_1=t a$, $s_2^2=t b$ where $t>0$ solves $t^2|a|^2+t|b|=1$. All 120 orders occur. The regular locus is dense by real analyticity. In a neighborhood with $s_2\ne0$ the coefficient map to directions is a local homeomorphism by the same formula.

Use the unfluxed $b$ of the [original braid](braided-orbits.md#1-a-closed-configuration-without-a-raw-interchange), put $z=-w/5$ in its notation and use zero RR shift for $H$. Then $P=1$ as a group element, so the exterior translation is zero. In the product formula the two terms involving $Zb$ cancel, leaving $\iota(-w)$, a period since $\rho\in5E$. The [exact check](checks/chamber_braids.py) multiplies the five affine matrices.

To give the flat bundle use two open patches on the complement of the graphs. In disk coordinates $(x',y')$ take
$$
       y'>-d/2,\qquad y'<d/2,\qquad
       d=\min_i |x'-p_i(s)|.
$$
Their overlap has a locally constant subset $I$ of labels lying to the left. Assign a transition $T_I$ from the lower to the upper patch. Use multiplication in traversal order, for example by using the right action on frames. Set $T_\emptyset=T_{\rm all}=1$. For every proper nonempty subset take the ordered product of the $H_i$ in the order given by a cyclic translate of one of
$$
         (0),\quad(0,1),\quad(0,2),\quad(0,1,2),\quad(0,1,3),\quad(0,1,2,3).
$$
These cover each required subset once. Thus $T_{I+1}=gT_Ig^{-1}$, which gives the cyclic identification in both patches. Namely the deck map $s\mapsto\zeta s$ decreases the labels of a given ordered set of positions by one. Identify the frame there back to the starting frame by conjugation by $g$.

A positive meridian enclosing a contiguous block $J$ after a prefix $I$ has value
$$
                          T_I^{-1}T_{I\cup J}.
$$
Base it along the upper side from the left boundary, crossing down just before the block and up just after. In order $01234$ this gives exactly $H_0,\ldots,H_4$, including the last one since their product is the identity. The outer meridian has the identity reading at every parameter.

## 3. What passes the matching test, and what fails

Put $V_i=-B_i w\bmod5$ in the even-form coordinates of the [commutator calculation](collision-test.md#1-the-family-and-the-local-equations). Identify these vectors with RR translations by dividing by five. Then
$$
              [H_i,H_j]=V_i-V_j .
$$
Their differences span a space $W$ of dimension three. At each $i$ the four differences have the unique relation up to scale that their sum is zero. Both assertions are checked over $\mathbb F_5$.

For any nonempty proper $J$ and disjoint $I$, the meridian just displayed differs from **any** product of its labels once each by an element of $W$, by reordering factors. This includes the case $I\cup J$ is the full set since the identity is the product in the original order. Moreover conjugation by $H_p H_q^{-1}$ corrects a product on $J$ by $|J|(V_p-V_q)$. Thus every such discrepancy is realized by conjugation inside the meridian group. This matches individual conjugacy classes and even those of proper clusters. The script also tests all 210 choices of $(I,J)$ directly.

But consider orders $01324$ and $03124$ on opposite sides of a wall where just $1,3$ coincide. Such a wall is attained with $s_2\ne0$ by choosing a general direction on that wall. The first tuple gives $H_1,H_3$ in the two middle slots in question. In the second tuple the value for label 3 is
$$
                         H_0^{-1}H_3 H_0=(V_3-V_0)H_3 ,
$$
writing the central factor multiplicatively here. A braid in the two-point disk can correct that value only by a multiple of $V_3-V_1$. The two vectors are independent.

Even a braid involving **all** strands cannot do this particular comparison. First swap the two by an elementary braid. The remaining difference would be a pure action leaving the other three meridians unchanged. Each of those three winding rows has to be constant modulo five by the unique relation above. By symmetry the three constants coincide. Subtract the all-pairs full twist to that power, which acts trivially. The only remaining possible correction modulo five comes from the same pair $1,3$, already ruled out.

Consequently flatness off the graphs and matching all these conjugacy classes permit screening without a fivefold collision. The local comparison property in §1 gives an additional constraint. Its status for a physical resolution of the affine defects remains to be established.
