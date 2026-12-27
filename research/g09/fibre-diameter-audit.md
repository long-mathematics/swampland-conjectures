# G09 follow-up · Fibre diameter and global distance

27 December 2026 · [Manuscript](../../papers/fibre-diameter.pdf) · [TeX](../../papers/fibre-diameter.tex) · [Exact checks](check_fibre_diameter.py) · [Output](fibre-diameter.txt) · [Original G09](README.md)

## Result and scope

For a fixed smooth projective polarized family with connected fibres of complex dimension $n$ and trivial canonical bundle over a smooth complex quasi-projective base, put $D=\operatorname{diam}(X_b,g_b)$ and $D_0=D(o)$. In the paper's normalization the draft gives

$$
c_n|\log(D/D_0)|-C \le d_{\rm pol}(X_o,X_b)
\le d_B(o,b) \le \sqrt n\,\log(D/D_0)+C .
$$

The first distance allows paths through other smooth polarized charts. The second uses the pullback Weil–Petersson metric on the given algebraic base. The additive constant can depend on the family. The upper coefficient is optimal over the stated class by the diagonal product of elliptic curves. The claim of sharpness includes abelian varieties. No optimal constant is claimed for strict holonomy or for the lower bound.

At a simple normal crossings boundary, after killing finite monodromy locally, $D^2$ is comparable to one plus the largest $-\log|t_i|$ for which $N_i a_0\ne0$. The maximum of the empty set is taken as zero. The result covers arbitrarily separated rates. It gives properness of the completed metric quotient and, for ordered positive scalar Laplace eigenvalues, $\sqrt{\lambda_k}\le C k\exp(-d_B/\sqrt n)$. The rate rescales if the metric convention changes. The count of small frequencies includes multiplicities.

The scope stops at scalar frequencies of a fixed-polarization, unwarped classical metric. Stability of quantum states, extra physical branches, a universal Planck normalization and geodesic uniqueness are separate questions. In particular D01 and G09 remain partial.

## Adversarial audit

This is an AI self-audit with separate proof routes and computational checks. No independent human or second-model sign-off is claimed. The most important points for an external referee are the passage from the relative form to a nonvanishing rectangle (Section 4) and the trace bound on quotient charts (Section 5).

| Attempt to break the argument | Check and conclusion |
|---|---|
| Drive the mean distance by a small exceptional tail. | The annulus comparison gives $\mu B(x,r)\le C_n r/D$ for every centre. Log pair distances have a dimensionally bounded centred second moment about $\log D$. Interpolating at fractional time on minimizing segments bounds their mean square variation without a factor of diameter. |
| Use a complex structure with nonzero irregularity. | Primitivity follows from differentiating the flat polarization identity, with harmonicity supplied by contraction with the parallel volume form. No vanishing of $H^1$ enters. In dimension one the volume form fixes the Kähler form directly. |
| Let a competitor leave the degeneration chart. | Proposition 3 applies along every polarized path. Proposition 12 supplies a second lower bound via the scalar spectral gap, using Bochner and min–max instead of varying pair distances. The two routes share the harmonic gauge and Ricci comparison inputs. Neither controls paths after adding nongeometric branches. |
| Change the marking without changing the metric space. | The sequence $i+j$ in the upper half-plane has constant unmarked elliptic geometry and diverges in the marked distance. This falsifies the unrestricted marked converse. The paper keeps only the lower bound on such covers. |
| Apply a growth theorem for flat sections directly to a moving period. | Lemma 4 uses a flat dual functional. Every partial monodromy filtration is built from kernels and images of morphisms of the full limiting mixed Hodge structure, hence respects the Deligne decomposition. The functional selecting the unique top summand has all required dual weights. Only the pairing with the moving period needs continuity. |
| Allow an exponentially small coefficient to be multiplied by a vastly larger spectator logarithm. | At the first violated prefix the coefficient vanishes on that face. Earlier ratio factors are already bounded by their target powers. Only powers of the logarithmic radius at that prefix remain to be absorbed by its own exponential. Naive freezing of every coefficient at the corner would fail this test. |
| Approach a face where the top nilpotency degree drops. | Lemma 5 uses the separately superharmonic log norm, the uniform lower bound and a complementary polytorus avoiding the zero locus. The comparison path uses powers $R$ and $R^\delta$, with $n\delta<1$. This isolates an integral degree gap. |
| Cross from one ordering to another, or tie several radii. | The constructed path lowers each largest tied block simultaneously. Interpolation bounds the lower coefficients uniformly using the next largest radius $M$. The square-root speed error integrates to a bounded amount per block even when the degree is zero. There are at most $r$ blocks. |
| Assume the smooth fibre of a weak semistable model is still Calabi–Yau. | It can be a blowup. All distances, volume probabilities and eigenvalues refer to the original smooth fibre. The pulled-back metric is semipositive. The top-form coefficient may have horizontal zeros. An exact Taylor support survives the ordered polynomial probe and gives a positive-probability box away from those zeros. |
| Lose the lower bound after contraction. | A vertical divisor defines a global logarithmic potential on the model. Its range is controlled by its own base logarithm. Integration by parts bounds the energy. The exceptional image has zero Sobolev capacity, so the Poincaré calculation takes place on the original smooth fibre. |
| Treat a ramified pullback of a projective metric as uniformly positive. | Section 5 uses the embedding form only in directions tangent to the limiting stratum. The remaining directions are controlled by logarithmic derivatives of global multiples of the vertical divisors. Eliminated variables contribute exponentially small ordinary derivatives. |
| Identify the leading coefficient of a polynomial with its value near the next scale. | The path proof bounds $P'-dP/u$ and $P''-d(d-1)P/u^2$ before division by the actual positive Hodge norm. It never divides by an uncontrolled approximation. |
| Follow a single eigenfunction through a multiple eigenvalue. | Proposition 12 transports a fixed finite-dimensional test subspace for a one-sided derivative and reverses time. Ordered eigenvalues are locally Lipschitz by metric comparison. A crossing does not require a differentiable eigenbasis. |

