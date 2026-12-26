# G21 for rigid quotients of abelian threefolds

**25 December 2026 update.** The [general quotient theorem](papers/graviphoton-quotients.pdf) now gives real modular invariant without the abelian restriction. The isomorphism conclusion below remains stronger for this subclass.

Research draft, 19 December 2026. [Exact finite certificate](check_abelian_quotients.py) · [Earlier G21 note](GRAVIPHOTON-NOTE.md).

**Status:** A proof for a class of compactifications, not the full Cecotti–Vafa conjecture. Internal mathematical and computational audit; no independent referee review or submission. In particular, general nonabelian linear groups and rigid threefolds not birational to such quotients remain outside the main theorem.

## Theorem

Let A be a complex abelian threefold and G a finite group of holomorphic automorphisms preserving a nonzero holomorphic volume form. Suppose the image of G in the group of linear automorphisms of A (the quotient by pure translations) is abelian. Suppose A/G has a smooth projective rigid Calabi–Yau crepant resolution X. Then A/G is isomorphic over C to its complex conjugate, and
\[
j(E_X)\in\mathbb R.
\]
Here E_X is the elliptic curve obtained from the integral periods of a holomorphic 3-form on X, as in [1] and the earlier note. No common fixed point of the affine action and no isolated-singularity hypothesis is required. The proof below constructs an anti-holomorphic automorphism of A/G; it need not be an involution in the affine cases. In particular, we do not claim descent of a specified smooth crepant resolution to R.

## 1. Reduction to an integral representation

Write A = V/L, where V is a complex vector space of dimension three and L a full lattice. Each automorphism is affine, with a well-defined complex-linear part. Quotient first by the finite normal subgroup T of translations in G. Then A/T is again an abelian threefold, the residual action of G/T is faithful on linear parts, and its quotient is the same A/G. Thus we may assume G abelian with injective linear representation.

Let Y=A/G. The finite quotient map induces an isomorphism H*(Y,Q)=H*(A,Q)^G: this follows from the vanishing of higher direct images of the constant rational sheaf for a finite map and exactness of the operation of taking invariants (averaging). These are natural mixed Hodge structures, hence the quotient cohomology is pure; see also [2] for the rational homology manifold property of finite complex quotient singularities. The invariant cohomology pairing is nondegenerate, since a dual class in A can be averaged; the top pairing on Y is the top pairing of their pullbacks on A divided by |G|. Consequently the pullback to a resolution is injective: a nonzero class has a dual class with nonzero top pairing, which stays nonzero on a resolution by the degree-one projection formula on fundamental classes. All maps respect Hodge structures.

Let chi_1, chi_2, chi_3 denote the three analytic characters of G. Translations act trivially on cohomology. Since the volume form is invariant,
\[
\chi_1\chi_2\chi_3=1.
\]
The representation on H^{2,1}(A) is the direct sum of the nine characters chi_i^{-1} chi_j^{-1}, by the determinant relation and complex conjugation. Rigidity of X therefore implies
\[
\chi_i\chi_j\ne1\quad\text{for all }i,j\in\{1,2,3\}.\tag{1}
\]
In particular no analytic character has order one or two and no reciprocal pair occurs.

The rational representation on L tensor Q has complex character list consisting of the analytic characters and their inverses. By (1) each Galois-conjugate pair occurs entirely on one side of the complex structure (with multiplicity if necessary). A rational irreducible representation of a finite abelian group is the cyclotomic field Q(zeta_m) corresponding to a Galois orbit of a complex character of order m. Thus the only possible dimensions of its simple factors are 2,4,6. The total dimension is six.

If a factor has dimension six, all characters are powers of one faithful character, and G is cyclic. If a factor has dimension four, its two analytic characters are powers of one character and the third is determined by their product through the determinant relation; again G is cyclic. In either case, a generator has no eigenvalue 1 by (1). Therefore its affine action has a fixed point: 1 minus its linear part is a surjective isogeny. Shift that fixed point to the origin.

