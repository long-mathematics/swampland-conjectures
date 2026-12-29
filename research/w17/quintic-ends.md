# Relative periods of all the lines on a quintic

**29 December 2026.** Let $X$ be a smooth quintic threefold and write $L_0,\ldots,L_{2874}$ for its lines on the open specified below. Take integral three-chains $\Gamma_j$ with boundary $L_j-L_0$ for $j=1,\ldots,2874$. For any Kähler metric let $\omega_k$ represent an integral basis of $H^3(X,\mathbb Z)$ by harmonic forms. Set
$$
                  A_{jk}=\int_{\Gamma_j}\omega_k .                    \tag{1}
$$
The array is intrinsic modulo integral entries. These are the real Betti coordinates of the Abel–Jacobi points, up to a unimodular change of basis.

**Result.** All $2874\cdot204=586296$ real entries of $A$ are jointly algebraically independent over the field generated over $\overline{\mathbb Q}$ by the absolute third-cohomology comparison matrices of $X$ and $\bar X$. This holds

1. on a density-one set of Gaussian rational quintics, counted as in [the paired calculation](quintic-periods.md), **conditionally** on the period orbit inclusion there, now for smooth divisor pairs,
2. without that input for almost every complex coefficient list, using locally algebraic de Rham frames over $\overline{\mathbb Q}$ to define the absolute period field.

In particular the cap for **any** nonzero integral degree-zero combination of these lines gives a transcendental reading on **every** nonzero integral test class. Even one such cap, taken modulo integral periods, generates a dense cyclic subgroup of the real torus. These are candidate confined magnetic readings in IIB. Their inclusion in a physical charge group is a separate question. In particular they could not lie in a discrete magnetic superlattice of full rank.

