# A second test in the sixteen-real-curve chamber

**29 December 2026.** On the very same threefolds where the [sixteen exceptional fibers can miss a rank-87 lattice](real-conifold.md), there is a different family of 640 lines. They lie in the quartic K3 fibers of the projection to $\mathbb P^1$. We exhibit a real open where all sixteen exceptional curves cluster as real curves but a nonreal pair of these other lines persists. At generic parameters there, one appropriate difference of the 640 lines has nonintegral readings on all nonzero integral test charges in third cohomology. This tests the assumption that counting only the sixteen vanishing-curve charges suffices.

The status of the two kinds of curve in the physical argument differs. We have no corresponding finite-volume Higgs transition for the lines in the K3 fibers. We prove a restriction on such a transition in §5. We do not infer that all these magnetic readings are physically realized, nor that they can be excluded.

## 1. The two families of curves

On $W=\{s x_1=t x_0\}$ let $h$ denote the hyperplane class from $\mathbb P^4$ and $l$ the one from $\mathbb P^1$. The threefold $X=\{sA+tB=0\}\subset W$ has class $l+4h$. There are two distinct degrees to consider.
* The exceptional curves for projection to $\mathbb P^4$ have $(l,h)$-degrees $(1,0)$.
* A line in a fiber of projection to $\mathbb P^1$ has degrees $(0,1)$. We call these vertical lines.

In particular they give independent integral homology classes, and all lines of the second kind are homologous to each other by weak Lefschetz. For the second count write $W=\mathbb P(E)$ in the convention of sublines for
$$
                E=\mathcal O_{\mathbb P^1}(-1)\oplus\mathcal O^3 .
$$
Use the relative Grassmannian $\operatorname{Gr}(2,E)$, with tautological subbundle $S$. The incidence is the zero locus of a section of the rank-five bundle
$$
                    \operatorname{Sym}^4 S^\vee\otimes\mathcal O(l)
$$
on this smooth fivefold. The full system evaluates onto every fiber since restriction to any line gives arbitrary quartics. Hence for general parameters the zero scheme is reduced and finite.
For Chern roots $x,y$ of $S^\vee$ on a Grassmannian fiber the integral of the fourth Chern class of $\operatorname{Sym}^4 S^\vee$ is
$$
 [x^3y^2](x-y)\left.\partial_t\prod_{j=0}^4(jx+(4-j)y+t)\right|_{t=0}
                             =320 .
