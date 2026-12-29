# Tensor cap with orthogonal–symplectic enhancements

**Conditional theorem for L03/L04, pending independent audit.** The sharp maximum remains **$T=193$** on adjoining the following sectors to the [mixed-attachment model](attachments.md). If a trivalent symplectic factor occurs then **$T\le179$**. This addresses one case where the original minimal reward and current assignment need not apply. We impose no common spatial form or Weierstrass geometry.

The [classical enhancement theorem](classical.md) extends this to arbitrary multiplicities of the stated defining bifundamentals and includes interacting unitary factors.

## Added hypotheses

* Keep the primitive null, positive decompositions, nonnegative generator pairings and local rules in the mixed model. Add any number of [isolated orthogonal–symplectic matter sectors](branching.md#local-hypotheses) with exactly those charges, simple incidences and nonnegative slots. Each added gauge charge has nonnegative integral level on $f$. Every level-zero gauge charge is present in a support. Every pair of distinct generators, including horizontal charges against support vertices, has nonnegative integral pairing. Here and below distinct gauge factors in these sectors have distinct charges.
* A vertical symplectic row has the position of a $U$ with its actual charge and incidences. It can meet uncharged vertices. Among gauge rows its only contacts are its specified orthogonal factors. We impose **no** unpaired-string budget on this charged symplectic row. An orthogonal row can meet its specified symplectic factors and unpaired $U$ vertices, with no other vertical neighbors. These incidence restrictions also apply to contacts across the horizontal and vertical sectors. All preexisting external entries retain their site rules. Require that they can be assigned along their actual contacts, counting all budgets simultaneously.
* Use the true current costs
$$
c_p(k,l)=\frac{l k(2k+1)}{l+k+1},\qquad
c_s(n,l)=\frac{l n(n-1)}{2(l+n-2)}
$$
at level $l$. On $f$ the new costs plus the preexisting prices divided by ten total at most 20. On each genuinely unpaired $U$ charge the new costs at its intersection levels against the added factors plus the existing charges total at most eight. These follow the normalizations of [Hamada–Jeon–Kim, (2.7)–(2.8), (3.13)](https://arxiv.org/abs/2607.05496v1). We assume these budgets and do not infer that a charged $-1$ generator can be Higgsed.
* Impose $29T\le273+Y_{\rm old}-\Delta$ where $Y_{\rm old}$ counts only the preexisting sectors and $\Delta$ counts the added sectors by dimensions. No estimate about double counting bifundamentals is needed for the new sectors.

## When no junction occurs

If every symplectic degree is at most two, [the matter identity](branching.md#local-hypotheses) gives $-\Delta\le28s$ for $s$ orthogonal rows. For scoring only, keep all vertical symplectic vertices as $U$, ignore horizontal symplectic factors and use $D_4$ for vertical orthogonal factors. Use price 40 and reward 28 for each horizontal orthogonal factor. Each such factor must meet some vertex in every support by positivity of the decomposition. These contacts are on $U$ sites after the relabeling. At an originally unpaired vertex these prices and the vertical currents can only decrease the bill. At a relabeled symplectic vertex the total is at most $2\cdot40$. Ignoring horizontal factors with zero assigned reward is allowed. Thus the [mixed-attachment certificate](attachments.md#certificate) applies. Equality already occurs in the [original example](sharp193.py).

## What the null charge forces near a junction

Write $p$ for a trivalent symplectic vertex of rank $a$. By [equation (2)](branching.md#an-exact-replacement-rule) we have $a\ge8$, and each neighbor has dimension $n\ge a+8\ge16$. The currents increase in rank and level, and $c_s(n,1)=n/2$.

1. If $p$ is horizontal, $c_p(8,1)=68/5$, $c_p(12,1)>20$ and $c_p(8,2)>20$. Thus $a\le11$ and its level is one. No neighboring orthogonal factor can be horizontal. The three vertical neighbors lie in **three distinct supports**, since in one support two contacts would already give level two.
2. If $p$ is vertical, it has degree at most two within its support by the [tree lemma](probe.md#the-tree-follows-from-the-charge-test). Every vertical neighbor belongs to that support. Thus one or two of its orthogonal neighbors are horizontal, since three would cost at least 24. With two horizontal neighbors their currents sum to at least $a+8$, so $a\le12$. With one horizontal neighbor the two vertical neighbors force the multiplicity of $p$ to be at least two by balance. The horizontal neighbor therefore has level at least two, of current at least $n-1$, forcing $n\le21$ and $a\le13$.

Any other symplectic factor of rank $b$ meeting one of these three orthogonal factors satisfies $a\ge8+b$ by (2). If its degree were at least two, its own slots would give $4b+16\ge(a+b+8)+(b+8)$, so $a\ge16$. Hence all these other symplectic factors are **leaves**. This describes the entire connected component. In particular distinct junctions would have disjoint charges, impossible since each uses at least $68/5$ of the total 20. In this one component the algebraic replacement turns every leaf into a degree-two vertex. It gives $-\Delta\le28(3+1)=112$ with no other correction.

## Scoring the exceptional component

Retain the original vertices. Give each of the three orthogonal charges 28 and put the additional 28 into the external reward. Continue to relabel all vertical symplectic vertices $U$ and score each vertical orthogonal vertex at $D_4$. The possible two vertical neighbors of the junction use at most $2\cdot40$ there after dropping its horizontal contacts. All other added components use the preceding nonbranching argument.

For clarity, let $Y_h$ include the additional 28, the horizontal orthogonal rewards and all other external rewards. For $m_s$ the number of vertices minus one, set $m=\sum_s m_s$ and $t=T-1-m\ge0$. A bound $2Y_s-rm_s\le C_s$ on each vertical support gives
$$
(58-r)(T-1)\le488+2Y_h+\sum_s C_s
$$
by gravity, dropping the nonnegative $rt$ on the left. The [junctions function in the certificate](attachments.cpp) verifies the following maxima by the same saturated recurrence as for mixed attachments. The listed prices are only site tests, so a test does not itself add any reward. A support with extra obligations can drop them for a weaker test.

| $r$ | Prices to place in this support | Upper bound on $2Y_s-rm_s$ |
|---:|---|---:|
| 53 | none | 178 |
| 53 | 80 | 0 |
| 55 | none | 0 |
| 55 | 40 | $-38$ |
| 55 | 40 and one of 20, 40, 52, 60 | $-55$ |

**Vertical junction.** With one horizontal neighbor the cost is at least 15, leaving at most five. Other external entries contribute at most 28. With two the cost is at least 16, leaving at most four, again worth at most 28. Thus $Y_h\le112$. In every support except the one with the junction, choose a contact with a fixed one of these horizontal neighbors. If it touches a true $U$, the cost of at least eight leaves the entire site available for the test price 80 after dropping this contact. If it touches a symplectic vertex there, the latter is a leaf in the gauge graph with no other gauge obligations. It too permits the price 80. Use $r=53$ and leave the junction support unrestricted. We obtain
$$
5(T-1)\le488+224+178=890.
$$

**Horizontal junction.** At most $20-68/5=32/5$ units remain, so the other external prices sum to at most 64 in tenths. Their total reward is at most 78. Use $r=55$. Each of the three distinguished supports has a vertical orthogonal neighbor of dimension at least 16. Relabel that vertex as the dedicated SO4 site of [the extended table](attachments.md#numerical-test), with current 80 and reward 28. Indeed, every neighboring original $U$ saw at least that current, and every neighboring symplectic vertex was a leaf in the gauge graph. The site can therefore carry the test label 40. The test uses the enlarged current exactly where required. Other external entries cannot use this dedicated site, since their charges are outside the component. Their usual placements survive.

If there are no other reward entries, $Y_h\le28$ and $3(T-1)\le488+56-3\cdot38=430$. Otherwise place one such entry in each distinguished support in addition to the label 40. Its price is among those of the last table row. With $Y_h\le106$ we get $3(T-1)\le488+212-3\cdot55=535$. Both cases give $T\le179$.

This proves the claim under the stated assumptions. It does not treat higher edge multiplicities, additional charged representations in the enhanced sector or unrestricted gluings. The [integral example at $T=13$](branching.md#a-charge-example-surviving-the-current-tests) shows why the charged junction case cannot simply be dropped from these numerical tests. Run [branching.py](branching.py) and use the [mixed verifier commands](attachments.md#reproduction-and-external-data-check) for the arithmetic and recurrence checks.