### Counterchecks by other methods

For the model with periods given by a nonnegative integral matrix times the base logarithmic variables, the complex Hessian of minus the log of the product of the periods gives a sum of independent squares. On a block varying with $u$, each nonconstant factor contributes $(a/(au+b))^2/4$. This checks the factor $1/4$, the degree and the sign of the leading speed term without the interpolation proof. For a rectangular elliptic product with component heights $s_j\ge1$, direct Euclidean geometry and Fourier series give

$$
 D^2=\tfrac14\sum_j(s_j+s_j^{-1}),\qquad
 \lambda_1=4\pi^2/\max_j s_j .
$$

The exact program enumerates 343 binary three-by-three exponent matrices with nonzero rows, six orders and four rate choices per order. It computes nilpotent lengths on the tensor basis separately from expansion of the Hodge polynomial. All 8,232 ordered tests pass, including ties, inactive variables and 120-digit separations. Eighty discrete simplex convolutions test the powers and the suppressed blocks in the integration bound. The output is deterministic and uses only the Python standard library. These finite tests cannot certify the analytic or algebraic-geometric steps.

## Priority check

The search on 27 December 2026 covered arXiv, indexed full-text literature and web results for Weil–Petersson distance versus Ricci-flat diameter, arbitrary-codimension and multiparameter degeneration, Hodge growth sectors, metric completion, and exponential Kaluza–Klein and Laplace eigenvalue bounds. It included a full-text reading of Monnee's preprint and comparison with the proof of Li–Tosatti. This is a targeted search. Preprints can be missed or incompletely indexed.

| Precedent | What was already available |
|---|---|
| [Wang (1997)](https://www.math.ntu.edu.tw/~dragon/Research%20papers/MRL-1997-0004-0001-A-014.pdf), [Tosatti](https://arxiv.org/abs/1311.4845), [Zhang](https://arxiv.org/abs/1410.2979) and [Zhang on equivalences](https://arxiv.org/abs/1711.00503) | One-parameter finite distance, canonical limits and diameter or compactification results. |
| [Li and Tosatti, Theorem 1.1 and Sections 3–4](https://arxiv.org/abs/2006.13068) | Sharp square-root log diameter along a polarized one-parameter degeneration with positive skeleton dimension. Their proof already uses a segment inequality, logarithmic regions, a cohomological trace bound and averaging of straight segments. |
| [Monnee, Theorems 1.1 and 3.1, Lemma 3.2](https://arxiv.org/abs/2610.00470) | The infinite-length criterion for arbitrary trajectories approaching a boundary stratum of any codimension and a single auxiliary charge working in every growth sector. The draft uses a dual formulation of the same weight mechanism. |
| [Bakker–Klingler–Tsimerman, Theorem 4.8](https://arxiv.org/abs/1810.04801) and [Abramovich–Karu, Theorems 0.3 and 2.1](https://arxiv.org/abs/alg-geom/9707012) | The sector norm bounds of Cattani–Kaplan–Schmid and Kashiwara, and weak semistable reduction. Both are inputs. |
| [Joshi–Klemm](https://arxiv.org/abs/1903.00596) and [Ashmore–Ruehle](https://arxiv.org/abs/2103.07472) | One-parameter BPS analyses and numerical Kaluza–Klein spectra on quintic moduli. The frequency bound here is a geometric assertion. |
| [Cao](https://arxiv.org/abs/2605.08023) | Small eigenvalues for induced background metrics on one-parameter degenerations. The present Laplacian uses the fibrewise Ricci-flat metrics. |
| [Original G09, Section 4](https://github.com/long-mathematics/swampland-conjectures/blob/6816439e76d714efe99ece694a264ca9bd5267cc/papers/infinite-distance-geodesics.pdf) | The logarithm of mean fibre distance as a global lower bound for the polarized quintic application. |

The search found no earlier statement combining the uniform largest-active-radius diameter law, the global endpoint comparison through arbitrary polarized charts, and the optimal upper coefficient for this class. The most promising individual priority claims are the uniform several-parameter diameter estimate and the sharp global upper distance estimate. The eigenvalue tower uses elementary comparison theory once these bounds are given. We make no priority claim for the one-parameter diameter exponent, the Hodge criterion for infinite length, the comparison inequalities for Laplace eigenvalues, or the physical distance conjecture.