$$
The coefficient formula extracts the top Schur class. Compare the quartic pencil coefficient of [Maulik–Pandharipande, Theorem 2](https://arxiv.org/pdf/0705.1653v3#page=7). The pushforward of the untwisted fifth Chern class is a universal multiple of $c_1(E^\vee)$ by the splitting principle and the Grassmann bundle formula. Its coefficient can be tested on $E$ the sum of four identical copies of a line bundle $M$. This tensors the dual tautological bundle on the ordinary Grassmannian by $M^\vee$ and contributes $4\cdot320\,c_1(M^\vee)$, so the coefficient is 320. Thus the count on $W$ is
$$
                   \int_{\mathbb P^1}320(c_1(E^\vee)+l)=640 .         \tag{1}
$$
An infinitesimal deformation in $X$ of a vertical line remains a vertical line. Its map to the base deforms by a constant since the tangent space to such maps is $H^0(\mathcal O_{\mathbb P^1})$ times the tangent of the base at that point. In a moving projective fiber the deformations of a line are precisely its Grassmannian tangent directions. Consequently reducedness gives $H^0(N_{\rm line/X})=0$, and adjunction on the Calabi–Yau threefold gives normal bundle $\mathcal O(-1)^{\oplus2}$.

No such line generically lies in the exceptional divisor. That family has dimension three and containment costs five conditions. For distinct lines over the same base point the incidence has dimension at most nine for skew lines and eight for intersecting ones before imposing the section. Vanishing costs ten and nine conditions, respectively, by quartic restriction in $\mathbb P^3$. Thus all are in distinct fibers. Two lines over distinct base points impose ten independent conditions, by taking the two independent combinations $s_i A+t_i B$. Projected lines meeting on the plane form a proper subfamily and so are absent generically. A vertical line outside the exceptional divisor meets it at one point. Having both quartics vanish there costs one more independent condition after vanishing along the line, by varying the other linear combination. Hence the union with the sixteen exceptional fibers is disjoint on a dense open.

The parameter space of two ordered lines in distinct fibers is irreducible and the section incidence over it is a projective bundle. Thus the action on the 640 lines is doubly transitive. The boundary representation
$$
                D_v=\ker(\mathbb Q^{640}\xrightarrow{\sum}\mathbb Q)
$$
is absolutely irreducible by the permutation commutant test. It is inequivalent to $D_e$, the 15-dimensional representation for the exceptional fibers.

## 2. Fixed pair in a pencil

Fix two general such lines $J_1,J_2$ in distinct fibers of $W$, with skew projections. Change the base frame so they lie at $[1:0]$ and $[0:1]$, respectively. A section containing both requires $A$ to vanish on the first projected line and $B$ on the second. A general member belongs to the open above by the incidence argument. We check the pencil conditions of [the fixed-curve method](quintic-ends.md#2-a-pencil-with-two-fixed-lines).

* Off the exceptional divisor and the fixed lines, projection gives local coordinates. If $s\ne0$ use $A$ divisible by a linear form vanishing on the first projected line but nonzero at the point. This gives arbitrary second jets by varying the cubic. Similarly use $B$ for $t\ne0$. For first jets at two distinct such points, to prescribe at one and vanish doubly at the other, take in addition two linear factors through the other point and missing the first. This leaves a linear factor for the first jet. Reverse the roles to prescribe the second jet of order one independently.
* On the exceptional divisor away from the two projected intersection points with the plane, the first jets of both quartics at the projected point are free by the same linear factors. Values supply value and vertical derivative and the projection has rank three there. Singularity in this stratum costs at least $5-3=2$ conditions. Over the intersection point for $J_1$ but off $J_1$, $t\ne0$ and the $B$ jet still supplies at least four conditions. The stratum has dimension one. The other intersection point works the same way.
* On $J_1$ the two derivatives normal to the line in the fiber can be prescribed by $A$ and the remaining derivative by the value of $B$, even at the intersection with the divisor. Here skewness matters. The cost for singularity is $3-1=2$, and likewise for $J_2$. For two sections the bad normal derivative matrices on either line have codimension two at a fixed point, so a general axis is smooth there.
The incidence estimates give a smooth axis by Bertini and a general pencil with only simple one-node singular fibers away from the divisor and the fixed lines. Indeed singularity off the base requires five conditions at a point, and a degenerate Hessian or a second singularity costs an additional condition after allowing the point to move. Transversality in the pencil follows from the free value at the node, or smoothness of the axis.

On the axis surface $S$ we have $K_S=(l+4h)|_S$, of degree four on each line. Thus $J_i^2=-6$. In the total space obtained by blowing up the axis the surface $(J_1-J_2)\times\mathbb P^1$ has square **12**. As in [the exceptional-fiber pencil](conifold-ends.md#2-the-fixed-fiber-pencil), deleting the bad fibers cannot kill its class, since their fourth homology is generated by restrictions of ambient divisors and their images in the total space pair to zero. For the singular fibers this uses a nonzero vanishing sphere by the local volume-form residue, exactly as in [the quintic fixed-line argument](quintic-ends.md#2-a-pencil-with-two-fixed-lines). A flat lift of the difference would contradict this nonvanishing by the residue sequence over the open curve. In applying the test one can forget all marked curves except the pair because the extension pulled back to this difference is the relative sequence for the pair. Thus the connected monodromy supplies all translations $\operatorname{Hom}(D_v,V)$ for $V=H_3(X,\mathbb Q)$.

For the combined curves the boundary space is $D_e\oplus D_v$ by independence of the two degree vectors. The joint translation subgroup maps onto each of the two separate ones by the common pure projection. It is the full product, since the pure symplectic action on $V$ and the two inequivalent irreducible permutation summands on the boundary admit no shared irreducible constituent between these translation modules. More explicitly the space of multiplicities for the standard symplectic module is a permutation-group submodule of $D_e^\vee\oplus D_v^\vee$ surjecting onto both. Semisimplicity of the finite group and their different dimensions force equality. Restricting to a finite-index subgroup of the full geometric fundamental group after this argument retains the connected translations.

Consequently the [exceptional-set calculation](chain-locus.md) applies verbatim with $m=654$. The single-family period dimension is still at most 86 since the projective orbit transports both curve sets. In the paired parameter test the number of independent readings is $654\cdot174=113796$.

## 3. A nonreal line with all sixteen exceptional curves real

Use the central plane restrictions of [the collision](real-conifold.md#1-sixteen-fibers-near-a-single-curve). Start with real extensions such that in the chart $s=1$, $x_0=x$, $x_1=t x$ the section becomes
$$
  v w^3-u^4+t v^4+(1+t^2)x w^3+(1+t^2)x^2 v^2+x^3 w.                 \tag{2}
$$
For example the last three terms come from $x_0 w^3+(x_0^2+x_1^2)v^2+x_0^3 w$ in $A$ and $x_1 w^3$ in $B$. Set $t=i$, take $\xi^4=i$, and consider the line
$$
                        u=\xi v,\qquad w=0
$$
with parameters $x,v$. At this line the derivatives of (2) in the two normal coordinates $u-\xi v,w$ are $-4\xi^3 v^3,x^3$. Multiplying each by the two linear coordinates of the line gives four independent quartics. The derivative in $t$ is $v^4+2i x^2 v^2$, which completes a basis. Thus the incidence section has invertible derivative in the five line parameters.

By the implicit function theorem a nonreal vertical line persists under small real perturbations of the extensions, still with $t$ near $i$. Keep the central plane restrictions while first moving to a general smooth central threefold by the Bertini argument of [§1 of the collision](real-conifold.md#1-sixteen-fibers-near-a-single-curve). Now make the sixteen-real perturbation there. The nonreal vertical line and its conjugate persist, and the sixteen exceptional curves are all in the same tube as before. Finally restrict to the dense open of §1 for both finite schemes. Each of these open conditions can be met simultaneously in a real Euclidean open of the full parameter space. In particular it contains real algebraic points after removing any further proper algebraic locus. The initial special equation (2) itself need not be smooth.

## 4. Restoring magnetic detection in the chain model

Write $c_D=-\pi$ for the action on $D_v$, where $\pi$ is permutation by real conjugation. By §3 there is at least one transposition. Even if all 640 lines occur in transpositions there is more than one orbit. Thus both eigenspaces in $D_v$ are nonzero. Pick one nonreal line and any line outside its conjugation orbit. Their difference has nonzero components in both eigenspaces. Indeed its image under $\pi$ cannot be proportional to it, since the support changes.

Now apply [the real chamber argument](real-conifold.md#3-exact-common-kernel-at-generic-parameters) with one modification. We no longer have a common tube containing the vertical lines. On a marked ball choose a conjugation-equivariant **rational** splitting by averaging any rational splitting $\gamma$ with $c\gamma c_D$. Hence (2) of that argument holds exactly for rational lifts. On returning to specified integral chains the difference is rational, which cannot change transcendence. Evaluation at the chosen difference on the space of maps satisfying $A c_D=c A$ is onto $V_\mathbb R$. As a result, every nonzero rational test gives a transcendental reading on that difference, for almost all real points of this open and, conditionally, for every real algebraic point off the proper single-family exceptional locus. This includes all tests in the rank-87 lattice missed by the sixteen exceptional curves at those very same points.

## 5. Can these lines be contracted like the sixteen fibers?

In this smooth Kähler chamber write $J=a l+b h$. Weak Lefschetz gives the two-dimensional space and the existence of both curves forces $a,b>0$. Conversely both positive coefficients give a Kähler class by restriction. From the complete intersection class $(l+h)(l+4h)$,
$$
           \int_X J^3=b^2(5b+12a),\qquad
           \int_{\text{fiber}}J^2=4b^2 .
$$
Thus the sixteen curves can shrink at $a=0$ with the cubic volume still positive, whereas $b\to0$ at bounded $a$ collapses the cubic volume and all smooth K3 fibers. The limiting semiample class $l$ maps to the base. There is no supporting nef class in this chamber for a small contraction of just the vertical lines. In the classical metric $-\partial^2\log\int_X J^3$ on this cone the line element is
$$
                    2(db/b)^2+\big(d(5b+12a)/(5b+12a)\big)^2 .
$$
This puts the volume-preserving $b\to0$ limit at infinite length in that metric. No extrapolation to the exact quantum metric is used.

The vertical lines are isolated calibrated curves in the interior. The construction of [oppositely wrapped cylinders and caps](conifold-flux.md) only needs a disjoint homologous pair and applies at the product probe level. But the [fifteen-photon Higgs calculation](higgs-flux.md) uses a different degeneration. One cannot transfer its physical hypotheses merely because the normal bundles of the curves agree. Deciding whether the new pairs are allowed ends matters for either a proof or a counterexample.

The [checks](checks/vertical_lines.py) verify the degree, line incidence derivative, pencil square, dimensions and volume metric.