The starting idea is the flat residue lift in [Barez, §§2–4](https://hexagonmath.org/pdf/2612.07067v1#page=3). His Theorem 2 assumes torsion of the Abel–Jacobi image for very general fibers. The quintic is explicitly among the exceptions to the supplied torsion criterion. Here we obstruct a flat lift directly using a pencil with fixed lines. We need no assertion of torsion or vanishing on the quintic.

## 1. The permutation representation

Use the open parameter space of smooth quintics. A general section of $\operatorname{Sym}^5 S^\vee$ on $\operatorname{Gr}(2,5)$, with $S$ the tautological bundle, cuts out the lines. Restriction of degree-five forms to a line is onto, so the incidence is a projective bundle and the general zero scheme is smooth of dimension zero. The count by the top Chern class is
$$
             [x^4y^3]\ (x-y)\prod_{r=0}^5(rx+(5-r)y)=2875,            \tag{2}
$$
using Chern roots $x,y$ of $S^\vee$. The coefficient formula follows by expanding in two-variable Schur polynomials. Only the top rectangle $(3,3)$ integrates to one in degree six, and multiplication by $x-y$ gives the alternants. It also follows that each line has normal bundle $\mathcal O(-1)^{\oplus2}$ by adjunction, splitting on $\mathbb P^1$ and vanishing of its tangent space to the zero scheme.

Ordered pairs of distinct intersecting lines have dimension $4+3+3=10$ and impose 11 conditions on a quintic. The restrictions are arbitrary binary forms agreeing at their intersection, as is seen in coordinate lines. Hence on a dense open all lines are pairwise disjoint. Ordered pairs of skew lines form an irreducible open of dimension 12 and impose 12 independent conditions, again by choosing coordinates. The corresponding incidence is a projective bundle. Over the open of smooth quintics with reduced disjoint lines its projection is finite étale and connected. Thus the line permutation group is doubly transitive.

Write $Z=\coprod L_j$ and
$$
 D=\ker\big(\mathbb Q^{2875}\xrightarrow{\ \sum\ }\mathbb Q\big),
 \quad V=H_3(X,\mathbb Q),\qquad
             0\longrightarrow V\longrightarrow E=H_3(X,Z;\mathbb Q)
                    \xrightarrow{\partial}D\longrightarrow0.         \tag{3}
$$
The sequence follows by integral weak Lefschetz and the exact sequence of the pair, also over $\mathbb Z$ with the corresponding lattices. The permutation action on $D$ is absolutely irreducible. The endomorphisms commuting with the whole permutation action on $\mathbb C^{2875}$ have dimension two, one matrix entry for each orbit on ordered pairs. The trivial constituent already accounts for one.

## 2. A pencil with two fixed lines

Choose two disjoint lines $L,L'$ and a general pencil of quintics containing them. The axis $B$ is a smooth complete intersection surface of type $(5,5)$. The associated total space is
$$
              Y=\operatorname{Bl}_B\mathbb P^4\longrightarrow\mathbb P^1,
       \qquad E_B=B\times\mathbb P^1 .
$$
We justify the genericity needed here.

* On either line, the two normal derivatives can be prescribed arbitrarily at a point. One may multiply an equation of that line by a form vanishing on the other and nonzero at the point. The two by three rank-drop condition has codimension two, so nowhere occurs on the lines for a general pair of equations. Bertini applies off the lines.
* At a point off the lines a quadric through both is a unit locally. Multiplying by cubics gives arbitrary second jets. At two distinct points off the lines one can choose a common such quadric. Cubics prescribe both first jets independently, as seen at two coordinate points. Thus the locus of a degenerate singularity off the lines has codimension at least two in the linear system, by imposing the five singularity conditions and Hessian degeneracy and allowing four parameters. Two distinct singularities cost at least $10-8=2$. Singularity on either line costs at least $3-1=2$. A general pencil avoids all these loci and is transverse to the single-node discriminant, smooth there by freedom to vary the value.
* A general member lies in the open of §1 by the ordered-pair incidence and transitivity of projective coordinate changes on skew pairs. Remove the finitely many bad parameters, and if necessary an additional point, so the base $T$ is a smooth affine curve. Any further finite deletions are harmless.

The signed surface
$$
                 D_Y=(L-L')\times\mathbb P^1\ \subset E_B
$$
is understood as a cycle. It has nonzero class even on $Y_T$. First, $K_B=5h$ gives $L^2=(L')^2=-7$ on $B$ by adjunction. For $i:E_B\hookrightarrow Y$ and $p_B:E_B\to B$, the class of $D_Y$ is $i_*p_B^*(L-L')$. The exceptional normal line has degree $-1$ on the fibers of $p_B$. Therefore
$$
                   \int_Y [D_Y]^2=-(L-L')^2_B=14 .                   \tag{4}
$$
Every deleted fiber $F$ has rational $H_4(F)$ generated by its hyperplane section. For smooth fibers this follows by duality and weak Lefschetz. For a single node the specialization collapses one vanishing three-sphere. More explicitly the Milnor piece is a disk cotangent bundle of $S^3$, collapsing the zero section gives the cone on the link, and the exterior is trivialized over the disk. The sphere is nonzero in the smoothing. In Morse coordinates $\sum_{i=1}^4 u_i^2=t$ the residue generator of the quintic is a holomorphic unit times the residue of $du_1\cdots du_4/(\sum u_i^2-t)$. Its integral over $\sqrt t\,S^3$ for positive $t$ is a nonzero constant times $t+o(t)$ by scaling and the real volume form on the unit sphere. The exact sequence of the collapse now gives an isomorphism on rational fourth homology. The hyperplane section is nonzero by degree.

The kernel of restriction $H^4(Y)\to H^4(Y_T)$ is the sum of the images of the fourth homologies of the deleted fibers, by duality with supports. These images are generated by the product of a fiber class with the ambient hyperplane class. Its square is zero. Equation (4) excludes $[D_Y]$ from the kernel, proving the assertion.

## 3. Full translation group

There is **no flat rational lift of $L-L'$** to relative middle homology over $T$. Indeed such a lift would also live in the pair with just $L\cup L'$ marked. The smaller relative group maps isomorphically onto the preimage of the one-dimensional boundary space in (3), by the pair sequences. By duality, a lift is a flat class of $H^3(X_t\setminus(L\cup L'),\mathbb Q)$ with residue $(1,-1)$. Over the affine curve the family of complements is locally trivial by isotopy of the smooth proper pairs. Since $T$ has the homotopy type of a graph, Leray lifts every such invariant class to the total complement in $Y_T$. The residue in its support sequence must be $(1,-1)$ on the two connected surfaces, by restriction to one fiber. Exactness would give $[D_Y]|_{Y_T}=0$, contradicting §2. Even a lift after a finite cover is impossible by averaging, since the boundary is fixed.

Consider now the Zariski closure $G$ of topological monodromy on (3) over the full open of §1. On the graded pieces its identity component maps onto $\operatorname{Sp}(V)$ and acts trivially on $D$. The first assertion follows from [odd-dimensional monodromy](quintic-periods.md#1-inputs-and-the-paired-family) and the second from finiteness. Choosing a rational vector-space splitting, the kernel of the action on the two pieces is a vector subgroup
$$
                        U\ \subseteq\ \operatorname{Hom}(D,V).
$$
Here a closed algebraic subgroup of a characteristic-zero additive group is a linear subspace, as can also be seen from integer multiples. If $U=0$ then $G^\circ$ is reductive, so (3) splits equivariantly for $G^\circ$. This gives a flat rational lift on a finite cover and hence on the fixed-lines pencil by restriction and averaging. Alternatively the linear equations for an invariant lift over $\mathbb C$ descend to $\mathbb Q$. This is impossible.

Conjugation on $U$ factors through the two graded pieces. Stability under the symplectic group forces $U=V\otimes D_1$ for a subspace $D_1\subseteq D^\vee$ by irreducibility of the standard representation. The entire permutation image preserves $D_1$ by normality. Double transitivity gives
$$
                         U=\operatorname{Hom}(D,V).                   \tag{5}
$$
In particular no assumption of the full symmetric group is necessary.

## 4. Extracting the real entries

Use relative **cohomology** dual to (3). Its kernel over absolute cohomology is the cokernel of $H^2(X)\to H^2(Z)$, of type $(1,1)$. Strictness gives the isomorphism
$$
                      F^2 H^3(X,Z)\ \simeq\ F^2 H^3(X).
$$
Choose a de Rham basis of the right-hand side and its unique filtered lifts on the left. For the arithmetic case all of this is over $\overline{\mathbb Q}$. A harmonic representative of type in $F^2$ restricts to zero on the complex curves. In the filtered cone of restriction it gives precisely the lift, with zero boundary form. Thus relative evaluation is actual integration of that harmonic representative over the chain. This also proves independence from the Kähler metric using the isomorphism and its conjugate.

In detail let $P$ be the $204$ by $102$ absolute period matrix of this basis on the cycles dual to the $\omega_k$. Let $R$ be the $2874$ by $102$ matrix of relative periods on $\Gamma_j$. Use conjugate frames and conjugate chains in $\bar X$, with the latter given the pushed-forward **real** orientations. Their boundaries have opposite orientation to the corresponding complex lines, which just changes a choice of basis in the boundary space. Then
$$
             A=(R\ \ \bar R)(P\ \ \bar P)^{-1}.                      \tag{6}
$$
Indeed $F^2$ and its conjugate are complementary in degree three. Both $R=AP$ and the conjugate equality follow by harmonic linearity. Closed integral additions to the chains shift the rows of $A$ by integer vectors.

For the geometric presentation blow up $X$ along the disjoint smooth curves and use the pair with its exceptional divisor. The pullback on relative cohomology is an isomorphism. Both pairs compute compact support cohomology of the same open complement, or one can collapse the closed member of each pair to a point. The map is filtered, with strictness by mixed Hodge theory. The exceptional divisor is smooth, possibly disconnected. This realizes the system in [OpenAI, §8.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf#page=42), including finite-coefficient comparisons. The union of all lines and the blowup are already defined over the unmarked open by the universal finite étale line scheme and disjointness. Individual labels can be chosen after a finite extension.

## 5. From translations to independence

Take the two-model family of [§1 of the paired calculation](quintic-periods.md#1-inputs-and-the-paired-family) and both relative and absolute comparisons. The two independent geometric factors give, in the connected closure, all the translations of (5) for each factor separately. Topological monodromy gives the same lower bound on the geometric dyadic closure by comparison at finite levels. Indeed Zariski closure of rational matrices extends under scalar extension, by taking linear equations on coefficients in each bounded degree. The finite detection and specialization argument of [§2 there](quintic-periods.md#2-keeping-the-image-after-specialization) applies to the combined integral system. Thus on a density-one set the specialized connected group still contains both full translation spaces. The translation subgroups are defined in rational Betti markings, so containment persists in the rational descent of the orbit theorem.

Fix such a point. Apply [the period orbit inclusion](quintic-periods.md#1-inputs-and-the-paired-family) to the inverse comparisons. In absolute and relative cycle coordinates translations fix the absolute periods and act, with arbitrary complex $2874$ by $204$ matrices $U_1,U_2$, by
$$
           R\longmapsto R+U_1 P,\qquad
           \bar R\longmapsto\bar R+U_2\bar P .
$$
The sign from dualization is absorbed into the arbitrary matrices. The two matrices $P,\bar P$ have full column rank. Hence (6) can be moved to **any** complex $2874$ by $204$ array while keeping both full absolute comparisons fixed. Complex conjugation relates the starting values only. It is not imposed along the complex algebraic orbit.

Clear denominators in a putative polynomial relation on $A$ with coefficients from the absolute period field. This gives an algebraic-coefficient relation on the comparisons. All denominators used in (6) and in the coefficients remain nonzero along the translations. The resulting polynomial on arrays must vanish everywhere, proving the claim. Independence also persists over the algebraic closure of the indicated coefficient field.

For the analytic statement choose local algebraic frames over $\overline{\mathbb Q}$, flat bases and lifts. Any relation holding identically on a ball, after denominators are cleared, complexifies to independent variables for the two factors. Continue it along arbitrary loops in both factors on the open where the frames are regular. Restriction to this open retains the monodromy. At each base point the polynomial therefore vanishes on the product of the monodromy closures. The same translation argument shows that all coefficients vanish wherever the denominators are defined. Excluding zeros of nonidentically zero real analytic expressions and denominators takes only a countable union of measure-zero sets over a countable atlas. This proves the second statement.

## 6. Consequences and scope

Write $m\in\mathbb Z^{2874}$ for multiplicities in the basis $L_j-L_0$, and $q\in\mathbb Z^{204}$ for a test class. For $m,q\ne0$, $m^tAq$ has a nonzero coefficient array, so is transcendental over the absolute period field. No nonzero torus character annihilates the class of $m^t A$, proving density by torus duality. In fact the $2874$ rows freely generate a subgroup modulo integral periods. All conclusions are invariant under changing integral bases, choosing different fillings or relabeling the lines.

For W17 the immediate implication is conditional. If a single such paired arm realizes a confined object, and its measured pairing is (1) up to integral shifts, its annihilator in any electric sublattice of the D3 lattice is zero. Conversely, a discrete superlattice containing the ordinary magnetic lattice has finite quotient, so its elements can give only rational readings. Inclusion of this arm would invalidate that discreteness hypothesis. Consequently a physical test has to distinguish an admissible tube from a configuration with a nonintegral phase alone.

The [checks](checks/quintic_ends.py) cover the enumerative and intersection arithmetic, the rank tests for the pencil, the permutation argument in finite examples and the real reconstruction and translation formulas.
