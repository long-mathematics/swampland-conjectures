# Isolated Hodge pairs · Verification record

**16 December 2026** · [Proof](papers/isolated-hodge.pdf) · [Source](papers/isolated-hodge.tex) · [Checker](verify_hodge.py)

## Revised manuscript

The [adversarial audit](HODGE-AUDIT.md) refers to the original manuscript at commit 2e0a71a. The revised proof incorporates its tensor comparison, isolation check and alternative argument for connected monodromy. Theorem 1 now uses only six planes for the counting step. Theorem 2 treats the full lattice. [Independent arithmetic checks](audit_hodge.py) cover the intersection and counting formulas. External review remains pending.

## Scope of the claim

Checked the [journal formulation](https://doi.org/10.1007/JHEP08(2024)039), p. 23, equations (4.1)–(4.2) and Appendix A, against [arXiv v3](https://arxiv.org/abs/2311.09295v3), §4.1. Both count points of the bundle, including the class label, with the base point isolated in the extra-tensor locus. We use the revised version throughout. An earlier version counted connected components without the current isolation condition.

| Step | Evidence and remaining review |
| --- | --- |
| Algebraicity | [Baldi–Klingler–Ullmo v4](https://arxiv.org/abs/2107.08838v4), Theorems 1.1 and 1.5, with simple adjoint group and level computed directly in §2. The full locus is countable by subvarieties. Only the positive-period union is used as a closed algebraic set. |
| Isolation | Section 2 bounds each zero-period subvariety by dimension 35 via the top period differential. Project the complement of the Fermat point in each such subvariety to the 460-dimensional space of directions. The argument needs a very general complex direction. It would be insufficient merely to show every component on the pencil was a point. |
| Level | Section 3 uses the constant section through the Fermat point to prove surjectivity on fundamental groups. Section 2 uses BKU §9.1 for the universal connected monodromy group and Definitions 4.13 and 4.15 for its level. In this Calabi–Yau case exterior squaring kills the possible top degree four. The surviving degree three suffices. |
| Hodge rank | [Braun, Fortin, Lopez Garcia and Villaflor Loyola v2](https://arxiv.org/abs/2401.00470v2), §§2.1–2.2. The character argument gives the rational subspace directly. A basis of the saturated integral lattice is unnecessary. |
| Small proof | Theorem 1 uses six disjoint planes with self-intersection 21, three differences and pigeonholing. This part needs no four-square formula. |
| Growth exponent | A fifth direction fixes parity. [Jacobi’s formula, Ewell Theorem 1](https://www.fq.math.ca/Scanned/41-3/ewell.pdf) gives the lower bound after fixing the other coordinates. An integral projection using four directions gives the upper bound. |

The proof is unconditional in the ordinary mathematical sense. It uses published theorems and no unproved arithmetic conjecture. It is a project draft awaiting independent review. The strongest checks for a reader are the direction-avoidance and monodromy arguments in §§2–3, and the distinction between changing the base and varying the norm.

## Reproduction

Run `python3 verify_hodge.py` with Python 3.10 or later. The script enumerates the primitive characters, checks conjugation, calculates the top exterior-square multiplicity, and verifies the intersection recursion and the Gram matrix. It checks the four-square formula through 256 and tests the parity step for both parities.

| Quantity | Result |
| --- | --- |
| Six-plane differences | 42 times the identity in rank 3 |
| Boxes in Theorem 1 | Norm interval and multiplicity checked for B = 1 through 32 |
| Primitive dimensions | 1, 426, 1751, 426, 1 |
| Degree-three adjoint multiplicity | 426 |
| Plane labels with fixed pairing | 216 |
| Gram matrix of the alternating sums | 288 times the identity in rank 27 |
| Counts in this sublattice at L = 288, 576, 864 | 54, 1,404, 23,400 |
| Exponent from either bound | 1749/2 |

The script assumes the geometric identification of the character spaces and the cycle intersections. It does not select a line, certify monodromy or prove the asymptotic theorem by sampling.

The paper builds from a clean directory containing only `isolated-hodge.tex`. Run `latexmk -pdf -interaction=nonstopmode -halt-on-error isolated-hodge.tex`. The five-page build uses pdfLaTeX, US Letter, 11 pt Latin Modern, one-inch margins and linked citations. The final build log had no missing characters, unresolved references or box warnings. The metadata and all five rendered pages were checked locally. All seven bibliography links resolved. No submission has been made.
