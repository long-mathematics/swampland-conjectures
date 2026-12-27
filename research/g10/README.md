# G10 · Geodesics and shortest paths near a conifold point

27 December 2026 · Christopher D. Long · [PDF](../../papers/conifold-geodesics.pdf) · [TeX](../../papers/conifold-geodesics.tex) · [Program](verify_g10.py) · [Output](output.txt) · [Figure](figure.py)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the proof. An [independent AI review](https://github.com/long-mathematics/swampland-conjectures/issues/30) confirmed Lemmas 6, 7 and 9. No human has reviewed the proof. For shortest paths the result is proved in the vector multiplet moduli space. It extends to the full space if that is globally a product.

## What is settled

[Raman and Vafa](https://arxiv.org/abs/2405.11611v3) state two parts of Conjecture 2: at most one geodesic between two marked points, and exactly one shortest path, which may pass through singular points at finite distance. Their section 6.1 offers the conifold point of the mirror quintic as evidence. The draft proves that both parts fail there. The double points are on one sheet of the infinite cover, so a finer marking does not remove them.

Conjecture 1 (contractibility, G08) is unaffected. Conjecture 2′ (asymptotic regions) is treated in the [G09 audit](../g09/README.md).

## Points to check first

1. **Uniform sweep formula (Lemma 6).** Turning is $h\,d\theta+O(\rho)$ with $h=1/(2\log(1/|z|)+2b)$. The error must be uniform as the starting angle tends to the direction of the tip. It is, because the non-radial part of the metric contributes $O(\rho)$ and $\rho$ is exponentially small in $L$.
2. **Limit at the tip (Lemma 7).** The sweep tends to $\pi$ within $O(\rho)$. This uses the bound on the change of angular momentum by $C\rho r^2\sqrt\Lambda$ near the closest point.
3. **Shortcut (Lemma 9).** At angle $\pi$ the path through the tip is longer than a broken line at height $\pi\eta/4$ by $\pi^2\eta^2/16$ to leading order. Second-order terms in $\eta$ are of the same size and cancel between the two paths.
4. **Metric (Proposition 2).** Needs a simple zero of the vanishing period and a positive limit of $e^{-K}$. Both hold for the mirror quintic.

## Numerical checks

`python3 research/g10/verify_g10.py` needs `mpmath`, `numpy` and `scipy`. It is floating point and is not part of the proof.

- The invariant Hermitian form is unique, and the product of the two monodromies has order five.
- In the mirror quintic at $|1-\psi^{-5}|=0.01$ the largest sweep is $\pi+0.12771$. At $\pi+0.1$ there are two geodesics, of lengths 0.0028576654 and 0.0028569487. The tie is at $\pi+0.12478$.
- A Clairaut quadrature agrees with the integrator below $10^{-10}$ in the logarithmic model.
- The three limiting constants $1$, $-3$ and $-\pi^2/16$ of the proof are approached as $\eta\to0$.

## Prior work

- [Cecotti](https://arxiv.org/abs/2407.09866v1) integrates the geodesics of the leading logarithmic metric and shows that complete stable geodesics are very restricted in rigid special geometry. For the gravitational case he states as a sub-conjecture that all Weil–Petersson geodesics are stable. The draft contradicts that.
- [Ruehle and Sung](https://arxiv.org/abs/2408.00830v1) argue heuristically for uniqueness and say they have no proof.
- [Blumenhagen, Kläwer, Schlechter and Wolf](https://arxiv.org/abs/1803.04989) saw geodesics bend toward the conifold point numerically.

Searches on alphaXiv, OpenAlex (23 citing works listed) and the web on 27 December 2026 found no earlier counterexample. They were not exhaustive.
