# A centerless level-four gauge group with a finite set of missing sites

**Free heterotic string test, 29 December 2026.** We give a four-dimensional torus orbifold in which the full connected perturbative gauge group is
$$
                   \operatorname{PSO}(8)=\operatorname{Spin}(8)/(\mathbb Z/2)^2 .
$$
The electric lattice is the root lattice $D_4$. There are no continuous spectator charges. In string units, take all six radii equal to any even integer $R\ge6$. At $q=(1,1,1,1)$ the lightest single string has $\alpha' M^2/4=1$, twice the tree-level comparison value $1/2$. This tests the **centerless prediction** following [Reece and Rudelius (62)](https://arxiv.org/pdf/2603.04494v1#page=20) within their perturbative one-string convention. The candidate has no center to divide out, even if one insists that the *entire* continuous group have trivial center. Compare the [prime-order root examples](../../papers/w17-chl.pdf), which have extra abelian directions.

Here is the full result. For $q\in D_4=\{q\in\mathbb Z^4:\sum q_i\ {\rm even}\}$ let $N=|q|^2$, $o$ the number of odd coordinates and $z,t$ the numbers respectively congruent to $0,2$ modulo four. A site **fails** exactly under the two simultaneous conditions
$$
 \begin{gathered}
 o=4\quad\text{or}\quad (o,z,t)=(2,1,1),\\
 R>\sqrt{N/2}+\sqrt{o/2}.
 \end{gathered}                                                     \tag{1}
$$
The count is of individual weights, including both signs.

| $R$ | Failing with two odd entries | Failing with four | Total |
|---:|---:|---:|---:|
| 6 | 2,208 | 512 | 2,720 |
| 14 | 104,448 | 31,456 | 135,904 |
| 24 | 1,032,576 | 324,448 | 1,357,024 |

In particular **every sufficiently large charge passes** at each fixed radius. The order of the limits in charge and radius matters. For $R\ge14$ the least index of an everywhere passing sublattice is eight, achieved by exactly seven lattices. The unique Weyl-invariant one at this index is $2\mathbb Z^4$.

