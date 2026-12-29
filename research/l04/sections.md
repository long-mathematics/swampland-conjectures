# The 193 cap in a local model with external sections

**L04, conditional result.** In the charge model below the exact maximum is **$T=193$**. This recovers a known number for an explicit system of local rules. The upper proof does not import any bound on tree size, the SCFT or LST lists, or any lens-space linear program. It uses the gravitational inequality, positive null decompositions, a short table of allowed incidences and an attachment hypothesis. The result and code need independent review.

The [mixed-attachment extension](attachments.md) removes the restriction to multiplicity-one sites and treats clusters split between sectors.

[Kim–Vafa–Xu, §4.1](https://arxiv.org/abs/2411.19155v3) give 193 in a broader physical program and describe the maximizing spectrum. [Hamada–Jeon–Kim, §3 and Appendix B](https://arxiv.org/abs/2607.05496v1) discuss gluing, including external generators beyond the section case. We do **not** deduce that every physical theory obeys the specific local model here. The [weaker decomposition test](probe.md) covers more general attachments with a much larger conditional cap.

## Model and statement

Take the positive null decomposition hypotheses of [the tree lemma](probe.md#the-tree-follows-from-the-charge-test). Explicitly, the lattice has signature $(1,T)$, $f$ is primitive null, $b_0\cdot f=2$, and supports are positive integral decompositions of $f$ into distinct charges $C_i$ of square $-b_i<0$ in $f^\perp$, with $b_0\cdot C_i\le2-b_i$. Use nonnegative pairings between distinct decomposing charges and a common positive tension functional. Distinct supports are orthogonal off their common null line. Write $m_s=k_s-1$ for the cost of a support on $k_s$ vertices. Then $\sum_s m_s\le T-1$, with strict inequality allowed.

The following table defines the vertical model. Numbers for current are in tenths. A reward $y$ is the contribution allowed on the negative side of the anomaly estimate. Each row specifies a vertex, including its required partner count. The whole reward for a cluster belongs to its central vertex.

| Type | $b$ | Reward | Current | Required partners |
|---|---:|---:|---:|---|
| $U$ |1|0|0|none|
| $M$ |2|0|0|none|
| $A$ |2|0|10|one $G$|
| $A^*$ |2|0|10|one $B$ or $C$|
| $S$ |3|8|20|none|
| $G$ |3|9|28|one $A$|
| $B$ |3|11|35|two $A^*$|
| $C$ |3|13|40|three $A^*$|
| $D_4$ |4|28|40|none|
| $F$ |5|52|52|none|
| $D_6$ |6|78|60|none|
| $D_7$ |7|105|70|none|
| $D_8$ |8|133|70|none|
| $E$ |12|248|80|none|

Besides the required partner edges, allow $M$–$M$, $M$–$A$ and all edges involving $U$, subject at each $U$ to a total neighboring current of at most 80 including external attachments. In particular an $A^*$ arm cannot continue into $M$. This distinction matters. For ordinary geometric clusters compare [Morrison–Taylor, §3 and Table 2](https://arxiv.org/abs/1201.1943v3). The extra $C$ type and the reward convention are motivated by [Hamada–Loges, Table 2](https://arxiv.org/abs/2507.20949v1). The displayed rules are assumptions, including for any enhancements one wishes to count this way.

An external entry has one of the following costs, with reward bounded by the second row.

| Current | 20 | 40 | 52 | 60 | 70 | 80 |
|---|---:|---:|---:|---:|---:|---:|
| Maximum reward |11|28|52|78|133|248|

The total cost is at most 200. In each support each entry must fit on a multiplicity-one $U$ and use its stated current there. In fact requiring this for just the three most expensive entries suffices. Multiple entries may share a site within its budget. An entry of cost 80 represents a section charge $H$ of square $-12$, with $H\cdot f=1$, meeting its indicated site once and no other component. Two such sections are mutually orthogonal. There is no corresponding square requirement in this relaxation for the cheaper entries.

Let $Y_v$ and $Y_h$ be the vertical and external rewards. Impose
$$
29T\le273+Y_v+Y_h .
$$
The reward envelope includes the usual loss of nine for a $G_2$–$SU(2)$ pair and allows up to eleven at the lowest external price. Incidences between vertical and external gauge clusters, higher levels, or charge types missing from the table require their own justification before applying this test.

## Certificate for saturated tree recursions

The tree lemma shows that every support is obtained from a single $b=0$ vertex by smooth births and node subdivisions. Each birth starts at $b=1$, spending one hit on each parent. A smooth child inherits its parent's multiplicity, while a node child takes the sum. The original has multiplicity one. These facts follow by reversing the balance equations in the lemma.

For integers $r,d>0$, maximize the score $dY_v-rm_s$ of a support. For a partial tree count a vertex only on its creation, with the original vertex paying no cost. Record a bit for whether the part contains an $E$, and optionally the number of new vertices modulo 12. Combine by adding the scores and residues, taking the logical OR of the bits and retaining the maximum for each state. The [C++17 verifier](sections.cpp) implements these rules.

An endpoint state specifies type other than $U$, exact hits used, and number of required partner incidences supplied. Hits range from zero to $b$, partner count from zero to the row's demand. This gives 103 states. Each vertex other than $U$ created by a subdivision splits its $b-1$ remaining hits and partner demand among the left edge, right edge and smooth branches. There are 329 such splits in all.

* An edge program omits endpoint weights. It either retains an allowed edge, inserts a terminal $U$ subject to the endpoint current sum, or creates an intermediate vertex and uses one of the splits. Both kinds of insertion cost one hit at each endpoint. For the last kind, join two edge programs and a branch list at the middle vertex, adding its weight once.
* A branch list is empty with zero hits and degree. Otherwise a smooth birth uses a hit, followed by the program on the new edge and the branch lists at the two ends. Only the old end can have other previously created edges. For a new $U$ there can be no later hit on it. It is then a terminal leaf. A $U$ born at a node is also terminal and has two neighbors.
* At an original vertex use $b$ hits and exactly its partner demand. An original $U$ has one hit, leaving its only child still adjacent. The case of two $U$ vertices is included.
* The interior of a subdivided edge has multiplicities at least two, including any descendants in branches starting there. For multiplicity-one attachments label the at most three external entries. In a branch list carrying a nonempty set of labels, distinguish the branch carrying the first label. Distribute the others between this branch and the remaining list. Pass the assigned subset down through smooth children until reaching a $U$ leaf whose available current covers it. Also allow a subset to be served at an original $U$.

The programs at intersecting subtrees are combined only through endpoint resources. Chronological interleavings in a genuine history give such a partition, since two distinct directions can never coalesce. Starting from terminal programs, the verifier increases the tables until an entire pass leaves them unchanged. This is an upper certificate by induction on the length of any finite history, including histories much longer than the number of passes. The iteration guard aborts the check on nonconvergence. It never accepts a truncated table. For the two calculations excluding $E$ the code removes that type before taking the closure.

## Applying the scores

Put $m=\sum m_s$, $t=T-1-m\ge0$. The anomaly condition reads
$$
29m+29t\le244+Y_v+Y_h .
$$
Suppose $T\ge194$, so $m+t\ge193$.

**No vertical $E$.** The certificate gives $Y_v\le25.1m$ in all cases and $Y_v\le25m$ with any 80 entry. The external maxima are small enough for a contradiction in both cases. In particular with an 80 entry $Y_h\le524$ and $4\cdot193>244+524$.

**A vertical $E$ and a mixed external profile.** The verifier enumerates all 192 multisets of external prices of total at most 200, including the empty one. For each of the 76 prefixes of length at most three in decreasing order it keeps the largest possible full reward $Y_h^*$. For each prefix except $(80)$ and $(80,80)$, a slope
$$
R\in\{26.5,26.8,27.1,27.3,27.5\}
$$
works as follows. A support without $E$ has $Y_s-Rm_s\le0$, and one with $E$ has $Y_s-Rm_s\le C\le0$. If the latter table is empty there is no such support. Otherwise
$$
193(29-R)>244+Y_h^*+C .
$$
All 74 checks are done with integers in tenths. The smallest margin is $17.1$. Summing over supports incurs $C$ at least once, contradicting the anomaly condition.

**The two remaining profiles.** Set $S_s=2Y_s-53m_s$, and $S=\sum S_s$. Then
$$
5m+58t\le488+2Y_h+S .
$$
The residue checks in the verifier give these upper bounds.

| External | Support | Residue of $m_s$ modulo 12 | Bound on $S_s$ |
|---|---|---|---:|
| one 80 | no $E$ | all | $-53$ |
| one 80 | with $E$ | 0 / other | $0$ / $-53$ |
| two 80 | no $E$ | 1 / other | $-53$ / $-106$ |
| two 80 | with $E$ | 11 / 0 / other | $-443$ / $-496$ / $-549$ |

With one 80 the inequality requires $S\ge-19+53t$. Thus $t=0$, $193\le m\le196$ and every support has residue zero, impossible.

With two 80 entries, $S\ge-515+53t$. There must be precisely one support containing $E$ and at most one without it. If another exists, the only possible residues are 11 and 1, with $S\le-496$, implying $t=0$ and $193\le m\le196$, again impossible. For a single support of residue zero the same interval is impossible. Thus there is a single support of residue 11, $S\le-443$, and $t\le1$. If $t=1$, $192\le m\le195$, impossible. For $t=0$, $193\le m\le207$ leaves only **$m=203$**.

## The lattice rules out the last case

Here the support spans $f^\perp/\mathbb R f$. Its two distinct section sites $a,b$ must have separation
$$
\sum_{ij\text{ on the path from }a\text{ to }b}\frac{1}{m_i m_j}=24 ,
$$
where $m_i$ now denotes a vertex multiplicity. Indeed, write $H_1-H_2$ modulo $f$ in the scaled basis $m_i C_i$. Its negative Gram is the tree Laplacian with edge conductances $m_i m_j$. The prescribed pairings are $+1,-1$ at the two sites and zero elsewhere, up to overall sign. Summing the Laplacian equation over either side of an edge gives unit current on the path and zero off it. Thus the energy is the displayed sum, and also $-(H_1-H_2)^2=24$.

One may use $a$ as original. For a smooth child of a multiplicity-one original, move its birth first, before other directions at that original. The two vertices after this birth have equal $b=1$ and multiplicity one, so exchange which is original and replay all later operations. Iterating along the smooth ancestry of $a$ gives the assertion. The path to $b$ then follows smooth multiplicity-one births with later subdivisions. Each such birth adds one unit to the separation. Each subdivision preserves it, by
$$
\frac1{ij}=\frac1{i(i+j)}+\frac1{j(i+j)}.
$$
For more than two vertices, the original $U$ carrying 80 must have child $M$. Starting there, follow a distinguished path of exactly 23 further smooth births to the other free $U$. Side branches and subdivisions still use the unrestricted tables. At residue 11 in a support containing $E$ the resulting bound is $S\le-931$. This contradicts the required $S\ge-515$. No support-size cutoff or list of extremal graphs is used.

## Equality and reproduction

[sharp193.py](sharp193.py) reconstructs the known $T=193$ example. Use sixteen copies of the chain $(1,2,2,3,1,5,1,3,2,2,1)$ separated by fifteen $12$ vertices, with an extra $1$ leaf at the first and last $12$. Place the two external sections at the endpoints. This is [N15, id 1676 in the Hamada–Jeon–Kim data](https://github.com/SungminJeon/SCFT-LST-SUGRA-bases/blob/6e42fe88fb9e6801e64cdb7c50b164e86fa44cb4/LST/data/TH192.tsv#L2).

The 193 vertices together with the first section form a lattice basis. The vertical Gram is negative semidefinite of corank one by the positive multiplicity relation, and the section pairs to one with its radical generator. This gives signature $(1,193)$. The script solves the integral pairing problem for every dual basis vector, both verifying unimodularity and constructing the second section and characteristic $b_0$. It checks a common positive timelike functional, the two sites, currents and all required pairings. The reward is $17\cdot248+16\cdot52+32\cdot9=5336$, giving anomaly slack 12.

Run from the repository root with a fresh temporary directory.

~~~sh
tmpdir=$(mktemp -d)
g++ -std=c++17 -O2 research/l04/sections.cpp -o "$tmpdir/sections"
"$tmpdir/sections"
python3 research/l04/sharp193.py
~~~

The result is a sharp statement about this local charge model. The unrestricted spectrum problem still requires an argument for additional types of attachment and the physical hypotheses.
