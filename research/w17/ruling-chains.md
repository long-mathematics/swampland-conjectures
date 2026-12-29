# The second and third vertical degrees with a flat shift

**29 December 2026.** Use the very general Gross–Popescu cover $X$. At each free degree $(m,0)$ for $m=1,2,3$ the entire moduli of pure stable sheaves of Euler characteristic one, summed over torsion refinements, is the disjoint union of eight smooth elliptic curves. These parametrize chains of $m$ successive rulings. The transgression of a flat three-form shift on such a component is $m$ times the [single ruling character](ruling-phase.md).

Thus an order-eight shift kills all the cohomology at $(2,0)$ even allowing an initial sign local system on each component. The [half-period calculation](exchanged-fibers.md) on its own has integral pairing with $(2,0)$. The electric calculation concerns twisted sheaf cohomology. In degree two even the curves in the families are reducible, so the simple smooth-curve quantization argument would need further justification here.

## 1. The supports

The fiber divisor is nef, so every component is vertical. A simple sheaf has connected support, hence lies set-theoretically in one fiber. Moreover multiplication by a local parameter of the base at that fiber is a nilpotent global endomorphism and therefore zero. One can compute on an open neighborhood of the proper support. The sheaf lies in the fiber scheme-theoretically.

No smooth fiber has an integral curve of hyperplane degree at most three. If it did, its square would be at most $9/16$ by the index theorem, hence zero by evenness and nefness on an abelian surface. It would be a smooth elliptic curve by adjunction and absence of rational curves. An embedding in degree at most three requires a plane cubic. But then all four quadrics vanish on the plane and the plane lies in the threefold. This is impossible since the strict transform of any surface has hyperplane square divisible by 16 by the [divisor basis and cubic](scroll.md#1-degrees-and-the-test-charge).

On a singular fiber a nonruling curve has degree at least eight by the [ruled normalization bound](scroll-index.md#1-the-possible-supports). Label the rulings by $x$ on its elliptic base $D$ and write $L_x$ for the line from $x$ to $x+\rho$. We choose one of the two orientations of the scroll parameter $\rho$. At very general parameter it has infinite order. Thus the connected reduced supports available in these degrees are finite chains
$$
                         L_x\cup L_{x+\rho}\cup\cdots\cup L_{x+(k-1)\rho}.
$$
There are no additional intersections since the elliptic normal embedding separates schemes of length four. Different starting points give different supports. In fact §§2–3 below apply to any simple sheaf supported on such a finite chain, with no degree bound.

## 2. Simplicity excludes multiplicities

First a simple pure sheaf $U$ on the scroll with this set-theoretic support is killed by the ideal of the reduced chain. Here one can use analytic neighborhoods and the equality of algebraic and analytic endomorphisms for coherent sheaves with proper support. On the ruled normalization take small disks about the $k$ ruling parameters, all related by translation. A local coordinate on the first disk transported along the chain and pulled back from the disks gives a function zero along each ruling. The functions agree on identified sections because the gluing is by translation. At the two outside endpoints also use small patches of the unused branches, taking the function there from the neighboring translated disk. These define a single function near the chain on the scroll. Concretely a regular analytic function at a double curve is a pair of functions agreeing on the double curve. The disks can be chosen disjoint for all the finitely many parameters and their outer neighbors.

Multiplication by this function is nilpotent, hence zero by simplicity. Generically on each component the function is a transverse parameter in the scroll. The ideal of the reduced chain therefore acts by zero generically, and its entire image is zero by purity.

On the normalization of the chain take the bundles $V_i$ obtained by restriction modulo torsion, of ranks $r_i\ge1$. The natural map $U\to\bigoplus_i V_i$ is injective by purity. At each node its image contains both summands vanishing at the node and projects onto each branch separately. This follows from multiplication by the conductor, as in [the two-branch calculation](lines.md#3-the-endomorphism-obstruction). Thus the remaining gluing condition at node $i$ is a subspace in the pair of fibers of some codimension $s_i\le\min(r_i,r_{i+1})$. At a smooth point on a single branch there is no gluing condition.

A tuple of global endomorphisms of the $V_i$ preserving those subspaces gives an endomorphism of $U$. Each node imposes at most $s_i(r_i+r_{i+1}-s_i)\le r_i r_{i+1}$ linear conditions, by composing the restriction to the subspace with the projection to its quotient. Riemann–Roch on each rational component gives at least $r_i^2$ endomorphisms. Therefore
$$
 \dim\operatorname{End} U\ \ge\
      \sum_i r_i^2-\sum_{i=1}^{k-1} r_i r_{i+1}
      =\tfrac12\left(r_1^2+r_k^2+\sum_{i=1}^{k-1}(r_i-r_{i+1})^2\right).
$$
Simplicity forces all ranks to equal one. Every node must have a nontrivial gluing or the sheaf splits there. The sheaf is consequently a line bundle on the entire reduced chain.

For Euler characteristic one the total degree is zero. The maximal subsheaf on either side of any cut vanishes at that cut, with Euler characteristic equal to the sum of the degrees on that side. Stability forces both integers to be at most zero since the reduced constant term of a proper smaller cycle would otherwise be larger. Thus all partial sums vanish and every component degree is zero. Since this is a tree the only such bundle is the structure sheaf. It is stable for every ample polarization, because a proper subsheaf has no sections and hence Euler characteristic at most zero.

## 3. Smoothness of these components

The chain $C$ is a local complete intersection in $X$. At a junction of two rulings use coordinates $(x,y,z)$ with the fibration given by $xy$ and $z$ the parameter along the elliptic double curve. The junction ideal is $(xy,z)$ after translating the coordinate so the parameter is zero. The coordinates on the two smooth branches can be chosen from the ruled normalization, where the base coordinates agree along the double curve. They extend to ambient coordinates, with a unit absorbed into $x$ or $y$ in the equation for the fiber. The two unused outer endpoints lie on the critical locus of the fibration.

A normal section of $C$ projects to a constant base displacement, necessarily zero at an unused endpoint by the critical-point condition. Thus at a junction $\delta(xy)=0$ and only the matched displacement $\delta z$ remains. On the smooth part of each ruling the displacement is normal in the ruled surface. It extends across each junction by this local description, and across an unused endpoint by the [single-branch argument](ruling-phase.md#1-the-complete-list-of-degree-one-supports). The normal line of each ruling in the normalization is trivial. Its constant displacement must agree with those of the neighboring rulings through the differential of translation. This gives at most one normal section. There is one since the whole chain translates with its initial point.

As $H^1(C,\mathcal O_C)=0$, the local-to-global Ext sequence gives a one-dimensional tangent space to the stable sheaf moduli. The family of structure sheaves over $D$ is flat, also seen by gluing the successive families by the nodal sections. Its proper parametrization is one-to-one and gives the full smooth component by the tangent bound. This establishes the asserted list for $m=1,2,3$.

## 4. The twist

Use the ordinary canonical orientation of a smooth elliptic component as in [Maulik and Toda, Remark 7.4](https://arxiv.org/pdf/1610.07303v4). For an ordinary flat difference $\chi$ tensor its shifted constant sheaf with the rank-one system whose loop holonomy is the membrane holonomy on the swept three-cycle. Each component of the moving chain contributes one copy of the swept cycle for the first ruling. Indeed its parameter loop is translated by a fixed multiple of $\rho$, homologous to the first loop, and the shared node sections do not contribute to the three-cycle. Hence the character is $m\theta_D(\chi)$.

For a shift with Bockstein of order eight this has order $8/\gcd(8,m)$ on every component. At all three degrees it stays nontrivial after adding any sign character, and the [torus cochain complex](ruling-phase.md#4-the-ground-state-test) is acyclic. The [checks](checks/ruling_chains.py) include the gluing bound, rank and twist examples. No claim about all physical magnetic readings or the completeness of this electric model follows.
