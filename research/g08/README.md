# G08 · Contractible marked moduli

29 December 2026 · Christopher D. Long · [PDF](../../papers/marked-moduli.pdf) · [TeX](../../papers/marked-moduli.tex) · [Group checks](verify_g08.py) · [Output](output.txt) · [Period checks](verify_periods.py) · [Output](periods-output.txt) · [Zeros for all families](verify_zeros.py) · [Output](zeros-output.txt)

**Status.** Draft. The [29 December independent AI audit](audit-2026-12-29.md) supersedes the earlier checks below. Claude developed the December 27 argument. OpenAI Codex independently reviewed Propositions 3 and 4 and revised the proofs and scope. No human verification is reported. [Issue 57](https://github.com/long-mathematics/swampland-conjectures/issues/57) tracks external review.

## Current results

- The charge covers of the fourteen hypergeometric parameter orbifolds split into seven contractible cases and seven with free fundamental group of infinite rank. The classification is for the specified marking and base.
- Proposition 3 uses independent commuting transvections and the cyclic abelian subgroups of a nonabelian surface group. It avoids the old global covering assertion for the mirror sextic. Its conclusion concerns the universal cover of the Hodge-completed level curve.
- Proposition 4 proves that the lifted top Hodge line meets every complex hyperplane. A suitable conifold lift gives exactly one simple intersection per sufficiently high sheet in each direction for each of the fourteen systems in the original coordinate. The paper gives a convergent expansion, its logarithmic correction and a simple pole of the projected period coordinate. [Exact and numerical checks](verify_escape.py) · [Output](escape-output.txt)
- Injectivity on the seven thin orbifold covers follows from [Filip, Theorem 7](https://arxiv.org/abs/2110.07533v2). Containment fails even there. Other bounded embeddings and the all-observables formulation of [Raman–Vafa](https://arxiv.org/abs/2405.11611v3) remain separate questions.

## Earlier review history

The next two sections record the 27 December assessment of the previous text. See the audit above for the replacement of the covering argument, the distinction between the proof and statement of Lemma 3.14, and the revised priority review.

## Second check of Proposition 3, 27 December 2026

A second pass by Claude tested Proposition 3 by routes that do not use the published matrices. This is not an independent review.

| Step | Result |
| --- | --- |
| The two conifold monodromies commute | Confirmed in two ways. The involution x₁ → −x₁ exchanges the two vanishing cycles, which forces their intersection number to be zero. Continuation of the periods gives a commutator equal to 1 up to 10⁻²⁷, while the other four pairs deviate by more than 1000. |
| The loop is nontrivial in the moduli space with level structure | Holds. The covering argument is now written out in the paper. |
| The statement that is contradicted | Theorem 3.10 and Corollary 3.12 of arXiv:1305.0231v6 were read again. The definitions agree with those used here. |
| The step that fails in the published proof | Found. The projection in Lemma 2.9 does not map into the period domain, and Corollary 2.18 is false by Proposition 4. In arXiv:2602.13947v2, Lemma 3.14 passes from tangent vectors to forms of higher degree, where the norm bound does not hold. |

## Check of Proposition 4, 27 December 2026

The first published version stated Proposition 4 for the seven families with arithmetic monodromy and a dense open set of base points. The proof used the density of the orbit of the cusp vector. Another pass by Claude found no error in it, but the statement was weaker than necessary. This is not an independent review.

| Step | Result |
| --- | --- |
| First version of the proof | Correct as far as this check goes. It is replaced, because the new argument is shorter and needs neither arithmeticity nor a point of maximal unipotent monodromy. |
| Stronger statement | Holds for all fourteen families and every base point. |
| Numerical test | A zero with winding number one was found for each of the fourteen families and five base points each, without published monodromy matrices. |
| Mirror quintic | With base point ψ = 0 there is a zero at ψ ≈ 0.36475 − 0.08714i after two conifold loops. |
| Prior work | Zeros of periods on the universal covering are studied by [Eskin, Kontsevich, Möller and Zorich](https://arxiv.org/abs/1609.01170v2) and by [Filip](https://arxiv.org/abs/2110.07533v2). They were not cited before and are now. |

## Checks and prior work

`verify_g08.py` needs sympy and takes a few seconds. It checks characteristic polynomials and orders for all fourteen groups, finds the elements g, verifies the relations in Sp₄(Z) and the nontriviality of the reduced words, and confirms the ranks in Proposition 5. For the seven contractible cases it finds no mutually local pair among short words.

`verify_periods.py` needs mpmath and takes about one minute. It continues the solutions of the Picard–Fuchs equation, checks the commutator, finds the zero with its winding number, and tests the two steps named above, including an exact example for Lemma 2.9. It also finds the zero for the mirror quintic. `verify_zeros.py` needs numpy, takes about 30 seconds and tests Proposition 4 for all fourteen families.

Brav and Thomas list relations in five of the seven cases. Arithmeticity is due to [Singh and Venkataramana](https://arxiv.org/abs/1208.6460) and [Singh](https://arxiv.org/abs/1308.4039v6) and is not needed for Theorem 1 or Proposition 4. A search on alphaXiv on 27 December 2026 and a reading of the papers above found no earlier statement about marked moduli spaces or about the conflicts in Propositions 3 and 4. A search in OpenAlex found none either. The thirteen works listed there as citing arXiv:1305.0231 were checked by title only. The search was not exhaustive.
