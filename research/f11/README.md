# F11 · Which cone theorem is needed for the curve towers?

29 December 2026. Statement and dependency audit. Neither long proof
has been independently certified here.

For the smooth complex projective threefold $X$ with trivial canonical
bundle and $h^1(\mathcal O_X)=0$ in [the boundary note](../f13/boundary.md),
use the pair $(X,0)$. In the following table effective means finite
nonnegative real sums of effective divisor classes. All groups act
through their numerical images.

| Required conclusion | [X. Li v2](https://hexagonmath.org/pdf/2612.03531v2) | [J. Liu v3](https://jihaoliu.org/abs/2612.0044v3/) |
|---|---|---|
| Effective nef domain under automorphisms | Theorem A, first action | Theorem 1.3(1) |
| Effective movable domain under pseudo-automorphisms | Theorem A, second action | Theorem 1.3(2) |
| Effective domain under pseudo-automorphisms | Theorem A, third action | Theorem 1.3(3) |

On a smooth threefold the Weil divisor formulation agrees with the
Cartier one. The first two domains are intersections with the effective
cone, not the full real closures. Big classes belong to the effective
cone by convexity, which is all the coverage needed at the input to
the curve argument. On the dual side the rational hull contains every
integral charge. No coverage of irrational boundary rays follows.

## One sufficient hypothesis

In fact assume only the following. There is a polyhedral cone in the
effective cone whose pseudo-automorphism translates cover the **interior**
of the movable cone. Even the cone itself need not be movable.

This is condition (2′) in [Gachet, Lin, Stenger and Wang, Theorem 6.1](https://arxiv.org/pdf/2406.07307).
In dimension three good minimal models for effective klt boundaries
give their Assumption 2.5 (take zero as the rational Calabi–Yau boundary)
and the inclusion used in part (ii), by Lemma 2.7 and Corollary 4.12.
Thus (iii) gives (3), then (i) gives (2) and (ii) gives (1).
Consequently the one covering implies both inputs for the common index.
It also gives finitely many small models up to isomorphism and the nef
assertion on each. This implication uses the threefold results and
does not purport to prove the covering.

## Two proof paths and their overlap

* Li v2 §1.6 converts a uniform upper bound on minimum lattice degree
  into polyhedral type. For the step from rational pseudo-effective
  classes to effective ones, §§2.5–2.6 supply an argument. In Lemma 2.10
  the required discreteness is **uniform** in the perturbation index.
  The determinant bound of Lemma 2.9 gives a common denominator.
  Indeed for each fixed prime the asymptotic fixed coefficients of
  $jD+A$ are nonnegative convex in the integer $j$, starting at zero.
  Therefore the supports are nested. Their bounded sizes give one finite
  union. Intersecting the fixed parts with $A^2$ bounds each sequence
  linearly. Nondecreasing first differences in one discrete subgroup
  with a finite upper bound stabilize. This gives rationality of the
  limiting fixed part. Movable termination then uses a Chern degree.
  The large-diameter analysis underlying the uniform minimum is a
  separate input. [Li's review materials](https://github.com/lixingying/Morrison-Kawamata-cone-conjecture/tree/d4dfea8b94eb572d710bbf7b35467fc14d0038df/Review)
  include tests of individual steps.
* Liu v3 uses lattice minima and a separate degeneration analysis.
  Lemma 20.4 seeks a nef model of a rational pseudo-effective class
  by controlling pullback errors for ample perturbations. It invokes
  [OpenAI, Corollary 1.2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/paper.pdf).
  The latter gives numerical semiampleness for **nef** rational Cartier
  divisors on klt rational Calabi–Yau pairs. It cannot be applied directly
  to a merely pseudo-effective class. For our smooth case a rational
  numerical class is enough. [The site's verification labels](https://jihaoliu.org/liuxiv.html#verification)
  distinguish AI review from formal and human checks.

Both routes use the relation between the effective and movable
formulations. Their statements reinforce one another but neither paper
is an independent audit of our curve or volume arguments. A fixed
threefold's finite list of small models implies no uniform bound on
the number of deformation types of varying threefolds.
