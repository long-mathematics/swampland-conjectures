# A forced order-three twist and the full highest-weight test

**Six-dimensional free heterotic string, 29 December 2026.** The [four-dimensional model](centerless.md) has a missing single string at $(1,1,1,1)$. Here we prove that, under the geometric four-torus hypotheses below, **every nonzero dominant weight** of the same connected group occurs as the highest weight of a passing single string. In particular the order-three sector supplies $(1,1,1,1)$ at $\alpha'M^2/4=1/3$, strictly below $1/2$. The mechanism also explains why trying to replace its order-three rotation by an inversion fails.

## 1. Setting and statement

Use the split $D_{16}^+$ gauge lattice and geometric $T^4$ parent with no Wilson lines, invariant metric and zero antisymmetric tensor. Assume an ordinary consistent supersymmetric orbifold by a finite group $F$ with the following properties.

* Its action on the torus is **faithful** and affine, with nontrivial linear image in $SU(2)$. Use the geometric boson action and the standard supersymmetric fermion lift. Allow ordinary discrete torsion. There are no dual shifts or extra parity twists.
* Its gauge action is by inner operations of the semispin group. It fixes pointwise the diagonal $\mathfrak{so}(8)$ acting on $\mathbb R^{32}=W\otimes\mathbb R^8$, $\dim_{\mathbb R}W=4$.
* The connected perturbative group is exactly this $\operatorname{PSO}(8)$. In particular every physical perturbative weight is in $D_4$ and the mass comparison has no spectator charge directions.