In the remaining case all three characters have order 3, 4, or 6. Exactly one character of order 4 is ruled out by the 2-primary part of the determinant relation; exactly two are ruled out by the 3-primary part. If all have order 4, the group is the full diagonal determinant-one mu_4^2: every proper subgroup has a proper image modulo two (two lifts of a mod-two basis would have odd determinant and generate the full group). Such an image lies in a line or zero, forcing at least one of the three coordinate exponents to be even and hence a character of order at most two. Otherwise split G into its 2-primary sign group G_2 and its 3-primary group G_3. Every character of G_3 is nontrivial. If G_3 is cyclic of order three, the determinant relation forces it to be scalar. If G_3 has order nine, it is the full diagonal determinant-one mu_3^2. In both cases G contains the scalar zeta_3 I.

To finish it suffices to construct a complex-antilinear lattice automorphism, possibly followed by a translation, normalizing the affine action. Such a map induces an anti-holomorphic automorphism of Y. The resulting holomorphic isomorphism Y to its conjugate is algebraic by projectivity and GAGA. Therefore X is birational over C to its conjugate. The integral degree-one period argument of the [earlier note](GRAVIPHOTON-NOTE.md), §1, gives the desired conclusion. It is important here that the final complex torus map preserves the actual integral lattice, not merely its rational span.

## 2. Cyclic orders with a cyclotomic factor of degree at least four

The possible orders m of individual characters with phi(m) <= 6 and m > 2 are 3,4,5,6,7,8,9,10,12,14,18 (this follows directly from the prime-power formula for phi). For a cyclic group, enumerate triples of fractions a_i/m_i in (0,1) with these denominators in lowest terms. The sum is integral, no pair (even repeated) sums to an integer, and the multiset of the three fractions and their negatives modulo one must contain every primitive character of each order equally often by rationality. The finite enumeration in the checker gives precisely the following exponents modulo the group order, up to permutation and simultaneous negation:

| Group order | Exponents | Rational factors |
|---|---|---|
| 3 | 1,1,1 | Q(zeta_3)^3 |
| 6 | 1,1,4 | Q(zeta_6)^2 + Q(zeta_3) |
| 7 | 1,2,4 | Q(zeta_7) |
| 8 | 1,2,5 | Q(zeta_8) + Q(i) |
| 12 | 1,4,7 | Q(zeta_12) + Q(zeta_3) |

The first two are included in §3. We check the last three integrally.

The ring of integers of a cyclotomic field is Z[zeta_m]. For m=3,4 these rings are Euclidean. The fields with m=7,8,12 also have class number one: their absolute discriminants are 7^5, 256, 144. The Minkowski bounds (n!/n^n)(4/pi)^{n/2} sqrt(|D|) are less than 4.14, 2.44, 1.83, respectively. For m=7 the residue degrees of 2 and 3 are 3 and 6, so there is no nontrivial ideal of norm <=4; for m=8 the unique prime of norm two is generated by 1-zeta_8; for m=12 there is no possible nontrivial norm below the bound. These are the usual cyclotomic ring, discriminant, prime factorization and Minkowski ideal theorems; see [3].

For order seven L is a fractional ideal in Q(zeta_7). It is principal, so choose a basis making L=Z[zeta_7]. Field conjugation preserves L and inverts the generator.

For either order eight or twelve, write the rational module as K_m + K_k for (m,k)=(8,4) or (12,3); let P_i be the projections of L. They are rank-one fractional ideals and may be normalized to the rings of integers O_m and O_k. Then L is a submodule of P=O_m + O_k surjecting onto both summands. A subdirect product of two modules is the inverse image of the graph of an isomorphism between their quotient modules: quotient each P_i by the elements which belong to L supported on that summand. These common quotients are annihilated by both cyclotomic polynomials and hence are cyclic modules over R=Z[t]/(Phi_m,Phi_k).

