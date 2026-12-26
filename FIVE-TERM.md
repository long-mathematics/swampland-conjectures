# Five-term fluxes tie the tadpole ratio of 17/5

**25 December 2026 update.** The [six-term calculation](research/referee-f06.md) extends the ratio bound. After the [disk correction](research/six-terms.md) the complete five-term table reproduced unchanged.

16 December 2026 · [Previous search](TADPOLE.md) · [Python checker](verify_five.py) · [Results by support](five_term_results.csv)

**The five-term maximum is $68/20=17/5$.** We counted exactly five nonzero coefficients in the $\chi_\ell$ basis of [Becker et al., v2](https://arxiv.org/abs/2407.16758v2), at the Fermat point of the $2^6$ model with $\tau=i$. Here $r$ is the complex rank of the Hessian on 90 deformations and the axiodilaton, and $Q$ is the covering-space charge. We used the quantization, charge and Hessian formulas (3.19), (3.21) and (3.25).

Only charges 20 and 24 occur for five terms with $0<Q\le26$. Integrality of the periods and the unimodular intersection pairing make $Q$ an integer. For $Q\ge27$, $r/Q\le91/27<17/5$. Together with the four-term calculation this makes $17/5$ sharp through **five** terms across the full budget $Q\le40$.

## A tying example

$$
\begin{aligned}
64G={}&(1+i)\chi_{111223}+i\chi_{112222}\\
      &+(1-i)(\chi_{123112}+\chi_{311221}+\chi_{321112}).
\end{aligned}
$$

Each term contributes 4 to $Q$. The checker also verifies that all 182 basis periods are Gaussian integers and recovers 20 by the inverse cycle pairing. Thirty-three two-dimensional pivots contribute rank 66. After discarding zero rows and columns, a four-cycle remains on $111331,\tau$ versus $123112,321112$. The last two flux coefficients agree and their labels are permutations, so the two columns of its off-diagonal block agree. This nonzero block has rank one and the symmetric cycle contributes two. The total rank is 68.

## Search coverage

We enumerated $\binom{90}{5}=43{,}949{,}268$ possible supports as 67,836 orbits under coordinate permutations. Orbit sizes sum to the binomial count. Burnside's lemma independently gives the orbit count by counting unions of permutation cycles. Only 107 orbits admit a quantized vector within the cutoff.

| Charge | Support orbits | Vectors on representatives | Labeled vectors | Highest rank | Highest ratio |
|---:|---:|---:|---:|---:|---:|
| 20 | 11 | 1,696 | 784,800 | 68 | 17/5 |
| 24 | 96 | 19,136 | 7,948,800 | 75 | 25/8 |

A representative count includes every coefficient vector on one support in each orbit. A labeled count multiplies by the orbit size of the support. We retain overall phases and make no claim that these are counts of inequivalent physical vacua. Exactly one five-term support orbit attains the maximum. There are 128 maximizing vectors on its representative and 46,080 with all labels restored.

The [four-term derivation](TADPOLE.md#exhaustion-of-supports-and-charges) explains the phase group $H$, the integer $m=|H|$, and the Gaussian numerators $u_\ell=mP_\ell A_\ell$ where $P_\ell=\prod_j(1-i^{\ell_j})$. We enumerate the residue classes of $u$ modulo $m$, then every lift in the positive-definite charge ellipsoid with all five coordinates nonzero. The minimum-charge check uses the nearest nonzero representative in each coordinate. This is exact because the charge is diagonal and changing a lift preserves all congruences.

As a second quantization check we solve the same real integer congruences $Du=0\bmod m$ one binary digit at a time. For a solution $v$ modulo $a$, every lift modulo $2a$ is $v+a\delta$ for a binary vector $\delta$. It works exactly when $D\delta=-Dv/a\bmod 2$. Starting with modulus one reaches $m$ since it is a power of two. This check and triangular elimination gave identical sets for all 447 distinct phase groups, totaling 61,008 residues across groups before support and charge restrictions.

## Exact ranks over a small field

A bound based on the pattern of nonzero entries leaves two possible improvements. Both could have rank 70 at charge 20 by that test. The second pattern, $111223,112132,131221,221212,312112$, has actual rank 66 for all 128 vectors. The separate vertex scalings from the previous search need not exist on this pattern. We instead normalize the entire Hessian in one step.

Write $t$ for the number of twos in $\ell$. The label contains $4-t/2$ ones and $2-t/2$ threes. Thus $P_\ell=-i\,2^{3+t/2}$, with $\overline{P_\ell}/P_\ell=-1$. A deformation-deformation entry in [equation (3.25)](https://arxiv.org/pdf/2407.16758v2#page=13) requires $j+k+\ell=(5,\dots,5)$, so the Gamma factors are evaluated at $1-\ell_d/4$. The mixed entry uses $\ell_d/4$. The second mixed delta vanishes by total degree. The reflection formula gives

$$
\begin{aligned}
\prod_d\Gamma(1-\ell_d/4)&=\Gamma(3/4)^2(\sqrt{2}\pi)^2\,2^{-t/4},\\
\prod_d\Gamma(\ell_d/4)&=\Gamma(1/4)^2(\sqrt{2}\pi)^2\,2^{-t/4}.
\end{aligned}
$$

In the ordinary entries $A_\ell\overline{P_\ell}=-u_\ell/m$. In the mixed entries $\overline{A_\ell}P_\ell=-\overline{u_\ell}/m$. Multiply the whole matrix by a common nonzero scalar and rescale the axiodilaton row and column by a second nonzero scalar. Since its diagonal vanishes, this leaves the rank unchanged and gives ordinary and mixed entries respectively

$$
 2^{1-t/4} u_\ell,\qquad 2^{1-t/4}\overline{u_\ell}.
$$

For $t=0,2,4$ the multipliers are $2,\sqrt2,1$. Each entry now lies in $\mathbb Q(i,\sqrt2)$. The checker performs fraction-free elimination with integer coordinates on $1,i,\sqrt2,i\sqrt2$. It computes the full 91-by-91 rank for every vector on representative supports and also checks it by removing rank-two pivots and solving the remaining matrix. The pattern is built both from the original congruences and from complementary labels. No floating-point thresholds enter the count.

## Reproduction and limits

Run `python3 verify_five.py` from the repository root with Python 3.10 or later. It imports [verify_tadpole.py](verify_tadpole.py) and recomputes the search before comparing the result against [five_term_results.csv](five_term_results.csv). Use `--write` to regenerate the CSV. Each row aggregates vectors by representative support, charge and rank. A single support can have multiple ranks. The column `term_rank` is the matching upper bound, and `rank` is the exact value.

This is a computer-assisted calculation under the published model equations. External replication remains open. The result depends on the specified basis and on quadratic masses at this special point. It leaves the unrestricted optimum, higher-order lifting and generic stabilization questions open. Any improvement now needs at least six nonzero terms and charge at most 26.
