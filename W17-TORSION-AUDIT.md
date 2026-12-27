# W17 · Long-lived tubes: audit and priority

26 December 2026 · [Research note](papers/w17-torsion-fivebranes.pdf) · [TeX](papers/w17-torsion-fivebranes.tex) · [Checks](check_w17_torsion.py) · [Independent audit](audit_w17_torsion.py) · [Lattice code](w17_twisted_tube.c) · [Output](w17-twisted-tube-output.txt)

**Conclusion.** A smooth five-dimensional relative of the Reece–Rudelius (RR) model has confined fractional monopoles at the semiclassical level. The tube is a fivebrane and an antifivebrane pinned at different fixed points of one torus. The result depends on the standard effective theory of one fivebrane and on the tree-level extremality criterion. It does not decide the RR orbifold, W24 or the general conjecture. AI-generated, with internal checks only.

## What changed from the earlier notes

| Earlier statement | Now |
|---|---|
| [Stability note](W17-STABILITY.md), Proposition 3: no trap on the instanton branch | Correct where the size mode is massless. That is a property of the holonomies at the brane. RR has 57, 84 and 84 such modes on wall 1 and none on wall 2 |
| Same note, §5.1: existence and stability of a separated pair are open | At the RR holonomies in the eleven-dimensional regime the pair on wall 2 is a local minimum, in the smooth quotient |
| Same note, §6: long-lived tubes should accompany nonzero splitting | False. Here only finitely many sites fail at each radius, so the splitting vanishes, and the tube is long-lived |
| [Paper II](papers/heterotic-fivebranes.pdf): torsion obstruction on wrapped fivebranes | Absent in the smooth quotient, because $H^4(D_f\times\mathbb R^3)=0$. It is still unresolved at orbifold points |
| [Endpoint note](W17-ENDPOINTS.md), Theorem 3: the tension has no floor | Unchanged. The tube is a local minimum, never a global one |

## Adversarial checks

1. **Is the target too weak?** [Etheredge et al.](https://arxiv.org/abs/2502.14951) §3.4 call their tubes necessarily unstable and long-lived, since tubes with endpoints can break. The same meaning is used here.
2. **Is the vacuum consistent?** The shift is by an order-three null vector of the circle lattice, so level matching is that of RR. The rotation lies in $SU(2)$. The Wilson line $a$ on the circle commutes with every holonomy and is a modulus.
3. **Does the size mode really lift?** Two derivations agree. One uses the minimal nilpotent orbit and the $SU(2)_R$ twist. The other uses 5–9 strings in type I and gives the same root condition.
4. **Could a large instanton cost nothing?** No. A field with the energy of one brane is invariant under the twist, so it commutes with the cube of the twist. The gaps make the remaining isotropy central. The bundle descends to a sphere with trivial 't Hooft class on it, and the charge is a multiple of three. This needs the gap at all three fibres.
5. **Do interactions spoil the minimum?** Their contribution to masses squared is smaller by $\alpha'/R^2$ or $(l_{11}/R)^3$ at fixed shape. The attraction does destabilize the pinned directions, with ratio about $0.13\,(l_{11}/R)^3$ to the twist mass at equal scales.
6. **Is the infinite tube a solution?** No, and the [capacity theorem](papers/w17-capacity.pdf) forbids it with bounded dilaton. The logarithmic running limits the length to $R\exp(2.7R^2/\alpha')$.
7. **Does the electric side survive $a\ne0$?** Yes for charges without circle winding, where $p_L^2-p_R^2=P^2$. Charges with circle winding and $p_R^2>p_L^2$ can fail by a relative amount $\alpha'/R^2$. These tubes do not detect them.
8. **W24.** All 39 fibres have between 9 and 30 massless size modes on each wall. This mechanism gives no trap at either wall.

## Lattice test

The [five-dimensional code](w17_twisted_tube.c) adds the circle to the earlier [plane code](w17_tube_lattice.c), for the $SU(2)$ of one root. The action is over-improved, so its bias is towards spreading. A pair of branes has $E=2$. The peak energy density measures how compact the pair is.

| Torus side | Added phase $t$, circle $\ell$ | Peak density, sweeps 50 / 100 / 200 | Outcome |
|---:|---|---|---|
| 18 | none | 1.9 / 1.4 / 0.6 | Spreads to uniform flux, $E=0.99$ |
| 18 | 1/6, 3 | 2.3 / 2.9 / 5.6 | Shrinks, then lost below the lattice spacing |
| 18 | 1/5, 2 | 2.9 / lost | Shrinks, then lost |
| 24 | none | 2.5 / 2.0 / 1.3 | Spreading, stopped at 500 sweeps |
| 24 | 1/6, 2 | 3.2 / 16.5 / lost | Shrinks, $E=2.01$ at sweep 100, then lost |
| 12 | none | 0.5 / 0.1 / 0.006 | Spreads |
| 12 | 1/6, 2 and 1 | falls | Spreads, inconclusive |

The final energies of the shrinking runs are far below the uniform-flux value, which is the minimum in the flux class. So the class changed when the instantons fell through the lattice. This is the artifact described in the endpoint note, and it is what collapse to a zero-size brane looks like on a lattice. The side-12 runs do not support the trap. The lattice keeps instantons at about two spacings, where the pair plus its twist energy costs about as much as compact Abelian flux. They are recorded because a reader repeating the test at that size would see spreading.

The pair starts as a zero mode at $t=0$, so $t$ is the phase mismatch at both fibres. With the size $r$ read from the peak density $48/r^4$, the twist energy on the two larger tori is 0.69 to 0.90 of the prediction $2(\pi t/\ell)^2r^2$.

## What a referee should test first

- The strongly coupled theory of a brane at the wall in the field of the antibrane. The vacua of a single brane have since been derived a second way, see the [test and its audit](W17-DUAL-AUDIT.md). They are compact, and they include extra vacua at the wall that the first draft did not expect.
- The step from the RR quotient to the orbifold limit $\ell\to0$.
- The bounce coefficient at weak coupling. Only its scaling is derived here. In M-theory at large volume it is [computed](papers/w17-torsion-flux.pdf).

## Priority

Targeted searches covered confined monopoles and the lattice weak gravity conjecture, heterotic fivebranes on torsion cycles, Aharonov–Bohm strings from torsion, fractional charges from Wilson lines, and twisted $E_8$ fivebranes.

| Work | Prior content |
|---|---|
| [Etheredge et al.](https://arxiv.org/abs/2502.14951), [Reece–Rudelius](https://arxiv.org/abs/2603.04494) | Confinement proposal, long-lived tubes in other string vacua, vortex mechanism for Wilson lines with unknown tension |
| [Wen–Witten, Nucl. Phys. B 261 (1985) 651](https://doi.org/10.1016/0550-3213(85)90592-9) | Minimal magnetic charge a multiple of the Dirac unit in Wilson-line models |
| [Berasaluce-González et al.](https://arxiv.org/abs/1206.2383), [Polchinski](https://arxiv.org/abs/hep-th/0510033) | Branes on torsion cycles as Aharonov–Bohm strings, and when such strings spread |
| [Witten](https://arxiv.org/abs/hep-th/9511030), [Ganor–Hanany](https://arxiv.org/abs/hep-th/9602120), [Seiberg–Witten](https://arxiv.org/abs/hep-th/9603003), [Keurentjes–Sethi](https://arxiv.org/abs/hep-th/0205162) | Small instantons, the $E_8$ fivebrane theory and its twisted compactifications |

I found no earlier identification of a confining tube in the class of Reece and Rudelius, and no earlier use of the pinning and gap criterion. The search was not exhaustive.
