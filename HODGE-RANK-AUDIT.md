# Proof audit | Counting Hodge Classes in the Flux Landscape

**16 December 2026 · 13-page research draft · AI audit, pending independent review**

## Assessment

I found one incorrect estimate in the cumulative proof and repaired it. The exponents, local factors and theorem statements survive. The argument for Theorem 1 now gives separate proofs of the restriction to the monodromy domain and of the dimension bounds on the lifted graph. I found no further gap under the stated hypotheses. This is an AI-assisted mathematical audit. Independent review and questions of priority remain open.

## Correction to Theorem 2, page 9

The original draft bounded the covolume $\Delta_z$ below by a constant times $M_z^R$ in both counting conventions. This works if $M_z$ is the first minimum. For new classes the shortest vectors can instead be generic. In $\mathbb Z^{R-1}\perp M\mathbb Z$, omitting the first summand, the shortest new length and covolume are both $M$. Thus the old inference fails for $R>1$. This example tests the lattice inference and makes no assertion about realization by a variation.

The replacement uses $M_z\le\lambda_R$, $\Delta_z\gg_R\lambda_R$ and the estimate $\#\{z:\lambda_R\le u\}\ll_\varepsilon u^\varepsilon$ on rank $R$. At radius $T$ the omitted main terms are bounded by

$$
T^R\sum_{\lambda_R>T}\Delta_z^{-1}
\ll_\varepsilon T^R\sum_{j\ge0}(2^jT)^{-1+\varepsilon}
\ll_\varepsilon T^{R-1+\varepsilon}
$$

for $0<\varepsilon<1$. This is within the stated error after $T=\sqrt X$. The same last-minimum argument already gave the tail in Theorem 3.

## Monodromy and Ax–Schanuel, pages 3–5

1. **Base and marking.** Work on $X=Y^{\mathrm{sm}}$ for the irreducible algebraic closure of the base arc. A small irreducible branch has connected regular part. Removing the rest of the singular locus of $Y$ leaves a path-connected dense set by Adamus, Proposition 7.6 and Theorem 2.7. Start in this set. Paths within it preserve the ambient marking. A connected finite étale cover $X'$ puts monodromy in the identity real component and removes torsion. A finite-index subgroup has the same connected Zariski closure.
2. **Two distinct inputs.** André, Theorem 1, supplies normality at the generic group. The proof of Gao–Klingler, Theorem 7.2, supplies orbit containment by constancy of the quotient period map. Their §3 confirms automatic admissibility in the pure case. No monodromy is computed on a small disc or at a singular point.
3. **Limit of flags.** The complex orbit at a smooth point has parabolic stabilizer and is closed in the flag variety. Its limit contains the endpoint. The limiting circle normalizes the fixed group. Conjugate positive and negative grades show directly that the real orbit at the endpoint is open in the same compact dual. It meets the real orbit from the smooth locus and hence equals it. This avoids assuming a real orbit is closed in its compact dual. If monodromy is trivial, $d=c=0$ and the argument $m\le c$ already excludes a positive-dimensional isolated branch.
4. **Analytic component.** Passage to a smaller disc preserves Zariski density by analytic continuation. A lift to $X'$ is still dense since a proper closed subset maps to one of smaller dimension under a finite map. Use the Zariski closure $Z$ of the lifted graph disc and a global irreducible analytic component $U$ of its intersection with the period fiber product containing a subdisc. Local finiteness suffices for this choice.
5. **Dimension test.** In ambient dimension $m+d$ the lifted graph has codimension $d$. Bakker–Tsimerman, Theorem 1.1, therefore gives $\dim Z\ge d+\dim U\ge d+1$, since the projection of $U$ is Zariski dense. This uses only the proper algebraic exceptional conclusion. Gao–Klingler, Theorem 1.1 and Remark 7.3, give the same dimension. No implication from weakly special to special is needed.
6. **Upper bound.** Solve the $c$ independent flag equations in the smooth ambient vector and flag space before restricting to the algebraic vector curve. Every incidence component through the initial pair has dimension at most $1+d-c$, even if the curve has several branches. Project those algebraic components and take the closure. Their flag image gives $\dim Z\le m+1+d-c$, incompatible with the preceding inequality when $m<c$.

