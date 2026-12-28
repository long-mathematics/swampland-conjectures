# G10 · Geodesics and shortest paths near a conifold point

27 December 2026 · Christopher D. Long · [PDF](../../papers/conifold-geodesics.pdf) · [TeX](../../papers/conifold-geodesics.tex) · [Program](verify_g10.py) · [Output](output.txt) · [Figure](figure.py)

**Status.** Submitted to Hexagon as 2612.09912v1. [Submission audit and revised bounds](../hexagon-dec27.md). ChatGPT (OpenAI) revised and checked the submission. The notes below describe the earlier draft. Claude (Anthropic) developed the original argument, program and text. ChatGPT (OpenAI) completed an [independent AI review of Lemmas 6, 7 and 9](https://github.com/long-mathematics/swampland-conjectures/issues/30#issuecomment-8123993132) and reran the numerical checks. The manuscript combines Claude's [parallel revision](https://github.com/long-mathematics/swampland-conjectures/pull/42) of the product and Jacobi arguments with ChatGPT's expanded proofs. No independent human verification is claimed.

## What is settled

[Raman and Vafa](https://arxiv.org/abs/2405.11611v3) conjecture that two marked points admit at most one geodesic and exactly one shortest path, possibly through a singularity at finite distance. The draft gives counterexamples to both statements on the **marked vector multiplet space of the mirror quintic**. The length metric includes the single conifold tip as in §6.1 and Figure 4 of their paper. The two smooth geodesics have the same lifted angular change, so finer markings preserve their common endpoints. At a transition angle a smooth path and a path through the tip are both shortest.

Holding the hypermultiplet coordinate constant preserves the geodesic equation in a product chart. The shortest-path tie extends to a global metric product by projection to the vector factor. A product neighborhood extending over the tip with a uniform positive cost of exit also suffices. The two lengths tend to zero, so a shorter competitor would eventually have to stay inside that neighborhood. Neither sufficient condition is established for the full space here.

Conjecture 1 (contractibility, G08) is unaffected. The [G09 companion note](../g09/README.md) studies the separate asymptotic conjecture, Conjecture 2′.

## Proof checks and revisions

1. **Uniform sweep (Lemma 6).** Compare the perturbed factor with the increasing function $r\sqrt{1+\eta\log(1/r)}$ on either side of closest approach. The bound $|J(s)-J(s_0)|\le C\rho r^2\sqrt{\Lambda}$ controls the total negative angular variation when $J(s_0)>0$. For $J(s_0)<0$ the positive variation is $O(\rho)$, excluding that sign for sweeps of at least one radian.
2. **Limit at the tip (Lemma 7).** First let the minimum radius tend to zero at a fixed cutoff $\kappa$. Then let $\kappa$ decrease to zero. The outer error stays bounded by $C\rho$ and the inner turning factor tends uniformly to zero. The resulting sweep lies within $O(\rho)$ of $\pi$ in the limit.
3. **Existence and compactness (Lemma 8).** Bounded lengths control lifted angles away from the tip. For arcs ending at the tip the proof takes diagonal limits on intervals bounded away from the terminal time. For a path of length $l$ passing through $y$, the sum $D$ of distances from the two endpoints to the tip satisfies $D\le l+2d(y,0)$. A positive length saving therefore prevents collapse to the tip.
4. **Shortcut (Lemma 9).** For the broken line of height $s=\pi\eta/4$, the exact logarithmic integral is $1-(\pi s/2+s^2\log s)/(1+s^2)$. The second moments differ from their radial values by $O(s\log(1/s))$. After cancellation of the radial terms, the length difference is bounded above by $-\pi^2\eta^2/16+O(\eta^3\log(1/\eta)+\rho)$ uniformly up to angle $\pi+A\rho$ for any fixed $A>0$. This excludes collapse at the transition.
5. **Metric and stability (Proposition 2 and Corollary 4).** The period hypotheses use a frame of the canonical extension with a simple zero of the vanishing period and positive limiting $e^{-K}$. For the conjugate-point argument the variation uses metric arclength. Changes of parameter and of exit time add only tangential terms.

## Numerical checks

`python3 research/g10/verify_g10.py` needs `mpmath`, `numpy` and `scipy`. It is floating point and is not part of the proof.

- The numerical invariant-form calculation gives a one-dimensional space, and the fifth power of the monodromy product agrees with the identity to working precision.
- At $|1-\psi^{-5}|=0.01$ the computed maximum sweep is $\pi+0.12771$. At $\pi+0.1$ the two initial angles are approximately $0.00007682$ and $0.03010735$, with lengths 0.0028576654 and 0.0028569487. The computed lengths of a smooth arc and the path through the tip agree at approximately $\pi+0.124777$. The calculation alone does not certify minimality at this radius.
- A Clairaut quadrature agrees with the integrator below $10^{-10}$ in the logarithmic model.
- The three limiting constants $1$, $-3$ and $-\pi^2/16$ of the proof are approached as $\eta\to0$.

## Prior work

- [Cecotti](https://arxiv.org/abs/2407.09866v1) integrates the geodesics of the leading logarithmic metric and shows that complete stable geodesics are very restricted in rigid special geometry. For the gravitational case he states as a sub-conjecture that all Weil–Petersson geodesics are stable. The draft contradicts that.
- [Ruehle and Sung](https://arxiv.org/abs/2408.00830v1) argue heuristically for uniqueness and say they have no proof.
- [Blumenhagen, Kläwer, Schlechter and Wolf](https://arxiv.org/abs/1803.04989) saw geodesics bend toward the conifold point numerically.

Searches on alphaXiv, OpenAlex (23 citing works listed) and the web on 27 December 2026 found no earlier counterexample. They were not exhaustive.
