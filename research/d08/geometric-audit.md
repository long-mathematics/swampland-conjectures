# D08 · Independent adversarial audit

**29 December 2026 · Recommendation — retain Partial and revise before submission.**

[December 28 source](https://github.com/long-mathematics/swampland-conjectures/blob/0407a60206d0e92bca786b4c77e873bada91512e/papers/brane-distance.tex) · [Review issue #63](https://github.com/long-mathematics/swampland-conjectures/issues/63) · [D05 source at the same revision](https://github.com/long-mathematics/swampland-conjectures/blob/0407a60206d0e92bca786b4c77e873bada91512e/papers/tower-scalar.tex) · [D05 on Hexagon](https://hexagonmath.org/pdf/2612.09909v1)

This review addresses the December 28 draft. The [second review](theorem-9-audit.md) covers the new Theorem 9 and supersedes the earlier fixed-ray discussion.

## Decision

The abstract, post-theorem interpretation, first table, catalog and issue describe a physical proof beyond what the arguments establish. The geometric product inequality and both sharpness examples survive. The main obstruction has a concrete witness on the very bicubic used for optimality. The numerical class of a shrinking family of smooth elliptic curves need not support even one integral-curve tower in the sense adopted by the paper. This is a counterexample to an inference, **not a counterexample to the brane distance conjecture**.


| Result evaluated | Importance /10 | Proof confidence /10 | Judgment |
|---|---:|---:|---|
| Theorem 1, real chord inequality | 6 | 9.9 | Pass |
| Theorem 2, integrated product and sharp bicubic bound | 7 | 9.7 | Pass with endpoint and supremum clarifications |
| Theorem 3, finite numerical list | 7 | 9.6 | Pass with bounded-case conventions |
| Semiampleness to fibres, conditional on the stated input | 5 | 9.8 | Pass as a geometric implication |
| Bicubic obstruction and stable sheaves at all multiplicities | 6 | 9.8 | Pass, no state-count claim |
| Theorem 4, Enriques ratios and exact quotient distance | 6 | 9.6 | Pass with lattice argument |
| Proposition 5 as corrected, surface intersections | 4 | 9.8 | Original (b) has an empty maximum |
| Claimed general physical deduction in the stated directions | 8 if proved | 1 | Unsupported by the supplied proof |

## 1. The decisive spectrum test

**Lines 53, 67–76, 203–211, 240 and 246.** D05 requires an integral class with a reduced irreducible curve in every positive multiple. D08 adopts that definition for Theorem 2. Theorem 3 only produces nonzero rational numerical intersections. There are three distinct issues.

1. Nef products are limits of ample products. The integral scale required by Bertini can diverge in that limit. A limit of directions of tower classes need not be a tower direction.
2. A fibre gives a geometric cycle. The cycle with multiplicity $m$, a connected degree-$m$ map onto the fibre, and a reduced irreducible image of degree $m$ are different objects.
3. Neither a tower of integral curves nor nonempty moduli of sheaves by itself constructs a tower of single-particle states. Multiparticle thresholds and possible cancellations of indices matter. Similarly, a prime divisor or calibrated surface is not a criterion of fundamentality.

**Counterexample.** Choose a general smooth $(3,3)$ bicubic in $\mathbb P^2\times\mathbb P^2$. The coefficient cubics in the first plane have no common zero, so all first-projection fibres are plane cubics. Any integral curve with $H_1 C=0$ lies in one such fibre and has $1\le H_2 C\le 3$. This bound applies even to components of reducible or nonreduced fibres. It excludes all positive rescalings of the vertical ray from D05. Writing $t=xH_1+yH_2$ with $9xy(x+y)=1$ gives

$$
y\sim (9x^2)^{-1},\qquad tH_1^2=3y,\qquad ds^2=(3+o(1))(d\log x)^2 .
$$

The fixed-volume moduli interval therefore escapes to infinity. Every fixed D05 tower class has $H_1q>0$ and grows. Even allowing any finite set of D05 classes fails. Yet the supremum at each endpoint pair can use different ample approximants to $H_1^2$. This also demonstrates why the two-point theorem cannot establish a fixed physical tower by integration alone.

**Repairs by case.** In cases I and II, $N=N_{k-1}$ has numerical dimension two. If $dN=\pi^*A$ after taking connected fibres, $d^2N^2=(A^2)[E]$ numerically for a smooth general genus-one fibre $E$. No section is needed. Non-flat special fibres are possible, so the bicubic argument is not claimed for every genus-one fibration. In III, $D_2|_S$ need not be ample. Replace the product by $LH$ with fixed very ample $H$. Its pairing is comparable to $x_2$, and for a general smooth surface fibre $S$ of the semiample $L$, the class $[S]H$ passes D05 by Bertini on $S$. The same replacement works on the surface edge in the new ray theorem. In II and III, adjunction and surface classification yield smooth K3 or abelian general fibres. The general fibre may be a multiple of the primitive numerical class. Positive factors cancel from the logarithms.

**Semiampleness.** For the threefold one can either assume the needed morphisms or invoke [OpenAI, October 3, Theorem 1.1](https://github.com/openai/math/blob/main/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/paper.pdf). I checked the statement in the PDF, blob 7c266602c40c0ba76b5185a10b7b2ba53e5cc3fa. The pair $(X,0)$ is projective klt in characteristic zero, $K_X\sim0$ is pseudo-effective, and $M$ and $K_X+M$ are nef for each rational test. Numerical equivalence to a semiample rational divisor suffices. Since $\mathrm{Pic}^0(X)=0$, after clearing denominators the remaining numerically trivial line bundle is torsion. I did not reprove the external preprint or its dependencies. The proof of the bounds does not require it. For older special cases see [Liu–Svaldi, p. 1584](https://ems.press/content/serial-article-files/26684?nt=1) and [Lazić–Oguiso–Peternell](https://doi.org/10.1093/imrn/rny191). The nef-and-big base point free theorem alone cannot be applied to these non-big classes. The rational surface in Proposition 5 has different canonical hypotheses.

**A positive mathematical substitute.** The revised Proposition 8 constructs, for each $m$, a stable pure one-dimensional sheaf on $X$ of cycle $m[E]$, Euler characteristic one, stable for every polarization. Push a degree-one bundle on a cyclic étale degree-$m$ cover down to $E$. Its pullback splits into degree-one translates. The determinant of any proper rank-$r$ subbundle gives $m\deg\le r<m$, yielding stability. Push it into the threefold. This elementary use of elliptic bundle theory imposes neither a global section nor a universal sheaf on the fibration. The Euler characteristic is auxiliary data. It must not be silently converted to a pure five-dimensional particle count.

**Physical interpretation.** [Etheredge–Heidenreich–Rudelius, equation (1.2) and footnote 1](https://arxiv.org/pdf/2407.20316) ask for a particle tower or a fundamental brane along the geodesic. [Reece, §3](https://arxiv.org/pdf/1808.09966) discusses the distinction from EFT solitons. [Braun–Morrison](https://doi.org/10.1007/JHEP08(2014)132) and [Lee–Lerche–Weigand, §§3.1–3.3](https://arxiv.org/pdf/1910.01135) supply the relevant M/F-theory and wrapped M5 interpretations. In particular LLW equation (3.2) relates a fibre index to the Euler characteristic. The free Enriques quotient has Euler characteristic zero. A vanishing index neither proves nor excludes a tower. A sectionless fibration can involve a discrete twist. A fixed finite spacing change is harmless for rates, but a tower must first exist. See also [Twisted fibrations in M/F-theory](https://doi.org/10.1007/JHEP01(2024)017).

A sufficient conditional statement asks for a persistent particle tower with characteristic mass bounded by a constant times the selected curve volume and, only where needed, a fundamental string with tension at most a constant times the selected surface volume. At the surface edge a critical string with an oscillator tower of scale $O(\sqrt T)$ also suffices for the particle rate. In a mixed sector the numerical string exponent $\alpha$ can be below $2/\sqrt3$, so that $\alpha/2$ alone is insufficient for the particle threshold. There is no need to postulate a membrane if a particle tower or string already gives rate one.

## 2. Pointwise bounds and fixed geodesic witnesses

**Original quantifiers.** A supremum over all charges need not be attained. A finite maximum at every endpoint allows changes of label. Pigeonhole gives one label only along a subsequence, even with arbitrarily large distances. For example the two continuous functions $s(1\pm\sin\log s)$ have maximum at least $s$ while each vanishes infinitely often. This example tests logic, not geodesic behavior. If every log ratio divided by distance has a limit, a finite maximum passes to the maximum of the limiting exponents. This weaker fact alone need not preserve the bounded additive error. On an eventually fixed order with a fixed winning side, the original proof already works. Intrinsic endpoint distance is always at most length, so its lower bounds cannot simply be transferred to the proper length of a nonminimizing geodesic.

The subsequent revision resolves the numerical quantifier issue under the hypotheses of [Theorem 9](theorem-9-audit.md).

## 3. Remaining issue #63 checks

**Normalization and Theorem 1, lines 37–51 and 114–138.** On the slice $t^2v=0$, $-\tfrac12\partial^2\log(t^3)$ restricts to $-3tv^2/t^3$. For the monomial cubic the sum-zero plane has half the Euclidean metric, so the squared norm of a projected coordinate differential is $4/3$. This matches [Rudelius, equations (4)–(5) and footnote 2](https://arxiv.org/pdf/2312.00120). For $f=\gamma^3$, the squared speed is $f'^2/(3f^2)-f''/(2f)$ and $g''/g=-2\sigma^2/3$. Strict concavity and positivity on an entire half-line force $g'>0$ at every finite point. The supporting real covector and boundary vector are well defined. Integrating $cb=2\sigma^2/3$ gives the product with the stated sign and constant. This does not impose charge quantization.

**Theorem 2, lines 140–152.** D05 Lemmas 5–6 suffice in one chamber. The test curves on modifications detect pseudo-effectivity by movable curve duality. Ample cuts of each prime divisor give the second family, so $HDE\ge0$ extends to $E=D$ and nef $H$. No equality of the full tower-dual cone with the test-dual cone is needed. The support argument now uses just the chord segment. Strict positivity of the pairing follows by Hodge index. Prime averaging uses positive denominators. Handle identical endpoints separately. The bicubic extremal curve is approached by rational ample products. The strict Hodge inequality orders the two divisor derivatives. Compact normalized charge bases justify uniform differentiation. The optimal constant is a limiting local ratio and need not occur at any two distinct points.

**Theorem 3, lines 154–212.** The bigness lemma and leading pair selection pass. In the three cases the exponent vectors are $(2,1),(1,1,1),(1,2)$. Define them even for tied logarithms. Twice the fixed-volume speed squared is the weighted sum of exponent-weighted squared log velocities minus the variance of the log velocities of the monomials minus one third of the square of their mean. The exponential correction integrates uniformly even when gaps vanish. The constant path avoids dividing by zero. Subtract the common log mean before the sector comparison. Include an ample square for bounded regions, and omit an empty divisor list. Lengths along big nef paths are legitimate by ample perturbation and endpoint convergence.

**Theorem 4, lines 214–228 and 242.** The quotient is free and the holomorphic three-form is invariant. The cubic is $6xy^2$. The radial and angular speed squares are $3/4$ and $1/4$. A nonzero effective restriction to a general K3 fibre pushes to $2\delta$ on the unnodal Enriques surface. The volume inequalities follow by positivity term by term. The invariant K3 pullback of a primitive half-pencil is primitive by descent of any putative root, and a general member gives an actual smooth elliptic curve. The numerical bound is attained by this curve and a K3 fibre. In contrast, curves with both nondecaying terms zero would have to lie in fibres of that pencil on the cover. Their degrees are bounded, excluding a fixed D05 tower. The supremum over D05 classes at each pair still equals $s$ by ample approximation.

The unique linear factor of the cubic fixes the hyperplane and the radical of the rank-ten quadratic factor fixes the rational positive line. Lattice invertibility fixes its scale. The zero section of $X\to Y$ identifies the integral lattice on the transverse summand. Thus the pairing at any translate of the base point is at least $1/\sqrt2$ after normalization. The log null pairing is 1-Lipschitz. Combining angular and radial lower bounds gives **exactly $s$** on the biregular automorphism quotient, improving the original $s-O(1)$. This does not address the full quantum duality group.

**Proposition 5, lines 88–109 and 230–234.** Part (a) passes since normalized positive combinations remain ample, so the ambient hyperbolic geodesic realizes the distance. In (b) the cone generated by the ample class $f+g$ on $\mathbb P^1\times\mathbb P^1$ already makes the stated generator selection empty. More strongly, on a rational surface with no nef isotropic generator in the chosen cone one must treat the bounded slice separately if tests must come from the cone. Read literally, if arbitrary external nef classes were allowed, a ruling could be added for that case. The revision removes the ambiguity. The blowup of nine suitably general points on a smooth cubic shows why a nef isotropic divisor on a rational surface need not move. The anticanonical strict transform has nontorsion normal bundle, so restriction gives only a single divisor per positive multiple. No physical F-theory model is asserted for that example. Remove the unconditional six-dimensional excitation entry. See [Lee–Lerche–Weigand](https://arxiv.org/abs/1808.05958) for a more specific physical setting.

**Flops, line 244.** A piecewise argument over finitely many regular walls with the required positivity could prove a real-charge inequality. Continuity of the cubic and its first two derivatives across a cubic wall does not supply the changing tower families, the global positivity statement, or a proof for arbitrary wall accumulation. The revision deletes the unproved extension.

## 4. Priority and verification record

The initial search used web and alphaXiv sources. The follow-up review also searched OpenAlex. Both searches are nonexhaustive.

| Prior work | Credit and distinction |
|---|---|
| [Etheredge, Heidenreich and Rudelius](https://arxiv.org/abs/2407.20316) and [Etheredge, Appendix A](https://arxiv.org/abs/2505.10615) | Physical threshold, saturation discussion, taxonomy and symmetric-flop and GMSV tests. |
| [Lee, Lerche and Weigand](https://arxiv.org/abs/1910.01135), [Heidenreich and Rudelius](https://arxiv.org/abs/2007.07892), [Kaufmann, Lanza and Weigand](https://arxiv.org/abs/2412.12251) | Fibration types, asymptotic regimes, gauge couplings, endpoint exponents and proposed tower mechanisms. The latter paper explicitly distinguishes tower existence from gauge-coupling analysis. |
| [Rudelius](https://arxiv.org/abs/2312.00120), [Cortés et al.](https://arxiv.org/abs/2612.27370), [Gendler et al.](https://arxiv.org/abs/2612.13855) | Prior gradient identities, positivity and monomial geometry of field-space growth. The product proof integrates along a normalized chord with a dual-cone argument. |
| [Long, D05](https://hexagonmath.org/2612.09909v1) | Geometric tower definition, dual positivity and pointwise radius. Its own limitations distinguish a pointwise convex hull from one tower along an entire geodesic. |

I found no earlier proof of the precise finite-distance product with the sharp bicubic comparison, the stated finite-list estimates with this Enriques sharpness calculation, or the proposed fixed-witness argument. Neither fibration classification nor the known edge rates should be claimed as new. No priority claim is justified for a physical solution.

The unchanged repository program passed, including 10,500 random two-point pairs. Its sector comparison uses leading logarithmic weights and selected scales. Its Enriques checks sample nonnegative coefficients, not the automorphism group. See the [reproduction instructions](README.md) for independent algebraic checks.
