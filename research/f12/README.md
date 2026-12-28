# F12 · BPS black-hole cone

27 December 2026 · Christopher D. Long · [PDF](../../papers/black-hole-cone.pdf) · [TeX](../../papers/black-hole-cone.tex) · [Program](verify_f12.py) · [Output](output.txt)

**Status.** Submitted to Hexagon as 2612.09914v1. [Submission audit and revised bounds](../hexagon-dec27.md). ChatGPT (OpenAI) revised and checked the submission. The notes below describe the earlier draft. Claude (Anthropic) developed the original argument, program and text. ChatGPT (OpenAI) performed an [independent AI review](https://github.com/long-mathematics/swampland-conjectures/issues/36), found a counterexample to the original Theorem 3(b) and supplied the horizon coordinates. This version combines [Claude’s corrections and numerical checks in PR #42](https://github.com/long-mathematics/swampland-conjectures/pull/42) with parallel proof revisions and exact regression tests by ChatGPT. No independent human verification is claimed.

## Results

[Alim, Heidenreich and Rudelius](https://arxiv.org/abs/2108.08309v1) argued on physical grounds that the closure of the image of the extended Kähler cone under D ↦ D² is the dual C of the effective divisor cone. [Gendler et al.](https://arxiv.org/abs/2212.10573v2), footnote 7, noted that a mathematical proof would be interesting.

- **Geometry (Theorem 1).** The map Φ given by D ↦ D² identifies the interiors. This is the threefold case of [Lehmann and Xiao](https://arxiv.org/abs/1607.05337), Theorem 1.8 and Corollary 3.20. The note gives a short proof using flops.
- **Regularity (Proposition 2).** The map is a C¹ diffeomorphism of the interiors. The moduli metric stays nondegenerate on flop walls.
- **Black holes (Theorem 3).** Fix the two-derivative static spherical flow with H = h + q/r². For every unit-volume vacuum the nonzero charges whose flow reaches a regular positive-area horizon with the scalar in the interior throughout, including at the horizon, are exactly the interior charges of C. This branch allows internal flop walls. The scalar can run along a wall but only finitely many changes of chamber occur.
- **Entropy (Corollary 4).** The entropy to the power 2/3 is strictly superadditive for nonproportional interior charges. The underlying inequality for the curve volume appears in Lehmann and Xiao, Theorem 3.17.

## Correction to Theorem 3(b)

For q outside C, the harmonic class H first leaves the interior at a positive radius. Write H₀ for that exit class. The squared norm of the static Killing field stays negative outside this radius and cannot tend to zero at the exit, ruling out a regular static Killing horizon there. For every prime divisor E with q·E < 0, the exit radius satisfies $r_0^2 \ge -(q\cdot E)/(h\cdot E)$. The physical scalar Y has unit volume, while the auxiliary class D also carries the metric scale. Escape of D from compact subsets does not determine the limit of Y.

| Exit class | Behaviour of the scalar | Example |
| --- | --- | --- |
| H₀ = 0 | Y remains at the original vacuum while the spatial warp factor collapses. | In example A take h = (3/2, 1) and q = (−3, −2). The exit occurs at r² = 2. |
| H₀ ≠ 0 and $\mathfrak M(H_0)=0$ | The norm of Y tends to infinity. | In A take h proportional to (1, 1) and q = (1, −1). The initial central charge is positive. |
| $\mathfrak M(H_0)>0$ | Y approaches a finite wall where a divisor shrinks. | In B take h proportional to (1, 3) and q = (3, 4). |

The opposite ray q = −ch with c > 0 gives the counterexample to the original scalar claim. The auxiliary class tends to zero as $D=\sqrt{1-c/r^2}\,D_\infty$, so normalization leaves $Y=D_\infty$.

## Proof checks

1. **Surjectivity.** Strict positivity on the compact unit slice gives a linear lower bound on the pairing with an interior charge. Thus the constrained minimum exists. The divisorial Zariski decomposition makes it a minimum over all big classes, so one can differentiate in every direction. [Kawamata](https://arxiv.org/abs/alg-geom/9701006), Corollary 2.7, excludes a minimum on the big movable boundary.
2. **Flop walls.** A rational class on the same local faces gives a common contraction target via its section ring. Restriction to a general surface is injective on H² by proper base change, the affine cohomology bound and duality. The Hodge index theorem then gives nondegeneracy. The quadratic chamber formulas give semialgebraic parameter sets on a compact charge segment.
3. **Horizons and exits.** Ingoing coordinates with s = r² give a nondegenerate C² metric at a single centre with interior charge. Removing an exact radial term gives a C¹ gauge potential in the same chart. At the boundary, the infimum formula gives upper semicontinuity of $\mathfrak M^{2/3}$ and concavity gives matching lower bounds along the approaching segments. For a nonzero limit of zero curve volume, a bounded scalar subsequence would have a big limit of unit divisor volume, contradicting the divergence of Φ(Y).

## Scope

- Metric extension alone does not guarantee an interior scalar. In B, the boundary charge (7, 14) has a chamber Jacobian of determinant −28 at (0, 1). The metric admits a local analytic extension even though the scalar reaches the divisorial wall.
- The chosen sign of the charge fixes the BPS orientation. At an SU(2) enhancement wall a Weyl-reflected continuation may admit further black holes, as the physics papers explain. Continuation through a strongly coupled boundary is outside this result.
- For finitely many distinct centres with interior charges, the proof gives exterior existence and the limiting area and scalar at each centre. Horizon differentiability needs a separate analysis, as [Candlish and Reall](https://arxiv.org/abs/0707.4420) illustrate.
- The criterion does not classify rotating solutions, general nonspherical solutions or quantum BPS particles.

## Verification

Run `python3 verify_f12.py` in this directory. The standard-library program checks 7,000 two-parameter charges and 1,500 flows with three parameters. It uses rational arithmetic for the first-exit examples, including a case with two competing roots, the boundary Jacobian and the matching conditions at the flop. Bulk numerical tests and additional checks of the scalar just before the first exit use double precision. For examples specifying only the direction of h, the program uses the indicated representative before vacuum normalization. The proof is independent of the computations.

Initial searches on alphaXiv, OpenAlex and the web on 27 December 2026 found no earlier link between the two results. [Vafa, Wu and Xu](https://arxiv.org/abs/2606.09996) discuss the cone identification. The searches were not exhaustive.