* For (8,4), R=F_2[t]/((t+1)^2) (Phi_8 modulo Phi_4 is 2). Inversion t to t^{-1} fixes R pointwise. Consequently conjugation on each quotient is the identity, all its submodules are preserved and every gluing is compatible with conjugation.
* For (12,3), Phi_12 modulo Phi_3 is 2(t+1), a unit times 2. Thus R=F_4. The common quotient is zero or R; in the latter case the gluing is multiplication by a nonzero element of F_4. Units of O_3 surject onto F_4^*, so a change of basis in O_3 makes the gluing the identity. The two conjugations then induce the same Frobenius map (t to t^{-1}) on R.

In all three cases the induced map on the normalized lattice is given by field conjugation in each summand. It inverts the linear action. It is complex-antilinear: after complexifying the underlying *real* representation it exchanges each eigenspace of a character with the reciprocal eigenspace, and (1) ensures that these eigenspaces belong exclusively to opposite complex-structure summands. This completes these cases (including affine actions, by §1).

## 3. The third-root and sixth-root linear lattices

Set zeta=zeta_3, O=Z[zeta], pi=zeta-1. The scalar zeta I gives L an O-module structure. It is a free O-module of rank three. All constructions below use bases for this scalar complex embedding.

### 3.1. G_3 scalar of order three

If G_2 is trivial, choose a free O-basis and use conjugation. Otherwise the sign group is cyclic of order two or the full even-sign group of order four. Let P be the direct sum of the projections of L onto the different sign-character components. Each component is free over O. For the order-two group the two projection operators become integral after multiplication by 2 (1+g and 1-g); for the order-four group an element acts positively on a chosen one-dimensional component and negatively on the other two, so again 2P is contained in L. Normalize P to the corresponding split module. L is determined by its image S in P/2P=F_4^3; each projection onto a sign block is surjective.

For the order-two group there are blocks of dimensions one and two. A subdirect product is either the full sum or the graph gluing of a common one-dimensional quotient. By changing the bases of the blocks the gluing is defined over F_2; these basis changes lift over O, since elementary matrices lift and the units of O surject onto F_4^*. For the order-four group the blocks are all one-dimensional. A line with all coordinate projections nonzero can be normalized to the line of (1,1,1); a plane can be normalized by making the nonzero coefficients of a defining linear equation equal to 1; the full space is already defined over F_2. Again the changes of basis lift via units. In every case S is then Frobenius invariant, so conjugation preserves L and inverts G.

### 3.2. G_3 of order nine

Choose h=diag(1,zeta,zeta^2) and the scalar generator. Let P be the sum of the three projected ideals, normalized by individual complex scalar changes to O^3. Applying the polynomial in h formed by the two other eigenvalue factors to L gives a scalar multiple of each projection; that scalar is a unit times 3. Hence 3P is contained in L. (The sign group, if any, commutes with all these constructions.)

Write R=O/(3)=F_3[epsilon]/(epsilon^2), epsilon=pi mod 3. Let S be the image of L in R^3. Put U=S mod epsilon and W={w in F_3^3 : epsilon w in S}. Then
\[
U\subset W,\qquad DU\subset W,\qquad D=\operatorname{diag}(0,1,2),
\]
because S is an R-module stable under h=1+epsilon D. The projections of U onto each coordinate are nonzero. If dim U >=2, W is all of F_3^3: otherwise U=W is a two-dimensional D-invariant subspace, necessarily a coordinate plane since D has three distinct eigenvalues. Thus S=U+epsilon F_3^3, which is conjugation invariant.

