# F06 referee report and two sharper finite results

**Verdict.** The six-term exclusion survives review. The same calculation with a larger cutoff gives the exact maximum **$19/6$ on exactly six terms**. A separate test of the lower Newton coefficients proves **minimum positive charge $9$ on arbitrary support**. The maximum through six terms remains $17/5$. These conclusions concern quantized $(2,1)$ flux in the specified $\chi_\ell$ basis of the $2^6$ Landau–Ginzburg model, at the Fermat point and $\tau=i$. The ratio uses the 91-variable complex Hessian and covering-space charge. The additional calculations below are internal computer-assisted results. Independent replication is warranted.

## Inputs and priority

[Becker, Brady, Graña, Morros, Sengupta and You, v2](https://arxiv.org/pdf/2407.16758#page=12) give the period, charge and Hessian formulas (3.19), (3.21), (3.25). [Their §4.1](https://arxiv.org/pdf/2407.16758#page=15) reports exhaustive searches through three $\chi$ terms and a partial search at four. [§4.2 and (4.8)](https://arxiv.org/pdf/2407.16758#page=17) give the four-term $68/20$ witness and identify charge $9$ as the shortest found in their database, with nine nonzero terms. Their integral-basis levels count different coordinates. [Rajaguru, Sengupta and Wrase](https://arxiv.org/pdf/2407.16756#page=12) also analyze this model, including stabilization beyond the Hessian. [Becker, Brady and Sengupta, §4](https://arxiv.org/pdf/2310.00770#page=17) prove a minimum of eight in the distinct $1^9$ model.

The pinned project already supplies the [four-term](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/TADPOLE.md) and [five-term](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/FIVE-TERM.md) upper bounds. The charge cutoff $26$ follows there from $r\le91$ and integrality. The Newton argument additionally bounds support by charge. Its interpolation principle belongs to established integer-valued polynomial theory, for example [Evrard on multivariate Bhargava factorials](https://doi.org/10.1016/j.jalgebra.2012.09.013). The specific denominator, support bound, exclusion of charges below nine, and exact six-term ratio are the useful distinctions here. I did not locate those proofs in the comparators checked. This is a targeted comparison, without a priority claim.

## Adversarial checks of the calculation

* The full grid of fourth roots is legitimate by the integral cycle description in [Appendix B](https://arxiv.org/pdf/2407.16758#page=24) and the Fourier argument of the four-term note. In particular the $182$-row restriction of the character matrix on all $182$ labels is invertible because the restricted intersection matrix is unimodular. Multiplying the mixed intersection block by that inverse expresses every period row integrally. The cycle checker verifies the inverse over the integers.
* Write $\pi=1+i$, $\alpha=\ell-\mathbf1$, $b_\alpha=P_\ell A_\ell$, $t=\#\{j:\alpha_j=1\}$. The univariate Newton polynomials $N_0=1$, $N_1=(x-1)/\pi$, $N_2=(x-1)(x-i)/\pi^3$ have triangular evaluation on $1,i,-1$ with unit diagonal entries $1,i,-i$. At $-i$ they are also integral. The products are a basis for polynomials of coordinate degrees at most two. The leading monomials at every total degree are distinct, so all terms of total degree above four vanish in the expansion of a quartic. Thus $u_\alpha=\pi^{6-t/2}b_\alpha$ is integral and $Q=\sum |u_\alpha|^2$. This gives $|\operatorname{supp}u|\le Q$ and $8b_\alpha\in\mathbb Z[i]$. The product evaluation is invertible on the three-node subgrid. The four-node matrix is rectangular. Integrality of $u$ alone does not suffice.
* The prefix test is valid because the first $k$ entries of a sorted image are componentwise bounded above by the sorted image of any $k$ chosen entries. The phase cache is keyed by the full set of relative phases, with weights keyed separately. Equal label sums allow one common shift. In the modular solver, least valuation ensures divisibility by the pivot in each active column. Back-substitution checks all eight digits, including nonunit pivots. The diagonal count by column operations is valid since every odd residue is its own inverse modulo eight. Direct rotations and the count validate the residue enumeration. Independent nearest lifts preserve the equations, including the minimum nonzero norm $64$ of a zero residue. The C++ arithmetic ranges fit the indicated integer types.
* In (3.25) a surviving ordinary triple has entrywise sum five. The mixed second delta is impossible by total degree. With $P_\ell=-i2^{3+t/2}$ the Gamma reflection formula gives relative factors $2,\sqrt2,1$ for $t=0,2,4$ after global and dilaton rescaling. Mixed entries conjugate the coefficient. The independent checker realizes the field action as a rational matrix of four times the rank. A matching bounds every nonzero minor even when entries repeat.
* The original rank script screens strict improvements. The independent check includes ties by using $\lfloor5R/17\rfloor$ and recomputing candidate vectors on all eligible supports by splitting the six coefficients into two triples. The 160 competitive vectors have $(Q,r)=(12,26)$ or $(12,36)$, with multiplicities 96 and 64. The calculation below includes those cases as well. The corrected lift routine keeps the entire disk $x^2+y^2\le\lfloor Q_{\rm cap}m^2/w\rfloor$ and rounds the coordinate bounds separately. Reproduction should use the corrected local routine. The pinned source alone has the earlier radius truncation.

## Exact six-term maximum

For comparison with $19/6$, every $Q\ge29$ is excluded by $91/29<19/6$. I compiled the same C++ source in memory with the cutoff increased from 26 to 29. The 118 original lines match after filtering back to 26. The orbit total is 902,367 for 622,614,630 labeled supports, with 7,406 relative phase groups and 2,992,608 residue vectors summed over those groups. There are 670 orbits with minimum at most 29.

| Minimum charge | Orbits | Largest matching $R$ | Orbits with $6R\ge19Q_{\min}$ |
|---:|---:|---:|---:|
| 12 | 4 | 64 | 4 |
| 16 | 2 | 50 | 0 |
| 18 | 3 | 52 | 0 |
| 24 | 109 | 81 | 10 |
| 28 | 552 | 82 | 0 |

For the 14 remaining supports I counted every lift through $\lfloor6R/19\rfloor$. I obtained the same ranks using the field implementation and the rational representation of the unpeeled matrix. The following counts include all phases on the representatives.

| Charge | Rank and count |
|---:|---|
| 12 | 26 (160), 36 (64) |
| 20 | 58 (768) |
| 24 | 70 (384), 71 (512), 72 (512), 74 (2,688), 75 (512), 76 (256) |

In particular $76/24=19/6$ occurs on one support orbit. For the labels in the order
$111223,112132,112312,113221,221221,222112$, use

$$
64A=(-1+i,-1-i,-1-i,-1+i,-i,-i).
$$

I verified all 182 basis periods, the inverse-pairing charge, the diagonal charge and the full rank for this example. The larger cutoff concerns minimum charges of supports. The rank table only counts vectors still competitive under the matching test.

### Reproduction of the expanded search

[sharp_six.py](sharp_six.py) recompiles the source in a temporary directory, checks the lower-cutoff table, checks the displayed witness and verifies both ranks on every competitive vector. It runs as part of `python3 research/verify.py --full` at the repository root. The [low-charge check](charge_floor.py) runs in the same suite.

## A lower bound on charge for all support sizes

The support inequality is sharp. Let

$$
B(x,y)=(x-y)(x-iy)/\pi^3,\qquad
P(x)=B(x_1,x_2)B(x_3,x_4).
$$

On fourth roots, $B(x,y)=y^2 N_2(x/y)$ is integral. The nine monomials in $P$ have allowed exponents and all nine normalized coefficients $u_\alpha$ are units. Thus $Q=9$. This realizes the charge reported in [§4.2 of Becker et al.](https://arxiv.org/pdf/2407.16758#page=17).

To exclude $1\le Q\le8$, the minima by support size one through six are $16,16,12,16,20,12$. The first four can be recovered by minimizing the project's period cost over each list of orbit representatives. The five-term and six-term counts supply the other two. Only seven or eight terms remain. At seven terms there must be six or seven coordinates prime to $\pi$. At eight terms every coordinate on the support is a unit.

The necessary binary equations come from lower Newton coefficients. In one variable,

$$
x=1+\pi N_1,\qquad x^2=1+\pi^2 N_1+\pi^3 N_2.
$$

Let $c(a,b)$ be the exponent of $\pi$ multiplying $N_b$ in $x^a$ for $b\le a$. The three rows of $c$ are $(0),(0,1),(0,2,3)$. For a multi-index $\beta$ of degree below four with entries between zero and two, set

$$
d(\alpha,\beta)=\sum_j[c(\alpha_j,\alpha_j)-c(\alpha_j,\beta_j)]
\quad(\alpha\ge\beta),\qquad D_\beta=\max_{\alpha\ge\beta}d(\alpha,\beta).
$$

The coefficient of $N_\beta$ is $\sum_{\alpha\ge\beta}\pi^{-d(\alpha,\beta)}u_\alpha$. It is integral and $D_\beta>0$. Multiplying by $\pi^{D_\beta}$ and reducing modulo $\pi$ therefore gives

$$
\sum_{d(\alpha,\beta)=D_\beta}u_\alpha=0\pmod{\pi}.
$$

Since $\mathbb Z[i]/(\pi)=\mathbb F_2$, these equations depend only on the set of coordinates prime to $\pi$. The following standalone exact check packs each column into a binary integer. A sorted set of weight six, seven or eight splits into consecutive blocks of sizes $3+3$, $3+4$ or $4+4$. The columns sum to zero precisely when the two blocks have equal binary sums. There are no weight-six or weight-seven sets and exactly 75 weight-eight sets. On those 75 sets the test fixes a common unit and tries all $4^7$ phases. It multiplies the period by $\pi^6$, so the coefficient becomes $\pi^{t/2}u_\alpha$ and both components must vanish modulo eight. Even the ternary subgrid rejects every candidate. This proves the lower bound.

See [charge_floor.py](charge_floor.py) for the standalone implementation.

The test uses a few million small dictionary entries. Its binary equations are necessary conditions only. Final rejection uses the original periods, so no sufficiency assumption enters the proof.

## Scope and remaining risks

The minimum positive charge concerns the full specified $(2,1)$ period lattice at the fixed point. It does not classify all vectors of charge nine. An improvement on $17/5$ could still occur for seven to twenty-six terms with $9\le Q\le26$. The calculations leave unrestricted rank optimization, generic-point questions, higher-order lifting, and physical choices beyond the quoted orientifold equations open. The rerun shares the C++ enumeration and the earlier support search with the main work. The rank cross-check and the new low-charge parity test give additional evidence within that framework. A separate implementation of the entire support sieve would improve confidence.
