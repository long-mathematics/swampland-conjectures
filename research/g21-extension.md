# G21 after the abelian quotient theorem

25 December 2026 · [Catalog](../CATALOG.md) · [Original paper](../papers/graviphoton-quotients.pdf) · [Previous audit](referee-g21.md)

**Update, 26 December 2026.** [G21 III](g21-iii-audit.md) gives a proposed counterexample using a Kummer fibration. The positive cases below retain their original hypotheses.

**Scope of the 25 December investigation.** [Cecotti and Vafa, p. 4, equation (6)](https://arxiv.org/pdf/1808.03483#page=5) propose that the rank-two integral period lattice of every rigid Calabi–Yau threefold gives an elliptic curve with real modular invariant. We treat smooth complex projective threefolds with trivial canonical bundle and $h^{1,0}=h^{2,0}=h^{2,1}=0$. That investigation did not produce a counterexample. The notes below are follow-up research. They are separate from the [Hexagon submission](hexagon-dec25.md).

**26 December follow-up** · [Eight intermediate Jacobians for rigid abelian quotients](../papers/graviphoton-spectrum.pdf) · [Hexagon 2612.08246v1](https://hexagonmath.org/2612.08246v1) · [Bibliography review](g21-ii-bibliography.md) · [Independent AI checks, priority review and reproduction](g21-spectrum.md)

The [companion paper](../papers/graviphoton-spectrum.pdf) realizes discriminant $-108$. Its modular rigid example over $\mathbb Q$ has a Griffiths intermediate Jacobian with $\mathbb Q(j)=\mathbb Q(\sqrt[3]{2})$, giving a proposed counterexample to Saito–Yui Question 7.1. The exact eight-value list uses the earlier G21 case reduction. The example itself is independent of that reduction.

## Where reality is proved

1. [Quotients and singular models](g21-products.md). It suffices that **some** normal projective klt birational model $Y$ with $K_Y\sim0$ Cartier has positive augmented irregularity. Equivalently, on that model, one can test for an infinite étale fundamental group of the smooth locus, a nonzero reflexive symmetric differential of positive degree or a finite self-map of degree greater than one. This covers $c_2$-contractions onto targets of dimension at least two. The new product case treats every finite volume-preserving quotient of an elliptic curve times a K3 surface under the stated birational and rigidity hypotheses. Its actual period order is Gaussian or Eisenstein of conductor at most four. The order bound is specific to this product case.
2. [Schoen fiber products](g21-schoen.md). A rigid smooth projective small resolution of a fiber product over $\mathbb P^1$ of two relatively minimal rational elliptic surfaces with sections is birational to its conjugate when all fibers are reduced and at most one surface is additive at each point. This covers all semistable pairs with arbitrary base matching. The one additional pair of fiber lists is $IV,I_3,I_3,I_2$ against $I_4,I_4,I_2,I_2$.
3. [Integral transfer](g21-transfer.md). For arbitrary rigid $X$ we give sufficient tests via maps with coprime degrees or exact period indices, a consequence for Hall subgroups, and a twisted derived equivalence criterion. The hypotheses about alignment, primitivity and the conjugate matter.

## What can be decided without a geometric presentation

* [Frobenius tests](g21-arithmetic.md) bound the primitive index of a given nonzero algebraic or absolute Hodge map to or from the conjugate. They also obstruct domination by products of curves. A negative test within these spaces does not on its own exclude a general integral Hodge isomorphism.
* [Decision theorem](g21-decision.md). Given a number-field model, real $j$ is decidable if there is a nonscalar absolute Hodge endomorphism on $H^3$. This includes all inputs dominated by products of curves or by abelian varieties. Two good reductions bound the integral order. Certified periods then select the actual class, even if the order also permits nonreal classes. We also obtain a field-of-definition restriction for this integral order.
* On every rigid input, certified intervals can eventually disprove reality whenever it fails. The converse search based on enumerating algebraic cycles is complete under the rational Hodge conjecture for the relevant tensors. This is a theoretical algorithm. The finite checkers below do not implement the general searches.

## Adversarial review

The derivations were subjected to separate AI reviews of the product, Schoen, transfer and arithmetic arguments, including exchanges of proofs between reviewers and a second check of the additive case and decision procedure. These are internal mathematical checks. There is no independent human referee report or proof-assistant verification.

| Attempted failure | Resolution or surviving limitation |
|---|---|
| A quasi-étale cover need not split equivariantly. | Take a maximal-irregularity Galois cover, trivialize its Albanese map by multiplication and count all lifts of each deck transformation. This makes the composite Galois without choosing a group section. |
| The K3 surface of the product cover can be singular. | Resolve its Du Val points with the lifted action and use equality of relative canonical divisors on a common resolution. There is no assumed crepant morphism from the given $X$. |
| Translation subgroups need not act faithfully on the K3. | First remove both projection kernels, resolve the symplectic quotient, then reapply the invariant Hodge calculation. Only at this stage does the translation group act faithfully and symplectically. |
| An exponent bound could allow nonreal CM. | The smaller Smith factor divides the fixed-point count, bounding the conductor. The exponent alone could admit the primitive interior form $(4,2,7)$ at discriminant $-108$. |
| Isogenous Schoen factors may be distinct. | Keep the generic Hom rank in the Picard calculation. Use the ample divisor obstruction to $I_1$ pairs only in the nonisogenous case. |
| Real models for the two surfaces need not agree on the base. | The proof constructs one antiholomorphic base map for the marked pair. In the five-point case it must commute with both deck involutions. The missing alignment would invalidate an argument using the surfaces separately. |
| Additive fibers can alter both rank and Euler terms. | Count unmatched Euler numbers and include the mixed contribution. Torsion specialization and the cross-ratio orbit eliminate the apparent III case. No simultaneous additive case is claimed. |
| Coprime isogenies to real lattices could suffice without qualification. | The CM lattice of discriminant $-23$ in the transfer note has real-invariant superlattices of indices two and three but itself has nonreal $j$. The non-CM examples attain the full gcd obstruction. Neither is asserted to arise from a rigid threefold. |
| A Brauer twist can affect integral cohomology. | The incoming differential into column three has torsion image, the outgoing one vanishes, and the higher odd filtration is finite. Division by the Azumaya degree is used only for the rational Hodge filtration. |
| Frobenius signs, torsion or residue characteristic might invalidate the test. | On free comparison lattices the determinant on the inert coset gives $+2q^3$ in the trace-square identity. Try both signs without a known character. Each reduction omits its own characteristic in the integral bound. |
| A numerical near-equality could be mistaken for an exact identity. | Certified separation works only with a proven finite list, or to exclude all reflections. A tiny imaginary part alone gives no positive certificate. |

## Reproduction

From the repository root, run the following with Python 3.9 or later. The second script also uses SymPy.

```sh
python3 research/check_g21_k3.py
python3 research/check_g21_extensions.py
python3 check.py
```

[Independent ideal enumeration](check_g21_k3.py) works directly with Hermite normal forms in the two rings. It leaves eight ideals in each ring under the necessary tests, seven abstract pairs of invariant factors in each, and eleven primitive reduced triples up to sign across the eight discriminants. This counts arithmetic candidates. Geometric realization of every candidate is unnecessary and is not asserted.

[Additional checks](check_g21_extensions.py) enumerate fiber partitions, test torsion corrections, check the Tate discriminant and mixed supports, and verify the intersection formula on 1,506 intermediate-lattice and reflection pairs with outer scale up to 20. The synthetic Frobenius tests exercise both signs and incompatible fields. These calculations supplement the proofs. They are not a search over all rigid threefolds.

## Priority check

The search covered the graviphoton and time-reversal conjecture, rigid intermediate Jacobians, finite product quotients, type IIK contractions, rigid Schoen fiber products, integral Hodge comparison for twisted equivalences, CM orders and Frobenius tests. We checked the following overlaps against the named results in the linked proofs.

* [Oguiso–Sakurai, §3](https://arxiv.org/pdf/math/9909175#page=26) already give the relevant geometric models, including the type IIK cases. [Cattaneo–Garbagnati](https://arxiv.org/abs/1312.3481) treat cyclic generalized Borcea–Voisin constructions. [Molnar](https://arxiv.org/abs/1502.02778) computes intermediate Jacobians for particular abelian examples. [Yasuda](https://arxiv.org/pdf/math/0110228) supplies the birational Hodge comparison. The point to distinguish here is control of the integral order for the K3 product with affine translations after both kernels have been removed.
* The Albanese splitting, symmetric differential test, fundamental group theorems and K3 fixed-point counts are established tools. The [product proof](g21-products.md) identifies the precise inputs. No priority claim is made for these or for the absence of infinite fundamental group in the smooth rigid case.
* [Schoen](https://doi.org/10.1007/BF01215188), [Cynk–Schütt, formula (4) and Proposition 4 in the preprint](https://arxiv.org/pdf/0910.2349#page=6), and [Kapustka–Kapustka, §1](https://arxiv.org/pdf/0802.3760) already supply the basic geometry and Hodge calculations. [Kapustka](https://arxiv.org/abs/0802.3763) constructs correspondences and [Donlagić](https://arxiv.org/abs/2504.09383) computes periods numerically. The additional argument here is common marked conjugation and its integral consequence, including the mixed case. We do not claim a new classification of rational elliptic surfaces or new threefold examples.
* [Ottem–Rennemo, Proposition 2.1](https://www.mn.uio.no/math/personer/vit/johnco/papers/mainrevised.pdf) already give the ordinary derived comparison. The twisted criterion is a deduction from existing topological K-theory and Hodge comparisons. The [transfer proof](g21-transfer.md) gives the integral argument explicitly.
* [Totaro, Corollary 4.2](https://www.math.ucla.edu/~totaro/papers/public_html/structure.pdf) and [Deligne](https://jmilne.org/math/Documents/Deligne82.pdf) supply CM and absoluteness for the curve-generated case. The arithmetic proof records precedents for the trace identity in the theory of $\mathbb Q$-curves. [Schütt, Proposition 3.1](https://arxiv.org/pdf/math/0511228) gives a related maximal-order restriction for Hecke characters. Compare the repository's earlier [conditional cube law](../CUBE-LAW.md). The integral two-place test and the recovery of an unreduced ratio use these classical ingredients together with existing computability results.

We found no proof of the general geometric conjecture or verified geometric counterexample in this search. We also did not locate these exact combined extensions in the sources reviewed. This bounded search cannot certify priority.

## Remaining problem

An arbitrary rigid threefold need not come with any of these constructions. The smooth variety itself has finite fundamental group, so simply taking more étale covers of it cannot guarantee the requisite positive augmented irregularity. Even a proof that every rigid period lattice was isogenous to its conjugate would still have to control its integral class. A universal argument must either produce an integral reflection by some other mechanism, or exclude the possible obstructions for the remaining geometric lattices. The more general quantum-gravity prediction requires separate input.
