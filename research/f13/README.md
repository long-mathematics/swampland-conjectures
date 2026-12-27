# F13 and F14 · Holomorphic curve towers

27 December 2026 · Christopher D. Long · [PDF](../../papers/curve-towers.pdf) · [TeX](../../papers/curve-towers.tex) · [Program](verify_f13.py) · [Output](output.txt)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the proof. An [independent AI review](https://github.com/long-mathematics/swampland-conjectures/issues/38) confirmed the argument and strengthened Theorem 2(a). No human has reviewed the proof. The proof relies on Theorem 1 and Proposition 2 of the [F12 draft](../f12/README.md).

## What is settled

[Alim, Heidenreich and Rudelius](https://arxiv.org/abs/2108.08309v1), section 6, state two conjectures about holomorphic curves in the dual C of the effective cone.

- **Tower version (F13, Theorem 1).** For every integral q in the interior of C there is an N such that every multiple of Nq is the class of a smooth connected curve. The curves move in families that dominate the threefold.
- **Sublattice version (F14, Theorem 2).** One k works for all charges in any closed cone inside the interior, with smooth connected curves. If the threefold is a Mori dream space, one k works on all of C, including the boundary, with effective cycles that have connected support.

## Idea

By F12, q = L² for a unique class L, which need not be proportional to a rational class. Multiplication by a class near L is invertible. So for rational A near L the equation A·B = q has a rational solution B near L. Multiples of A and B have no base points after a flop, and their general members meet in a smooth connected curve.

## Limits

- The results concern curves. They do not show that a Gopakumar–Vafa invariant is nonzero or that a quantum BPS state exists.
- Charges on the boundary of C, and a uniform k near the boundary, stay open for threefolds that are not Mori dream spaces.

## Points to check first

1. **Lemma 3 on flop walls.** A must be chosen in the face that contains L. Then A stays nef on the model where B is nef.
2. **Integral classes in Theorem 1.** Removing the finitely many points where the surface meets flopped curves must not change its second homology.
3. **Lemma 4.** The curve in the fibre of the fibration defined by a facet class must avoid the locus where the models differ.

## Checks

`verify_f13.py` uses floating-point numbers only to locate L. The solutions A and B are rational and A·B = q is verified exactly, for 3594 charges in three examples from [2108.08309](https://arxiv.org/abs/2108.08309v1) and [2212.10573](https://arxiv.org/abs/2212.10573v2). In the first example phase II is treated through its isomorphism with phase I.

## Prior work

[Lehmann and Xiao](https://arxiv.org/abs/1607.05337) prove that rays of irreducible movable curves are dense. [Wu](https://arxiv.org/abs/2610.33724v2) proves density for smooth curves with ample normal bundle, and obtains every rational interior ray for certain blowups. Searches on alphaXiv, OpenAlex (46 works citing 2108.08309) and the web on 27 December 2026 found no earlier statement for Calabi–Yau threefolds. They were not exhaustive.