If dim U=1, choose a generator u with every coordinate nonzero. Then W contains the independent vectors u,Du and hence has dimension two or three. The remaining gluing is specified by a lift u+epsilon v modulo epsilon W. Multiplying coordinates by 1+epsilon a_i, which lifts to zeta^{a_i}, can kill v (choose a_i=-v_i/u_i). This does not change U or W, and commutes with the whole linear action. Now S=U+epsilon W, invariant under epsilon to -epsilon, so conjugation preserves L and inverts the linear group. This proves the claim for linear actions.

## 4. Affine actions in the third-root and sixth-root case

There need not be a common fixed point; we explicitly handle the translations.

Normalize the affine scalar k=zeta I to fix the origin (1-zeta is an isogeny). Commutativity with k forces all remaining translations to lie in M=A[pi], a three-dimensional vector space over F_3, identified with L/pi L by l to l/pi. The translations form a group cocycle. Since |G_2| is prime to 3, averaging this cocycle on G_2 gives a change of origin by an element of M which kills the translations on G_2 and leaves k linear. All remaining translation values are G_2-invariant by commutativity. If G_3 is scalar there is nothing left to prove.

For G_3 of order nine, the only remaining affine generator is h of §3.2, now with translation b in M^{G_2}. Write N=h-1 on M. Its order-three relation is N^2 b=0, since 1+h+h^2=N^2 in characteristic 3. A further shift by an element of M changes b by an element of NM. The relevant quotient is therefore H=ker(N^2)/NM. We show that some anti-linear lattice map c inverting the linear group satisfies [cb]=-[b] in H. Indeed h^{-1} acts trivially on H, and the equation
\[
c b+h^{-1}b=(h^{-1}-1)t\quad(t\in M^{G_2})
\]
then says that the affine map z to c(z)+t conjugates the affine h to its inverse. If the difference is in NM and is G_2-invariant, t can be chosen G_2-invariant by averaging a preimage. This map also conjugates k and every sign generator to its inverse.

Here are all cases using the normalized S of §3.2. On M, ordinary conjugation acts as minus field conjugation on L/pi L, since pi/bar(pi)=-zeta is -1 modulo pi.

* W=F_3^3. The module L is the inverse image of U modulo pi. Choose integer lifts of a basis of U and complete to a basis modulo pi. Then M decomposes into a weight-zero part U and a weight-one part F_3^3/U represented by pi times lifts; pi^2P is contained in pi L. The action of c on these parts is respectively -1 and +1. The map N is the linear map U to F_3^3/U given by D, zero on the other part. For dim U=3 the weight-one part is zero; for dim U=2 this map is onto the one-dimensional other part, so H has c action -1. If dim U=1, N has rank one and H has two one-dimensional parts, with c acting by (-1,+1). This case can occur only when G_2 is trivial (a full-support line cannot be invariant under a nontrivial even sign matrix over F_3). Write [b]=(x,y) in these parts. If x=0 use -c instead of c. If x is nonzero, compose c with the commuting diagonal unit multiplication zeta^{a_i}. On H this induces an arbitrary shear from the first part to the second: the added vector diag(a_i)u can be any vector because all u_i are nonzero, and we quotient by the existing image of D. Choose that shear so the second component of the resulting c[b] is -y while the first is -x. This proves the required claim.
* dim U=1, dim W=2. After normalization W=span(u,Du). View M as three graded basis pieces of weights zero, one, two with representatives u, pi Du, pi^2 w for w outside W (integer lifts can be chosen as above). N maps the first to the second nontrivially and the second to the third nontrivially: the three vectors u,Du,D^2u are independent by the Vandermonde determinant and full support of u. Thus N has a single three-dimensional Jordan block, and ker(N^2)=NM. The cocycle class is zero, and conjugation works.

This argument uses the actual finite torsion module, not only its rational representation. It completes all affine actions in the order-three/six case.

## 5. Fourth-root affine case: finite certificate

The remaining group is the full mu_4^2, with generators g=diag(i,i,-1), h=diag(1,i,-i). Normalize g to fix the origin since 1-g is an isogeny. The translation of h is then b in M=A[1-g] and satisfies (1+h+h^2+h^3)b=0.

