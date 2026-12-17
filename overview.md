# Swampland conjectures

Which low-energy theories can arise from quantum gravity? We track the proposed constraints and the mathematical questions they raise. **Our first result is a counterexample to the isolated Hodge pair count in Grimm and Monnee’s Conjecture 1.** The distinction is between an isolated point of a moduli space and the many integral classes it can support.

**16 December 2026** · Private research · [Scored catalog](CATALOG.md) · [Research notes](NOTES.md) · [Sources](SOURCES.md) · [Scoring guide](GUIDE.md) · [CSV](catalog.csv) · [Offline browser](swampland.html)

## Counting Hodge classes in the flux landscape

**A sharp rank theorem for isolated points** · [Paper](papers/hodge-rank.pdf) · [TeX](papers/hodge-rank.tex) · [Proof and citation audit](HODGE-RANK-AUDIT.md) · [Arithmetic checks](check_hodge_rank.py)

For any fixed polarized integral variation of even weight, the draft bounds the number of topologically isolated points of the extra Hodge tensor locus carrying a new class of square at most $X$ by $O_\varepsilon(X^\varepsilon)$. A class is new if it does not remain Hodge nearby. The proof uses the monodromy on the smooth locus of each algebraic closure and applies Ax–Schanuel on a finite cover.

When all exact-square pair counts are finite, their upper growth exponent is $\max(0,R/2-1)$, where $R$ is the largest Hodge lattice rank at those isolated points. The same exponent holds for indivisible classes. At rank at least five the draft gives a local-density formula with a power-saving error. The weaker maximality convention requires a separate level hypothesis. Independent review is pending.

### Earlier counterexample

**Counting Hodge classes over one isolated point** · [PDF](papers/isolated-hodge.pdf) · [TeX](papers/isolated-hodge.tex) · [Exact checks](verify_hodge.py) · [Verification](VERIFICATION.md) · [Adversarial audit](HODGE-AUDIT.md)

