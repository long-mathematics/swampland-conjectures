# The singular fibers of the first Gross–Popescu pencil of type (1,10)

**30 December 2026.** For the very general [degree-25 threefold $Y$](ten-geometry.md), the singular fibers have the following description. The table refers to the small resolution with the exceptional curves as sections.

| Number | Degree $e$ of the elliptic double curve | Degree $q$ of a ruling | Kernel of $\Gamma$ on the double curve |
|---:|---:|---:|---|
| 2 | 5 | 2 | $\langle\iota\rangle$ |
| 6 | 10 | 1 | trivial |

Each fiber is obtained from a ruled surface over the double curve by identifying two disjoint sections by an infinite-order translation. Both normal directions to the double curve have infinite order. In particular the two quintics lie on **different** fibers. Merely knowing the degrees in [the characteristic class calculation](scroll-characteristic.md) would not specify these features.

## 1. Translation at the boundary of the pencil

Every fiber is integral. Indeed any prime component is a divisor of class $aH+bF$ with integral coefficients by [the rank calculation](ten-geometry.md#3-rank-from-the-smoothing-directions). Pairing with $HF$ gives $a=0$, and relative ampleness gives $b>0$. The sum with multiplicities has $b=1$. Cartier fibers on smooth $Y$ have no embedded components.

Let $B=\mathbb P^1$ and $U\subset Y$ be the smooth locus of the map to $B$. It contains every section. We give details showing that $U$ is a commutative group scheme acting on $Y$, with the exceptional section $R$ as identity. Compare [Gross and Pavanelli, Lemma 1.2](https://arxiv.org/pdf/math/0512182v1#page=3) for type $(1,8)$.

Over the open of smooth fibers there is an abelian scheme. On $Z=U\times_B Y$ translation of the second factor by the first defines a birational map over $U$. The total space $Z$ is smooth since $U\to B$ is smooth. Locally on $U$ this map preserves a nowhere-zero top form. Indeed $\omega_{Z/U}$ is pulled back from the base by the Calabi–Yau condition, and a generator restricts to a translation-invariant volume on each smooth fiber. Multiply by a local volume of $U$. The same argument works for inversion on $Y$ over $B$. The inverse maps preserve the corresponding forms as well. By properness over the parameter base these maps are defined at every codimension-one point. The form identity forbids a contracted divisor by the Jacobian criterion. We therefore have isomorphisms off sets of codimension at least two.

On $Z$ let $H'$ be the strict pullback of $H$ from the second factor, and $L=H'-H$. On the general fibers $L$ is numerically trivial. The same holds for the inversion calculation on $Y$. By constancy of intersections in the flat projective family, $L^2=L H=0$ on every surface fiber. Pull back to a resolution of each integral surface. There $H$ has positive square, so the Hodge index theorem gives numerical triviality of the pulled-back $L$, hence also of $L$ on the fiber. Thus $H'$ is relatively ample. Sections of every multiple of the two corresponding divisors agree under strict transform by extension across codimension two, also locally over the parameter base. Taking relative Proj gives an isomorphism everywhere. The action preserves the smooth locus. All group laws hold by density and separatedness. In particular each $\gamma\in\Gamma$ acts on $Y$ by translation by its section $\gamma R$.

This also proves that the full group of sections is $\Gamma$. Translation by any section fixes $F$ and pulls $H$ back to $H+bF$ by the rank and the restriction to a smooth fiber. Preservation of the cube forces $b=0$. The section is therefore contracted by $H$ since $R$ is, hence is one of the 50 exceptional sections.

The morphism to $V$ embeds each fiber in $\mathbb P^9$. Indeed it is injective there and is an isomorphism away from the nodes. At a node the kernel on tangent spaces of the small resolution is exactly the tangent of its exceptional line by the usual local model $(s,t,w)\mapsto(s,t,ws,wt)$. This line is a section so its tangent is transverse to the fiber. The restriction is proper and injective with injective tangent maps, hence a closed immersion in characteristic zero.

## 2. The normalization of a singular fiber

Fix a singular fiber $T$ and put $G=U\cap T$. This connected commutative algebraic group is the dense open orbit. By the structure theorem for connected algebraic groups there is an extension
$$
                1\longrightarrow L\longrightarrow G
                      \longrightarrow D\longrightarrow 0
$$
of an abelian variety by a connected affine group. The group $G$ cannot itself be proper, since $T$ is singular. It cannot be affine either. The fixed point theorem for connected solvable linear groups on complete varieties would give a point of $T$ fixed by all of $\Gamma_5$, contradicting [freeness](ten-geometry.md#2-a-free-action-of-order-25). Thus $D$ is elliptic and $L=\mathbb G_m$ or $\mathbb G_a$.

The closure of $L$ in $T$ has normalization $\mathbb P^1$ with the usual extended action of $L$. Acting on that curve gives a proper birational map
$$
                     f:S=G\times^L\mathbb P^1\longrightarrow T
$$
which is an isomorphism on $G$. The missing locus in $S$ consists of two sections over $D$ in the multiplicative case and one in the additive case. A section maps equivariantly to a closed orbit $C$. It cannot be contracted by freeness of $\Gamma_5$. It maps by a finite étale map of degree $l$ between elliptic curves, since the map is a quotient of $D$ by a finite subgroup up to translation. Consequently $f$ is finite and is the normalization. All the boundary points map into the singular locus since $G$ is the entire smooth locus.

Each boundary section has self-intersection zero. In the multiplicative case the associated line on $D$ is translation-invariant by the group extension, hence has degree zero. In the additive case translation on $\mathbb P^1$ has trivial derivative at infinity, giving a trivial normal line. Thus if $q$ is the degree of $f^*H$ on a ruling, $e$ the degree on $C$ and $h=le$ the degree on a boundary section, we get
$$
                 20=(f^*H)^2=2qh,\qquad qle=10.                    \tag{1}
$$
In the two-section case $h$ is common to both. The action of $\Gamma_5$ on $C$ is faithful by freeness and is by translations preserving $H|_C$, so $5\mid e$. We have $e=5$ or $10$. If $e=5$, the translation by $\iota$ must be trivial on $C$ since it has order dividing two and preserves a degree-five line bundle. Thus $C=E_X$ or $E_W$. Conversely a fixed quintic is singular in its fiber since $\iota$ is translation by a section disjoint from the identity on the smooth locus.

## 3. The multiplicative case

Adjunction gives $\omega_T\simeq\mathcal O_T$. Finite duality for normalization identifies $f_*\omega_S$ with $\mathcal H om_T(f_*\mathcal O_S,\mathcal O_T)$, the conductor. The latter identification is by multiplication in the common function field. Thus as an ideal on $S$ the conductor is invertible, of class $K_S$, and vanishes along each of the two boundary sections. Indeed if a conductor element were a unit at one point above the singular orbit it would be a unit downstairs, forcing normality nearby, impossible along a singular curve. There are no other components of its support. Since $K_S$ has ruling degree $-2$, both sections have multiplicity one.

Locally analytically at a point of an orbit $C$ the normalization is a disjoint union of $k$ smooth branches with marked sections mapping isomorphically to the germ of $C$, by étaleness. The conductor is the ideal of these reduced sections. Modulo it the subring from $T$ is precisely the diagonal copy of $\mathcal O_C$, since $C\subset T$ is a closed smooth orbit. The local ring is therefore the ring of $k$ smooth branches with equal restrictions to that curve. It has embedding dimension $k+1$. The case $k=1$ is smooth and $k>2$ cannot embed in the smooth threefold. Hence $k=2$ and the equation is an ordinary double crossing. In particular one can use coordinates in $Y$ in which $\pi$ has local expression $xy$, absorbing a unit since the divisor is reduced.

There are now two possibilities. If the sections map to different curves they must each give a connected étale double cover. The quotient $f_*\mathcal O_S/\mathcal O_T$ on either curve is the quotient of the pushforward from its double cover by the constants along the sheets, a nontrivial two-torsion line. This quotient has no sections. The normalization sequence then gives $h^1(T,\mathcal O_T)\le h^1(S,\mathcal O_S)=1$. Semicontinuity in the flat family gives at least two, a contradiction. Thus the sections map isomorphically onto the same curve, identified by a translation $\rho$ by equivariance.

Write $N$ for the normal line of one marked section in the ruled surface. The two normal directions in $Y$ to $C$ are $N,N^{-1}$ after identification, since the branches are globally labeled and transverse and translation preserves degree-zero line bundles. If $M=H|_C$, the two restrictions of $f^*H$ to the marked sections show that
$$
                  N^{\otimes q}\simeq t_\rho^*M\otimes M^{-1}       \tag{2}
$$
up to inversion. Indeed subtract $q$ times a marked section from $f^*H$ to obtain a pullback. Thus $N$ has infinite order exactly when $\rho$ does. At degree five this holds by [the normal calculation](ten-geometry.md#4-the-normal-calculation).

At degree ten the rulings are lines. The endpoints cannot coincide since each line embeds, and $2\rho\ne0$ since otherwise the lines above $x$ and $x+\rho$ would coincide, contradicting birationality. Hence $T$ is the union of chords with step $\rho$. Here $\iota$ acts nontrivially on $C$ by its known fixed locus, so $\Gamma$ acts faithfully.

## 4. The additive case

Suppose $e=5$. If $l=1$ the translation by $\iota$ belongs to $L$, impossible since the additive group has no element of order two and the exceptional sections are disjoint. If $l=2$ then $q=1$. The normal of the boundary section in $S$ is trivial and the derivative of $f$ gives a section of the pullback of $N_{C/Y}$ to that double cover. It is nonzero. Indeed the ruling is a line, and tangency to $C$ would put that line entirely inside the fixed four-plane, whose intersection with $V$ is just a smooth quintic. This contradicts (4) of [the normal calculation](ten-geometry.md#4-the-normal-calculation).

Thus $e=10$ and $q=l=1$. Every ruling must be a tangent line to $C$. Otherwise the normalization is an immersion at a point with a unique preimage, hence gives a smooth image germ there by finiteness, a contradiction. Also $\Gamma$ acts faithfully on $C$ as in the degree-ten multiplicative case.

## 5. The exceptional degree-ten surfaces form too small a family

We exclude both tangent surfaces and chord surfaces of torsion step at degree ten. We keep the ambient coordinates fixed throughout this count.

**Parameters for the curve.** The curve $C$ spans $\mathbb P^9$. Its span is invariant under $\Gamma$, the two eigenspaces of $\iota$ are irreducible for the shift and clock, and the curve cannot be contained in either fixed four-plane. Thus $C$ is elliptic normal of degree ten. Up to projective equivalence with its marked translations such an embedding depends on at most one parameter. For a fixed elliptic curve all degree-ten lines are equivalent by translation, and the translation marking of $\Gamma$ has finitely many choices inside its ten-torsion. Two realizations of the same marked curve in the given coordinates differ by a projective centralizer of $\Gamma$, since the marked automorphisms of a nondegenerate complete embedding determine the projective transformations. This centralizer has dimension one. Indeed a commuting projective transformation commutes with lifts up to a character of the finite group. The trivial character subgroup consists of independent scalars on the two inequivalent five-dimensional blocks modulo overall scalar. Hence the embedded $C$ depend on at most two parameters. For each fixed torsion order there are just finitely many choices of step on $C$. The tangent case adds no parameter. These are algebraic families, for example by using a finite level cover for the elliptic curves with marked torsion and the space of projective frames realizing the marked action.

**Odd quadrics on a surface.** For either surface $T$ in this count we claim
$$
                    \dim H^0(\mathcal I_T(2))^{\iota=-1}=5 .        \tag{3}
$$
The 25 mixed quadrics are the odd part for the lift $(X,W)\mapsto(X,-W)$. Write $M=\mathcal O_C(1)$ and identify a quadric with its symmetric tensor in $H^0(C\times C,M\boxtimes M)$. Restriction to the diagonal $\Delta$ surjects onto $H^0(C,M^2)$ by the vanishing below and averaging the swap. The odd part of this target has dimension ten. Indeed the involution on $C$ is a free translation and the linearized degree-20 line descends to degree ten on the quotient. The two characters give that descended line and its two-torsion twist. The kernel among symmetric tensors consists of those vanishing along $2\Delta$, since their first normal derivative is antisymmetric on the diagonal.

For the chords require in addition vanishing on the graph $\Delta_\rho$ of the translation, equivalently also on $\Delta_{-\rho}$. These graphs are disjoint from one another and the diagonal. Restriction from the kernel onto $H^0(\Delta_\rho,M\boxtimes M)$ is surjective. First prescribe arbitrary values on the two graphs interchanged by swap, taking the values to correspond under swap. Lift both and average. For tangent lines the additional condition is vanishing of the second normal coefficient on $\Delta$, with target $H^0(C,M^2)$ since the conormal is trivial. To see the condition, differentiate the identity $Q(x(t),x(t))=0$ twice on a local lift of $C$ for the symmetric bilinear form $Q$. The coefficient of second order in $Q(x(t),x(t+s))$ is $-Q(x'(t),x'(t))/2$. Thus vanishing is exactly containment of the tangent line. Again the restriction is onto by vanishing and averaging, as the square of the conormal is swap-invariant.

For clarity, the required $H^1$ groups vanish on $C\times C$ for $M\boxtimes M$ minus $\Delta$, minus $2\Delta+\Delta_\rho+\Delta_{-\rho}$, or minus $3\Delta$ respectively. A total of $k\le4$ translates of the diagonal leaves an ample line. Pull back along the isogeny $(x,y)\mapsto(x+y,x-y)$ to obtain numerical degrees $20,20-4k$ on the two factors with no mixed part, both positive. Apply Kodaira vanishing. All the restrictions are equivariant for simultaneous $\iota$, which acts trivially on the conormal of $\Delta$ under a translation frame. Each additional target again has odd dimension ten by descent. This gives $25-10-10=5$ as claimed.

**Recovering a finite set of parameters.** If $T\subset V$ for some allowed $y$, the five odd quadrics obtained from the Pfaffians in [Gross and Popescu, p. 48](https://arxiv.org/pdf/math/0001089v1#page=48) span (3). They are the even cyclic shifts of
$$
    -(ab+cd)x_0x_5+bc(x_1x_4+x_6x_9)-ad(x_2x_3+x_7x_8).
$$
Their supports are in different coordinate-sum classes modulo ten. Thus the odd space itself determines the triple of coefficients up to common scale. Equivalently it determines
$$
                     [u_1v_1:u_1v_2+u_2v_1:u_2v_2] ,
$$
so recovers the unordered pair $[u],[v]$ by factoring a binary quadratic.

For each ordering there remains a possible relative scale $\lambda$ between $u$ and $v$. The even equations have the form
$$
          A_u(X)\wedge A_u(X)+\lambda^2 A_v(W)\wedge A_v(W)=0.
$$
The first term does not vanish identically on $T$. Indeed projection of $C$ to the $X$-space has no base point, since $C$ avoids the fixed planes. It factors through $C/\langle\iota\rangle$ by the full degree-five series there, as the five independent coordinates exhaust that space. Consequently a chord projects to a nonconstant line since $\rho$ is neither zero nor of order two. A tangent does too since the quotient is étale and the series embeds. Such a line cannot lie in the smooth quintic defined by the first term. This proves finiteness of the remaining scales for every ordering that occurs in our open family.

We obtain incidence images of dimension at most two for each order, and likewise for tangent surfaces. A very general point of the three-dimensional $y$-space avoids their closures. This step is essential because the moduli count of the curves alone would leave open a positive-dimensional family of parameters containing the same surface.

## 6. Counting the fibers

Only multiplicative fibers remain, with infinite-order translation by §3 and §5. The two fixed curves give exactly two degree-five double curves. The identity $c_2(Y)=\sum [C]$ of [the logarithmic tangent calculation](scroll-characteristic.md#1-where-the-second-chern-class-lives) and $c_2H=70$ now leave $(70-2\cdot5)/10=6$ degree-ten double curves. This proves the table. The normalization has the split form $\mathbb P(\mathcal O\oplus N)$ because of its two disjoint marked sections. In particular the smooth group of a singular fiber has only constant regular functions, by the direct sum of the powers of the nontorsion line $N$.

The [checks](checks/ten_fibers.py) verify the coordinate weights, the recovery of the symmetric product, the degree and kernel choices and the dimensions used in the count. They do not replace the geometric arguments about the normalization or the incidence maps.
