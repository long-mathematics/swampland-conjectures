# One braid orbit suffices, even across walls

**29 December 2026.** Keep the [fixed disk, cyclic positions, boundary action and unfluxed initial tuple](collision-test.md#1-the-family-and-the-local-equations) over $S^3$. Allow arbitrary closed collision sets, with the single exclusion that the five positions never all agree. Use the flat transport on the graph complement to identify boundary frames over $S^3$.

**Theorem.** Suppose the represented meridians at all regular parameters belong to **one braid orbit**. In other words each regular configuration can be reached from the initial one by a motion of distinct points carrying the labels and transporting the representation of the disk free group to the specified one. The braid may go anywhere in the disk. If regular parameters are dense, then the exterior product $P$ has finite order and
$$
           P_{(5)}=[m]+\lambda[v],\qquad
           v=(0,0,3,1)^t,\quad \lambda\in\mathbb F_5 .
$$
Hence the five-primary part pairs by $4/5$ with $Q-3\rho/5$. This is the [missing-label conclusion](missing-label.md) without a connectedness or [local comparison](chamber-braids.md#1-a-local-condition-with-no-connectedness-requirement) assumption. Individual conjugacy tests cannot replace the orbit assumption by the [screened wall example](chamber-braids.md#2-an-explicit-family-which-screens).

If regular parameters are not dense, the same conclusion holds with one additional condition. At every parameter with **four** distinct positions, permit a formal resolution of the double position into two nearby points, in the initial braid orbit, agreeing on loops outside small disjoint disks around the four positions. Require such a resolution for arbitrarily small disks. For dense regular parameters this follows by taking a nearby regular sample, since the loops outside the disks can be held fixed along a short parameter path. No matching condition at two or three distinct positions is required.

## 1. The two braid choices

Suppose the conclusion fails. Write $M=\mathbb F_5^{10}$ for the unordered pair coordinates and put
$$
        W=\{l\in M:l_{ij}=a+b(i+j)+cij,\quad a,b,c\in\mathbb F_5\}.
$$
Use the following consequences of the [row test](missing-label.md#1-what-a-stabilizing-braid-can-do).

* A pure braid preserving **just one** represented meridian $i$ has row $l_{ij}$ affine in $j$ modulo five. The test uses the one row together with the cyclic closure equation, which always holds for the initial tuple. In fact the action on that meridian is a central correction, the sum of its pair commutators weighted by winding. Consequently the same test holds with any path to that meridian.
* A pure braid preserving the tuple has pair windings in $W$ modulo five. All these statements apply after any transport in the orbit, since meridians only change by conjugation in the meridian group with the given labels.
* The sum of the five cyclic translates of any element of $W$ is zero.

Write $\delta>0$ for the minimum diameter of the five positions and fix $0<\epsilon<\delta/100$. As in the [edge construction](chamber-braids.md#1-a-local-condition-with-no-connectedness-requirement), triangulate equivariantly with the initial parameter a vertex. Require that the oscillation of each position on a simplex be less than $\epsilon$, and that each closed star map into a configuration of disjoint disks of radius less than $\epsilon$. The latter means that each label stays in its specified disk there, with several labels allowed in the same disk. This follows by compactness and continuity.

At each vertex choose a resolved configuration and a representation in the initial orbit, keeping the actual tuple at regular vertices. At a four-position vertex use the additional condition. At a vertex with fewer positions simply separate the labels by arbitrarily small amounts and transport the initial tuple by any braid to them. Make the choices in cyclic orbits. This is consistent since the standard cyclic braid acts on the initial tuple by the imposed boundary conjugation, by [cyclic closure](braided-orbits.md#1-a-closed-configuration-without-a-raw-interchange). Choose the resolutions small enough to stay in the disks of every incident star, with the small vertex disks also contained there.

For every edge $e$ choose two motions between the resolved endpoint configurations.

* A braid $B_e$ compares the representations simultaneously. This exists by membership in the orbit.
* A reference motion $A_e$ stays in the disjoint disks of a star containing the edge. Such a braid exists by connectedness of the labelled configuration space in each disk. There is no requirement that it compare representations.

Use translates and reversals for both choices. Let $d_e\in M$ be the winding modulo five of $B_e$ followed by the reverse of $A_e$. It is equivariant and changes sign on edge reversal. Winding is additive here by following each labelled pair difference, including when the intermediate motions have different endpoint positions.

## 2. Compatible projections at fine partitions

Attach a partition $p_\sigma$ of the five labels to each simplex $\sigma$. Join labels whose actual positions are at distance at most $8\epsilon$ at any vertex of $\sigma$, and take connected components. A face has a refining partition. At one fixed vertex each joined pair has distance at most $10\epsilon$, so each component has diameter at most $40\epsilon<\delta$ there. Thus every partition is proper.

For a partition $p$ write $M_p$ for vectors supported on pairs within its blocks. We need two facts.

1. On a face $f$ the winding of the three reference motions belongs to $M_{p_f}$. Each label stays within $3\epsilon$ of its actual position at a fixed vertex of the face, using the edge disks and the oscillation bound. Between different blocks the difference stays in a ball missing zero.
2. On an edge with at least four blocks, the row of $d_e$ at every singleton label is affine. Indeed both endpoints have at least four actual positions. That label occupies its edge disk alone. Take the based meridian around the disk with its path outside all the edge disks. Its holonomy agrees between the actual endpoints by flatness along the edge, including if there are collisions elsewhere. The chosen resolutions preserve it. The reference motion leaves this same loop available, while $B_e$ transports the entire representation. Their difference therefore preserves that meridian, as required by the row test.

When $p_e$ has at least four blocks, fact 2 implies
$$
                           d_e\in W+M_{p_e}.                          \tag{1}
$$
Indeed choose two singleton rows $i,k$. Any two affine rows agreeing at their common pair extend uniquely to $a+b(i+j)+cij$. To see this, the two slopes fix $b,c$, then one intercept fixes $a$ and symmetry fixes the other intercept. Every further singleton row agrees at $i,k$, hence agrees everywhere. All pairs left over are internal.

For every partition $p$ with at least three blocks,
$$
                             W\cap M_p=0 .                            \tag{2}
$$
A nonzero affine row has at least three nonzero entries, requiring a block of size at least four. For each **three**-block partition choose a linear projection $L_p:M\to W$ identical on $W$ and zero on $M_p$, possible by (2). Make the choices equivariantly. No partition with two, three or four blocks is stabilized by the five-cycle, since an invariant equivalence relation is given by cosets of a subgroup of $C_5$.

Define an equivariant $W$-valued 1-cochain $h$ on edges by
$$
 h_e=
 \begin{cases}
  \text{the unique }W\text{ component in (1)} & \#p_e\ge4,\\
  L_{p_e}(d_e) & \#p_e=3,\\
  0 & \#p_e=2.
 \end{cases}
$$
Here $\#p$ counts blocks. The projections at different three-block partitions need no mutual compatibility on all of $M$. If $p_e$ refines a three-block partition $p$, then $h_e=L_p(d_e)$ by (1) and $M_{p_e}\subseteq M_p$. This restricted compatibility is enough. The [finite check](checks/single_orbit.py) constructs the projections and tests all 85 proper refinements of the 25 three-block partitions.

## 3. Reduction to two blocks

Write $\omega(f)$ for the winding of the three $B_e$ around each oriented face. It takes values in $W$, since the face braid stabilizes the represented tuple. It is an equivariant cocycle, since the argument changes on oppositely oriented copies of every edge of a tetrahedron cancel. The reference winding is $\omega(f)-\sum_{e\subset\partial f}d_e$, with edges oriented by the face.

Consider the corrected cocycle
$$
                         \eta=\omega-\mathrm d h .
$$
It vanishes at every face with at least three blocks. Indeed choose any three-block coarsening $p$ of $p_f$, possibly $p_f$ itself. Project the reference winding by $L_p$. The result is zero by fact 1, while $L_p$ preserves $\omega(f)$ and sends the edge terms to $h_e$.

Now lift $\eta$ to the direct sum of copies of $W$ indexed by the 15 two-block partitions. At a face with two blocks place its value in its own summand, otherwise take zero. The lift is equivariant with the simultaneous cyclic action on partitions and on $W$. It is still a cocycle. In a tetrahedron all faces at which $\eta$ can be nonzero have the **same** two-block partition, since they refine the proper partition of that tetrahedron.

Take an edge path from the initial parameter to its deck translate. Concatenate its five translates to get an invariant cycle $c_0$. Fill by a 2-chain $D$ over $\mathbb F_5$. As in the [edge argument](chamber-braids.md#1-a-local-condition-with-no-connectedness-requirement), evaluation of the lifted cocycle on $D$ is independent of the filling since $H_2(S^3,\mathbb F_5)=0$. Thus its value is invariant. Summing the entries on any orbit of two-block partitions gives the cyclic norm of an element of $W$, hence zero. It follows that $\eta(D)=0$. Also $h(c_0)=0$ by the same cyclic norm. Therefore
$$
                        \omega(D)=\eta(D)+h(c_0)=0.
$$
But $\omega(D)$ is the winding of the actual comparison braids on $c_0$. The path to the translate implements the required cyclic action on the initial tuple. Its braid differs from the standard cyclic braid by a pure stabilizer. Taking the fifth power gives zero cyclic norm from the stabilizer and a full twist from the standard braid, as in the [outside circuit](missing-label.md#3-the-circuit-computed-from-outside). This is nonzero modulo five, the desired contradiction.

The projections subtract a cochain from the winding calculation. They need not be realized by stabilizing braids. In particular this argument does not infer local braid equivalence from global orbit membership. To apply the result to W17 one still needs the physical meridian data, a realization of the end and control of the electric spectrum.
