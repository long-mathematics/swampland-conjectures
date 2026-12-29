# F13 and F14 · Holomorphic curve towers

**29 December extension.** [Boundary theorem and opposite convention](boundary.md) · [Smooth towers on positive-volume walls](wall.md). The new uniform result assumes two polyhedral coverings. The original submission below is unchanged.

27 December 2026 · Christopher D. Long · [PDF](../../papers/curve-towers.pdf) · [TeX](../../papers/curve-towers.tex) · [Program](verify_f13.py) · [Output](output.txt)

**Status.** Submitted to Hexagon as 2612.09908v1. [Submission audit and revised bounds](../hexagon-dec27.md). ChatGPT (OpenAI) revised and checked the submission. The notes below describe the earlier draft. Claude (Anthropic) developed the original argument, program and text. ChatGPT (OpenAI) proposed the shorter integral homology argument and the strengthening of Theorem 2(a) in an [independent AI review](https://github.com/long-mathematics/swampland-conjectures/issues/38#issuecomment-8124072334). This version combines Claude's [parallel revision](https://github.com/long-mathematics/swampland-conjectures/pull/42) with ChatGPT's expanded proofs and index-one example. No independent human verification is claimed. The geometric inputs are Theorem 1 and Proposition 2 of the [F12 draft](../f12/README.md). The correction to F12's discussion of charges outside the cone does not affect either input.

## Results

[Alim, Heidenreich and Rudelius](https://arxiv.org/abs/2108.08309v1), section 6, ask for holomorphic curves representing multiples of integral charges in the dual cone C of the effective divisor cone. We require a nonzero real charge and retain the integral homology class, including torsion, in the conclusion.

- **F13, Theorem 1.** For each interior charge q, there is an integer N such that every positive multiple of Nq is represented on X by a smooth connected curve. Its normal bundle splits as two line bundles of positive degree. For each multiple the family covers a dense open subset of X.
- **F14, Theorem 2(a).** One N gives all these conclusions simultaneously on any fixed closed cone K whose nonzero classes lie in the interior of C.
- **F14, Theorem 2(b).** If X is a Mori dream space, one k works on all of C, including its boundary, for effective one-cycles with connected support. The cycle can have several components and multiplicities. An irreducible representative on the boundary would be a stronger result.
- **Example B, Section 4.** For the toric hypersurface of [Gendler et al., Appendix C.2](https://arxiv.org/abs/2212.10573v2), index one suffices for connected effective cycles in the entire first quadrant. This includes the closed dual cone.

## Proof and review

1. **Common nef model, Lemma 3.** By F12, q = L². Near L there are finitely many locally rational polyhedral nef chambers, all containing L. Impose every wall equality through L and choose rational A nearby in that subspace. Then A is nef on every local model. Multiplication by A is invertible, so the solution B of A·B = q is rational for rational q. The same A works throughout a neighbourhood of the given charge.
2. **Integral classes, Theorem 1.** Take globally generated multiples nA and nB on the chosen model. A general surface S in the first system meets the excluded locus in finitely many points. A general divisor in any positive multiple of the second system misses those points. Their intersection is smooth and connected by Bertini. It is a complete intersection on the chosen model. On X the transformed divisors might share additional flopping curves. Removing the finite set from S preserves integral second homology, so the multiples computed on S transfer to X. The torsion exponent τ then gives N = τ n².
3. **Uniform smooth curves, Theorem 2(a).** The slice of K of ample degree one is compact. Cover it by finitely many rational polytopes with a fixed A on each, cut them by the inverse images of the nef chambers under the linear map q ↦ B(q), and take cones. On each piece Gordan's lemma gives finitely many monoid generators for the integral charges modulo torsion. Their B classes are big and nef on one model. A common n makes all these classes and the A classes globally generated after multiplication. Tensor products give the same n for every charge on the piece.
4. **Boundary of a Mori dream space, Lemma 4.** The [Hu–Keel decomposition](https://arxiv.org/abs/math/0004017) gives a fibration for each facet of the effective cone after a birational contraction and Stein factorization. A general curve fibre, or a general complete intersection in a larger fibre, avoids the excluded locus and spans the dual extremal ray. Choose a member of each of the finitely many families through a common general point. Take the least common multiple of the saturation indices of independent subsets of their classes in the free lattice. Multiplying by the torsion exponent then gives an index for the connected cycles of Theorem 2(b).

## The index-one construction

The charge matrix (C.5) presents the ambient fourfold as the bundle of one-dimensional quotients of $E=\mathcal O^{\oplus 2}\oplus\mathcal O(2)$ over $\mathbb P^2$. The smooth anticanonical hypersurface is ample. Lefschetz gives integral curve coordinates by pairing with the base hyperplane and the tautological quotient class.

On the space of sublines $U\subset E$ let $Q=E/U$. The cubic equation on each plane fibre restricts to a section of $\operatorname{Sym}^3Q\otimes\mathcal O(1)$, where the twist comes from the base. The top Chern number is 177, so some fibre contains a line $F$ of degree $(0,1)$ in the hypersurface. This value agrees with entry $(0,1)$ in Table 3 of Gendler et al. The argument does not identify the two enumerative multiplicities.

The line $F$ meets the divisor $x_5=0$, a product $\mathbb P^2\times\mathbb P^1$. Fixing the second coordinate of the meeting point gives a plane on which the equation is linear. Choose a line $L$ through that point in its zero set. Then $L$ has degree $(1,0)$, so every nonzero nonnegative pair $(q_1,q_2)$ has the connected effective representative $q_1 L+q_2 F$. Reducible supports and multiplicities are allowed.

## Limits

The general boundary question and a uniform index as charges approach that boundary remain open. These geometric results do not imply a nonzero Gopakumar–Vafa invariant or a quantum BPS state.

## Checks

`verify_f13.py` uses floating-point approximations to locate L and checks the rational products A·B = q exactly. The review reproduced the recorded output for 3,594 charges in three examples from [2108.08309](https://arxiv.org/abs/2108.08309v1) and [2212.10573](https://arxiv.org/abs/2212.10573v2). In the first example phase II is treated through its isomorphism with phase I.

The program checks the quartic for the top Chern class at five integers, then applies the projective bundle relation to recover 177.

For example B the numerical identity

$$
21q = 7(q_2-2q_1)(0,3) + 3q_1(7,14)
$$

holds throughout the closed cone $q_2 \ge 2q_1 \ge 0$. The coefficients are nonnegative integers for integral charges. This arithmetic illustration is separate from the geometric construction of connected cycles with index one. The identity alone does not give smooth representatives of index 21.

## Prior work

[Lehmann and Xiao](https://arxiv.org/abs/1607.05337) prove that rays of irreducible movable curves are dense. [Wu](https://arxiv.org/abs/2610.33724v2) proves density for smooth curves with ample normal bundle, and obtains every rational interior ray for certain blowups. The initial searches on alphaXiv, OpenAlex and the web on 27 December 2026 found no earlier statement of the interior tower theorem for Calabi–Yau threefolds. They were not exhaustive.
