# Half a magnetic period from exchanging the scrolls

**29 December 2026.** On the very general [Gross–Popescu cover $X$](scroll.md), the degree $(1,0)$ is invisible to all the [translated torsion pairs](translated-pair.md). There is another construction using an **infinite-order** three-cycle and a nontranslation isometry. We prove there are integral cycles and a chain
$$
     [P]\in H_3(X,\mathbb Z),\qquad s_*[P]=[P],\qquad
     \partial W=sP-P,\qquad
                      \int_W\eta_{(1,0)}=\tfrac12\pmod1 .             \tag{1}
$$
Here $s$ is an involution exchanging the singular fibers in pairs and $\eta_{(1,0)}$ is the harmonic four-form dual to a curve charge of the displayed free degree. The period is the exterior flux in the linear product problem with a smooth joined cap. In particular there is a potential magnetic response to [lifting the ruling ground states by a flat shift](ruling-phase.md). Its status as a physical magnetic end in that vacuum requires extra input.

## 1. An involution with two smooth invariant fibers

Use $s:x_i\mapsto x_{5i}$ with suffixes modulo eight. In the [four equations](scroll.md#2-two-equations-at-a-section) it exchanges the roles of the two nearest-neighbor products when necessary and preserves the quadrics as a set. It conjugates the projective translations by $g\mapsto5g$. It preserves the fibration with exceptional sections up to an automorphism of the base. Indeed it takes a general embedded Heisenberg-invariant abelian fiber to another such surface and permutes the nodes, all of which lie on every such fiber in the projective model. Use [Gross and Pavanelli, Theorem 1.1(5)](https://arxiv.org/pdf/math/0512182v1). The induced birational involution of the base extends on $\mathbb P^1$. The lift to $X$ follows by normalizing the graph of the fibration on the projective model, since the morphism from $X$ to the graph is proper, birational and finite by the section property. It preserves $H,A$, so is an isometry of the Ricci-flat Kähler metric by uniqueness.

No singular fiber can be fixed. On its elliptic double curve the linear part of such an automorphism would act by $5$ on the entire eight-torsion. Its integral trace would be $10$ modulo eight, thus $2$ since the absolute trace is at most two. A finite-order linear part with trace two is the identity, which does not induce multiplication by five. The base involution therefore exchanges the eight scrolls in four pairs and has two fixed smooth fibers, denoted $T,T'$.

On the torsion subgroup of $H_2(X)$ the action is multiplication by five by [the section-difference formula](section-torsion.md). Indeed one may change the origin section without changing differences. On $\operatorname{Tor}H_3(X)$ it is also multiplication by five, by duality. We will see that $s$ acts trivially on $H_3(X)$ modulo torsion.

## 2. Invariant two-cycles in the two fixed fibers

Use either $T$ or $T'$. Let $\Lambda=H_1(T)$ with polarization matrix $\operatorname{diag}(J,8J)$ for the standard alternating matrix $J$ of size two. The affine action on the abelian surface induces a linear involution $S$ on $\Lambda$, self-adjoint for this form because it preserves the form and is its own inverse. The action by $5$ on the polarization kernel gives the block expression
$$
                  S=\begin{pmatrix} aI&8B\\ C&dI\end{pmatrix},
                         \qquad d\equiv5\pmod8.
$$
The diagonal blocks are scalar by self-adjointness in size two, and $C=J^{-1}B^t J$. Preservation of the form on the second block gives
$$
                      d^2+8\det B=1.
$$
In particular $\det B=\det C$ is odd. If $e,f$ are the basis vectors of the first block, $e,f,Se,Sf$ span a lattice of odd index. After localization at two, $\Lambda$ is two copies of the regular module for the group of order two.

Write $\Xi=H_2(T)=\bigwedge^2\Lambda$, and similarly $\Xi'$ for the other fixed fiber. The exterior square of two regular modules is the sum of two sign modules and two regular modules. The two internal exterior squares give the signs and the cross terms give the regular modules. Hence on $\Xi$ and $\Xi'$ the invariants are exactly the image of the norm $1+s$. This holds integrally since the quotient is killed by two and vanishes after localization at two. In particular
$$
                     H\cdot q\text{ is even for every }q\in\Xi^s .    \tag{2}
$$
Nevertheless there is a $q\in\Xi$ with $H\cdot q=1$, for instance $e\wedge f$ with the appropriate sign. Its pushforward $Q$ to $X$ has free degree $(1,0)$ and is **integrally invariant**. Indeed the difference $sQ-Q$ is vertical torsion from a smooth fiber. There is no such nonzero class by [§§2–3 of the torsion calculation](section-torsion.md#2-an-integral-detection-argument-on-the-smooth-locus) for $K=0$.

## 3. A relative lattice calculation

All homology is integral. We establish
$$
                 \ker(1+s:H_3(X,T)\to H_3(X,T))
                              =(s-1)H_3(X,T).                        \tag{3}
$$
Equivalently the first group cohomology of the order-two group on this relative module vanishes. The proof uses only the topology of the eight pinches, the two fixed fibers and the global homology ranks.

Let $F$ be the inverse image of the closed disk obtained by removing a small invariant open disk around the value of $T'$. Then $H_3(F,T)$ is the direct sum of eight rank-two groups, interchanged in pairs. To see this, use disjoint small disks about the eight singular values joined by spokes to the value of $T$, equivariantly under the half-turn. The complement outside the small disks retracts relative to their boundaries to the boundary circles and the spokes. Lift the retraction over the smooth bundle. The inverse image of the tree of spokes retracts to $T$. Excision reduces the relative group to one for each disk neighborhood relative to a nearby smooth fiber. The local model is the product of a two-torus and a pinched two-torus, by [Gross and Pavanelli, proof of Theorem 1.4, p. 6](https://arxiv.org/pdf/math/0512182v1). The map on homology from the smooth fiber is onto in degrees two and three, with kernel of rank two in degree two, by Künneth and the collapse of one circle. Thus the local relative group in degree three is free of rank two. This proves the assertion. In particular $H_3(F,T)$ is eight regular modules.

By excision and the oriented normal disk of $T'$, $H_4(X,F)=\Xi'$ equivariantly. The sequence of the triple gives
$$
           \Xi'\longrightarrow H_3(F,T)\longrightarrow H_3(X,T).
$$
The first map kills at least a rank-one subgroup, since intersecting the hyperplane divisor with $T'$ gives a nonzero element coming from $H_4(X)$. The target $H_3(X,T)$ has rank eleven. Indeed $b_3(X)=6$, the image of $H_3(T)$ in $H_3(X)$ is torsion by [the smooth-locus restriction](flat-action.md#1-reduction-to-the-monodromy-of-smooth-tori), and $\Xi\to H_2(X)$ has rank one. Thus the image from $H_3(F,T)$ already has the full rank $16-5=11$. The map is onto integrally since its cokernel embeds in the free group $H_3(X,F)=H_1(T')$. The kernel in $\Xi'$ has rank one, is saturated and generated by the primitive polarization dual $\xi'$ of $T'$. Consequently
$$
                0\to\Xi'/\mathbb Z\xi'\to H_3(F,T)
                                      \to H_3(X,T)\to0.               \tag{4}
$$

For the cyclic group of order two the positive-degree cohomology of a regular module vanishes. In even positive degree the cohomology is invariants modulo norms, and in odd degree it is the kernel of the norm modulo differences. Thus $H^2(\langle s\rangle,\Xi')=0$ by §2 and $H^3(\langle s\rangle,\mathbb Z\xi')=0$ since $\xi'$ is fixed. The exact sequence for the quotient shows $H^2(\langle s\rangle,\Xi'/\mathbb Z\xi')=0$. Now (4) proves (3).

For completeness (4) gives trace $0-(-2-1)=3$ on $H_3(X,T)$ over the rationals. The kernel of $\Xi\to H_2(X)$ has trace $-2-1=-3$. The sequence of the pair therefore gives trace six on $H_3(X,\mathbb Q)$, equal to its dimension. The involution acts identically there.

## 4. Odd norm and the half period

Take an integral cycle representing $q$ in $T$ from §2, with image cycle $Q$. Choose a three-chain $Z$ in $X$ with $\partial Z=sQ-Q$. Then $Z+sZ$ is closed and
$$
                [Z+sZ]\ \text{is odd in }H_3(X)/\mathrm{torsion}.    \tag{5}
$$
In fact the image of $H_3(T)$ in $H_3(X)$ is the **entire** torsion subgroup. This follows from the [ruling specialization](ruling-phase.md#3-the-loop-of-rulings) or directly from (1) of that calculation. Restriction of a flat class with nonzero Bockstein to $T$ is nonzero and real lifts restrict trivially. The torsion linking characters therefore separate the full quotient, forcing surjectivity onto torsion.

If (5) failed, subtract a closed cycle from $Z$ to make the new norm torsion, using the trivial action on free third homology. Thus the relative class of the new $Z$ would be in the kernel of the norm. By (3) it would equal $(s-1)b$ in $H_3(X,T)$. Taking the boundary gives $(s-1)q=(s-1)\partial b$ in $\Xi$. The invariant $q-\partial b$ would have degree one, since $\partial b$ dies in $X$. This contradicts (2).

By the unimodular middle intersection pairing choose an integral three-cycle $P$ pairing oddly with $Z+sZ$. Its class is invariant modulo torsion. Write $u=s_*[P]-[P]$. Then $6u=0$ since $(1+s)u=0$ and $s$ acts by five on torsion. The torsion group is $(\mathbb Z/8)^2$, so $u$ is killed by two and is four times some torsion class. Subtract that class from $[P]$ to arrange integral invariance, without changing the odd pairing. We may now take $W$ as in (1).

The chain $W+sW$ is closed. With invariant harmonic $\eta_{(1,0)}$ the intersection calculation modulo two gives
$$
 \begin{aligned}
  2\int_W\eta_{(1,0)}
     &=Q\cdot(W+sW)\\
     &\equiv(sQ-Q)\cdot W
       \equiv Z\cdot(sP-P)
       \equiv (Z+sZ)\cdot P
       \equiv 1\pmod2 .
 \end{aligned}
$$
The middle equality modulo two is the boundary formula for the transverse intersection of the two chains. Representatives can be taken in general position with the lower-dimensional boundaries disjoint. This proves (1). It would miss the effect to test translations on torsion cycles alone.

## 5. Scope of the end calculation

The [smooth cap construction and projected field calculation](translated-pair.md#2-smooth-caps-with-bounded-transverse-size) only require equality of the two homology classes and apply here. Their two arms now have opposite **free** homology charges. Individual arms can source massless fields. They should be kept at bounded transverse separation when discussing a combined tube. In the projected magnetic field the straight arms still give zero source and the left cap has half-integral exterior flux on the ruling charge. Since $[sP]=[P]$, every ordinary flat change of the three-form has equal integrated holonomies on the two internal cycles, even if the flat background on $X$ breaks $s$.

We have proved an isometry statement for the metric and an integral period in the linear theory. Equality of these holonomies gives no general symmetry of the shifted quantum vacuum. Neither the worldvolume dynamics in that background nor a gravitationally backreacted and endable physical pair has been established. Also a half-integral reading distinguishes odd first degrees and by itself says nothing about even first degrees with zero base charge.

The [checks](checks/exchanged_fibers.py) cover the projective action, the two-local module calculation, ranks, traces, torsion adjustment and intersection parity.
