# The two fixed elliptic curves in degree 25

**30 December 2026.** We test a different abelian surface pencil in which the subgroup of projective translations has **even** order but the characteristic vertical degree is **odd**. We verify the rank of the charge lattice by a node calculation and prove that the two fixed elliptic quintics are rigid on every finite étale cover. The normal calculation uses only the defining equations near the two curves.

## 1. Geometry and notation

Use the first threefold of [Gross and Popescu, Theorem 7.4(1), pp. 47–50 and Remark 7.5](https://arxiv.org/pdf/math/0001089v1#page=47), over $\mathbb C$, with very general parameter
$$
                   y=(0,a,b,c,d,0,-d,-c,-b,-a)\in\mathbb P^3_- .
$$
Write $V=G_y\cap\tau^5 G_y\subset\mathbb P^9$ and $Y=V_{10,y}^1$ for the smooth projective small resolution on the side with abelian fibration $\pi:Y\to\mathbb P^1$. We use their construction of the pencil, the 50 ordinary double points forming the orbit of $\sigma^5 y$, the flop making the exceptional curves sections, and the intersections
$$
   H^3=25,\quad H^2F=20,\quad F^2=0,\qquad
   (H,F)\cdot R=(0,1),\quad (H,F)\cdot l=(1,2).
$$
Here $H$ is the pullback of a hyperplane, $F$ the fiber divisor, $R$ any exceptional section and $l$ the proper transform of the line from $y$ to $\tau^5 y$. In particular $H$ is relatively ample since its morphism is finite on every fiber. We give a rank proof below since the Hodge numbers in that remark are stated without the calculation.

Let $\sigma$ be the cyclic shift and $\tau$ the clock of order ten. The group
$$
   \Gamma=\langle\sigma^2,\tau\rangle\simeq\mathbb Z/5\oplus\mathbb Z/10
$$
acts projectively. It lifts to the small resolution by the invariant surface construction and equivariant flop. The general pencil members in the proof on [p. 48](https://arxiv.org/pdf/math/0001089v1#page=48) are images of level-marked abelian surfaces under alternating diagonal maps commuting with $\Gamma$. Thus $\Gamma$ acts fiberwise by translations on smooth members, preserving the polarization of type $(1,10)$. Choose $R$ as origin. These translations supply all 50 exceptional sections since the action on the nodes is simply transitive.

Separate the coordinates as
$$
   X_i=x_{6i},\qquad W_i=x_{6i+5},\qquad
   u_i=y_{6i},\qquad v_i=y_{6i+5}\qquad(i\bmod 5).
$$
Identify any odd five-vector with its entries at $1,2$, so $u=(-d,b)$ and $v=(a,-c)$. For $A_u(X)_{ij}=X_{i+j}u_{i-j}$ the two Grassmannians impose
$$
                   \operatorname{rank}(A_u(X)\pm A_v(W))\le 2.       \tag{1}
$$
The involution $\iota=\tau^5$ changes the sign of $W$. Its fixed locus on $V$ is the disjoint union of the two smooth elliptic normal quintics $E_X,E_W$ in the coordinate four-planes by [the fixed locus calculation on p. 50](https://arxiv.org/pdf/math/0001089v1#page=50). No node lies there. Both curves are vertical since $\iota$ acts freely on general fibers.

## 2. A free action of order 25

The subgroup $\Gamma_5=\langle\sigma^2,\tau^2\rangle$ acts freely on $V$. In the two coordinate spaces its generators are the same cyclic shift and the same primitive clock. A nonidentity element has five simple eigenvalues on each copy. An eigenvector $s$ is either a coordinate vector for a pure clock, or has all coordinates nonzero by the cyclic recurrence. The projective fixed points thus have the form $(X,W)=(r s,t s)$.

For each such $s$ the locus of $w\in\mathbb C^2$ with $\operatorname{rank} A_w(s)\le2$ is contained in a finite union of lines through zero. Indeed for a coordinate vector the two disjoint pairs give rank four when both entries of $w$ are nonzero. With full support take $w=(1,0)$, giving a weighted five-cycle with every four-vertex Pfaffian nonzero. By (1) the two vectors $ru+tv,ru-tv$ would both have to belong to this finite union. For any two defining linear forms $L,M$, a necessary condition is
$$
                    L(u)M(v)+L(v)M(u)=0 .
$$
This is a nonzero polynomial, also when the lines agree. There are only finitely many choices, and $u,v$ vary independently. This proves freeness and hence also freeness on $Y$.

## 3. Rank from the smoothing directions

A general relative projective motion of the two Grassmannians gives a smooth simply connected Calabi–Yau with $b_2=1$ by [Ottem and Rennemo, introduction](https://arxiv.org/pdf/1706.09952v2#page=1). We show that at least 49 of the 50 vanishing three-spheres are independent over the rationals.

At a node $x$, the two three-dimensional conormal spaces of the affine cones intersect in a line $\mathbb C\nu_x$, since the combined Jacobian has rank five. For an infinitesimal projective motion $M$ of the second factor the local smoothing coordinate has differential proportional to
$$
                              \nu_x M x .                            \tag{2}
$$
Indeed eliminate five independent local equations. The remaining equation has zero linear part in the space variables, and its first variation is the relation between the two normal systems applied to the motion. The ordinary double point has one-dimensional smoothing space given by this constant term. Scalar matrices act trivially in (2).

The [exact calculation](checks/ten_geometry.py) forms all 50 rows $\nu_x\otimes x$ using the five Pfaffians on each side. At $(a,b,c,d)=(1,2,3,4)$ modulo 101, with primitive tenth root 14, the two ranks at every node are three and the combined rank is five. Row reduction gives rank **49** on the motion space. This lower bound lifts to the generic point in characteristic zero. In detail, each conormal and intersection generator is obtained by elimination with pivots nonzero in this reduction. The generic ranks three and five are already known from the node description. The same choices therefore define local bases and nonzero generators on an open set of the characteristic-zero parameter space. A nonzero minor modulo 101 remains nonzero over the cyclotomic function field. The argument does not need smoothness elsewhere in that reduction.

To relate (2) to topology, work over a small ball of motions. The intersection family is a local complete intersection near the central fiber since both factors are smooth and have proper intersection. The relative dualizing line has a nowhere-zero section by adjunction, using $K_{\mathrm{Gr}(2,5)}=-5H$ on both copies and $K_{\mathbb P^9}=-10H$. Near each node the Morse lemma with parameters gives $\sum_{j=1}^4 z_j^2=s_x$, with $s_x$ the smoothing coordinate, and this section is the residue times a holomorphic unit. The period over the small vanishing sphere is
$$
                          s_x\,(c_x+O(\|M\|)),\qquad c_x\ne0 .
$$
Indeed substitute $z=\sqrt{s_x}\,u$ in the residue. The unit contributes its nonzero constant times the nonzero real-sphere integral to the leading term. Odd Taylor terms integrate to zero. The local sphere class is single-valued, since the antipodal map has degree one on $S^3$. A linear relation among the classes in one nearby smooth fiber persists on the connected complement of the local discriminants by transport. Its period relation hence vanishes to first order in every direction. By (2) there is room for at most one independent relation.

Let $M_0$ be the common compact complement with 50 boundary components $S^2\times S^3$. Work over $\mathbb Q$. By Mayer–Vietoris the vanishing spheres span the image of $H_3(\partial M_0)$ in $H_3(M_0)$, embedded in the smoothing, since the smoothing pieces retract onto the $S^3$ factors. By duality for the pair the image of $H_2(\partial M_0)$ in $H_2(M_0)$ has complementary rank in 50. Indeed the two kernels in boundary homology are exact annihilators by the pair sequences and Poincaré–Lefschetz duality. The smoothing kills this latter image, whereas the small resolution retains $H_2(M_0)$ since its pieces retract onto the $S^2$ factors. Thus $b_2(Y)\le 1+(50-49)=2$. The section and line force equality. The same surgeries preserve simple connectivity by van Kampen. The intersection matrix against $R,l$ is unimodular, proving that $H,F$ are an integral basis of $H^2(Y,\mathbb Z)$.

For the characteristic degree use a general hyperplane missing the nodes. On each Grassmannian let $P=c_2(S^*)$ for its tautological bundle $S$. From $T=S^*\otimes(\mathbb C^5/S)$ we get $\operatorname{ch}_2(T)=3H^2/2-P$. Subtracting the ambient tangent contribution $5H^2$ gives $\operatorname{ch}_2(Y)=-2H^2-P_1-P_2$ on the hyperplane. Each $P_i$ is represented on its Grassmannian by $\mathrm{Gr}(2,4)$, a quadric of degree two. The other Grassmannian has degree five, so each term contributes ten to $c_2H$. We obtain
$$
                  c_2H=70,\qquad c_2F=0,\qquad
                  \operatorname{PD}(-p_1/4)=(35,0)                 \tag{3}
$$
in the free degrees, using the trivial tangent and normal of a smooth abelian fiber for the middle equality.

## 4. The normal calculation

Let $E=E_X$. We prove for very general $y$ that
$$
            H^0(E,N_{E/Y}\otimes\eta)=0
                 \quad\text{for every torsion }\eta\in\operatorname{Pic}^0 E ,
                                                                        \tag{4}
$$
including $\mathcal O_E$. The same proof exchanges the coordinate spaces. By adjunction $\det N_{E/Y}=\mathcal O_E$, so these twists are acyclic.

The odd directions identify the normal bundle with the kernel of
$$
     \mathcal O_E(1)^5\longrightarrow\mathcal O_E(2)^5,\qquad
          W\longmapsto A_u(X)\wedge A_v(W).                           \tag{5}
$$
The map has rank three along $E$ by smoothness and the two signs of (1). The curve depends only on $[u]$. Keep this general and specialize $[v]=[u]$ in (5). The map is then the linearization of the quintic equations in its own five coordinates. It has rank three everywhere since the quintic is smooth and cut out scheme-theoretically by the Pfaffians. By the Euler sequence its kernel $N_0$ fits into
$$
                 0\to\mathcal O_E\to N_0\to T_E\to0.
$$
This specialization concerns the matrix along $E$ only. The threefold itself can degenerate there. Rank at most three holds identically since the wedge with a decomposable nonzero bivector has rank three on all bivectors. Thus we have a bundle in a neighborhood of this parameter by properness. For nontrivial torsion $\eta$ the claimed vanishing holds for $N_0$ by the sequence. For each order use the finite étale family of nonzero torsion points of that order over the smooth quintic parameters. Semicontinuity and finiteness exclude only a proper closed subset for that order on the open of constant rank. Taking all orders proves (4) off the trivial twist.

For the trivial twist use the [second matrix in the check](checks/ten_geometry.py). The five $W_i$ are linear forms in $X$ since the quintic is linearly normal. A quadratic vanishes on the elliptic normal quintic precisely when it is in the span of the five independent Pfaffians. Indeed the embedding is projectively normal, giving $15-10=5$ independent quadrics, and the five nonzero Pfaffians have disjoint monomial supports. Substitution in (5), with five auxiliary Pfaffian coefficients for each of the five outputs, thus gives 75 scalar equations in $25+25=50$ unknowns. In the ordering of the script the rows
$$
                     0,\ldots,38,\quad 41,\quad 45,\ldots,49,
                                  \quad 60,\ldots,64
$$
give determinant $-4$ at $u=(1,1),v=(0,1)$. This is an integer polynomial test. It does not assume that this particular specialization is smooth. Generically the kernel is zero, completing (4).

Every connected finite étale cover of $E$ is an isogeny after choosing origins. Its pushforward of the structure sheaf splits into torsion lines by the deck characters. Thus (4) excludes normal sections on every such cover. On a free translation quotient by $K\subseteq\Gamma_5$ it remains true for the images of both quintics, by pullback along the étale map on the curves.

For any stable bundle $U$ of rank $k$ and degree one on $E$, $\operatorname{End}U$ is the sum of the $k^2$ lines in $\operatorname{Pic}^0(E)[k]$. In fact $U\otimes\eta\simeq U$ for those twists by the determinant classification. The resulting line maps into $\operatorname{End}U$ are independent in every fiber by the trace pairing with their inverses. Distinct terms pair to zero since the corresponding nontrivial degree-zero line has no section. Consequently (4) gives $H^0(E,\operatorname{End}U\otimes N_{E/Y})=0$. This is precisely the rigidity needed in the [constant-support argument](quotient-vertical.md#2-two-sources-of-nonvanishing), independent of any classification of the other fibers.
