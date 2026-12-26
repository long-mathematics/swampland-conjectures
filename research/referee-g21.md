# G21 referee report on finite quotients of abelian threefolds

**Assessment.** I found no counterexample or unresolved gap in the theorem of [geometry.md](geometry.md) under its stated hypotheses. It gives real $j$ for the elliptic curve of integral periods of a smooth projective rigid Calabi–Yau crepant resolution of a finite volume-preserving quotient of a complex abelian threefold. The revised note incorporates the two short proofs below. They remove the local base change in §3 and the dependence on computer enumeration in §5. This is an internal mathematical audit. It does not certify priority, formal correctness, or the universal geometric or physical conjecture.

## 1. Geometry and integral descent

After dividing by the translation subgroup, the induced linear action is faithful. If the original action was ineffective, take its image first. A finite holomorphic group action on an abelian variety is algebraic by projectivity. A finite-order linear map with determinant one fixing a hyperplane pointwise is the identity. Hence there is no divisorial ramification, and the quotient has Gorenstein quotient singularities. The invariant volume form descends on the free locus and extends to a nowhere vanishing volume form on the crepant resolution.

For a precise comparison use [Yasuda, Corollary 3.16, also Theorem 1.5](https://arxiv.org/pdf/math/0110228), with the resolution itself as common space and vanishing relative canonical divisors. The orbifold Hodge decomposition for the quotient stack gives the identity contribution and the age-shifted fixed components modulo the centralizer. Equivalently use [Batyrev, Theorem 7.5](https://arxiv.org/pdf/math/9803071) together with [his correction to the abelianization algorithm, Theorem 2](https://arxiv.org/pdf/math/0009043). The correction concerns an input to the proof. The formula used here also follows directly from Yasuda.

With $V$ the analytic tangent representation, $\bigwedge^2 V^*\otimes\overline V^*\simeq V\otimes V$ by the determinant and unitarity. Its invariants vanish exactly when $V$ and $\bar V$ have disjoint constituents. A fixed elliptic component of a nonidentity element has age one because the normal eigenvalues are reciprocal and nontrivial. For a centralizer orbit of components, invariants reduce to those of the stabilizer of one component. A group of translations preserves its holomorphic differential. This gives a positive contribution to $h^{2,1}$, with no cancellation because these are direct summands of Hodge structures. A statement using the entire group stabilizer instead of the component stabilizer in the centralizer could miss contributions.

Rigidity and Hodge decomposition give $b_3=2$, and the real and imaginary parts of a nonzero holomorphic volume form span real third cohomology. Thus integration on free integral homology gives a lattice. On the resolved graph of a dominant rational self-map the first projection $p$ has degree one. For every integral degree-three class $u$,

$$
p_*\operatorname{PD}(p^*u)=\operatorname{PD}(u).
$$

This gives genuine surjectivity over the integers. For a descending isogeny, equality of pulled-back volume forms up to its complex determinant holds on the common free open set and hence everywhere. Integrating gives inclusion of the scaled lattice in the original lattice. For a birational map both projections have degree one and give equality up to scale. Projectivity identifies an antiholomorphic automorphism of the quotient with an algebraic isomorphism to its conjugate, yielding a birational map of the resolutions. This establishes the claimed implication without any assumption that reality survives an isogeny or that a chosen resolution descends to the reals.

## 2. The reducible case and the conductor bound

Let $H$ be the nontrivial kernel of a line character. Its action on the two-dimensional complement is faithful in $SU(2)$. The real trace on this complement is rational since twice that trace plus two is the integral lattice trace. A rational algebraic integer in $[-2,2]$ gives just orders $1,2,3,4,6$. For an even kernel, the unique involution acts as minus the identity on the complement. Adding the identity to it gives twice the projection. For an odd kernel, the center of the 3-group contains a nonidentity, nonscalar element whose centralizer is a circle, so the kernel is cyclic of order three and summing over it gives three times the projection. Consequently $d PL\subset L$ with $d=2$ or $3$. The projected lattice is discrete, and the induced line action preserves it.

The line character excludes orders one and two by the untwisted test. A generator of its image can have its projected translation killed by moving the origin, since the nontrivial multiplier minus one is an isogeny. Every projected translation then lies in the image $B$ of the homomorphism on $H$. Conjugation proves stability under the full Gaussian or Eisenstein order $R$.

* The 3-primary image is cyclic of order at most three by the same circle argument on a Sylow subgroup. A Gaussian action is impossible on a group of order three, while the Eisenstein action of a cube root is trivial there.
* If a point of order four occurred, its double would be the nonzero image of the unique involution. Every lift of another nonzero point of order two would have order two, four, or six. Order four is impossible for such a lift because its square would have nonzero image. In the other cases the point equals the image of the involution. A finite abelian 2-group of exponent four with a unique involution is cyclic of order four, incompatible with both quadratic unit polynomials modulo four.
* With nonzero 2- and 3-parts, every sum of nonzero points of these orders lifts to order six. Tripling gives the same nonzero involution image, forcing a cyclic 2-part of order two, impossible for the necessary Eisenstein action.

For $\beta\in d\operatorname{Ann}_R(B)$, the sublattice $d PL\subset L$ clears both lattice and translation denominators for $1+\beta P$. Its determinant acts on periods whenever nonzero, and zero is automatically a multiplier. The ring of multipliers therefore contains the following orders. The bounds list possible orders contained in it, so the actual conductor may divide the bound.

| Kernel | Projected translation image | Order contained |
|---|---|---|
| Even | Trivial or 3-primary | $\mathbb Z+2R$ |
| Even | Nonzero 2-primary | $\mathbb Z+4R$ |
| Odd | Trivial or 3-primary | $\mathbb Z+3R$ |

Here $\mathbb Z+d(1-\zeta_3)R=\mathbb Z+dR$. Combining the odd denominator with a nonzero 2-primary image would give a spurious conductor six. The odd case rules this out.

For primitive positive definite reduced forms, identifying the two signs at the boundary, the full lists for the possible discriminants are short.

| Discriminant | Reduced forms $(a,b,c)$, with $b\ge0$ |
|---:|---|
| −3 | (1,1,1) |
| −12 | (1,0,3) |
| −27 | (1,1,7) |
| −48 | (1,0,12), (3,0,4) |
| −4 | (1,0,1) |
| −16 | (1,0,4) |
| −36 | (1,0,9), (2,2,5) |
| −64 | (1,0,16), (4,4,5) |

For the primitive equation $a\tau^2+b\tau+c=0$, a multiplier $m+n\tau$ must have $a\mid nb,nc$, hence $a\mid n$. This proves the multiplier-ring formula used in the draft. All forms lie on a real-$j$ boundary. No class-number-one inference for the nonmaximal orders is needed.

If all lines are faithful, a faithful character makes the group cyclic. The determinant excludes even order since the three exponents would all be odd. The rational rank-six representation uses only faithful characters, leaving odd orders $1,3,7,9$. Rigidity excludes the identity group and the determinant excludes nine. The exponent obstruction for five also works, including the required two zero eigenexponents in the real representation. For seven the Minkowski bound is approximately $4.12953$, while the first possible primes above two and three have norms eight and 729. Field conjugation after principalizing the lattice is antilinear because reciprocal eigenspaces lie on opposite sides of the complex structure. The fixed-origin shift is legitimate in both surviving cyclic cases.

## 3. Irreducible groups without scalars

Rationality of $\chi+\bar\chi$ and disjointness give a Galois orbit of exactly two characters. Hence the character field is imaginary quadratic. If seven divides the group order, each element with order divisible by seven has a primitive eigenvalue whose order is divisible by seven. The degree bound forces order seven or fourteen for this eigenvalue, exhausting the six dimensions. Order fourteen violates the determinant. At order seven the exponent triples are $(1,2,4)$ and their negatives, giving field $K=\mathbb Q(\sqrt{-7})$. At all other elements the values are rational by disjoint conductors. Orthogonality therefore gives exactly $2|G|/7$ elements of order seven.

For a cyclic order-seven subgroup, its distinct eigenlines force a diagonal centralizer. Any 7-subgroup of that centralizer acts faithfully on each eigenline and has exponent seven, so has order at most seven. A larger Sylow would strictly enlarge the normalizer inside the Sylow and hence the centralizer, since the automorphism group of a cyclic group of order seven has order six. Thus counting Sylow subgroups gives normalizer order 21. It cannot be abelian because an element of order 21 has already been excluded. This last observation replaces the eigenprojector calculation of the centralizer. An element $p$ of order three in that normalizer permutes all three lines.

For $c\in C_G(p)$, the eigenvalues on the three lines of $p$ are the Fourier coefficients of $\chi(cp^j)$. Two are conjugate over $K$ in $K(\zeta_3)$. The roots of unity there are exactly sixth roots, since this degree-four field has quadratic subfields of discriminants $-3,-7,21$, excluding fourth and fifth roots. Their relative norm is one. The determinant forces eigenvalue one on the fixed line of $p$. The fixed point argument below now excludes rigidity.

Without seven, the order is $2^a3^b$, hence the group is solvable by Burnside. A nontrivial abelian normal subgroup is nonscalar in the scalar-free case. Its character spaces are a transitive orbit, necessarily three lines. A monomial three-cycle lift $p$ cubes to the identity by the determinant. In the full diagonal subgroup only scalars commute with $p$. Any element commuting with $p$ has permutation a power of this cycle, and division by that power leaves a commuting diagonal. Hence $C_G(p)=\langle p\rangle$. Its action on the fixed line is trivial.

### Direct integral replacement for both local norm arguments

Take $D=C_7$ in the first case and the diagonal kernel in the second. In both cases $V^D=0$ and $C_D(p)=1$. In the second case the three distinct characters of the original abelian normal subgroup are transitively permuted, so none is trivial. Put $N=1+p+p^2$. For any $\ell\in L^p$, grouping the nonidentity elements of $D$ into orbits under conjugation by $p$ gives

$$
0=\sum_{d\in D}d\ell=\ell+\sum_{d\in\mathcal R}N d\ell,
$$

where $\mathcal R$ contains one representative of each three-element orbit. Thus $L^p=NL$ integrally. For an affine lift $p+t$, its order-three relation gives $Nt\in L^p$. Subtract a lattice vector from $t$ to make $Nt=0$, so $t\in(1-p)V$. There is a fixed point and hence an elliptic fixed component. This calculation bypasses the scalar extension and works even without the coprimality argument in the monomial case.

## 4. Irreducible groups with scalars

Normalize the scalar of order three to be linear. Since a commutator with trivial linear part is trivial in the faithful residual group, all translations lie in $M=A[\pi]$, of exponent three. The lattice is free over $O=\mathbb Z[\zeta_3]$. Its rank-three basis spans the complex vector space, so every linear group element has its matrix over this ring in that basis.

With a noncentral abelian normal subgroup the three character lines give a monomial basis. The diagonal characters are defined over $\mathbb Q(\zeta_3)$. Indeed the Galois action on them centralizes a three-cycle and has 2-power order, since seven has been excluded, the 3-exponent is at most three, and only 2-power roots remain to adjoin. Its permutation image is trivial. Character projectors therefore have only rational integer denominators over $O$. This proves discreteness of the projected ideals before normalizing them. Monomial maps then carry each projected ideal onto the next, so their nonzero entries are units.

The sign subgroup is zero or the full even sign group by cycling coordinates. The diagonal cube-root group contains the scalar line in the determinant-one plane, leaving dimensions one or two. When signs occur, averaging the cocycle over the four signs removes their translations. Normality forces every other translation into $M^{V_4}=0$ since the four matrices sum to zero. Twice each coordinate projection is integral. Modulo two, a three-cycle has three distinct eigenvalues over $\mathbb F_4$, and Frobenius followed by index reversal preserves each eigenline. This proves lattice preservation of the stated antilinear map. For a transposition lift with exponents $a_i$ modulo three, a scalar diagonal 3-part makes the first differences constant, so $a_i+a_{-i}$ is constant. The remaining sign ratio has even parity by the determinant. This verifies normalization of the entire group, including any odd permutation.

Without signs the monomial case contains a normal order-27 subgroup, the preimage of the three-cycle subgroup. In the other case the preimage of a minimal nonzero normal subgroup modulo scalars has nonzero commutator pairing into the scalar center. Its radical lifts to a characteristic center, hence an abelian normal subgroup of the ambient group. The center must be exactly the scalars, making the pairing nondegenerate and forcing prime three. A 3-subgroup has exponent three. A reducible one is diagonal by the dimensions of irreducible 3-group representations. An irreducible one has scalar center by Schur and has an abelian nonscalar normal subgroup from a central order-three subgroup modulo that center. It is therefore monomial of order at most $9\cdot3$. These arguments give a normal irreducible Sylow $H$ of order 27 in both cases.

The kernel of the action on $H/Z$ consists of inner actions on $H$ times its scalar centralizer, by perfection of the alternating pairing. Therefore $G/H\hookrightarrow SL_2(3)$. For a nontrivial 2-subgroup the unique involution maps to $-I$. Other nonidentity elements have order four and square to that involution, because the eigenvalues of a semisimple 2-element over $\mathbb F_3$ are reciprocal and have order dividing either two or four. Thus $C_G(t)=ZS$ for the chosen involution $t$ and Sylow 2-subgroup $S$. Averaging on $S$ makes it linear and preserves the scalar normalization. If an order-four element acted by minus one on the fixed line, its two complementary eigenvalues would be equal fourth roots of order four, violating the character field by its trace.

Labels of fixed components of $t$ are $L_-/(1-t)L$. The image of $1-t$ modulo $2L_-$ has order $[L:L_++L_-]\le4$, using the injection induced by $1+t$ into $L_+/2L_+$. This leaves at least four labels. They have exponent two, so a nontrivial scalar cube root fixes no nonzero label. Raising a stabilizing product of a scalar and an element of $S$ to the order of the latter forces the scalar factor to be trivial. Thus a nonzero component has a centralizer stabilizer acting only by translations, contradicting rigidity. This argument concerns extensions of a **normal** order-27 group. Other groups containing an order-27 subgroup can fall under the sign argument.

## 5. Heisenberg lattices and a proof by hand on the cocycle classes

Use the draft's four ordered bases, numbered **1 through 4** in display order. Polynomial projection for the diagonal generator $h$ introduces a factor of three up to a unit. Lattices between $3O^3$ and $O^3$ can be classified modulo three. The flag $U\subset W$ in the draft is stable under a single Jordan block. The diagonal condition forces $W$ to contain the sum-zero plane if $U$ is the constant line, and forces $W$ to be the full space if $U$ is the sum-zero plane. When only the constant line and sum-zero plane occur, the lift of the constant vector has a free coefficient in the one-dimensional quotient by that plane. The diagonal unit $Q$ changes that coefficient by one and normalizes $H$. Thus there are six normalized submodules, of which three are identified by $Q$. The four displayed bases cover all cases. This does not assert pairwise inequivalence under a larger normalizer.

The following replaces the finite calculation. On $M=L/\pi L$, let $N=p-1$ and $D=h-1$. A normalized translation cocycle vanishes on the scalar and factors through $H/Z$. Its generator values satisfy

$$
N^2x=D^2y=0,\qquad Ny=Dx.
$$

Changing origin by an element of $M$ adds $(Nv,Dv)$. A lattice normalizer $F$ acts on these classes by $(F_*t)(g)=F t(F^{-1}gF)$. A fixed class is precisely the condition that a translation can be appended to $F$ to normalize the affine group. The action $c$ of complex conjugation on $M$ includes the factor $\pi/\bar\pi=-\zeta_3$, since the torus point represented by $v$ is $v/\pi$.

In rows 1 and 4 respectively, $D=0$ and $N=0$, and the other operator is a single nilpotent Jordan block of size three. In row 4 this follows by applying $h-1$ to $u$ and then again, which gives successive nonzero coefficients in the second and third basis positions. Direct substitution shows $p$ acts trivially modulo $\pi L$ there. In either row $\ker J^2=\operatorname{im}J$ for the nonzero operator $J$, leaving a one-dimensional space of classes. Conjugation is a lattice normalizer of order two, so either it or its negative fixes every class.

For both middle rows, let $T=Q_*$, and let $R$ be the action of conjugation on classes. The linear identities $QpQ^{-1}=zhp$, $QhQ^{-1}=h$, $\bar p=p$ and $\bar h=h^{-1}$ give

$$
T(x,y)=(Qh^{-1}(x-y),Qy),\qquad R(x,y)=(cx,-ch^{-1}y).
$$

Work modulo coboundaries in coefficients of the given basis over $O$, reduced modulo $\pi$.

* In row 2 take $d=(1,1,0)$, $e=(0,0,1)$, $\ell(v)=v_1-v_2$, where the coordinates here are numbered 1, 2, 3. Then $Nv=\ell(v)d$, $Dv=\ell(v)e$, $(Q-1)v=v_1 e$ and $c=\operatorname{diag}(-1,-1,1)$. Thus $x,y\in\langle d,e\rangle$, with coboundaries the multiples of $(d,e)$. Unique representatives are $x=B e,\ y=C d+A e$. Applying $T$ gives $x'=-C d+(B-A-C)e$ and $y'=C d+(A+C)e$. Adding $C(d,e)$ restores the normal form.
* In row 3 take $f=(1,0,0)$, $d=(0,1,-1)$, $e=(0,0,1)$. For $v=a f+r d+b e$ one obtains $Nv=-b d$, $Dv=a d$, $(Q-1)v=-a d+a e$ and $c=\operatorname{diag}(-1,1,1)$ in the original coefficient coordinates. Coboundaries remove the two $d$-components independently. Unique representatives are $x=A f+B e,\ y=C f-A e$. Applying $T$ modulo the two removable components gives $x'=(A-C)f+(B-A-C)e$ and $y'=C f-(A-C)e$.

Consequently, in **both** rows,

$$
T(C,A,B)=(C,A-C,B-A-C),\qquad R(C,A,B)=(C,-A,B).
$$

If $C\ne0$, choose a power of $T$ making $A=0$. The new class is fixed by $R$. If $C=0$ and $A\ne0$, choose a power of $T$ making $B=0$. The new class is fixed by $-R$. If $C=A=0$, use $R$. Conjugating back gives a normalizer of the required form since $\bar Q=Q^{-1}$. This proves the assertion for every cocycle, including those with no common fixed point.

As a check, the union of the two eigenspaces of $R$ comprises 11 of the 27 middle-row classes. Each of the other 16 classes is handled by exactly one of the remaining two powers, eight per power. The coboundary group sizes in the four rows are $9,3,9,9$, yielding exactly the draft counts.

### Reproduction

I ran both submitted programs with assertions enabled. [check_heisenberg.py](check_heisenberg.py) correctly combines both signs with the factor for antiholomorphic action on torsion. [check_g21_independent.py](check_g21_independent.py) uses $O/\pi^3$ with $\pi^2=-3-3\pi$, so its reductions of $a+b\pi$ modulo $(9,3)$ in the two coordinates are valid. Its identities on the finite module verify the translation terms, while the displayed linear identities above are needed on the ambient space. Both programs returned the claimed counts.

The extra [referee_g21.py](referee_g21.py) uses the standard library. Run `python3 referee_g21.py` with Python 3.9 or later. It enumerates all 56,632 subspaces of $\mathbb F_3^6$ by reduced row echelon form and obtains exactly the six stable normalized lattices. It computes the integral action in rank-six coordinates, checks the two formulas for $T,R$ on every cocycle in the middle rows and the sign test in the other rows, and reproduces the quadratic-form table. The proof above uses no enumeration of translation vectors.

## 6. Priority and interpretation

I searched for rigid torus quotients, crystallographic group classifications, real structures, intermediate Jacobians, nonabelian orbifold Hodge numbers, the graviphoton theta problem, and recent Hexagon work.

* [Cecotti and Vafa, §3, equation (6)](https://arxiv.org/pdf/1808.03483) formulate the real-invariant expectation using periods over an integral basis. [Bönisch, Elmi, Kashani-Poor and Klemm](https://arxiv.org/pdf/2204.06506) discuss time reversal, CP and graviphoton couplings in more general compactifications. I found no all-quotient theorem in that discussion.
* [Roan, Theorem 1](https://arxiv.org/pdf/math/0407193) identifies the intermediate Jacobians in the order-three and order-seven examples. [Molnar](https://arxiv.org/pdf/1502.02778) studies explicit product quotients and corresponding intermediate Jacobians, including a distinct arithmetic question about their L-series. These computations precede the period argument here. In the rigid case Poincaré duality identifies the integration torus with the intermediate Jacobian.
* [Gleißner and Kotonski, Theorem 1.1](https://arxiv.org/pdf/2204.01414) already classify the eight finite nonempty fixed-locus cases up to biholomorphism and distinguish them topologically. Each is therefore isomorphic to its conjugate. This includes Heisenberg examples. [Their subsequent classification](https://arxiv.org/pdf/2409.01050) concerns isolated canonical singularities. [Gachet](https://jep.centre-mersenne.org/articles/10.5802/jep.277/) also imposes freeness in codimension two. None supplies the general fixed-curve argument.
* [Fischer, Ratz, Torrado and Vaudrevange, Table 5.7](https://arxiv.org/pdf/1209.3906) count 331 nonabelian space-group classes in the relevant supersymmetry sector. [Fischer, Ramos-Sánchez and Vaudrevange, Tables 1–2](https://arxiv.org/pdf/1304.7742) compute their Hodge numbers. The ten $\Delta(27)$ entries on p. 31 include nine with $h^{2,1}=0$ and one with $h^{2,1}=4$. These counts concern affine equivalence, which differs from equivalence by a change of origin in one basis. The entries for $\Delta(54)$, $\Sigma(36\phi)$ and $\Sigma(72\phi)$ all have positive $h^{2,1}$. The separate order-108 group $\Delta(108)$ has $(36,0)$, consistent with the sign-group branch. Hodge tables do not themselves identify integral period lattices.
* Recent related Hexagon preprints [Arithmeticity and transcendence of Calabi–Yau threefold attractors](https://hexagonmath.org/pdf/2612.01933v1) and [Galois conjugation and charge discriminants of Calabi–Yau attractors](https://hexagonmath.org/pdf/2612.01942v1) concern different arithmetic questions about the extreme Hodge plane, charge lattices and K3 products. I saw no statement of the finite-quotient period theorem there. I did not rely on their proofs.

The [pinned repository's abelian result](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/GRAVIPHOTON-ABELIAN.md) proves a stronger conjugacy conclusion for abelian linear image. The extension examined here is the real-period conclusion for arbitrary finite linear image, including fixed curves. This bounded search did not identify an earlier statement at exactly that scope. It cannot rule out an equivalent result in the literature. The argument leaves general rigid Calabi–Yau threefolds and the broader supergravity conjecture open.