The test uses the Cartan-weight formulation and the [tree-level prescription of Heidenreich, Reece and Rudelius, (3.7)–(3.17) and the orbifold discussion on p. 18](https://arxiv.org/pdf/1606.08437v3#page=16). We separate the calculation from two important issues. Two massless gauge bosons already carry $q=(1,1,1,1)$ together. Exclusion of an interacting particle cannot be inferred from the free test. Also a noncentral magnetic meridian could act on the roots themselves. Thus the result challenges the central-quotient explanation at tree level and leaves the general [magnetic inclusion](README.md) open.

## 1. A free action and its gauge lift

Start with the supersymmetric $\operatorname{Spin}(32)/\mathbb Z_2$ string and a rectangular six-torus with coordinates $x_i,y_i$, $1\le i\le3$, in complex pairs $x_j+\mathrm i y_j$. Set the torus antisymmetric tensor and the continuous Wilson lines to zero in the parent. Write $n,w$ for integer momentum and winding labels in each circle. An ordinary half translation $S$ acts by $(-1)^n$. Use also $D$ acting by $(-1)^{n+w}$, a simultaneous ordinary and dual half translation. Both commute with the reflection in their circle since the signs are unchanged by negation.

Take four generators $g,h,u,v$ of $F=(\mathbb Z/2)^4$.

| Generator | Pairs reflected | Additional circle operations | Gauge matrix on the four blocks |
|---|---|---|---|
| $g$ | 2 and 3 | $D$ on $x_1$ | $X_1$ |
| $h$ | 1 and 3 | $D$ on $x_2,x_3$ | $X_2$ |
| $u$ | none | $S$ on $y_1$ | $Z_1$ |
| $v$ | none | $S$ on $y_2$ | $Z_2$ |

The rotations lift through $SU(3)$ on right fermions, so exactly one of the four chiral supercharges of the parent internal spin representation is invariant. The right lift is trivial on $u,v$. For a nonidentity rotation $g,h,gh$ the unreflected pair is respectively 1, 2, 3 and its $x$ circle has $D$. Without rotation, any nonidentity element has an ordinary half translation. In particular the action on the original coordinates is free and every nonidentity twist requires half winding in at least one *unreflected* direction.

For the gauge action let $\mathbb R^{32}=W\otimes\mathbb R^8$, with orthonormal basis $e_a$ of $W$ indexed by $a\in\mathbb F_2^2$. With $\epsilon_i$ the two basis vectors put
$$
 X_i e_a=e_{a+\epsilon_i},\qquad Z_i e_a=(-1)^{a_i}e_a .
$$
These real matrices have determinant one. The anticommutations $X_iZ_i=-Z_iX_i$ prevent using them as commuting operations on bare vector fermions. We use the **bosonic gauge lattice theory** $D_{16}^+$, with roots of length squared two and the chirality in which the half-integral vectors have even sum. Its level-one current zero modes give the connected inner action of the semispin group, with global form as in [Kaidi, Tachikawa and Yonekura (2.2)](https://arxiv.org/pdf/2411.04344v1). The representation of $SO(W)$ on eight copies lifts to $\operatorname{Spin}(32)$ since the induced winding on $\pi_1$ is eight times the generator. In the gauge theory $-I_W$ acts trivially. For example split the eight real coordinates into four planes and diagonalize the action on each complex four-vector. The operation $-I_W$ can be realized by the shifts $(1/2,-1/2,1/2,-1/2)$ on each row. The full vector belongs to the self-dual $D_{16}^+$, so all vertex phases are one. This gives a genuine action of $F$ on the parent.

Each nonidentity gauge operation, represented by $X^p Z^d$ for two bit vectors $p,d$, has trace zero on $W$ and square $(-1)^{p\cdot d}$. Conjugate it inside $SO(W)$ to two plane rotations. In the four complex rows just described, the momenta in its twisted module have the form $P\in D_{16}^++V$ with the shift determined by
$$
 \begin{array}{c|c|c}
 p\cdot d &\text{row up to order and plane orientations}& V^2\\ \hline
 0 &(0,0,1/2,-1/2)&2\\
 1 &(1/4,-1/4,1/4,-1/4)&1
 \end{array}                                                       \tag{2}
$$
Here $V^2$ uses all sixteen entries. This follows by diagonalizing the inner action and using the ordinary lattice shift module. Equivalently a phase $e^{2\pi i P_0\cdot V}$ for every untwisted momentum $P_0$ specifies the twisted momentum coset by mutual locality and self-duality. The sign convention for $V$ is immaterial since $2V\in D_{16}^+$. The diagonalization of a given element leaves the common $SO(8)$ Cartan fixed. We do not assume that all four matrices are simultaneously toral.

## 2. Anomaly check including mixed terms

We use the standard finite gauging construction. See [Giaccari and Volpato, §2.1](https://arxiv.org/pdf/2210.10034v3#page=9) for the associator obstruction and [Robbins, Sharpe and Vandermeulen, (3.2)–(3.9)](https://arxiv.org/pdf/2106.00693v1#page=15) for its cyclic phases. We include a spin check since cyclic tests need not detect arbitrary finite-group anomalies and one must account for the right GSO projection. Compare [Cheng and Parra De Freitas, §§2–4](https://arxiv.org/pdf/2604.19634v1), who treat cyclic heterotic examples with a different parent.

**Detection in the group at hand.** The spin anomaly group for an elementary abelian 2-group of rank $l$, after removing the pure gravitational term, has size
$$
 8^l4^{\binom l2}2^{\binom l3}.
$$
Use [Grigoletto and Putrov, (4.13)–(4.17) and Tables 2–4](https://arxiv.org/pdf/2106.16247v2#page=44). Restrictions to cyclic subgroups are injective as a collection. Indeed in $\mathbb Z/8$ units, pullbacks of a cyclic generator restrict to the bit parities $\bigoplus_{i\in S}a_i$ on an element $a$. Taking integer linear combinations gives the functions
$$
 a_i,\quad 2a_i a_j,\quad 4a_i a_j a_k .
$$
This follows by expanding a parity in ordinary integers. These functions generate a group of the displayed size by evaluation on supports of sizes one, two and three successively. Thus they exhaust the possible anomalies and the restrictions detect them. In particular the test includes mixed three-generator terms.

**Cyclic restrictions.** In the order-two case a bosonic cyclic anomaly contributes either 0 or 4 in these units. The nontrivial bosonic class evaluates to $-1$ on $\mathbb{RP}^3$ with its tautological class by the cubic cup product, so remains nontrivial on spin manifolds. Equivalently the signature in the cyclic twisted sector is whether the conformal spin is 0 or $1/4$ modulo $1/2$, after the common gravitational contribution is removed.

* In the bosonic gauge lattice, (2) gives spin $V^2/2=0\bmod 1/2$. Terms from the original lattice and the cross term respect this congruence. Thus the full gauge action has zero anomaly.
* A reflected compact boson contributes zero. Including either shift on a reflected coordinate still gives a symmetry conjugate to the reflection by a torus of momentum and winding phases, with the same oscillator ground dimensions on both sides. On an unreflected circle, $S$ shifts winding by $1/2$ and contributes zero modulo $1/2$. The operation $D$ shifts both labels by $1/2$ and contributes $1/4$ modulo $1/2$ by the spin $nw$. Thus a nonidentity rotation always contributes 4 from the bosons, and a pure translation contributes zero.
* In light-cone variables there are eight transverse real right fermions. A sign on one real chiral fermion gives a generator of the cyclic spin anomaly up to sign. A nonidentity rotation flips four, contributing 4 modulo eight. Including the right fermion parity as an extra generator changes the count to its complement, still four. With no rotation one has zero or eight signs. This checks all restrictions also on $F$ times the right parity. The bosonic gauge lattice already includes its choice of chirality.

The total is zero in every case. The geometric spin lifts form a group since they come from $SU(3)$, and preserve the worldsheet supercurrent with the indicated geometric actions. The left current action is a separate anomaly-free factor. For definiteness use the right supersymmetric projection and choose no additional discrete torsion coupling $u,v$ to right fermion parity. The torus and right-fermion anomaly cancels on its own, so one may combine its trivialization with that for the gauge factor and gauge the diagonal action. For the pure $u$ sector below the only right twist on the torus is the geometric half translation. This check uses the action on the gauge lattice theory directly. Treating the anticommuting four-dimensional lifts as a commuting representation before the left GSO projection would not be valid.

## 3. Connected gauge group and mass normalization

Write $\mu=\alpha' M^2/4$. The contributions of an unreflected circle to the two mass operators are
$$
              \tfrac14(n/R+wR)^2,\qquad \tfrac14(n/R-wR)^2 .
$$
The left intercept is $-1$. On the right, the other contributions including the intercept are nonnegative after the supersymmetric projection. For a twist rotating two pairs, in the NS sector four reflected real bosons and four sign-twisted real fermions give $8/16=1/2$, canceling the NS intercept. In the R sector the changes in bosonic and fermionic ground dimensions cancel. Pure translations preserve the usual GSO projection. The left twist contributions before intercept are nonnegative as well. With any nonzero winding along an unreflected circle, averaging both mass equations gives $\mu\ge R^2/16-1/2>1$ for $R\ge6$. All nonidentity twists therefore lack massless states, and so do all nonzero windings of the parent.

At zero winding a massless vector must have all torus momenta zero. The geometric rotations have no common fixed direction, removing the torus vectors on both sides. The invariant gauge currents form precisely the diagonal $\mathfrak{so}(8)$. The two $Z$ signs first retain four copies, and the two $X$ permutations act transitively. The level is four. In the same notation, the invariant adjoint matter from the three internal complex right polarizations gives three adjoint chiral multiplets, since each geometric character occurs once in the permutation action on the four copies.

For a momentum matrix $P$ in any sector the four Cartan weights are $q_i=\sum_a P_{ia}$. The rows of the shifts (2) sum to zero. The sums of four integral or four half-integral entries are integers, and their total is even. Oscillators in the diagonalized lattice description are Cartan neutral. Thus all weights lie in $D_4$ and the gauge roots already generate it. The faithful connected perturbative gauge group is adjoint. This statement about the continuous group allows additional finite symmetries.

The Cartan metric of the currents is $4 I_4$. The comparison in (3.17) of the cited tree-level argument is
$$
                         \mu\le A:=N/8 .                             \tag{3}
$$
It is the squared norm of the diagonal projection divided by two. In the covering theory a Cartan field along this invariant direction survives the quotient, and there are no extra twisted massless fields to source. This uses the toroidal tree comparator in the invariant sector. It does not settle quantum changes of long-range forces or the spectrum of color charges in the interacting theory.

## 4. Untwisted weights

At fixed $q$ minimize $h=P^2/2$ on $D_{16}^+$ before projection. For four integers of sum $q_i$, the minimum occurs when they differ by at most one, by moving a unit from the largest to the smallest. For $r_i=q_i\bmod4$ the excess above $q_i^2/8$ is $r_i(4-r_i)/8$. Four half-integers give the same formula with $r_i$ shifted by two modulo four. The integral or half-integral choice is global. Both satisfy the sum parity since $q\in D_4$. Therefore
$$
                 h_{\min}=A+\frac{3o+4\min(z,t)}8 .                  \tag{4}
$$
This is an integer. A necessary condition for passing with no gauge twist is $h_{\min}-1\le A$, excluding exactly the first line of (1).

We show this condition suffices in the untwisted sector, setting all windings to zero. The neutral site may use the graviton. At nonzero charge take a minimizing momentum and match levels with one right external NS fermion and $h_{\min}-1$ right external boson oscillators of mode one. In light-cone quantization these excitations are available for every integer $h_{\min}\ge1$.

* With strict inequality the margin is at least $1/4$. Choose momenta 0 or 1 on $y_1,y_2$ to cancel the two $Z$ signs, and momentum one on each of $x_1,x_2,x_3$. The additional term in $\mu$ is at most $5/(4R^2)$. The orbit under $g,h$ now has four distinct geometric momentum labels, so the projection is nonzero.
* With equality $z=t=2$, $o=0$. Write $q_i=4k_i+2{\bf1}_{i\in J}$ with $|J|=2$. Choose any two blocks $B$ and take
  $$
        P_{ia}=k_i+{\bf1}_{i\in J}{\bf1}_{a\in B}.
  $$
  Both sign actions are trivial since each negative set contains two blocks and each extra column has sum two. Use no geometrical momenta. A nonzero translation of the four block labels stabilizing $B$ acts on the momentum state by $+1$. To see the sign use the integral sector of the gauge fermions. The ground at integral momentum fills the first $|P_{ia}|$ modes of a complex fermion or its conjugate. The parity of each entire block is the same. The stabilizer exchanges two equal pairs of blocks, giving the square of the same fermionic sign. The orbit sum is nonzero.

At $(1,1,1,1)$ one can put all four units in just one block, with all geometric momenta zero. Both signs are then trivial, and the four block translates are distinct. This realizes $\mu=1$. Lower weight is impossible by (4) and the winding bound of §3.

## 5. When winding fills the missing sites

Assume one of the two failing patterns from (4) and write
$$
 \delta=o/8,\qquad M=A-\delta .
$$
Here $M$ is a dimensionless level parameter. For clarity in this section the mass variable is always $\mu$. For any twisted sector the gauge weight excess per row over $q_i^2/8$, in eighths, is
$$
 \begin{array}{c|rrrr}
 r_i &0&1&2&3\\\hline
 (0,0,1/2,-1/2)&2&1&2&1\\
 (1/4,-1/4,1/4,-1/4)&1&2&1&2
 \end{array}                                                       \tag{5}
$$
Both choices of the underlying lattice coset give these numbers. To check a row reduce the sum modulo four by uniform translation. With the indicated fractional parts take entries of range at most one giving the required sum, which is minimizing by unit transfers. For example the first row at sums zero, one and two uses $(0,0,1/2,-1/2)$, $(0,0,1/2,1/2)$ and $(1,0,1/2,1/2)$, respectively.

The first pattern contributes $1-\delta$ in total excess. The second contributes $1/2+\delta$ and requires a geometric rotation, so also costs $1/4$ on the left from four real twisted bosons. In either case the mass equations for some unreflected direction imply
$$
     \mu\ge M+\tfrac14(n/R+wR)^2,\qquad
     \mu\ge\tfrac14(n/R-wR)^2,\qquad |w|\ge1/2 .
$$
Thus passage requires $R\le2(\sqrt A+\sqrt\delta)$ by the triangle inequality. This proves necessity against arbitrary momenta, twists, fractional modes and windings.

For sufficiency use the $u$ sector, with $w=1/2$ on $y_1$, all other windings zero. Choose the row minima of the first pattern in (5) on the integral branch. They give $h=M+1$. The two signs $Z_1,Z_2$ are simultaneously diagonal in the block coordinates here, with a shift of $+1/2,-1/2$ on the two negative blocks of $Z_1$. Put $W=R^2/2$. Choose momentum $n$ on $y_1$ satisfying
$$
                  M+n/2\in\mathbb Z_{\ge0}.                         \tag{6}
$$
This is possible since $2M$ is integral. Use that many right external boson oscillators of mode one in addition to the usual NS fermion. This gives both level matching and invariance under $u$. Indeed the order-two shift projection phase in its own twisted sector is $\exp(2\pi i(h+n/2))$, from translation around the twisted circle on the worldsheet or the shift formula $P_0\cdot V+V^2/2+n/2$ with $P=P_0+V$. Discrete torsion has trivial diagonal.

The other translation $v$ acts by a gauge sign and $(-1)^{n_{y_2}}$. Take an eigenvector at these minima and cancel the sign with $n_{y_2}=0$ or 1. The sign exists since the centralizer action is linear after anomaly cancellation, and $Z_2$ commutes with the chosen shift and preserves the minimizing weight space. Give each $x_i$ momentum one as before so the four translates under the rotations are distinct. The rotations preserve the charge, and any reversal of winding merely gives a different state of the same energy. This projection costs at most $4/(4R^2)$ beyond the $y_1$ momentum and winding.

* If $2M\ge W$, take $n=-W$ or $-W+1$ to satisfy (6). The total circle cost on the left is at most $5/(4R^2)<\delta$.
* If $2M<W$, take $n=-2M$. The supposed radius inequality is precisely $(W-2M)^2\le4R^2\delta$ in this range. We need the slack to be at least four. For $o=4$, $N=4\bmod8$ so $M$ is integral. The difference $2R^2-(W-2M)^2$ is divisible by four and cannot vanish since $\sqrt2$ is irrational. For $o=2$, $N=6\bmod8$, so $W-2M$ is odd and at most $R-1$. Thus $R^2-(W-2M)^2\ge2R-1$.

In both cases the projected state has $\mu\le A$. This proves (1). Keeping only the limiting zero-winding spectrum at arbitrarily large charge would give an incorrect infinite set of failures.

## 6. Minimal magnetic tests

First ask for an additive subgroup avoiding the two patterns in the first line of (1), ignoring the radius cutoff. Reduce modulo $4\mathbb Z^4$ to a group of size 128. If every coordinate of every vector is even, we are inside the subgroup of order 16 from $2\mathbb Z^4$. Otherwise there is a vector with two odd entries on some pair $I$. Its two remaining entries are equal and even modulo four.

Every other vector with odd entries must have exactly the same odd positions. A disjoint pair would give four odd entries on summing. A pair with just one common position would, after doubling the second vector and adding the first, give unequal remaining even entries. Also any all-even vector must have its two entries outside $I$ equal modulo four, by addition to that first vector. Thus the subgroup is contained in one of the six groups
$$
 H_I=\{q\in D_4:q_j=q_k\in\{0,2\}\pmod4,\quad\{j,k\}=I^c\}
$$
where equality of those entries is modulo four. Each of these has 16 residues and avoids the failing patterns. These and $2\mathbb Z^4$ are exactly the maximal groups, of index eight. Only $2\mathbb Z^4$ is Weyl invariant.

Now let $R\ge14$ and consider a sublattice $L$ of index $d\le8$ that passes the actual finite-radius test. It contains $d D_4$. If $d$ is even and $L$ has a vector of one of the two bad residue types, reduce each entry by multiples of $2d$. The residue modulo four is preserved and the new vector has length at most $2d\le16$. It fails by (1), since $16/\sqrt2+\sqrt2<14$. In the odd case one can simply use $(d,d,d,d)\in L$ of length at most 14, which fails as well. This proves the claimed least index and its equality cases. The least coarseness is two since $2D_4$ passes and $D_4$ fails.

Use a fixed Cartan and pair an electric weight with a magnetic reading $m$ by $q\cdot m$ in the coordinates of (1). The ordinary magnetic lattice is $D_4^*=\mathbb Z^4+\mathbb Z(1/2,1/2,1/2,1/2)$. If the subgroup of magnetic characters is finite, an everywhere passing annihilator requires order at least eight for $R\ge14$. At order eight with Weyl symmetry the only possibility is
$$
 \frac{\tfrac12\mathbb Z^4}{D_4^*}\simeq(\mathbb Z/2)^3 .           \tag{7}
$$
It is sufficient for the free electric inclusion. Its generators are half rotations in individual planes. They act nontrivially on roots. This is a lower bound and an abstract solution to the character test. No physical end supporting such a measurement has been assumed or constructed.

## 7. Checks and scope

The [checks](checks/centerless.py) verify the projective matrices, the invariant algebra on the block factor, cyclic and mixed tests, independent row minima and the stabilizer signs in the equality case. They compare the winding witness with the exclusion bound at 49 radii, enumerate all passing residue subgroups and count failures by convolution of signed squares. The counts use the strict inequality in (1). The checks concern finite algebra. The string gauging argument and the physical interpretation of the comparator require separate review.

The free one-string test is different from a test allowing disconnected multiparticle states. In this vacuum every root is carried by a massless gauge boson and the roots span the whole electric lattice. Also a finite union of failing sites at each radius allows other passing sublattices of much larger index. Excluding (7) alone would not exclude them. A counterexample to W17 still needs control over **all** qualifying particles and **all** physically admitted magnetic readings at the same coupling.
