# Sharp tensor bound with mixed attachments

**L03/L04 theorem, pending independent review.** The sharp maximum is still **$T=193$** when the [section model](sections.md) is enlarged as follows. External entries may use sites of **any multiplicity**, including sites created by subdividing edges. A cluster can cross between the vertical and horizontal sectors. The rules below include the ordinary minimal clusters and the three extra frozen clusters of [Hamada–Jeon–Kim, (3.11)–(3.12)](https://arxiv.org/abs/2607.05496v1), with the specified gluing and anomaly assumptions. We prove a conditional implication. We do not prove that all quantum gravity spectra reduce to these inputs.

The [junction extension](junctions.md) covers additional orthogonal and symplectic factors with half-hypermultiplets, including charged three-way junctions.

## Numerical test

Keep the primitive positive null decompositions, adjunction and pairings of [the tree lemma](probe.md#the-tree-follows-from-the-charge-test), the gravitational inequality $29T\le273+Y_v+Y_h$ and the [two tables of weights](sections.md#model-and-statement). Use current in tenths. Besides those vertical types allow the following. Where the table specifies partners, those are **all** the neighbors other than $U$.

| Additional type in the code | $b$ | Reward | Current | Non-$U$ neighbors |
|---|---:|---:|---:|---|
| GR |3|9|28|none|
| B0, BR |3|11|35|zero or one $A^*$, respectively|
| C0, CR, CR2 |3|13|40|zero, one or two $A^*$, respectively|
| P2 |2|0|10|none|
| P3 |2|0|10|one Q2|
| Q2 |2|0|0|one P3|
| P7 |2|0|70|none|
| SO4 |4|28|80|none|

Here SO4 is a code for a square $-4$ vertex with current 80. The names do not specify a group of the same name. Partner counts on the original $A^*$ type now allow the additional three-curve types with positive demand as central vertices.

The multiset of external prices has sum at most 200. An entry may use any $U$ subject to that vertex's total budget of 80, or a dedicated site as follows.

| Price | 20 | 40 | 52 | 60 | 70 | 80 |
|---|---|---|---|---|---|---|
| Maximum reward | 11 | 28 | 52 | 78 | 133 | 248 |
| Dedicated site allowed | P2 or P3 | SO4 | none | P7 | none | none |

A dedicated site serves at most one entry and pays its indicated vertical current on neighboring $U$ vertices. It may be unused. It is enough that the three highest priced entries can be placed simultaneously in **each** support. A single price-80 entry is unrestricted in level. With two such entries, require mutually orthogonal charges of square $-12$ pairing once each with $f$ and nonnegatively with every support vertex, attached to their indicated $U$ sites. In the current interpretation this last level restriction is automatic. An $E_8$ at level two costs 155, leaving no room for another at level one.

## Why these weights suffice for the indicated clusters

Here is one sufficient set of physical inputs to the numerical test. Use the negative-charge configurations of [Hamada–Jeon–Kim, §3.3](https://arxiv.org/abs/2607.05496v1) with their minimal matter, the critical-string current bound (2.7)–(2.8) and the unpaired-string budget (3.13). More explicitly, after deleting unpaired $-1$ vertices, suppose the remaining components are the ordinary clusters in (3.11), chains of unpaired $-2$ vertices and the three configurations (3.12). Assume all vertical vertices are present in the decompositions and distinct generator pairings are nonnegative. Require the gravitational reward envelope stated above for any further sectors. The following check uses no completeness of a list of little string theories.

* A vertical central curve of square $-3$ keeps its cluster's entire reward even when arms go horizontal. Retain the full current at that curve and count only the vertical arms in the table. A vertical arm at a horizontal $-3$ becomes P2 or P3. In the latter case Q2 is the outer unpaired $-2$ of the $(3,2,2)$ configuration. A $-2$ left alone after its charged neighbor is removed can be treated as $M$. For a horizontal $-3$ use price 20 and reward at most eleven. The two-arm configuration has $V=27$ and $H_{\rm ch}=16$. The additional three-arm type in the relaxation can instead be counted at price 40 and reward 13 when horizontal, provided any required dedicated site is permitted. We do not need it for (3.11).
* A horizontal ordinary central curve of square $-4,-5,-6,-7,-8,-12$ has minimum current $40,52,60,70,70,80$, respectively, and the corresponding reward bound in the table. Use one external entry. Any positive-level charge must meet some vertex of each support because $f$ is its positive sum. For the indicated ordinary clusters such a meeting for the central curves in this bullet must be at a $U$. For the preceding bullet it can instead be at the indicated arm. At a $U$ we can discard all but one chosen contact per entry and charge only the level-one price, even for multiple intersections.
* The square $-1$ charge $\hat 1$ with $b_0\cdot\hat1=-1$ must be horizontal by the equality in the tree lemma. The isolated $SU(8)$ with a symmetric square has reward 27 and fits price 40. For $SU(16)_{\hat 1}$ coupled to $SU(8)_{-2}$ the **full** reward is 54. The two cannot both be horizontal because their minimum currents sum to 220. The $SU(8)$ therefore supplies P7 and we use price 60. The horizontal $SU(16)$ has current at least 150. In any other support a $U$ contact, if allowed, would more than cover the price.
* The $SO(16)_{-4},SU(8)_{-2}$ cluster has **full** reward 55. Its double edge prevents both endpoints being vertical by the tree lemma. If both are horizontal use two price-40 entries, with rewards 28 and 27. If only $SO(16)$ is horizontal, use price 60 and its vertical partner P7. If only $SU(8)$ is horizontal, use price 40 and the vertical SO4 site. The vertical reward 28 and external reward 27 add to 55. These counts use the [direct matter check](matter.md), avoiding the simple-row discrepancy.

Prices were rounded down in several cases. Unused external arms and uncharged generators can consume current without being needed for this upper bound. The rule for any sector omitted from the graph remains the **total** reward inequality. Arbitrary enhancements require a proof of that inequality or a separate reduction.

## Certificate

[attachments.cpp](attachments.cpp) uses [placements.hpp](placements.hpp) and [support.hpp](support.hpp). The [rank calculation](../l03/clusters.md) uses the same site recurrence with additional rank tests. For the extended table there are 166 endpoint states and 453 ways to split the resources of a new non-$U$ vertex among two edges and a branch list. The [base recurrence and its proof](sections.md#certificate-for-saturated-tree-recursions) still apply. There is one change affecting all three programs, for an edge, an intermediate vertex and a list of branches. Each program now also records the multiset of external entries it must place. All splits between two subprograms are tried. A newly created dedicated site can take one allowed entry before the split. A terminal $U$ can take all entries assigned to it within its current budget. At the original vertex the same possibilities are tried, including a $U$ original with a single neighbor. These operations cover each actual site exactly where it is introduced. In particular a $U$ at an internal node can now take an external entry.

As before, a full pass without improvement certifies all finite derivations. With $m_s$ the number of vertices minus one, the unrestricted vertical closure proves the sharp inequality
$$
45Y_s\le1237m_s.
$$
The ratio is attained with $m_s=90$ and reward $2474$ by eight $E_8$, seven $F_4$ and fourteen pairs. See, for example, [N8, catalog id 527](https://github.com/SungminJeon/SCFT-LST-SUGRA-bases/blob/6e42fe88fb9e6801e64cdb7c50b164e86fa44cb4/LST/data/TH090.tsv#L28). Thus a uniform bound of $26.5$ per independent direction would fail even though that rate controls many long chains.

The remainder follows the [score argument](sections.md#applying-the-scores) with these explicit checks.

1. If no vertical $E$ occurs, use $Y_s\le25.5m_s$ without price 80 and $Y_s\le25m_s$ with price 80. Both slopes contradict $T\ge194$ after adding the allowed external rewards.
2. For the 74 mixed prefixes with a vertical $E$, use the same five trial slopes. The minimum strict margin is $171/10$. The 192 complete price profiles include all lower-cost entries when bounding the total reward.
3. For one and two price-80 entries, the residue bounds in the table of [the section proof](sections.md#applying-the-scores) all survive, even before restricting the multiplicities of the two sites. Only a single spanning support at $m_s=203$ could remain. There are then exactly two price-80 entries, so their prescribed pairings force separation 24. The path calculation uses the enlarged vertical table. At residue 11 with a vertical $E$ it gives $2Y_s-53m_s\le-931$, excluding that case.

This gives $T\le193$. The [known equality example](sharp193.py) already satisfies the smaller model. The tensor number and the extremal example are known from [Kim–Vafa–Xu, §4](https://arxiv.org/abs/2411.19155v3). Our test concerns which additional explicit charge assumptions suffice.

## Reproduction and external data check

~~~sh
tmpdir=$(mktemp -d)
g++ -std=c++17 -O3 research/l04/attachments.cpp -o "$tmpdir/attachments"
"$tmpdir/attachments"
python3 research/l04/sharp193.py
~~~

As an independent comparison of inputs, [catalog_crosscheck.py](catalog_crosscheck.py) reads the [published TSV files and their format](https://github.com/SungminJeon/SCFT-LST-SUGRA-bases/tree/6e42fe88fb9e6801e64cdb7c50b164e86fa44cb4/LST). Pass the path to that checkout's LST/data directory. The check reconstructs the tree and weights, tests balance and adjunction, checks the vertical contact rules and compares the reward to the listed anomaly for every row. It passed all **12,762** supports, with 598,484 vertices. This comparison checks the vertical inputs in that dataset. It gives no completeness claim, independent proof audit or validation of all external attachments.