The main distinction is between the isolated base point of [Grimm–Monnee, (4.1)–(4.2)](https://arxiv.org/pdf/2311.09295#page=25) and the isolated pair in their (4.7)–(4.8). The paper gives a replacement theorem for Conjecture 1. It makes no claim to solve the physical charge bound for Calabi–Yau families.

## Additional proof checks

| Point checked | Finding |
|---|---|
| Uniform lattice bound | The binary completion identity is correct. Greedy independent vectors give bounded index by rescaling the flag and packing. Fixing the last coordinates gives extra decay in the last minimum. A binary count in the maximal order also handles nonsquarefree discriminant parameters. |
| Indivisibility | The lattices and the generic sublattice are saturated. Scaling preserves the property of being new. Rank one must be handled separately in the cumulative inversion. |
| Optimality | A single maximal-rank lattice gives the limsup lower bound by averaging over annuli. This argument alone gives no lower bound on each exact square. |
| Summing fibers | An estimate on individual shells of base points does not give the cumulative estimate needed here. The geometric proof bounds distinct points with a witness anywhere up to the budget. |
| Generic classes | Infinite isolation sets and a nonzero generic lattice would give infinitely many pairs on every square represented by the generic lattice. The paper classifies finiteness of all shells and also counts just the new pairs without this restriction. It does not assert existence of such an infinite isolation set. |

## Urbanik's theorem, hypothesis by hypothesis

[Urbanik, §§1.2–1.3 and Theorem 1.10](https://arxiv.org/pdf/2512.04491#page=3) requires an atypical domain of definition and a tensor whose stabilizer equals the generic special Mumford–Tate group of that domain. The degree sum counts a point once. His §3.1 uses the stabilizer inside the ambient group.

1. In the standard orthogonal case with dimension at least six the ambient adjoint group is rationally simple. No nonzero vector is generic.
2. The flag condition for a nonzero Hodge vector has codimension $\sum_{j>0} h^{k+j,k-j}$. The horizontal dimension bound for an isolated condition is $m\le h^{k+1,k-1}$. A nonzero higher grade makes the defining intersection atypical. The argument works at a singular zero because it uses arcs, not just first derivatives at the point.
3. The stabilizer is $\mathrm{SO}(v^\perp)$. Its Lie algebra is simple in the stated range. On the domain the connected conjugates of the nontrivial Hodge circle are Zariski dense. Countability of proper rational subgroups gives the generic group equality.
4. The arithmetic projection presents only finitely many local conditions of the fixed square in a small marking. Each through the point is isolated. Maximality, period dimension zero and degree one follow. A finite covering for monodromy preserves local isolation.
5. Theorem 1.10 therefore applies with tensor degree one. The proof in the draft does not assume the often stronger conclusion that each vector is a different special subvariety. A smaller ambient group need not have the required stabilizer equality. The general theorem is independent of Urbanik's Theorem 1.10 and its proof.

## Other geometric steps

- **Lemma 4 and Proposition 5.** In negative exponential coordinates the flag condition for the initial middle vector is exactly $Xv=0$. In each positive-dimensional algebraic branch, equality of the base dimension and orbit codimension would make the incidence projection locally finite and onto. [Real approximation, Theorem 25.70](https://www.jmilne.org/math/Books/iAG2017.pdf#page=576) gives nearby rational translates missing the initial point. Their nearby intersections contradict topological isolation. This does not require generic monodromy to be simple.
- **Lemma 7.** The reduction bounds use [Bakker–Klingler–Tsimerman, Definition 4.11](https://arxiv.org/pdf/1810.04801#page=17) with [the correction in §1.5](https://benjamin-bakker.github.io/DefArithErr.pdf). Row normalization of the Hodge metric has uniformly bounded inverse. Its integral pairing with a Hodge vector yields the linear coordinate bound. Only a polynomial bound is needed.
- **Theorem 1.** A continuous selection of an isolated solution can switch branches at a collision. Partitioning further by continuity of a positive separation radius prevents this. [Pila, Definition 3.4 and Theorem 3.6](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p11-p.pdf) are applied to vector coordinates only. A block is locally semialgebraic. The proof bounds values on the connected components of its local constancy locus and never assumes the whole block is semialgebraic, analytic or mapped constantly. It needs no definability of the exceptional set.
- **Proposition 8.** For maximal point components, rational translates alone cannot contradict accumulation. Each algebraic subvariety through such a point is Hodge generic if positive-dimensional. André normality and [Baldi–Klingler–Ullmo, Definitions 4.13–4.15 and Propositions 7.4–7.5](https://arxiv.org/pdf/2107.08838#page=29) apply factor by factor. Cartan stability supplies reductivity of the real Lie stabilizer. Rationality descends containment from one real simple summand to its rational simple factor. The modular example gives exponent $1/2$ at rank one for this convention in level one, so dropping all hypotheses in this version would be false.

## Arithmetic strengthening

Lemma 10 proves the determinant and error bounds directly. The normalization agrees with [Waibel, (1)–(2)](https://arxiv.org/pdf/2012.04311#page=2) after replacing the matrix there by twice the Gram matrix. The local series divided by covolume is $O_r(\Delta^{4/r-1})$ by splitting the complete sum bound at $\Delta^{2/r}$. This decay permits the infinite sum in Theorem 3. A separate estimate uses the dual minimum and includes the full nonzero Poisson contribution. For last minimum above $L^{(r-4)/(8r)}$, the binary estimate is used instead. Inverting for indivisibility commutes with the convergent sum because the inversion at a given square is finite. The progression lower bound uses one maximal lattice and Hensel lifting at the finitely many bad primes. The power saving is not claimed optimal.

## Reference ledger

The bibliography contains 17 unique keys with 33 citation commands. Their key sets agree. Numbering below follows the PDF. Journal metadata and theorem numbering were checked separately where versions differ.

| Entry | Source and check |
|---|---|
| 1 | [Adamus](https://www.math.uwo.ca/faculty/adamus/teaching/9607B2025/CAGI.pdf), revised 2015, Theorem 2.7, Theorem 5.12 and Proposition 7.6. Connectivity and proper image. |
| 2 | [André](https://www.numdam.org/article/CM_1992__82_1_1_0.pdf), Theorem 1. Normality in the derived generic group. |
| 3 | [Bakker–Grimm–Schnell–Tsimerman](https://arxiv.org/abs/2112.06995v3), proof of Proposition 5.1. Local marked sectors and definability. |
| 4–5 | [Bakker–Klingler–Tsimerman](https://arxiv.org/abs/1810.04801v2), Theorem 1.5 and Definition 4.11, with [erratum](https://doi.org/10.1090/jams/1025), §1.5. The restriction on maximal compacts is respected. |
| 6 | [Bakker–Tsimerman](https://arxiv.org/pdf/1712.05088#page=2), §1.2 and Theorem 1.1. Monodromy compact dual and codimension inequality. |
| 7 | [Baldi–Klingler–Ullmo](https://arxiv.org/abs/2107.08838v4), Definitions 4.4, 4.9, 4.13 and 4.15, Propositions 7.4 and 7.5. Level is the minimum over rational simple factors of the maximum over their real simple factors. |
| 8 | [Cattani–Deligne–Kaplan](https://arxiv.org/abs/alg-geom/9402009), Theorem 1.1 and Corollaries 1.2–1.3. Algebraicity for the flat translates. The bibliography follows the journal DOI pagination. |
| 9 | [Coste](https://arxiv.org/abs/2611.32426v1), Theorems 3.2 and 3.12. Selection and uniform bounds on components. |
| 10 | [Gao–Klingler](https://arxiv.org/abs/2101.10938v3), §3, Theorem 1.1, proof of Theorem 7.2 and Remark 7.3. [Journal publication](https://doi.org/10.1007/s00208-023-02614-w) added. |
| 11 | [Grimm–Monnee](https://arxiv.org/abs/2311.09295v3), (4.1)–(4.2), Appendix A and Conjecture 3. The draft distinguishes ordinary isolation from maximality. |
| 12 | [Long, Hexagon 2612.02809](https://hexagonmath.org/2612.02809). Title, rank, parity and growth were checked against the submitted sextic source and prior submission identifier. The public record could not be retrieved. No proof of Theorems 1–3 depends on this example. |
| 13 | [Milne, Algebraic Groups](https://www.jmilne.org/math/Books/iAG2017.pdf#page=576), Theorem 25.70. Real approximation for a connected rational group. |
| 14 | [Milne, modular forms](https://www.jmilne.org/math/CourseNotes/MFletter.pdf), Theorem 2.12, Lemma 8.7 and Theorem 8.8. Fundamental region and the level structure. |
| 15 | [Pila](https://doi.org/10.4007/annals.2011.173.3.11), Definition 3.4 and Theorem 3.6, degree one. Local regularity and families of blocks. |
| 16 | [Urbanik](https://arxiv.org/abs/2512.04491v1), Definitions 1.2 and 1.7–1.9, Theorem 1.10, Corollary 1.12, Theorem 2.1 and Lemma 2.2. Degree count and height input. |
| 17 | [Waibel](https://arxiv.org/abs/2012.04311v2), equations (1)–(2). Normalization of the main term only. The uniform remainder is proved in the draft. |

## Reproduction

From the repository root run the following commands with Python 3 and a PDFTeX installation including Latin Modern and microtype.

~~~sh
python3 check.py
python3 check_hodge_rank.py
cd papers
for pass in 1 2 3
do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error hodge-rank.tex || exit 1
done
~~~

- The repository catalog and pencil checks passed. The generated README includes the rank result.
- The separate script checked 5,000 binary completions, twisted Gauss bounds on four binary forms, 350 eight-square shells and primitive densities, and the error inequalities for ranks 5–5,000. The Gauss test uses complex floating-point arithmetic with tolerance.
- Two added tests cover the omitted generic sublattice and the primitive correction by direct enumeration in rank five for $A_2\perp\langle1,3,6\rangle$ at powers of 2, 3 and 5. These are finite regression checks. The geometric arguments require mathematical review.
- A clean three-pass build from the two source files produced 13 pages without unresolved references, missing characters or box warnings. Extracted text matched the visually inspected build.

Manuscript SHA-256  
`55c172a7b1ee0304f86e5f787411da2c78e4afc8c841c612a69d5d7064f6ec71`

Check script SHA-256  
`a166eda5a7d782bb28436d9974a833788a0317b16c2747c07a2c07c9fe4489a6`