Use O=Z[i] (unrelated to the prior O) and normalize the projections of L to P=O^3. The three even sign matrices lie in G. For each coordinate j the operator 1 plus the even sign matrix fixing that coordinate is twice projection, so 2P is contained in L. Thus L is specified by an F_2-subspace S of P/2P=F_2^6 stable under g,h, with surjective projection onto each F_2^2 coordinate. Conjugation on Gaussian integers is the identity modulo 2, hence it preserves every such L and inverts g,h on linear parts.

We verify the affine compatibility by an exhaustive finite certificate (standard-library Python, run without -O). A normalized translation b in M is represented as v/2 with v modulo 4P, since 2(1-g)^{-1}P is contained in P. Two representatives differ by 2L modulo 4P; this is exactly 2S, embedded by doubling the bits of S. Membership in M means (1-g)v is in 2S modulo 4P. For each S, compute
\[
M=\{v\in(\mathbb Z/4)^6:(1-g)v\in2S\}/2S,
\quad J=(h^{-1}-1)M.
\]
The checker generates all 2,825 subspaces of F_2^6 by adjoining a vector and its coset, dimension by dimension. It keeps precisely the g,h-stable subspaces with surjective projections onto each coordinate. There are eight, of cardinalities 8,8,16,32,32,32,32,64. Each gives |M|=16, also the degree of 1-g. It tests all b satisfying the order-four relation (128 trials in total), verifying
\[
\bar b+h^{-1}b\in J
\]
using exact arithmetic modulo 4 and, independently, direct existence of t in M satisfying the equation of §4. Each trial passes. Consequently z to bar(z)+t conjugates both affine generators to their inverses. No enumeration of period values or numerical approximation is involved. All code operations and the finite reductions are specified above so the proof is reproducible without a computer algebra system.

This finishes the proof of the theorem.

## 6. Further positive cases

(1) **All type III_0 quotients with the hypotheses of [4].** Gleißner and Kotonski's Theorem 1.1 gives exactly eight biholomorphism classes of Gorenstein abelian-threefold quotients with finite nonempty fixed locus by a translation-free action preserving volume; these classes are pairwise topologically distinct. Conjugation preserves the hypotheses and underlying topology, so each quotient is isomorphic to its conjugate. The same integral-birational-period proof gives real j for all eight smooth rigid crepant resolutions, including the nonabelian Heisenberg examples. This is a corollary of their existing classification, not a priority claim. The theorem of §1 is broader than this corollary in allowing non-isolated fixed loci for abelian linear parts.

(2) **Product quotients with an abelian elliptic projection.** Let Y=(S x E)/G, with S a smooth projective surface with trivial canonical bundle and E an elliptic curve, the finite action factorwise preserving the product volume form, and the projected group in Aut(E) abelian. Suppose a crepant resolution X is rigid CY. If every multiplier on E were +/-1, the product of the holomorphic 2-form on S and the conjugate of the holomorphic 1-form on E would be a nonzero invariant (2,1) class, contradicting §1. Therefore some element of the projection has a multiplier of order 3,4, or 6. Acting by that element on E alone commutes with the entire action, descends to the quotient and defines a birational automorphism of X. It multiplies the volume form by that root of unity. Integral birational period invariance implies a corresponding automorphism of E_X. The classification of automorphisms of complex elliptic curves gives j=0 (order 3/6) or 1728 (order 4). This also applies to a product of three elliptic curves with factorwise G-action and an abelian projection to at least one factor.

(3) **Derived equivalence is sufficient.** The integral third cohomology lattice (mod torsion) of a smooth projective Calabi–Yau threefold is a derived invariant as a Hodge structure, by Addington’s result with the fuller account by Ottem–Rennemo, as cited in [7], Introduction, implication (iii) → (iv). Thus an equivalence with the derived category of its complex conjugate suffices for real j, even without birational equivalence. No such universal equivalence has been proved.

