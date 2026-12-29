# A reflection quartic fills the remaining degrees on the cover

**29 December 2026.** In the [Gross–Popescu threefold with the exceptional sections](scroll.md), a projective involution has a smooth elliptic fixed curve of free degree $(4,8)$. It gives stable sheaves of Euler characteristic one at **every** degree
$$
                       n\in8\mathbb Z_{\ge0},\qquad m>0,\qquad 2m\ge n .
$$
In particular it handles all four families left by [the vertical construction](several-sections.md). Together the two arguments give the following comparison for every one of the 37 translation subgroups $K$, on a very general pencil. Write $d=\max(1,|K|/8)$ and $e=\exp(G/K)$.

* The common kernel of the [relative periods of translated membrane pairs](translated-pair.md) is $e\mid n$.
* In this kernel every nonzero integral site of the closed two-chamber cone $0\le dn\le2m$ has a pure stable one-dimensional sheaf of Euler characteristic one, for every ample polarization. Degrees are modulo torsion.

This comparison leaves open the relation to physical magnetic ends and the unsigned electric spectrum. It only concerns the indicated cone. In particular a sheaf can have deformations, and existence alone does not compute vanishing-cycle cohomology.

## 1. Two quadrics in the fixed plane

Use the [coordinates of the four quadrics](scroll.md#2-two-equations-at-a-section), and set $u=ac$, $v=-b^2$, $w=a^2+c^2$. The involution
$$
                  \gamma:x_i\longmapsto x_{1-i}
$$
takes $f_i$ to $f_{1-i}$ with equation suffixes modulo four. In the plus eigenspace the coordinates are
$$
           (z_0,z_0,z_1,z_2,z_3,z_3,z_2,z_1).
$$
The fixed $\mathbb P^3$ cuts out the two equations
$$
\begin{aligned}
 q_0&=u(z_0^2+z_3^2)+v(z_0z_1+z_2z_3)+w z_1 z_2,\\
 q_2&=u(z_1^2+z_2^2)+v(z_0z_2+z_1z_3)+w z_0 z_3 .
\end{aligned}
$$
At $(a,b,c)=(1,2,3)$ the Hessian determinant of $q_0+t q_2$ is
$$
                 -16(11t^2+26t+11)(19t^2-42t+19).
$$
It has four simple roots. Thus the intersection is smooth at general parameter. Indeed a singular point would be a common zero in the radical of a pencil member, giving a multiple determinant root by the cofactor formula. This is a connected complete intersection by the Koszul resolution, hence a smooth genus-one curve $E$ of degree four by adjunction.

None of the nodes is fixed. For the node indexed by $g\in G$ with the marked point $y$ as origin, coordinate reversal $\iota:x_i\mapsto x_{-i}$ sends $g$ to $-g$ since it fixes $y$ projectively. Composing with the shift gives the reflection, so fixedness of such a node would require $2g$ to be a primitive shift, impossible. The quartic therefore lifts unchanged to the small resolution $X$.

## 2. Its base degree is eight

The reversal acts on the general smooth abelian fiber by inversion with the marked section as origin. Indeed for the level embedding, inversion for a symmetric representative of the polarization is projective and reverses the two translations. The projective centralizer of the shift and clock consists of their products, so the displayed reversal differs from inversion only by translation. It fixes the marked point, which gives the claimed formula when that point is the origin. This is the same centralizer argument as for the [elliptic scrolls](scroll-index.md#1-the-possible-supports). The reflection acts as a translation composed with inversion. On an abelian surface over $\mathbb C$ this has 16 reduced fixed points by multiplication by two.

The diagonal projective transformation $\tau^4:x_i\mapsto(-1)^i x_i$ preserves the fiber and its linear lift anticommutes with the lift of $\gamma$. Thus the two eigenplanes contain eight of the fixed points each. The plus plane meets the general embedded fiber in exactly eight reduced points. This proves $A\cdot E=8$ for $A$ the fiber divisor. This argument computes the actual intersection on $X$ because the fixed points miss the nodes.

## 3. Attaching arbitrarily long chains

In a singular fiber write the scroll rulings as lines joining $x$ to $x+\rho$ on the elliptic normal curve, with $\rho$ of infinite order for the very general choice. On the elliptic curve $\gamma$ has the form $x\mapsto b_0-x$. The ruling parameter therefore transforms by $x\mapsto b_0-\rho-x$. At any of the four solutions of $2x=b_0-\rho$ the endpoints of the ruling are exchanged. A linear involution exchanging their lines has one eigenline of each sign on their span. Thus the plus quartic meets this ruling at a unique point off the double locus, with scheme length one by linear intersection with the plane.

Take successive rulings starting here, with parameters $x+\rho,x+2\rho,\ldots$ after the first. None of the later parameters is fixed since $\rho$ has infinite order. A fixed point on a later ruling would either be off the double locus, forcing the ruling to be invariant, or at an endpoint $x+k\rho$ satisfying $2(x+k\rho)=b_0$. The latter would require $(2k-1)\rho=0$. Thus every later ruling misses $E$. These lines form a nodal chain, with no other intersections by separation of length-four schemes on the elliptic normal curve. The scroll maps isomorphically to its image from the fiber, as checked [here](scroll-index.md#1-the-possible-supports).

For $n=8j>0$ choose a stable bundle of rank $j$ and degree one on $E$, for example by the [étale construction](scroll.md#5-stable-sheaves-throughout-the-two-chamber-cone). It is pure as a sheaf on $X$, has free degree $(4j,8j)$ and Euler characteristic one. Every proper subsheaf has Euler characteristic at most zero. Attach $m-4j$ lines by the [successive kernel construction](several-sections.md#3-adding-any-excess-degree). The resulting sheaf has the desired degrees and the same Euler characteristic bound on proper subsheaves, proving stability. At $n=0$ just use the structure sheaf of a chain of $m$ lines.

## 4. An infinitesimal check

The curve should not be counted as infinitesimally rigid. Its normal bundle on $X$ satisfies
$$
                          h^0(E,N_{E/X})=1
$$
for general parameter. To see this take the minus coordinates $h_i$ specified by writing the pairs $(x_0,x_1),(x_2,x_7),(x_3,x_6),(x_4,x_5)$ as $(z_i+h_i,z_i-h_i)$. In the normal sequence in $\mathbb P^7$ the two directions from the quadrics of the plus plane map isomorphically to the two even equations. The remaining normal directions in the ambient space give $\mathcal O_E(1)^4$. The two odd equations on these directions are the derivatives in $h$ of $(f_0,f_2)$ at $h=0$, up to a nonzero scalar. Denote this two by four linear matrix by $D$.

Global sections of $\mathcal O_E(1)$ are linear forms in $z$, and the quadrics vanishing on $E$ are spanned by $q_0,q_2$. Thus a normal section is a four-vector $l$ of linear forms with $Dl$ a pair of linear combinations of $q_0,q_2$ with constant coefficients. Adjoin the four coefficients as unknowns. The [exact check](checks/reflection.py) finds that the resulting matrix of size twenty has identically zero determinant in $u,v,w$ and rank nineteen at $(1,2,3)$ in the original parameters. The added coefficients are uniquely determined by $l$. This gives the asserted dimension. The calculation alone does not decide whether the first-order direction integrates.
