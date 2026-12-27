# W17 · Fivebrane test and torsion flux: audit and priority

26 December 2026 · [Heterotic note, Section 5](papers/w17-torsion-fivebranes.pdf) · [Torsion flux note](papers/w17-torsion-flux.pdf) · [TeX](papers/w17-torsion-flux.tex) · [Exact checks](check_w17_dual.py) · [Numerical test](audit_w17_dual.py) · [Output](w17-e8-vacua-output.txt)

**Conclusion.** The step on which the heterotic tube depends passes a second derivation that does not use the fivebrane theory. The test found one wrong expectation in the earlier draft, now corrected. It also led to a version in M-theory at large volume that needs neither the fivebrane theory nor a gap condition. AI-generated, with internal checks only.

## The test

One fivebrane wrapped on the twisted three-manifold could have failed in two ways. Its vacua could contain a noncompact direction, or the gap condition could differ from $\beta\cdot u\not\equiv\pm\frac13$.

| Question | Method | Result |
|---|---|---|
| All vacua of one brane | M2-brane on K3 at the fixed points of an order-three automorphism | A sphere, a genus-one curve, and two spheres and four points at each wall. All compact |
| Same count | Two Lefschetz formulas from the action on $H^2$ | Euler number 18, eight isolated points. Agrees |
| Second special point of the torus-reduced theory | The surface is smooth there | Harmless. Two of three vacua meet |
| Gap condition | $U(1)$ theory at one collapsed curve, extended by a hypersurface argument | One vacuum escapes exactly at $\beta\cdot u=\pm\frac13$ |
| Gap condition at the full $E_8$ point | Numerical solution of the 29 vacuum equations of the affine $E_8$ quiver | Agrees for all holonomies used |

## Numerical results

| Holonomy | Roots at $\pm\frac13$ | Disagreement between three directions | Vacua stay finite |
|---|---:|---:|---|
| Wall 2, trivial holonomy | 0 | 0.0013 | yes |
| Wall 1, the holonomy of the paper, fibre 0 | 0 | 0.0020 | yes |
| Wall 1, the holonomy of the paper, fibre 1 | 0 | 0.0023 | yes |
| Wall 1, the holonomy of the paper, fibre 2 | 0 | 0.0018 | yes |
| Wall 1, undeformed, fibre 0 | 57 | 15.2, and 6 tracks lost | no |
| Wall 1, undeformed, fibre 1 | 84 | 10.8 | no |
| Wall 1, undeformed, fibre 2 | 84 | 7.1 | no |

The nine vacua are the Euler number of the resolved $E_8$ singularity. They were found from the known weights at the fixed points and by closed loops in parameter space, with no new vacuum in the last 120 loops. A finite limit along one direction is not evidence of compactness. At $a=0$ and $f=1,2$ the positions converge along each direction to values that depend on the direction. That is why three directions are compared.

For single roots of heights 1, 4, 9 and 29, one vacuum escapes at $\beta\cdot u=\pm\frac13$, at a rate equal to the largest coefficient of the root. None escapes at 0 or $\frac12$.

## What changed

| Earlier statement | Now |
|---|---|
| No extra vacua are expected for commuting holonomies | Wrong. There are extra vacua at each wall, of Euler number eight. They are compact, so the tube is unaffected |
| All modes other than $x,y,\sigma$ have mass squared of order $1/R^2$ | Not true at special points of the vacuum set, where a brane at the wall is strongly coupled. The proof for the pair now uses compactness of the vacua |
| Size modes are gapped only for suitable $a$ | On one more circle with a generic Wilson line they are gapped for every $a$ |

## Adversarial checks of the torsion flux note

1. **Is the vacuum consistent?** The linking form must satisfy $L(\xi,\xi)=0$. Otherwise the field equation needs external flux. A flat example with holonomy $\mathbb Z_7$ fails this and was dropped.
2. **Index of the flat example.** It is nine, not three. The first draft missed two-forms with one leg on each rotated torus. The script caught it.
3. **Lower bound on five-brane masses.** $S\times\gamma$ is not always the smallest five-cycle in its torsion class. The theorem uses only that the least volume is positive and scales as $t^5$.
4. **Can the M2-branes dissolve?** Only into the gauge field of a collapsed curve. On a smooth manifold at large volume they end on M5-branes and nothing else.
5. **Even torsion.** Half-integral shifts of flux quantization and of the five-brane anomaly have order two. The theorems are restricted to odd order.
6. **Four-dimensional decay formula.** The critical radius exceeds the size of the manifold by $(t/l)^3$.
7. **Backreaction.** $\kappa_4^2T$ falls as $t^{-6}$. Logarithmic running of moduli limits the length of a static tube to an exponentially large value.

## What is still open

- The RR orbifold itself, W24 and the general conjecture.
- Superextremality at every site of the M2-brane lattice.
- The strongly coupled theory of a brane at the wall in the field of the antibrane. Its effect is suppressed by $\alpha'/R^2$ and was not computed.
- Review by a specialist of rules (B1)–(B3) for M5-branes in a torsion background.

## Priority

Searches covered torsion flux and the lattice weak gravity conjecture, Freed–Witten anomalies and confined monopoles, heterotic fivebranes on three-tori, and order-three automorphisms of K3.

| Work | Prior content |
|---|---|
| [Etheredge et al.](https://arxiv.org/abs/2502.14951) | Examples in string and M-theory, a general argument for Higgsing (§7), and a suggested link to generalized Freed–Witten anomalies (§8). No torsion-flux analysis |
| [Reece–Rudelius](https://arxiv.org/abs/2603.04494) | The inclusion $\Gamma_{\rm ext}\supseteq\Gamma_{\rm con}^\vee$ and the Wilson-line examples |
| [Ganor–Morrison–Seiberg](https://arxiv.org/abs/hep-th/9610251), [Seiberg–Witten](https://arxiv.org/abs/hep-th/9607163) | The $E_8$ theory on tori and the K3 moduli space of a wrapped fivebrane |
| [Artebani–Sarti](https://arxiv.org/abs/0801.3101) | Order-three non-symplectic automorphisms of K3 and their fixed loci |
| [Freed–Witten](https://arxiv.org/abs/hep-th/9907189), [Maldacena–Moore–Seiberg](https://arxiv.org/abs/hep-th/0108100), [Witten](https://arxiv.org/abs/hep-th/9610234) | Branes that must have others ending on them in a torsion background |

I found no earlier statement that torsion flux gives fractional charges and confined monopoles with dual lattices, and no earlier use of the K3 automorphism for a twisted fivebrane. The search was not exhaustive.
