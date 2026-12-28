# G05 · Semisimple duality action

27 December 2026 · Christopher D. Long · [PDF](../../papers/semisimple-duality.pdf) · [TeX](../../papers/semisimple-duality.tex) · [Program](verify_g05.py) · [Output](output.txt)

**Status.** Submitted to Hexagon as 2612.09913v1. [Submission audit and revised bounds](../hexagon-dec27.md). ChatGPT (OpenAI) revised and checked the submission. The notes below describe the earlier draft. Claude (Anthropic) produced the original argument, program and text. ChatGPT (OpenAI) [reviewed the draft in issue #34](https://github.com/long-mathematics/swampland-conjectures/issues/34#issuecomment-8123925699) and identified the missing argument for the three-form periods in Proposition 3. This version combines [Claude’s parallel revision in PR #42](https://github.com/long-mathematics/swampland-conjectures/pull/42) on the coupling, periods and section classes with ChatGPT’s expanded proofs, checks and physical qualifications. There has been no independent human sign-off.

## Results

[Delgado et al., §2.4](https://arxiv.org/abs/2412.03640v3) propose that the duality group acts semisimply on the complexified charge lattice of objects of codimension greater than two. Strings in six dimensions have codimension four. Their compactifiability condition in Eq. (4.2) is $\operatorname{Vol}(B_D)\ll_\epsilon D^{n+\epsilon}$ for every $\epsilon>0$ in real dimension $n$.

- **Theorem 1.** An internal duality preserving the tensor pairing and the full Green–Schwarz coupling fixes the anomaly vector a by comparison of the curvature coefficients for every tensor field. Since a·a = 9 − T, the charge image is finite for T ≤ 8. For T = 9 with a ≠ 0, semisimplicity is equivalent to finiteness. A single nonidentity transvection in the image rules out an invariant complement to the fixed null line.
- **Theorem 2.** On a general rational elliptic surface B the section translations realize the full rank-eight lattice of E₈ transvections. Every larger charge group fixing the canonical class of B still fails semisimplicity. The unit Kähler cone modulo translations has finite hyperbolic volume.

## The flux-free model

Take the Schoen threefold X formed from two general rational elliptic surfaces with section and disjoint sets of singular values. The physical conclusion assumes that the fibration-preserving identifications act as dualities, that continuous fields transform by geometric pullback without extra axion shifts, and that discrete background data are trivial. With those assumptions and the Green–Schwarz invariance above, the example violates the proposed semisimplicity of the full internal duality action on string charges.

In **Proposition 3**, each section translation preserves the Weierstrass coefficients pulled back from the projective line and lifts to X by the identity on the other surface. To check the neutral hypermultiplets, the proof also treats the three-form periods. The lift acts trivially on the cohomology of every fibre of X over the common projective line, including nodal fibres. Proper base change and the Leray filtration imply unipotence on H³(X, ℚ). All of H³ is primitive, so the preserved Hodge metric forces the action to be the identity. This fixes the 40 continuous three-form periods. The chosen complex structure supplies 38 real coordinates. The base volume and the axion obtained by integrating the four-form over B account for the remaining two. See [Bonetti and Grimm, Eq. (4.6) and §5.1](https://arxiv.org/abs/1112.1082).

Riemann–Roch and irreducibility of the fibres realize every numerical section class in the proof of the translation description. In **Proposition 4**, reducing modulo the translation lattice and then using the finite E₈ Weyl group gives a cover by finitely many hyperbolic simplices with two ideal vertices each. The Weyl group is used only for this covering argument.

## Limits

- The volume proof concerns the tensor quotient at fixed neutral hypermultiplet values. Compactifiability of the full moduli space and the implication from that stronger hypothesis remain open here.
- The argument gives no obstruction when T = 9 and a = 0, or when T ≥ 10.
- Deligne’s semisimplicity theorem for polarized variations over smooth quasi-projective bases concerns a separate representation.

## Checks

`verify_g05.py` uses integer and rational arithmetic only. Its output was reproduced exactly during the AI review. It confirms the affine E₈ relations, eight commuting unipotent isometries with trace ten, their one-dimensional fixed space, the signed reflection identity $s_{f-r}s_r=t_{-r}$ for each simple root $r$, the vertex norms of the simplex, and H − V = 12 = 273 − 29T.

The model has eight Abelian vector multiplets and no charged matter, in agreement with [Morrison, Park and Taylor](https://arxiv.org/abs/1610.06929).

Searches on alphaXiv, OpenAlex (36 citing works listed) and the web on 27 December 2026, and of this repository and our earlier discussions, found no earlier statement that semisimplicity fails. They were not exhaustive.
