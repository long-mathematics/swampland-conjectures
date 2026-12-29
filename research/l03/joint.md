# Combining the two rank bounds with one anomaly budget

**L03 conditional theorem, pending independent review.** Allow arbitrary numbers of [minimal cluster supports](clusters.md) and [enhanced classical supports](unpaired.md) in the same charge system, with the separation and contact assumptions below. Then
$$
\operatorname{rank}\mathfrak g\le480,\qquad
T+\operatorname{rank}\mathfrak g\le489 .
$$
The maxima are sharp. In fact if both kinds of support have positive rank, both inequalities are strict. Two different examples give the sharp total, as in [Kim–Vafa–Xu, §4](https://arxiv.org/abs/2411.19155v3). The point here is to control both contributions at once without granting either a second gravitational allowance.

## Combined test

Use the common lattice, tensions, null charge, positive decompositions and nonnegative intersection hypotheses of the two theorems. Use one gravitational inequality and one current bound of 20 on $f$. All ranks are semisimple. Retain supports with positive gauge rank, dropping empty ones and leaving their directions available in $T$. Each retained support belongs to just one of the two families. Use $n_s$ for its number of vertices minus one and set $t=T-1-\sum n_s\ge0$.

* The **minimal** family has the vertical types, rewards $Y_j$, horizontal prices and rank tests of the [minimal theorem](clusters.md#input-and-scope), with horizontal reward $Y_h$ from the price table. Use the actual assignment of the minimal clusters described there. In particular prices 80 come from $E_8$. With only these prices the bound $8e$ in that theorem applies to the minimal horizontal ranks unless a center has a missing arm. If there are horizontal minimal factors but no vertical minimal factors, there is at least one price.
* The **classical** family uses the rows and defining products of the [unpaired extension](unpaired.md), including the restriction on $M$ contacts. Write $D_s$ for the vertical anomaly cost counting all its horizontal products, $V_c$ for classical horizontal vector dimension and $H_c$ for matter charged only under horizontal classical factors.
* No hypermultiplet is charged under both families. All mixed-family contacts of horizontal gauge factors with vertical supports are at genuinely uncharged vertices. Require a $U$ contact on each minimal support for each horizontal classical factor. On a classical support each minimal price above 40 must have a $U$ contact. With both kinds of support present the first requirement can be dropped for classical doublet groups of level-one cost one. At each $U$ use the actual joint current bound of eight. Use the simultaneous placement assumptions of the [mixed model](../l04/attachments.md#numerical-test) on all minimal supports, with room for the required classical contacts. For the two $E_8$ sections keep the lattice conditions there.
* Prices and currents hereafter are in tenths. In addition to the level-one prices $52,60,70,80$, the corresponding costs at level at least two are at least $94,111,133,155$. These follow from $10l\dim\mathfrak g/(l+h^\vee)$ for $F_4,E_6,E_7,E_8$. The frozen cases assigned price 60 have at least this cost as well. Total horizontal rank is at most 20.

With $W=Y_h+V_c-H_c$, the single budget is
$$
\sum_{\rm classical}(D_s+29n_s)+\sum_{\rm minimal}(29n_j-Y_j)+29t\ \le\ 244+W. \tag{1}
$$
The separation assumption permits this addition with the stated matter counts. Apply the original theorem of the relevant family if the other family is completely absent.

## Both families have vertical rank

By the contact rule each classical factor with positive level has level-one cost at most 80. Charge its full vector dimension to the upper bound on $W$. For use in the minimal recurrence give it a label by rounding its level-one cost down to the largest of $20,40,52,60,70,80$ that fits, or zero if none fits. Each nonzero label fits simultaneously at a $U$. Allowing the recurrence to place it on a dedicated site as well is a relaxation.

Keep the three largest nonzero labels of the combined multiset of classical labels and minimal prices, or fewer if there are fewer. Call the resulting prefix $p$. Record separately the number $m$ of **minimal** prices above 40. No such price can fit at a $U$ next to an orthogonal group since that already costs at least 40. Inspection of the [classical shapes](README.md#deriving-the-trees) gives the following rules.

* With $m\ge1$ each classical support is $C_j$, $A_j$ or $L_0$. With $m\ge2$ it is $C_j$ and $m=2$, since two large prices cannot use the same $U$.
* For $A_j$ or $L_0$ the sole possible $U$ has multiplicity two. The level-two cost above applies to the large price. There is no room for another large price at that site. The current knapsack then gives $W\le284$.

[The allocation code](joint.py) uses capacity 200, charging the minimal prices and the classical costs rounded down to tenths. It takes all additions, recording the largest reward plus vector dimension for each used capacity, prefix and $m$. It gives 184 pairs $(p,m)$ and $W\le524$. The [minimal recurrence](../l04/attachments.md#certificate) gives $45Y_j\le1237n_j$ and the classical theorem gives $D_s+29n_s\ge15n_s$. Thus $\sum_{\rm classical}n_s\le51$.

Select a classical support $s$ of smallest slope $\beta_s$ in the [energy inequality (4)](README.md#energy-inequality). For a rational rate $a>0$ use the score on a minimal support
$$
 K_j(a)=Y_j+aR_j-(29-a)n_j .
$$
Here $R_j$ is the vertical rank estimate. The [integer closure](joint.cpp) uses $100a=60,65,75,85,100$ with a vertical $E$ present globally, and $100a=100,140$ with none. In the former case mark $E$ and in the latter mark positive vertical rank and exclude $E$. For each prefix use only rates where all scores are nonpositive. At least one marked support exists, so the maximum marked score $Z$ bounds the **sum** of minimal scores. With $\alpha=\min(a,\beta_s)$ this is still true at rate $\alpha$ by monotonicity.

If either target is reached, $W$ must satisfy
$$
 W\ \ge\ \alpha\big(\min(460,468-n_s)-1\big)
             +c_s+\beta_s-244-Z. \tag{2}
$$
Indeed the required vertical rank is at least 460 or at least $468-\sum n_j-t$, summing over both families. Each minimal cost in (1) is at least $\alpha(R_j+n_j)-K_j(a)$. Each other classical support costs at least $\alpha(R_j+n_j)$ since $c_j\ge\beta_j n_j$. At the selected one keep $c_s$ and use the extra $(\beta_s-\alpha)R_s\ge\beta_s-\alpha$, since it has positive rank. Also $29t\ge\alpha t$. This gives (2).

For $p=(80)$ or $(80,80)$ with $m>0$, at least one actual $E_8$ must be served. Its $U$ cannot touch any charged vertex. This excludes $C_0,L_0$ and, with $m=2$, also $C_1$. With $p=(80)$ and $m=1$ on $C_1$ we have an empty endpoint, an empty middle and a charged opposite endpoint. The latter has $D_s-\alpha(R_s-1)\ge17$, since its defining dimension $x\ge2$, its cost is at least $x(x+15)/2$, and the smallest choice is symplectic of rank one. For $x\ge3$ use $\alpha\le1.4$ and $R_s\le x$. Thus $D_s+29n_s-\alpha(R_s-1)\ge75$, allowing an extra 18 in (2) since $c_s+\beta_s=207/4+5$.

The verifier takes the best applicable rate for each case. There are 22,254 comparisons with a vertical $E$ and the same number without. In the first case the minimum excess of the required lower bound over the allowed $W$ is $33/20$. In the second it is $4073/52$. This proves strictness when both kinds of vertical support occur.

## Only minimal supports

With all classical factors horizontal use the [classical matter payments](../l04/classical.md#from-matter-costs-to-sites). Each head without a $Z$ contributes a price 40. A path with horizontal head and horizontal $Z$ contributes two prices 40. The remaining positive or $Z$ rows need no price. There is no three-head symplectic junction here. Its three horizontal orthogonal neighbors would each have dimension at least 16 by the [junction constraints](../l04/junctions.md#what-the-null-charge-forces-near-a-junction), exceeding the current bound. All charged classical contacts into the minimal supports are at $U$, so the prices fit there. Consequently the tensor theorem and all ordinary cases of the minimal rank theorem apply to the merged prices. They use only the combined horizontal rank estimate 20.

The exception is when the prices are only $e$ copies of 80 and there are classical factors left without prices. Keep one actual classical contact on $U$ per support with current at least 10. The verifier uses the tag 10, which only $U$ can serve, in addition to the prices. At $a=1$ with vertical $E$, or $a=1.4$ with no vertical $E$ and marking positive rank, it finds $K_j(a)\le0$ and
$$
 Z<468a-(244+248e).
$$
Thus the sum of vertical ranks and $T-1$ is below 468 by (1), using the classical payments in place of $V_c-H_c$. This gives the total bound. It gives the rank bound when $T\ge9$. For $T\le8$ there are at most $2(T-1)$ vertical vertices of rank at most eight apiece. If neither family has any vertical support, the same price payments give $29T\le273+524$ and rank at most 20.

## Only classical supports

Use (1) without the minimal sum. The crude upper bound $W\le780$ still holds by current since all minimal rewards per current unit are at most 31. Thus the [unpaired argument](unpaired.md#costs-without-a-sign-assumption-at-empty-sites) works through $n_s=68$ and requires $W>287$ at either target.

### At least one minimal price above 40

The site test already used in the joint case shows that all shapes are $C_j$, since $A_j$ or $L_0$ would give $W\le284$. Now the selected term $G_s$ of the [unpaired inequality (6)](unpaired.md#costs-without-a-sign-assumption-at-empty-sites) exceeds 482 on every $C_j$. With no price 80 the full dimension knapsack gives $W\le458$ after reserving the large price. With exactly one price 80 and no classical $SO(q)$ of $q\ge23$ it gives $W\le482$. The only larger possible orthogonal dimensions are 23 and 24, both necessarily level one. At the symplectic contact keep the first leaf cut with $h=23/2$ in [inequality (7)](unpaired.md#what-can-pay-for-the-other-shapes). This raises the required bound above 524.

With two prices 80 the two endpoints of every chain are empty, as are their neighbors. Only internal $Z$ rows can be charged. Put $N=T-1$. Each retained chain has $k_s=n_s-3\ge1$ inner sites after the four zeros. Its classical quadratic cost dominates half the Dirichlet energy with diagonal 2 and off-diagonal $-1$ on these sites. For that matrix $A_k$, solving $A_k v=\mathbf1$ gives $v_i=i(k+1-i)/2$ and
$$
 e(k)=\mathbf1^T A_k^{-1}\mathbf1=k(k+1)(k+2)/12.
$$
By Cauchy–Schwarz and superadditivity, $\sum D_s\ge(\sum R_s)^2/(2e(N-3))$. Here $4\le N\le51$ by (1) and $W\le524$. At either target one would need
$$
 29N+\frac{\min(460,468-N)^2}{2e(N-3)}\le244+524 .
$$
The exact check excludes every integer in the interval.

### All minimal prices at most 40

Assume there is at least one such price. For a selected D or E shape all horizontal minimal factors must meet $U$ since no other empty site exists and there is no cross-family sharing. Their actual level-one costs fit in the residual 16 argument of the [unpaired theorem](unpaired.md#selected-d-or-e), so the horizontal rank still costs at most 16. Add the two items of doubled cost and reward $(4,11),(8,28)$ to the horizontal calculation. The largest orthogonal dimension $J\ge24$, if present, is at most 28 since a minimal price uses at least two rank-budget units. All these comparisons are strict.

On the other shapes condition on the largest classical vector dimension, reserve one minimal price and allow both minimal items among the others. Without a classical horizontal factor the small prices alone cannot give $W>287$. The [current calculation and contact estimates](unpaired.md#what-can-pay-for-the-other-shapes) now leave only $SU(17),SU(18),SU(19)$ or $SO(q)$ with $18\le q\le36$, each at level one. All cut comparisons still pass. In the last direct orthogonal estimate for $q=36$ allow 11, instead of eight, for all remaining horizontal contributions. The resulting lower bound on $D_s-W$ is $2495/8>273$.

## Checks and limitations

~~~sh
set -e
tmpdir=$(mktemp -d)
g++ -std=c++17 -O3 research/l03/joint.cpp -o "$tmpdir/joint"
"$tmpdir/joint" > "$tmpdir/scores"
python3 research/l03/joint.py < "$tmpdir/scores"
~~~

The [C++ recurrence](joint.cpp) and [rational comparisons](joint.py) supplement the tests in the two component proofs. The proof does not cover arbitrary gauge enhancements on a single exceptional tree, matter shared between the two families, or unrestricted contacts at uncharged $-2$ sites. It does not deduce its string hypotheses from anomaly cancellation.
