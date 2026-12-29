# Sharp rank 296 for the minimal cluster model

**L03 conditional theorem, independent audit pending.** In the mixed minimal cluster model below the following three maxima are simultaneous.
$$
T\le193,\qquad \operatorname{rank}\mathfrak g\le296,\qquad
T+\operatorname{rank}\mathfrak g\le489 .
$$
The [integral example](../l04/sharp193.py) has 17 $E_8$, 16 $F_4$ and 32 $G_2$–$SU(2)$ pairs, so its rank is $17\cdot8+16\cdot4+32\cdot3=296$. The example and the total 489 are known from [Kim–Vafa–Xu, §4](https://arxiv.org/abs/2411.19155v3). Here we bound rank separately, including all mixtures of supports in the model. The [classical enhancement problem](unpaired.md) has a different rank maximum, 480. This proof does not assume a bound on the size of a little string theory from a classification.

## Input and scope

Take the [mixed-attachment theorem](../l04/attachments.md#numerical-test) as stated, including its vertical and horizontal tables, positive null decompositions, budgets and section hypotheses. In particular use its original rewards, without the extra allowance for higher products. That theorem gives $T\le193$. Add the following **rank** tests. Use the indicated vertical ranks, or upper bounds on them, with the sum of horizontal ranks at most 20.

| Type in the two tables | Rank |
|---|---:|
| $U,M$, Q2 |0|
| $A,A^*$, P2, P3 |1|
| $S,G$, GR |2|
| $B$, B0, BR |3|
| $C$, C0, CR, CR2 |4|
| $D_4,F$ |4|
| $D_6$ |6|
| $D_7,D_8$, P7 |7|
| $E$, SO4 |8|

If the entire external price multiset consists of $e=1$ or $2$ entries of price 80, use horizontal rank at most $8e$ **unless** at least one vertical center has a missing arm. In this exception use the full bound of 20. The allowed centers for the exception are GR, B0, BR, C0, CR and CR2. No condition on the positions of the other arm contacts is needed.

These tests have the following interpretation for the minimal clusters of [Hamada–Jeon–Kim (3.11) and (3.12)](https://arxiv.org/abs/2607.05496v1), under the hypotheses and placement rules of the mixed-attachment theorem. The ordinary centers of square $-3$ in that list carry $SU(3)$, $G_2$ or $\mathfrak{so}(7)$, according to the number of arms. Each charged arm carries rank one. A frozen vertical $SU(8)$ or $SO(16)$ gives P7 or SO4. Each horizontal center and each frozen cluster with a horizontal factor produces a price in the [placement argument](../l04/attachments.md#why-these-weights-suffice-for-the-indicated-clusters). Thus with only prices 80 a horizontal factor other than an $E_8$ can only be an arm of a vertical center, if there are no additional sectors. The actual current bounds the horizontal rank. We also allow the indicated three-arm types with the rank and price tests above.

## Scores for arbitrary finite supports

Let $n_s$ be the number of vertices minus one in support $s$, $R_s$ its tabulated rank and $Y_s$ its reward. Write $n,R,Y$ for totals over supports. For the horizontal reward bound $y$, gravity and the tree lemma give
$$
 n\le T-1\le192,\qquad 29n\le244+y+Y.
$$
A violation would require $R\ge277$. It suffices to bound
$$
 K_s=dY_s+aR_s-29d n_s
$$
from above, since then $\sum K_s\ge277a-(244+y)d$.

[clusters.cpp](clusters.cpp) uses the [finite closure recurrence](../l04/sections.md#certificate-for-saturated-tree-recursions) with [mixed placements](../l04/placements.hpp). At vertex creation add $d$ times reward and $a$ times rank, and subtract $29d$ except at the original vertex. Every $U$ has zero rank and reward. Track a bit for the presence of $E$ in the support. The maximum for bit zero is $x$ and for bit one is $z$, with an empty class having value $-\infty$. For each complete horizontal price profile use only its largest three prices for placement, or all if fewer. Use the maximum full reward $y$ among profiles with that prefix.

* With a vertical $E$ somewhere, require $x,z\le0$ and use $\sum K_s\le z$.
* Without any vertical $E$, require $x\le0$ and use zero, or $x$ when at least one support is required. In a further trial omit the $E$ type entirely and mark a vertex of positive rank instead. In that calculation $x,z\le0$ and $\sum K_s\le z$ suffice, since $R\ge277$ would require at least one such vertex.

The exact trials have $d=600$, $a\in\{600,650,750,767,1000,1200,1250\}$. Omit the $E$ type in the last two trials and use the rank bit only in the last. The closure is verified by a pass with no improvements. All scores and the tests for strict inequalities are integers. There are 192 profiles and 76 prefixes. Without vertical $E$ all pass. With vertical $E$ all except $(80)$ and $(80,80)$ pass. The minimum strict margins in the two calculations are $9000/600$ and $178/600$ respectively. For example at prefix $(20,20,20)$ we allow reward 110. With $a=767$ the required score is at least 59 but a support containing $E$ has score at most $-119$.

## The two special profiles

Assume there is a vertical $E$. With $e$ external entries of price 80 and no other prices use
$$
 S_s=2Y_s+6R_s-62n_s,\qquad
 6R\le 2(244+248e)+4\cdot192+\sum_s S_s .
$$
The constant term on the right is 1752 or 2248. The same recurrence now subtracts 62 per nonoriginal vertex and records $R_s$ modulo 18 by addition. The modulus is motivated by one $E_8$, one $F_4$ and two pairs adding rank 18 in the extremal chain. No assumption of such a decomposition enters the bounds.

| $e$ | $E$ in support | Upper bound | Better bound with residue condition |
|---:|---|---:|---|
| 1 or 2 | no | $-62$ | $-180$ unless $R_s\equiv0$ |
| 1 | yes | $0$ | $-114$ unless $R_s\equiv0$ |
| 2 | yes | $-482$ | $-782$ unless $R_s\equiv10$ |

For the missing-arm exception, require a single distinguished center on **one** support. In the site calculation use a tag 81 that can only be served at one of the six indicated types. It exceeds every $U$ budget and is excluded from the external price and reward sums. With one external $E$ the marked support has score at most $-286$ without vertical $E$, or $-114$ with it. With two external $E$ the respective maxima are $-510,-868$. Thus the sum is at most $-114$ or $\max(-510-482,-868)=-868$, respectively. Both exclude $R\ge277$.

Otherwise the horizontal rank is at most $8e$. For $e=1$ a violation requires $R\ge289$, so $\sum S_s\ge-18$. This forces $R\equiv0\bmod18$ but $R\le292$, impossible. For $e=2$ a violation requires $R\ge281$, so $\sum S_s\ge-562$. There must be just one support containing $E$, with residue 10, and all others have residue zero. Thus $R\equiv10\bmod18$ but $281\le R\le294$, again impossible. The code also takes the closure of the residue bounds under adding arbitrary further supports. This proves the rank claim.

## Reproduction and scope checks

~~~sh
tmpdir=$(mktemp -d)
g++ -std=c++17 -O3 research/l04/attachments.cpp -o "$tmpdir/tensor"
"$tmpdir/tensor"
g++ -std=c++17 -O3 research/l03/clusters.cpp -o "$tmpdir/rank"
"$tmpdir/rank"
python3 research/l04/sharp193.py
~~~

The optional [rank data check](rank_data.py) parses the gauge algebra column of the [published LST tables at the pinned revision](https://github.com/SungminJeon/SCFT-LST-SUGRA-bases/tree/6e42fe88fb9e6801e64cdb7c50b164e86fa44cb4/LST/data) and compares its rank to the one computed from each tree. Run it with the path to the LST/data directory as argument. All 12,762 match, including 7,008 with a vertical $E$. The largest $R_s+n_s$ in that dataset is 472 on N15, id 1676. The comparison does not certify the scope of the local rules or the proof.

Extending this result to arbitrary enhancements requires joint estimates for their larger ranks and the change in matter contribution. Neither this theorem nor the classical calculation establishes the general reduction from quantum gravity.