## 7. Audit, priority and limits

* The rational Hodge-theoretic step only imposes (1); it does not assert that arbitrary rank-two rigid Hodge structures admit an integral conjugation. Every later step constructs the required map on the original integral lattice up to integral change of coordinates; this avoids an illicit transfer of reality across isogeny.
* The affine actions were addressed separately. In §4 the quotient by NM and the sign-invariant averaging are essential; it is not enough to delete translations. §5 checks exact finite torsion arithmetic for every lattice and compatible normalized generator, not a random sample.
* The roots enumeration has ten triples including simultaneous negatives; the highest-order possibilities 14 and 18 are excluded by the explicit rationality and determinant tests. The Gaussian certificate independently tests an actual translation witness in addition to image membership. Both were executed successfully. The main theorem depends on the displayed standard cyclotomic facts and the finite certificate as well as the proofs, not on an unperformed classification of all torus quotients.
* The third-root arguments and class number reductions were checked algebraically. A full independent referee audit has not occurred. 
* [4] already supplies the eight-type-III_0 corollary. The mixed and non-isolated abelian-linear-part proof here is an independent derivation; searches for real/conjugate rigid torus quotients, cyclic/abelian quotient real structures, and rigid intermediate Jacobians did not locate the identical theorem. Related work [4–6] classifies quotient types under various hypotheses; this bounded search cannot guarantee priority for the stronger class theorem. [5] treats actions free in codimension two, not the general non-isolated fixed-locus setup here.
* Search of research-radar (Gleißner, Kotonski, Calabi-Yau quotient, cyclotomic lattice) returned no indexed matches. The prior octic note concerns a different rank-four monodromy issue.
* The general conjecture remains open. In particular, a general rigid CY need not come from an abelian variety, and a general finite linear group need not be abelian. Odd Hodge weight, unimodularity, and rank two alone do not imply real j: arbitrary complex elliptic lattices yield abstract polarized integral Hodge structures of this type by changing the Hodge types to (3,0),(0,3) and choosing the polarization sign appropriately. A geometric argument is required. The physical extension to all consistent N=2 supergravity is still broader.

## References

1. S. Cecotti and C. Vafa, *Theta-problem and the String Swampland*, arXiv:1808.03483v1 (2018), §3. https://arxiv.org/abs/1808.03483v1
2. L. G. Maxim, *Intersection Homology & Perverse Sheaves, with Applications to Singularities*, Graduate Texts in Mathematics 281, Springer (2019), §6.6 (rational homology manifolds). https://doi.org/10.1007/978-3-030-27644-7
3. L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Graduate Texts in Mathematics 83, Springer (1997), Ch. 2 (basic cyclotomic facts); standard Minkowski ideal bound as used explicitly above. https://doi.org/10.1007/978-1-4612-1934-7
4. C. Gleißner and J. Kotonski, *Crystallographic Groups and Calabi-Yau 3-folds of Type III_0*, arXiv:2204.01414v1 (2022), Theorem 1.1 and Remark 2.2. https://arxiv.org/abs/2204.01414v1
5. C. Gachet, *Finite quotients of abelian varieties with a Calabi-Yau resolution*, J. Éc. polytech. Math. 11 (2024), doi:10.5802/jep.277. https://jep.centre-mersenne.org/articles/10.5802/jep.277/
6. C. Gleißner and J. Kotonski, *The classification of rigid torus quotients with canonical singularities in dimension three*, Rend. Lincei Mat. Appl. 36 (2025), 315–352. doi:10.4171/RLM/1070. https://ems.press/journals/rlm/articles/14299253
7. N. Addington and B. Tighe, *On an example of Aspinwall, Morrison, and Szendrői*, arXiv:2407.11176. https://arxiv.org/abs/2407.11176 (see discussion of integral Hodge structures and derived equivalence).