[Grimm and Monnee, p. 23, equations (4.1)–(4.2)](https://doi.org/10.1007/JHEP08(2024)039) predict that for a polarized variation of even weight and level at least three, the number of pairs $(z,v)$ at self-intersection $L$ grows more slowly than every positive power of $L$. The point $z$ must be isolated in the locus of extra Hodge tensors.

| Question | Status and argument |
| --- | --- |
| Can one such point support polynomially many classes? | **Theorem 1 · F20 disproved in our revised draft.** Six disjoint planes give three classes with Gram matrix $42I_3$. On one level-three pencil with a single exceptional point they give $N(L)\gg\sqrt L$ for infinitely many $L$. |
| How fast does the count grow in this example? | **Theorem 2 · Solved here for the exponent.** The primitive Hodge lattice has rank 1,751. For all sufficiently large $n$ we prove $N(288n)\ge c n^{1749/2}$. For all positive $L$ we prove $N(L)\le C L^{1749/2}\log(2L)$. |
| Does the count of distinct isolated base points obey a subpolynomial bound? | **Theorem 1 of the [rank paper](papers/hodge-rank.pdf).** Yes for topologically isolated points carrying a new class, even cumulatively up to the given square. |
| Can the pencil be given explicitly over a number field? | **Open in this project.** The avoidance argument chooses a very general complex direction. The planes in the special fiber are explicit. |

The revised paper incorporates the internal audit, including the comparison of tensor conventions and a second proof of connected monodromy. This AI-assisted research draft awaits external mathematical review. The computational checks cover the finite parts. The argument uses [algebraicity in positive period dimension](https://arxiv.org/abs/2107.08838v4) and the [Fermat Hodge calculation](https://arxiv.org/abs/2401.00470v2). It makes no claim about fully stabilized physical vacua.

### Restricted Pfaffian definability

**The Binyamini–Novikov Conjecture on the Modular $j$-Function** · [PDF](papers/modular-j.pdf) · [TeX](papers/modular-j.tex) · [Proof and citation audit](MODULAR-J-AUDIT.md) · [Symbolic checks](check_modular_j.py)

The paper proves that the graph of $j$ on any nonempty complex open subset of the upper half-plane is not definable in the restricted Pfaffian structure, even with real parameters. [Grimm and Monnee’s Conjecture 2](#f21) allows other sharply o-minimal structures and remains open.

Submitted to Hexagon as `hexagon:2612.03174` under CC BY 4.0. The manuscript is primarily AI-generated and awaits human review.

### Physical tadpole on Calabi–Yau fourfolds

**Research draft** · [Paper](papers/physical-tadpole.pdf) · [TeX](papers/physical-tadpole.tex) · [Audit](PHYSICAL-TADPOLE-AUDIT.md) · [Exact checks](tadpole/)

On the Fermat sextic a shifted primitive Hodge flux has rank **415 of 426** at charge 435/4. A full-rank flux costs 447/4, three units above budget. No correction by at most two plane differences or signed type-three moves reaches budget from that full-rank witness. The resolved double-plane quotients with up to four nodes paired with six lines admit no isolated solution within budget. On the elliptic model over projective three-space, a transverse integral flux has rank at least 2336 of 3878 at charge 944 of 972. The physical conjecture remains open.

### Numerical tadpole bound in type IIB

**F06 · Disproved for the special-point extension by [Becker et al.](https://arxiv.org/abs/2407.16758v2)** · [Four-term proof](TADPOLE.md) · [Five-term result](FIVE-TERM.md) · [Checker](verify_five.py) · [CSV](five_term_results.csv)

We reproduced 68 massive fields at covering-space charge 20 in the non-geometric $2^6$ model. Our computer-assisted calculation gives a **sharp maximum of $17/5$** at the Fermat point with $\tau=i$ for fluxes using at most five nonzero coefficients in their basis. Exactly five terms tie the record at charge 20. At charge 24 the highest rank is 75, giving $25/8$. Any improvement needs at least six terms and charge at most 26. The unrestricted optimum and the generic questions F04–F05 remain open in this project.

## Results by others

These precise cases have answers even though their broader catalog questions may remain open.

| Question | Resolution and scope |
| --- | --- |
| S01, S02, S04 and S05 in holography | [Harlow and Ooguri](https://arxiv.org/abs/1810.05338v2) exclude global symmetries and treat long-range gauge completeness under AdS/CFT hypotheses. Compactness uses an additional boundary condition. |
| W04, W07 and W25 in toroidal orbifolds | **Disproved in general.** The [example near (4.31)](https://arxiv.org/abs/2201.08380v2) violates primitive-charge and lightest-particle requirements while twice every lattice vector works. |
| W21 for general conformal field theories | **Disproved as proposed.** A [clockwork construction](https://arxiv.org/abs/2301.08262v3) defeats the uniform order-one starting charge. The projected three-dimensional result in W22 has narrower hypotheses. |
| D17 in two dimensions | [A vanishing nontrivial primary dimension](https://arxiv.org/abs/2405.00674v2) forces infinite distance, exponential decay and a tower under the paper’s unitarity assumptions. |
| F01 for fixed self-intersection | [Bakker, Grimm, Schnell and Tsimerman, Theorem 1.1](https://arxiv.org/abs/2112.06995v3) prove definability, properness over the base and finite fibers for the self-dual locus. Positive-dimensional components can still contain infinitely many points. |
| F24 in positive period dimension | [Baldi, Klingler and Ullmo, Theorem 1.5](https://arxiv.org/abs/2107.08838v4) give algebraicity for the factorwise positive-period locus at level at least three. Corollary 1.6 covers the sextic family. |

## Implications

Read an arrow as a deduction with the stated hypotheses. It makes no assertion that the premise holds universally. The IDs link to the register below.

@@relations

**Where the arrows stop.** W05 does not give W04, as the orbifold example shows. WGC extremality and repulsive force differ in the presence of [massless scalar exchange](https://arxiv.org/abs/1906.02206v2). A finite-volume quotient need not have finite diameter. D03’s asymptotic slope does not specify D02’s onset scale. A02 by itself need not control the Kaluza–Klein gap in A04 if another tower is light. A positive maximum can violate C02 while satisfying C03. F01 at each fixed norm gives no growth bound as the norm varies, as our F20 example demonstrates.

## Conjecture status and sources

@@counts

**Unsolved** means open in the works screened. **Partial** includes conditional arguments, verified subclasses and limited evidence, with the scope indicated in the row. **Debated** flags a formulation or interpretation still in dispute. **Disproved** applies to the version in that row. Reported counterexamples, conflicting preprints and our project draft carry separate labels. A linked source can motivate a follow-up question we formulated ourselves. The [full catalog](CATALOG.md) gives the first check for each question.

@@register

## Reproducing the work

Run `python3 check.py` to regenerate the catalog and check the register, ratings, references and implications. Run `python3 verify_hodge.py` for the pencil and `python3 check_hodge_rank.py` for the rank paper. Run `python3 verify_tadpole.py` and `python3 verify_five.py` for the four-term and five-term searches. The [verification notes](VERIFICATION.md) describe the clean PDF build and which steps require mathematical review.

Run `python3 check_modular_j.py` with SymPy to verify the Wronskian, both scalar differential equations and the fractional linear action on the fundamental matrix. The [audit](MODULAR-J-AUDIT.md) covers the proof steps beyond these identities.
