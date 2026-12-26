# Graviphoton periods for arbitrary finite quotients of abelian threefolds

The abelian case is known in this project. The argument below also covers nonabelian linear groups and allows fixed curves. All affine cocycles are now treated by hand. Three computations check the arithmetic. This research draft has received internal mathematical review only. No general assertion about rigid Calabi–Yau varieties or all quantum gravities is made.

**Theorem.** Let a finite group act by holomorphic automorphisms on a complex abelian threefold, preserving a holomorphic volume form. Suppose the quotient admits a smooth projective rigid Calabi–Yau crepant resolution $X$. The elliptic curve of integral periods of a nonzero holomorphic volume form on $X$ has real $j$. There is no restriction on the linear image or on the dimensions of fixed loci.

Quotient first by the translation kernel, replacing the abelian variety by an isogenous one. Write the result as $A=V/L$, and identify the residual group $G$ with its faithful unitary linear part in $SU(3)$, remembering its translation cocycle. For abelian $G$, an alternative is to invoke the [repository's abelian theorem](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/GRAVIPHOTON-ABELIAN.md). Section 2 below covers that case independently.

## 1. Three tests

* The orbifold Hodge-number formula for a projective crepant resolution gives $H^{2,1}(A)^G=0$. Since the determinant is one, this means $V$ and its complex conjugate have no common irreducible constituent. Also, if some element fixes an elliptic component and its stabilizer **inside the centralizer** acts on that component by translations, then $h^{2,1}(X)>0$, impossible. Indeed the two nontrivial normal eigenvalues are reciprocal and the age is one. The quotient of this component contributes its $h^{1,0}=1$ shifted by $(1,1)$. Both tests use only the ordinary, untwisted-by-discrete-torsion geometric resolution. See [Yasuda, Theorem 1.5](https://arxiv.org/pdf/math/0110228), or [Batyrev, Theorem 7.5](https://arxiv.org/pdf/math/9803071) with the [correction to the abelianization algorithm](https://arxiv.org/abs/math/0009043). Here the action has no nonidentity pseudoreflections.
* Write $\Lambda$ for the periods of a holomorphic volume form on $X$ over integral three-cycles. This is a full lattice by rigidity. The real and imaginary parts of the form are a real basis of $H^3$, hence integration gives a real linear isomorphism $H_3(X,\mathbb R)\to\mathbb C$. The unimodular pairing on the free lattice identifies its ratio, up to modular change and orientation, with the graviphoton period ratio. If a self-isogeny of $A$ commutes with the affine action, its complex determinant $a$ satisfies $a\Lambda\subseteq\Lambda$. Indeed it descends to a dominant rational self-map of $X$, scaling the volume form by $a$. Resolve the graph with projections $p,q$ from a common smooth variety, $p$ birational. Then $q^*\Omega=a p^*\Omega$, and $p_*$ on integral homology is surjective by Poincaré duality and the degree-one projection formula. Applying the same argument to a birational map and its inverse gives equality up to homothety. Thus an antiholomorphic automorphism of the quotient suffices, since it yields a birational equivalence with the conjugate by projectivity.
* An element of prime order $p$ forces $p-1\le6$ from the integral lattice. Order five is impossible since the analytic exponents would be $\pm1,\pm2,0$ modulo five with nonzero sum. Order nine is impossible since the exponents would be $\pm1,\pm2,\pm4$ modulo nine, again with nonzero sum. In each case the exponents follow by adjoining the negatives to get the rational six-dimensional representation.

## 2. All reducible representations

Every reducible representation here contains a line. First suppose some such line $W$ has character $\lambda$ with nontrivial kernel $H$. Write $V=U\oplus W$ with $U$ an invariant complement of dimension two, possibly reducible. Now $H$ is a nontrivial finite subgroup of $SU(U)$. No nonidentity member of $H$ has a fixed vector in $U$. The projection $P$ to $W$ is thus the average over $H$. In particular $L'=PL$ is a lattice and $E=W/L'$ an elliptic curve. The order of $\lambda$ is $3,4$ or $6$ by the elliptic lattice and the first test. Set $R=\mathbb Z[\lambda(G)]$, either Gaussian or Eisenstein. The lattice $L\cap W$ is also an $R$-module.

Every element of $H$ has order $1,2,3,4$ or $6$. Its trace on $U$ is real and twice that trace is integral by the rational representation, so the trace is a rational algebraic integer of absolute value at most two. For even $|H|$, its unique involution acts as $-I_U$, hence $2PL\subseteq L$. For odd $|H|$, it is a 3-group and is cyclic, since the centralizer in $SU(2)$ of a nontrivial central element of this group is a circle. Thus $H=C_3$ and $3PL\subseteq L$. Let $d$ be 2 or 3 accordingly.

Choose a lift of a generator of $\lambda(G)$. Move the origin to make the projected affine action of this lift on $E$ linear, using surjectivity of $1-\lambda$. The projected translations of $H$ form an $R$-stable group $B\subset E$, the image of a homomorphism, by conjugation. All projected translations of $G$ now belong to $B$.

Here are the possibilities for an annihilator of $B$.

1. A Sylow 3-subgroup of $H$ is cyclic of order at most three by the same centralizer argument. Thus $B_3$ is trivial in the Gaussian case, since $x^2+1$ has no root modulo three. In the Eisenstein case it is killed by $1-\zeta$, for $\zeta=\exp(2\pi i/3)$.
2. A nontrivial 2-primary image has exponent two. Otherwise a point of order four exists, whose double is the image of $-I_U$. Every nonzero point of order two must then equal this image, since a lift has order two or six, or has order four with nonzero doubled image. Thus the 2-primary image would be cyclic of order four. Neither $x^2+1$ nor $x^2+x+1$ has a root modulo four.
3. Simultaneous nonzero 2- and 3-parts are impossible. Otherwise adding a nonzero 3-point to each nonzero 2-point gives points of order six. Their triples must all equal the image of $-I_U$. That would make the 2-part cyclic of order two in the Eisenstein case, contradicting the absence of a root of $x^2+x+1$ modulo two.

For every $\beta\in d\,\mathrm{Ann}_R(B)$, $1+\beta P$ preserves $L$ and fixes all translations modulo $L$. In fact for a translation vector $t$ one has $(\beta/d)Pt\in L'$. The complex determinant is $1+\beta$, so the period multiplier ring contains $\mathbb Z+d\,\mathrm{Ann}_R(B)$ by the second test, with $\beta=-1$ automatic. Consequently it contains an order of conductor $1,2,3$ or $4$ in the Gaussian or Eisenstein field. For the possible ideal $d(1-\zeta)R$, adjoining integers gives $\mathbb Z+dR$.

An even kernel with nonzero 2-primary image gives the order $\mathbb Z+4R$ inside the multiplier ring. An even kernel otherwise gives $\mathbb Z+2R$, and an odd kernel gives $\mathbb Z+3R$. All such lattices are homothetic to their conjugates. For an elementary check, reduce their period ratio to the standard modular domain and let $a\tau^2+b\tau+c=0$ be primitive with $a>0$. Its multiplier ring is $\mathbb Z+\mathbb Za\tau$ by multiplying $1,\tau$, so $b^2-4ac=-3f^2$ or $-4f^2$ for $f$ dividing the stated conductor. For $f=1,2,3,4$, enumerating $1\le a\le\sqrt{|D|/3},\, |b|\le a\le c$ leaves only $b=0,\ |b|=a$ or $a=c$ (for $-3,-12,-27,-48,-4,-16,-36,-64$ respectively the counts with $b\ge0$ are $1,1,1,2,1,1,2,2$). Each equality identifies $\tau$ with $-\overline\tau$ up to a modular transformation. This argument uses the integral lattice throughout.

**The remaining reducible actions.** If every line constituent is faithful, the presence of one makes $G$ cyclic, so all constituents are faithful lines. Its order $m$ is odd by determinant one (three primitive exponents for even order would sum to an odd number). The six-dimensional rational representation is a sum of faithful cyclotomic representations, hence $\varphi(m)\mid6$. By §1 the only possible odd orders are three and seven, since the trivial group violates rigidity. The generator acts without eigenvalue one, so we can translate the origin to a fixed point. For order three the generator is scalar and an Eisenstein basis gives the required conjugation. For order seven, $L$ is a fractional ideal of $\mathbb Z[\zeta_7]$ inside its rational cyclotomic module. This ring has class number one. Indeed the discriminant has absolute value $7^5$, so the Minkowski bound is less than $4.14$, whereas the residue degrees of 2 and 3 are 3 and 6. No proper integral ideal has norm at most four. Identify $L$ with $\mathbb Z[\zeta_7]$ by a module isomorphism. Conjugation preserves the lattice and inverts the generator. Its extension to real tangent spaces exchanges reciprocal eigenspaces, hence is antilinear since by §1 no character occurs on both sides of the complex structure. This concludes the reducible case without a finite affine enumeration.

## 3. Irreducible representations without a scalar

For an irreducible analytic character $\chi$, the first test and rationality of $\chi+\bar\chi$ imply that the character field is imaginary quadratic. Its Galois orbit consists exactly of the two distinct characters.

First suppose seven divides $|G|$. An element of order seven has exponents $1,2,4$ up to negation and permutation. Thus the field is $K=\mathbb Q(\sqrt{-7})$. Any element whose order is divisible by seven has order seven, because a primitive eigenvalue of order a multiple of seven can only have order seven or fourteen by the degree bound, already using all six dimensions, and three odd exponents cannot sum to zero modulo fourteen. At elements of order prime to seven the character is rational by disjointness of the cyclotomic fields. The squared absolute difference of the two characters is seven on order-seven elements. Orthogonality gives exactly $2|G|/7$ such elements. Any order-seven subgroup $C$ is Sylow, since its centralizer is diagonal with exponent-seven 7-part of rank one (every nonidentity 7-element acts without eigenvalue one), and a larger 7-group normalizing it would centralize it. Therefore $|N_G(C)|=21$. The centralizer is just $C$, as its action on each eigenspace is by roots in $\mathbb Q(\zeta_7)$ (use the character projection onto that eigenspace), and the normalizer has odd order.

An element $p$ of order three in the normalizer thus permutes the three eigenlines cyclically. It has a fixed point even for the affine action. To see this, write $N=1+p+p^2$. The quotient $L^p/NL$ is killed by three. In fact for $\ell\in L^p$ one has

$$
0=\sum_{d\in C}d\ell=\ell+\sum_{d\in\mathcal R}N d\ell ,
$$

where $\mathcal R$ contains one representative of every nonidentity orbit in $C$ under conjugation by $p$. Indeed $V^C=0$ and $C_C(p)=1$. Thus $L^p=NL$. The affine translation lift $t$ has $Nt\in L^p$, so subtracting a lattice vector puts it in $\ker N=(1-p)V$.

Write $\zeta=\exp(2\pi i/3)$ throughout. Every element of the centralizer of $p$ acts trivially on the fixed line. Indeed its eigenvalue there is the average of $\chi(cp^j)$, hence is $\pm1$ in $K$. On the other two lines the eigenvalues lie in $K(\zeta)$ by the same Fourier projection and are conjugate over $K$. All roots of unity in this biquadratic field are sixth roots (its quadratic subfields have discriminants $-7,-3,21$, and a primitive seventh root would require degree six). Their relative norm is one. The determinant now forces the first eigenvalue to be one. The first test excludes this case.

Thus $G$ has order $2^a3^b$, so it is solvable by Burnside's theorem. If the scalar subgroup is trivial, take a nontrivial abelian normal subgroup. Its distinct character spaces are transitively permuted and therefore are three lines. Let $D$ be the full diagonal kernel in this monomial basis. A lift $p$ of a three-cycle has order three by the determinant. The diagonal group has order prime to three, because otherwise its elementary 3-torsion has a nonzero vector fixed by $p$ and hence a nonidentity scalar. The integral norm argument applies to $D$ directly. Its character spaces are nontrivial by transitivity, and a diagonal element commuting with $p$ would be scalar, so $V^D=0$ and $C_D(p)=1$. Thus $p$ has an affine fixed point. The centralizer of $p$ is $\langle p\rangle$ since a commuting diagonal element must be scalar. The first test again excludes rigidity.

## 4. Irreducible representations with a scalar

The scalar subgroup is now $Z=\langle\zeta I\rangle$, so the character field is $\mathbb Q(\zeta)$. In the scalar case seven cannot divide the order, since an order-seven element would give character field $\mathbb Q(\sqrt{-7})$ by the eigenvalue calculation in §3. Thus $G$ is solvable by Burnside. Normalize the scalar affine generator to be linear by changing origin. Put $O=\mathbb Z[\zeta]$, $\pi=\zeta-1$. The lattice is free of rank three over the Euclidean ring $O$, and all translations belong to $M=A[\pi]\simeq L/\pi L$ by commutation with the scalar.

Suppose first there is a noncentral abelian normal subgroup. As in §3 the representation is monomial. The projected lattices on the three lines are fractional $O$-ideals up to scale, since the projectors have coefficients in $\mathbb Q(\zeta)$. For the last assertion each diagonal entry of any $g\in D$ is a root of unity, with characteristic polynomial over $\mathbb Q(\zeta)$. More directly, to see the character lines individually over this field, Galois acts on the three characters of $D$ and commutes with a transitive permutation group containing a three-cycle. Its permutation image thus has order dividing three. There are no ninth roots by §1, and adjoining roots of 2-power order to $\mathbb Q(\zeta)$ has 2-power degree. Hence all three characters are defined over $\mathbb Q(\zeta)$, as required. Normalize the projected ideals to $O$. The monomial entries are now sixth roots of unity. A further diagonal unit change makes a lift of the three-cycle the pure permutation $p$.

The 2-part of $D$ is trivial or the full even sign group $V_4$, by cycling the coordinates. Its 3-part is scalar or all determinant-one cube roots, by dimension over $\mathbb F_3$.

* If $V_4$ occurs, averaging on $V_4$ by a shift in $M$ kills all translations on $V_4$, and normality kills all others because $M^{V_4}=0$ (the sum of the four matrices is zero). Twice every coordinate projection is integral. Thus $2O^3\subset L\subset O^3$. The image modulo two is invariant under $p$, and hence a sum of eigenlines of $p$ over $\mathbb F_4$. Complex conjugation followed by the transposition $s:i\mapsto-i$ of the indices $i\in\mathbb Z/3$ fixes each eigenline and preserves the lattice. It normalizes $D$ and sends $p$ to $p^{-1}$. If the permutation image contains $s$, write a lift as $\mathrm{diag}(w_i)s$. For full diagonal 3-part, every determinant-one monomial lift of the same permutation with sixth-root entries is in the group. For scalar 3-part, write $w_i=\pm\zeta^{a_i}$. Conjugating $p$ by the lift gives $p^{-1}$ times a diagonal in $D$, so the cyclic differences of the $a_i$ are constant. Thus $-a_{-i}-a_i$ is constant. The conjugated lift differs from the original by a scalar cube root times even signs. The resulting antiholomorphic map descends, as required.
* Without signs, $D$ has order nine by noncentrality. The subgroup generated by $D,p$ is a normal nonabelian group $H$ of order 27, with center $Z$, acting irreducibly.

If instead every normal abelian subgroup is scalar, take a minimal nontrivial normal subgroup of $G/Z$, elementary abelian by solvability, and let $H$ be its preimage. The commutator pairing on $H/Z$ takes values in $Z$, is nonzero and is nondegenerate, since its radical lifts to the center of $H$, abelian and normal in $G$. Thus $H$ is a 3-group of order at least 27. In fact every 3-subgroup has order at most 27. It has exponent three by §1. If reducible, the dimensions of its irreducible constituents are powers of three, so it is diagonal of order at most nine. If irreducible, the preimage of a central subgroup of order three modulo its scalar center is abelian normal and nonscalar. It gives three permuted lines and hence order at most $9\cdot3$.

In both remaining cases, $H$ is therefore an irreducible normal Sylow subgroup with $H/Z\simeq\mathbb F_3^2$. Conjugation embeds $G/H$ into $SL_2(3)$, by the commutator form. Indeed an automorphism trivial modulo $Z$ and on $Z$ is given by a homomorphism $H/Z\to Z$, hence inner by nondegeneracy. The centralizer of $H$ is scalar.

**No proper extension of this normal Sylow subgroup is rigid.** If $G/H\ne1$, take a Sylow 2-subgroup $S$ of $G$. Its unique involution $t$ maps to $-I$ in $SL_2(3)$, so $C_G(t)=ZS$. Indeed $S$ centralizes its unique involution, and the fixed subspace of $-I$ on $H/Z$ is zero, giving $C_H(t)=Z$. A shift in $M$ kills translations on $S$ by averaging and keeps $Z$ linear. On the one-dimensional $+1$-eigenspace of $t$, all of $S$ acts trivially. Indeed every other nonidentity element of $S$ has order four and square $t$, by the characteristic polynomial of a 2-element of $SL_2(3)$. Eigenvalue $-1$ on the line would force equal eigenvalues $i,i$ or $-i,-i$ on the other two dimensions by determinant one, contradicting the character field.

Write $L_\pm$ for the two eigensublattices of $t$. The components of $A^t$ are indexed by $L_-/(1-t)L$, by applying $1-t$ to lifts. This group has order at least four, since $[L_-:2L_-]=16$ and $[L:L_++L_-]\le4$ by injection into $L_+/2L_+$ via $1+t$. A nonzero component label cannot be fixed by a nonidentity scalar, since $\zeta-1$ is a unit modulo two. If $\zeta^j s$ with $s\in S$ stabilizes it, then so does $\zeta^{j\operatorname{ord}(s)}$, forcing $j=0$ modulo three. The first test now contradicts rigidity.

## 5. The Heisenberg case

It remains to take $G=H$. The previous monomial argument for a 3-subgroup, or diagonalizing a maximal abelian subgroup, gives generators

$$
z=\zeta I,\qquad p e_i=e_{i+1},\qquad h=\mathrm{diag}(1,\zeta,\zeta^2).
$$

Indeed the diagonal subgroup has order nine and hence contains every determinant-one triple of cube roots. Projected ideals can again be normalized to $O$, with $p$ pure. Put $P=O^3$. Interpolation in $h$ gives $3P\subset L\subset P$. Modulo three, write $O/(3)=\mathbb F_3[\pi]/(\pi^2)$. Let $U=L\bmod\pi$, $W=\{w\in\mathbb F_3^3:\pi w\in L\bmod3\}$. Then $U\subset W$, $\mathrm{diag}(0,1,2)U\subset W$, and both spaces are invariant under $p$, a single Jordan block. The nonzero invariant spaces are the constant line $C$, sum-zero plane $B$, and whole space. $U\ne0$ by the projections. If $U=B$ then $W$ is the whole space by the diagonal condition. If $U=C$, $W$ contains $B$. In the case $U=C,W=B$, a lift of the all-ones vector can be made all ones modulo three by multiplying by a power of $Q=\mathrm{diag}(\zeta,1,1)$, since only its $\pi$-coefficient modulo $B$ matters. This change normalizes $H$.

The four lattice representatives, written with $u=(1,1,1)$ and $e_0,e_1,e_2$ the standard basis, have the following exact checks.

| Basis over $O$ | Cocycles | Classes modulo coboundaries | Remaining after successive $j=0,1,2$ |
|---|---:|---:|---|
| Standard | 27 | 3 | 0, 0, 0 |
| $e_0-e_2,e_1-e_2,\pi e_2$ | 81 | 27 | 48, 24, 0 |
| $u,\pi e_1,\pi e_2$ | 243 | 27 | 144, 72, 0 |
| $u,\pi(e_1-e_2),\pi^2 e_2$ | 27 | 3 | 0 (only $j=0$ needed) |

**Proof on cocycle classes.** Number the rows of the table from 1 to 4.

On $M=L/\pi L$, let $N=p-1$ and $D=h-1$. A normalized translation cocycle vanishes on the scalar and factors through $H/Z$. Its generator values satisfy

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

**Independent computational check.** The following calculation is implemented by the accompanying [check_heisenberg.py](check_heisenberg.py). Identify $M$ with $L/\pi L$ by division by $\pi$. The translation cocycle vanishes on $z$, hence factors through the elementary abelian quotient. In each basis enumerate $x,y\in\mathbb F_3^3$ as translations of $p,h$. Keep just

$$
(1+p+p^2)x=(1+h+h^2)y=0,\qquad x+py=y+hx .
$$

For $j=0,1,2$ test $c=\pm Q^j\circ\mathrm{conjugation}$ whenever it preserves the lattice (check both directions). On $M$, take the basis matrix of the antilinear map modulo $\pi$ with the extra factor $\pi/\bar\pi=-\zeta$, absorbed by the two signs. For each generator $g=p,h$ write $cgc^{-1}=p^ah^bz^k$ by exact matrix matching. Test for a single $v\in M$ making

$$
c\,t(g)=t(cgc^{-1})+(cgc^{-1}-1)v
$$

for both generators, where $t$ is the cocycle. The equation for $z$ holds automatically. The table shows every cocycle passes, so the affine map $a\mapsto c(a)+v$ normalizes the action. This independently checks the last step of the proof. The second check uses different lattice coordinates, and the third checks all $56{,}632$ subspaces modulo three and the two cohomology actions.

## Scope and references

See also [Roan, Theorem 1](https://arxiv.org/pdf/math/0407193) for the order-three and order-seven cases and [Molnar](https://arxiv.org/pdf/1502.02778) for specific product quotients. The [Cecotti–Vafa proposal](https://arxiv.org/abs/1808.03483) extends far beyond these quotients. The class result uses no assertion that an isogenous elliptic curve inherits real $j$. The finite calculation checks only the indicated arithmetic steps. Related classification and Hodge-number work includes [Fischer–Ratz–Torrado–Vaudrevange](https://arxiv.org/abs/1209.3906), [Fischer–Ramos-Sánchez–Vaudrevange](https://arxiv.org/abs/1304.7742), and the isolated fixed-locus classification of [Gleissner–Kotonski](https://arxiv.org/abs/2204.01414). No uniqueness, priority or general real descent claim is intended.