We work in the tree prescription of [Heidenreich, Reece and Rudelius §3](https://arxiv.org/pdf/1606.08437v3#page=16), with the highest-weight test of [Reece and Rudelius](https://arxiv.org/pdf/2603.04494v1#page=2). In the four complex rows for the common Cartan, the weight at gauge momentum $P$ is $q_i=\sum_{a=1}^4 P_{ia}$. Root lengths squared are two. The level is four. Set
$$
 N=|q|^2,\qquad A=N/8,\qquad \mu=\alpha'M^2/4.
$$
Write $o$ for the number of odd entries, $z,t$ for the numbers congruent to $0,2$ modulo four, and $m=\min(z,t)$.

**Claim.** For each $q\ne0$ in $D_4$, $q_1\ge q_2\ge q_3\ge |q_4|$, there is a physical one-string highest weight $q$ at
$$
                 \mu=\frac{3N+o+4m-8}{24}\ \le\ A.                  \tag{1}
$$
This is a construction, with no claim that the mass is always minimal. Equality in (1) requires $z=t=2$. Weight zero has the graviton. This proves the electric part of the test in this regime independently of the monopoles. It does not control the long-range forces or particle poles at finite coupling.

## 2. Why the rotations must form a three-group

By the real centralizer of the vector representation, a lift of any gauge operation to $\operatorname{Spin}(32)$ has orthogonal image $B\otimes I_8$ for $B\in O(4)$. Here fixing the currents is an identity on the Lie algebra, so passing through finite central quotients does not weaken this condition. $B$ is defined up to overall sign. At a given $B$, changing the spin lift by $-1$ adds one integral unit to one shift entry, up to $D_{16}^+$. Indeed the new operation agrees on integral momenta and changes sign on the half-integral coset.

A geometric inversion with any translation part has order two and has fixed points. By faithfulness it is an involution $g$ in $F$. Its gauge matrix has $B^2=\pm I$. Conjugate the geometric action to pure inversion. Use the cyclic level condition of [Honecker and Trapletti (5)–(9)](https://arxiv.org/pdf/hep-th/0612030v2#page=5) for an order-$d$ rotation with right shift $v$ and gauge shift $V$,
$$
                       d(V^2-v^2)\in2\mathbb Z.                    \tag{2}
$$
In this case $v=(1/2,-1/2)$. To read the shifts, diagonalize the columns inside each complex row, leaving the common Cartan fixed.

1. If $B^2=I$ and $B$ has $r$ negative eigenvalues, take $r$ entries $1/2$ in each row. Then $V^2=r$, an integer for either spin lift. Equation (2) fails.
2. If $B^2=-I$, take the row $(1/4,-1/4,1/4,-1/4)$. Then $V^2=1$ and (2) fails again. **The other lift passes** since adding one unit changes $V^2$ by a half-integer. In that module every $P\in D_{16}^++V$ for the modified shift has integral row sums of odd total. This follows from the global even-sum condition on both original cosets.

For the second case we need an odd weight **after projection**. Choose an integral correction to the unmodified quarter shift consisting of a unit opposite one entry. All odd-sum integral corrections have the required coset. This gives $P^2/2=3/4$, a vector weight. Together with the left geometric vacuum of dimension $1/4$ it has left mass level zero. On the right the four twisted bosons and four NS fermions give total dimension $1/2$, with a nonempty GSO-projected zero-mode space. Start at any one fixed point. The orbifold generator acts trivially on the matched states by worldsheet translation. We use the ordinary cyclic projection, unaffected by discrete torsion on $(g,g)$.

Here is a way to ensure projection under the rest of the centralizer even if the massless seed itself drops out. Let $K$ be the stabilizer of this point in $C_F(g)$. Its linear action is faithful since a translation fixing a point is the identity. The seed and its $K$-span have the same weight and mass level. Include the prescribed centralizer phases. For a consistent gauging the action on the full twisted space is linear and on this span factors through $K/\langle g\rangle$. Pairs of left internal coordinate oscillators at distinct half-integer frequencies contain the tensor square of the defining two-dimensional representation of $K\subset SU(2)$. This square contains the trivial representation and the faithful three-dimensional representation of $K/\langle g\rangle$ by rotations. Its tensor powers contain all irreducibles of the quotient. For example, matrix entries separate the points of a finite group and generate its function algebra by polynomial interpolation. The trivial summand lets one pad degrees. Take distinct frequencies for **all** pairs so no symmetrization restriction intervenes. Their total level is integral. Match with external right bosonic modes of frequency one. These neutral oscillators therefore supply a dual of a nonzero seed constituent. The resulting invariant survives averaging over the remaining centralizer orbit since the fixed-point labels are distinct. This proves the contradiction with the adjoint global form, including for projections which eliminate the initial light state.

It follows that no linear part is $-I$. For any rotation the real trace is $4\cos\theta\in\mathbb Z$ on the lattice, and $2\cos\theta$ is a rational algebraic integer. Thus the only possible orders are $1,2,3,4,6$. All even orders have a power $-I$. By Cauchy's theorem the nontrivial linear image is a three-group. A central element of order three puts the whole image in a common circle in $SU(2)$, hence it is $C_3$.

Let $U$ be the kernel of the linear action. It consists of translations. Each lift $\theta$ of a generator has order three because its linear part $L$ satisfies $1+L+L^2=0$. The column determinant is a well-defined sign on $F$. Both $\theta$ and every $u\theta$, $u\in U$, have sign $+1$, so this holds throughout $F$. With $B$ chosen to have cube one, the number $r$ of rotating real two-planes is $0,1$ or $2$. There is a unique spin lift modulo the semispin kernel of order dividing three. Its shift has $V^2=8r/9$, while $v^2=2/9$. Equation (2) forces $r=1$. The gauge row for this twist is
$$
                         (0,0,1/3,-1/3).                           \tag{3}
$$

## 3. The shifted weights

In (3), minimize $P^2/2$ with the four row sums prescribed. For a fixed choice of original coset in a row the entries differ by at most one at a minimum. Otherwise moving a unit between the extreme entries decreases the norm. Conversely no change of zero sum can decrease the norm for such a row, by decomposing it into unit transfers from donors to receivers. Adding a constant one to all entries in a row preserves the excess over $q_i^2/8$. The four possibilities give

| Original coset | $q_i=0\bmod4$ | $1$ | $2$ | $3$ |
|---|---:|---:|---:|---:|
| Integral, excess in $1/72$ | 8 | 11 | 20 | 11 |
| Half-integral, same units | 20 | 11 | 8 | 11 |

For example in the integral row of sum one, change $-1/3$ to $2/3$. For sum two increase one zero as well. The half shift changes the residue by two. The coset choice is global and the parity constraint holds since $q\in D_4$. The minimum gauge dimension is therefore
$$
        h(q)=A+\frac{E(q)}{72},\qquad E(q)=32+3o+12m.               \tag{4}
$$
The geometric left ground contributes $2/9$, so $h(q)+2/9-1$ gives (1). We have $E\le56$, with equality precisely at $z=t=2$. The mass level is nonnegative for $q\ne0$ since $N=2$ requires $o=2$ and all other such $N$ are at least four. It is in $\tfrac13\mathbb Z$ by $N\equiv o+4t\bmod8$ and the equal parity of $z,t$.

The right NS ground contributes $2/9$ from bosons and $1/9$ from fermions before the intercept $-1/2$. A GSO-allowed fermion of frequency $1/6$ brings it to zero. One can also see this by shifting a single vector weight against one component of $(1/3,-1/3)$ in the bosonized NS description. Bosonic oscillators of frequency $1/3$ now match the required level. The $\theta$ projection holds by level matching. In $C_F(\theta)$ every other coset modulo $\langle\theta\rangle$ is represented by a translation fixed by $L$. These act freely on the geometric fixed-point labels. Starting with one label, averaging cannot annihilate the state, even with discrete torsion.

## 4. Passing with the requested highest weight

Suppose $E<56$. For any positive root $\alpha$, dominance gives $|q+\alpha|^2-N\ge2$. In (4) the norm increase contributes at least 18 in the table units. The only possible drop of at least 18 in $E$ is $50\to32$, since $E$ takes the values $32,38,44,50,56$. But $50$ means two odd entries and two even ones of opposite residues. Reaching $32$ requires changing both odd entries to even, which leaves the original two opposite residues in place, a contradiction. Thus $h(q+\alpha)>h(q)$. Raising currents commute with the twist and projection and preserve dimension. The projected minimum state is a highest weight.

When $z=t=2$ use instead the **untwisted** integral branch. Write $|q_i|=4k_i+2{\bf1}_{i\in J}$ with $|J|=2$. For each two-element set $D$ of columns set
$$
       P_{ia}=\operatorname{sgn}(q_i)
           (k_i+{\bf1}_{i\in J}{\bf1}_{a\in D}).
$$
These momenta have dimension $A+1$, with $A$ integral. Every column is dominant by monotonicity of the rounding on nonnegative even entries and the chamber inequality for the last sign. The zero modes of positive roots in a single column kill the momentum ground by the strict norm increase in that column. Hence the same holds diagonally.

There is an invariant nonzero linear combination of these ground states. In the integral fermion sector use the first $k_i$ complete shells of the four complex fermions of row $i$, using their conjugates for the negative sign. Each full shell is a determinant of $W$ and invariant. In each of the two exceptional rows the next shell transforms as $\bigwedge^2 W_{\mathbb C}$, or its dual. Contract the two shells with the invariant real metric, also identifying the dual if needed. In an orthonormal real basis this gives the sum over common sets $D$ with the fermionic ordering signs. The distinct momentum labels ensure it is nonzero. The choice of spin lift cannot change an integral state. There is no geometric momentum or winding. An external right NS fermion and $A$ external right bosons of frequency one finish the construction, with $\mu=A$. This proves (1).

## 5. An example of order 48

Take two copies of the hexagonal torus, with shortest lattice vectors of length $R\ge6$ in the radius convention of [the four-dimensional test §3](centerless.md). Let $\theta$ act by $(\zeta_3,\zeta_3^{-1})$. Take all sixteen half translations and form
$$
                    F=(\mathbb Z/2)^4\rtimes C_3.
$$
On $W=\mathbb H$ the two pairs of translation generators act by left and right multiplication by $i,j$, respectively, modulo common signs. Within each pair the two actions anticommute before quotienting. The group $SO(W)$ lifts on eight copies, and $-I_W$ acts trivially on $D_{16}^+$ as checked in [the four-dimensional construction §1](centerless.md). Thus these give a homomorphism into the semispin group. Represent $\theta$ by quaternion conjugation by $(1+i+j+k)/2$. It cycles $i,j,k$. On the two half-translation planes choose bases identifying their order-three actions with this cycle on the three nonzero bits. This is possible since both geometric actions have irreducible polynomial $x^2+x+1$ over $\mathbb F_2$.

**Finite gauging.** Include the right fermion parity in the anomaly check. On the Sylow two-subgroup, each nonidentity translation acts on the columns with trace zero and square $+I$ or $-I$. These have the same two gauge rows and zero cyclic anomalies as in [§§1–2 of the four-dimensional construction](centerless.md), with its spin-bordism detection proof and references. Pure half translations have zero spin difference, and zero or eight fermions change sign. This checks all mixed restrictions on that elementary abelian subgroup. On the Sylow three-subgroup, (3) gives $3(V^2-v^2)=2$. The ordinary cyclic anomaly test suffices here since $\widetilde\Omega_3^{\rm Spin}(BC_3)=\mathbb Z/3$, directly by the homology spectral sequence. Indeed the positive-degree homology with mod-two coefficients vanishes, and the degree-three integral term survives. The bosonic cyclic class detects this term.

For clarity, restriction to these Sylow subgroups detects the entire finite anomaly. The transfer to a Sylow cover followed by projection induces multiplication by its index on ordinary integral homology. It is therefore a $p$-local isomorphism on the spin-bordism spectral sequence at the Sylow prime $p$, hence on spin bordism in degree three. Thus projection alone is surjective there after localization. At primes outside the group order there is no reduced part. This argument uses only the ordinary homology index formula, without assuming an index formula on generalized homology. Take the supersymmetric right projection and no extra discrete torsion.

**Massless test.** Nonzero winding in the parent or a translation sector gives $\mu\ge R^2/16-1/2$ by averaging the two levels, since a nonzero half-lattice vector has length at least $R/2$. At zero winding, nonzero momentum cannot give massless states. The left and right quaternion actions generate all real endomorphisms of $W$. Hence the invariant algebra in $\mathfrak{so}(32)$ is exactly the diagonal $\mathfrak{so}(8)$ and $\theta$ fixes it. Torus vectors are absent. There are no untwisted charged hypers because the translations already retain only the invariant currents, and internal right polarizations have nontrivial $\theta$ action. The two internal complex planes give eight real invariant metric and antisymmetric tensor scalars together, hence two hypers. Indeed the complexified left and right internal vectors each have two copies of each nontrivial character.

Each choice of nontrivial rotation has one conjugacy class of lifts and centralizer $C_3$ since $1-L$ is invertible on the half translations. There are nine geometric fixed points. The right massless NS modes are the two internal fermions of frequency $1/6$ and supply scalars only. At left gauge plus oscillator dimension $7/9$ there is one copy of each root and six zero weights. The roots use the integral minimum in (4). At zero the four choices of row in which to exchange $(1/3,-1/3)$ for $(-2/3,2/3)$ cost $1/3$ above the vacuum, and there are two geometric modes of the same cost. The half branch is too heavy. Pairing conjugate sectors gives an adjoint hyper and two singlet hypers per point, in agreement with the local count in [Honecker and Trapletti, Table 1, row 3c](https://arxiv.org/pdf/hep-th/0612030v2#page=8). The global projection changes the gauge algebra in that comparison. In all sectors the gauge shifts have zero row sum in the canonical lift, so all physical weights are in $D_4$. The roots generate this lattice. This verifies the group hypothesis.

The count gives $H=9\cdot28+20$, $V=28$, $T=1$ and $H-V+29T=273$. As a geometric comparison, the [Morrison–Taylor construction §4.3.2](https://arxiv.org/pdf/2108.02309v2) with $f=cA^2,g=c'A^3$ on $\mathbb P^1\times\mathbb P^1$ has a smooth generic $(4,4)$ divisor $A=0$ of genus nine and full two-torsion for distinct cubic roots. This match in gauge data does not establish a duality or determine massive spectra.

The [check](checks/k3_weights.py) constructs the projective quaternion action, checks its centralizers and the inversion exception, recomputes the two row tables and light coefficients, and tests all charge residues and root steps. The group projection, anomaly argument and interpretation of the tree bound still require independent review. Smooth K3 compactifications with curved bundles need not have any of the twisted sectors used here.

## 6. Rigidity of the gauge image

There is a converse to the example at the level of the finite action. Up to further pure translations in the kernel of the gauge homomorphism, **the group of order 48 is forced**. This conclusion concerns the action, leaving the metric and the gauging data free.

First, the determinant argument in §2 puts the column image in $PSO(4)$. Its inverse image inside the semispin group splits over this subgroup by the eight-copy lift, with an extra central sign. That sign is a character of $F$ and is trivial since $\theta$ and every $u\theta$ have order three.

Let $P$ denote the image of $U$ in $PSO(4)$. On $W_{\mathbb C}$ take the full inverse image of the column group in $SO(4)$, including the scalar signs. Its representation is irreducible. Indeed a nonscalar invariant endomorphism would give a nonzero invariant skew component or an invariant traceless symmetric one, by taking real and imaginary parts and transposes. The first gives a new gauge current by tensoring with the identity of $\mathbb R^8$, the second by tensoring with a skew operator there. Either contradicts the invariant algebra.

The inverse image of $P$ alone acts irreducibly too. Its isotypic components are permuted transitively by a lift of $\theta$. There cannot be three equal-sized components in dimension four. In the single isotypic component write the space as an irreducible module times a multiplicity space. The lift of $\theta$ acts as an intertwiner on the first factor times a matrix on the second, by Schur's lemma. An eigenline of that matrix rules out multiplicity greater than one.

The commutator of lifts from $P$ is a sign. This alternating pairing is nondegenerate on $P$ because a lift in its radical would be scalar by irreducibility. Hence $P$ is elementary abelian of exponent two. A nonscalar lift has trace zero since some conjugation negates it. Character orthogonality on the double cover now gives $2\cdot4^2=2|P|$. In $PSO(4)=SO(3)\times SO(3)$ each projection has order at most four by simultaneous diagonalization of commuting real orthogonal involutions. Thus $P$ is a product of the two full groups of diagonal signs of determinant one. In quaternion coordinates these are exactly the two pairs of generators in §5.

The relation $1+L+L^2=0$ descends to $P$ so the order-three action cycles the three nonidentity elements in each projection. Taking the quotient torus by the pure translations $\ker(U\to P)$, the remaining sixteen translations are its entire two-torsion. The rotation can be centered at a fixed point. This also explains the nine fixed-point packets in the example. One cannot avoid (3) by choosing a smaller projective translation group while retaining this connected group and the stated geometric hypotheses.
