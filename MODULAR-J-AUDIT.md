# Audit of The Binyamini–Novikov Conjecture on the Modular j-Function

16 December 2026 · Internal mathematical review of the standalone manuscript

**Assessment.** I found no unresolved proof gap after rederiving the obstruction using derivations fixing the two independent input variables. This is an AI audit. It does not constitute human verification, peer review or a priority determination. The paper relies on neither the six-line K3 geometry nor the lattice-counting arguments in the earlier research drafts.

## Proof checks

| Item | Audit finding |
|---|---|
| Target | The question in §4.3 of the ICM article concerns first-order definability of the graph on a complex open set. Real parameters are allowed. The result about the inverse jet is stronger. |
| Lemma 3 | Compactification takes place after introducing intermediate values. An analytic symbol is only evaluated on its actual compact domain. Gabrielov's Lemma 3 supplies a nonsingular lift of dimension two and full projection rank. Projection of the smooth analytic graph to its inputs is a local isomorphism. This gives an invertible Jacobian in the remaining variables. |
| Restriction of germs | A putative drop is witnessed by finitely many analytic functions after clearing denominators. Passing to a smaller open box preserves all required non-identically-zero functions by uniqueness on a connected domain. No regular presentation specifically at the original base point is required. |
| Proposition 4, descending spaces | Start with field derivations fixing the rational input field. An arbitrary field derivation is not presumed to satisfy the analytic chain rule. Each scalar equation imposes at most one condition. Commutation follows from symmetry of ambient mixed partials before evaluation. The last space consists precisely of derivations annihilating the implicit witnesses and chain. |
| Matrix image | Scalars are real meromorphic germs. Multiplication by the inverse matrix identifies the image with a subspace of the real Lie algebra after extending scalars. Six free derivatives on a transcendence basis give the initial dimension. Injectivity on the final space gives the final dimension. The analytic coordinate partials preserve the rational input field and normalize every space. |
| Descent | A single hyperplane must occur if the dimension drops. Its defining row, normalized at a nonzero coordinate, has both partial derivatives zero by stability, so has real constant coefficients. Constant matrix lifts give bracket closure. A complex hyperplane alone would not yield the requisite contradiction. |
| Lie algebra | The invariant real trace pairing forces real adjoint rank at most two for a nonzero normal. The traceless complex centralizer has complex dimension one for both semisimple and nonzero nilpotent elements. Thus the real rank is four. |
| Lemma 5 | The monodromy computation gives the right action with entries in order d,b,c,a, up to a common sign. Squaring the two elementary unipotent lifts removes the signs. Complexification of a real polynomial relation precedes extension by any definable germs. Independent continuation in the two variables gives the product of two copies of the complex special linear group. |
| Endpoints | Theorem 2 uses regular local inverse branches. Every nonempty open domain of the forward function contains an unramified point off the two exceptional values. On a real interval the two independent continuations fail. The Riccati calculation explains why that distinction is essential. |

## References and production

All eight references are cited. I checked the restricted-chain definition and the exact conjecture in [Binyamini–Novikov](https://doi.org/10.4171/ICM2022/117), the complement theorem and regular lift in [Gabrielov](https://www.math.purdue.edu/~gabriea/exist.pdf), and modular invariance, the Schwarzian chain rule and the rational coefficient in [Freitag–Scanlon](https://arxiv.org/pdf/1402.4588). I checked [Freitag](https://arxiv.org/pdf/2109.09230), [McCulloch](https://doi.org/10.1017/jsl.2024.22), [Jones–Wilkie](https://doi.org/10.1112/blms/bdn004), [Kesting](https://arxiv.org/abs/2311.06980) and [Freitag–Jimenez–Nagloo](https://arxiv.org/abs/2604.26187) for context and scope. The argument uses no claimed sharpness of a Noetherian structure.

The exact symbolic checks covered the Wronskian, both scalar second-order equations and the change of fundamental matrix under a fractional linear map. They do not validate the field-theoretic argument. The submission consists solely of the self-contained pdfLaTeX source. This audit is separate.
