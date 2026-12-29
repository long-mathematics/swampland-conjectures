# A conditional sharp tensor bound with all negative rows in the matter table

**L03/L04 theorem, pending independent adversarial review.** Assume the charge, string and incidence tests below. Allow the full negative-square table specified here, including shared spinors and matter charged under three or more factors. Then **$T\le193$**, and equality occurs. The sharp number is known in the physical program of [Kim–Vafa–Xu, §4](https://arxiv.org/abs/2411.19155v3). Here the object is to prove sufficiency of explicit tests. In particular we derive the gravitational reward estimate from the matter dimensions without assuming that all gauge factors can be Higgsed simultaneously.

This extends the [defining bifundamental theorem](classical.md). The treatment of higher products and the extra current allowance matter even for small groups. For example a single full $(2,2,2)$ of three $SU(2)$ factors of square $-2$ fills all their slots and has $\Delta=8-9=-1$. Scoring every such factor as an uncharged $-2$ without an adjustment loses this unit.

## Assumptions

Use a common integral charge lattice of signature $(1,T)$, a primitive null charge $f$ with $b_0\cdot f=2$ and the positive finite decompositions, adjunction, tensions and nonnegative pairings of the [tree lemma](probe.md#the-tree-follows-from-the-charge-test). All simple gauge charges are distinct generators. Write $b=-C^2>0$ for each, and assume $b_0\cdot C=2-b$ except for the symmetric unitary head with $b=1$, $b_0\cdot C=-1$. Require level $l=f\cdot C\ge0$ and membership in a decomposition for every level-zero factor. Distinct support vertices, and horizontal charges against them, pair nonnegatively. Additional uncharged support vertices are unpaired $U$ of square $-1$ or $M$ of square $-2$. Assume the local and mixed anomaly pairings and
$$
29T\le273-\Delta,\qquad \Delta=H_{\rm ch}-V .
$$
This statement is for semisimple gauge sectors. It also permits disjoint sectors already satisfying the [mixed model](attachments.md) with their own integer rewards added to the right side, provided placements use actual contacts simultaneously and the sectors exchange no charged matter. The two level-one $E_8$ sections, when present, must be mutually orthogonal.

Use the actual current $l\dim\mathfrak g/(l+h^\vee)$ on $f$ with total at most twenty. At each **genuinely unpaired** $U$, require total at most eight with levels given by intersections. For any old mixed sectors their certified lower prices suffice. No unpaired budget is imposed on a charged vertex of square $-1$.

Use the following additional tests on uncharged neighbors. They are assumptions about strings, separate from anomaly cancellation.

* Allow unpaired $U$ contacts subject to the current test. Allow $M$–$M$ and $M$ against an ordinary charged $-1$ with gravitational pairing one or a charged $-2$ except as restricted below. The special unitary symmetric head and all rows of $b\ge3$ have no uncharged vertical neighbors other than $U$.
* A $-2$ gauge row meeting a head or a $b=3$ gauge row has no uncharged vertical neighbors except $U$. Here heads are the symmetric unitary and $SO(n)$ without spinors at $b=4$. In the one-arm $b=3$ case one may also allow the $M$ continuations of the mixed table. This means $A$–$M$ for a vertical pair, and a P3–Q2 pair when only the arm is vertical. In that case require these precise site rules. These relaxations are unnecessary for the proof with only $U$ neighbors.
* If retaining old mixed sectors, every contact of a relabeled $M$ or $U$ with their uncharged sites must be allowed by the mixed table. In the pure table below only the preceding two tests are needed.

These tests use charge and incidence data. We do not establish them for every quantum gravity spectrum. There is no upper cutoff on the size of an individual support.

## Matter rows and sharing

Use the [classical table](classical.md#input) with its notation $H_s,H_a,Z,P_s,P_a,P_3,P_6$. The dimension of a defining representation is the argument, so $P_s(2k)$ is $Sp(k)$. Add $SU(3)$ at $b=3$ with no hypers and the rows below. Each entry is the **total** number of copies before sharing, including contributions induced by all products. Dimensions are indicated in parentheses.

| Factor | $b$ | Representations and counts |
|---|---|---|
| $SO(n)$, $7\le n\le12$, also 13 for $b=2$ | 1,2,3 | $n-4-b$ vectors, $16(4-b)/d$ spinors of dimension $d=2^{\lfloor(n-1)/2\rfloor}$ |
| $G_2$ | 1,2,3 | $10-3b$ defining (7) |
| $F_4$ | 1 to 5 | $5-b$ defining (26) |
| $E_6$ | 1 to 6 | $6-b$ defining (27) |
| $E_7$ | 1 to 8 | $(8-b)/2$ defining (56) |
| $E_8$ | 12 | none |

Use the multiplicities in [Hamada–Loges 2024, Table 5](https://arxiv.org/abs/2311.00868v3), including 26 for $F_4$ and $b=6-k$ for $E_6$ with $k$ fundamentals. Compare [Hamada–Loges 2025, Table 3](https://arxiv.org/abs/2507.20949v1), where the printed 28 and the $E_6$ square need care. We assume the tabulated simple rows as input. At $SO(8)$ the spinors split equally between the two chiralities. Indeed the coefficient of $x_1 x_2 x_3 x_4$ in the fourth trace is $+12$ or $-12$ from the eight weights $(\pm x_1\pm x_2\pm x_3\pm x_4)/2$ of fixed sign parity, and zero for the vector and adjoint. Thus each of the three eight-dimensional representations has $4-b$ slots.

Allow arbitrary products of these individual representations subject to the slot counts, reality and anomaly pairings. A block has weight $w=1$ or $1/2$, the latter only for a pseudoreal tensor product. Full copies of a pseudoreal product can be split for accounting. Its dimension with multiplicity is $h=w\prod d_i$. It consumes $h/d_i$ slots at factor $i$. The mutual intersection of factors $i,j$ receives
$$
w\,\lambda_i A_i\,\lambda_j A_j\prod_{a\ne i,j}d_a
$$
in the conventions of the anomaly equations. In particular the contact graph of a block is complete.

## Reduction of interactions

Call a spinor-bearing orthogonal row or a $G_2$ row $R$. For any row put $\Delta_i^0=$ total single-factor matter dimension minus the adjoint dimension. Counting dimensions once gives
$$
\Delta=\sum_i\Delta_i^0-\sum_{\text{blocks on }r\ge2\text{ factors}}(r-1)h. \tag{1}
$$
We will distribute the cost $(r-1)h$ among the factors and, in two cases, a small external allowance. A row with reward $y$ can spend $\Delta_i^0+y$.

The [pair check](negative_pairs.py) tests which extra representations can meet. No new slot count exceeds seven. Thus a partner of any new representation has dimension at most fourteen, even allowing half steps. A tensor already occupying at most one slot needs a partner of dimension at most two. The following is the resulting list, besides defining links of the classical model.

* $E_6,E_7,E_8$ cannot share. $F_4$ can share only a half with $Sp(3)$ or $Sp(4)$ at $b=1$, or $Sp(3)$ at $b=2$. Its charge at $b=3,4,5$ therefore remains isolated among gauge rows.
* An $R$ can meet $P$ or $Z$ using its defining representation or a real spinor of dimension 8 or 16. At $SO(n)$ with $n\ge10$ no spinor can be shared. Among two $R$ rows only the full $G_2,G_2$ product at $b=1$ is possible. A $b=3$ row can meet $Z$ only by a half with $Z(2)$, consuming at least $7/2$ of the four doublets. Call this $Z(2)$ an arm. It cannot meet another gauge row.
* The only other possibility is half the alternating 6 of a $P_a(4)$ with $P_s(2)$ or $Z(2)$. In particular it can occur at a terminal $P_a(4)$ of a classical path. Each such 6 is used at most once.

For $r\ge3$ only defining $Z$ and $P$ slots occur. For the new representations, two other dimensions must have product at most fourteen. The pair check tests all such triples and also rules out arity at least four by allowing one more factor of dimension two with the most favorable multiplicity. For the remaining rows, let $a$ be the smallest participating dimension. Slot counts are at most $\max(2a,a+9)$ there, and must be at least $a^{r-1}/2$. Thus $a\le5$ and $r\le5$. At dimension two the actual maximum is ten slots. For $3\le a\le5$, twice the maximum divided by $a$ is at most eight. Hence each dimension is at most ten. This excludes the heads, which if present would require at least two slots, hence dimension at least ten. Equality at ten would require a half with two doublets and a real or complex ten, which cannot give a pseudoreal product. The full list has [27 minimal blocks](negative.py).

## Distribution of costs

First separate the [full paths](classical.md#full-edges-at-heads) at the heads $H_a,H_s$. The same confinement proof applies. A path's $Z$ has dimension at least eight and cannot share with an $R$ since the latter has at most seven slots in any one representation. Nor can such a $Z$ participate at higher arity, as is also seen in the list. A terminal $P$ has at most one defining slot left, excluding all further shared defining matter. The alternating 6 is handled separately. Keep the former path rewards, including the [reservations at cut ends](classical.md#cost-of-each-removed-path). The check below verifies that these reservations and the new payments can be made together.

For each remaining shared block start by charging $h/2$ to every participant. There is a further cost $(r-2)h/2$ at arity at least three. At a two-factor block a **transfer** from a positive or square $-2$ row means that it pays this much above its half and the other row pays the same amount below its half.

### Positive and square $-2$ defining rows

After reserving half of every defining slot, including unused ones, a $Z$ has one unit left, $P_s(2k)$ has $7k$, and $P_a(q)$ has $7q/2+1$. The remaining amounts at $P_3,P_6$ are 10,20. Use the following payments.

1. An alternating 6 shared with a doublet costs six overall. Charge **one** to its unitary row and five to the doublet, which has reserved three and needs two more. At $P_a(4)$ the one comes from the available excess or from $\delta=1$ in the path identity. At $Z(2)$ there is one unused slot since this link consumes three and no other block fits. Its ordinary unit plus the half-dimension of the unused slot pay the two. The $P_s(2)$ case is included in the arithmetic check.
2. At a remaining $H_s(n)$, transfer $7k/2$ from each $P_s(2k)$ on a half edge. This works because $\Delta^0+28=(n-7)(n-8)/2$ and the head thus pays $(n-7)k/2$ per edge. Each unused defining slot supplies $(n-7)/2$ slack.
3. On a link with $R$ at $b=2,3$, transfer one from $Z$ and $3q$ from a unitary $P(q)$. When $Z(2)$ meets a seven-dimensional representation it has a spare half-slot, so transfer another $1/2$. On a half edge from $P_s(2k)$ use $k$ times the coefficient in the following table. A full link through a real representation to $P_s$ is two half edges. Blank entries require no transfer.

| Row and representation | $b=2$ | $b=3$ |
|---|---:|---:|
| $G_2$ | | $5/2$ |
| $SO(7)$ vector | $3/2$ | |
| $SO(7)$ spinor | $1/2$ except zero at $k=4$ | 3 except $5/2$ at $k=2$ |
| $SO(8)$ any eight | 1 | 3 |
| $SO(9)$ vector | | $5/2$ |
| $SO(9)$ spinor | $13/4$ | 6 |
| $SO(10)$ vector | | 2 |
| $SO(11)$ vector | | $9/4$ |
| $SO(12)$ vector | | $12/5$ |
| $SO(13)$ vector | $1/14$ | |

4. The half edge from $Sp(3)$ to $F_4$ at $b=2$ transfers 13. No transfer is needed for $F_4$ at $b=1$. The former row has $\Delta^0=26$ and pays $39-13=26$.
5. Use the payments specified in the opening list of [negative.py](negative.py) for the extra cost of the 27 higher products. In that list $z$ denotes $Z$, $p$ a symplectic factor, and $a$ a positive unitary factor, all labelled by **dimension**. The code verifies the total cost for each block against (1). The only amounts paid externally are $1/2$ per half $(z2,z2,z2)$ and two per half $(z2,z2,p4)$.

### Paying the two external amounts

Each $(z2,z2,z2)$ forms a triangle, impossible entirely in vertical supports. Assign $1/2$ to one horizontal doublet. It can occur at most twice since each block uses two slots. This costs at most one per unit of its horizontal current. In $(z2,z2,p4)$ the two doublets have mutual intersection two. Hence at least one is horizontal. Both together cost at least two if horizontal, and a single horizontal one costs at least $3/2$ since its level is at least two. Both use all four slots on this block. Thus the cost two can be paid at rate $4/3$ per unit of horizontal current. None of these paying doublets has any other price or serves as an arm. In total we can use an extra **$4/3$ per unused unit of horizontal budget**, rounded down on the combined bound since $\Delta$ and the other rewards are integral.

## Finite local checks and the symplectic exceptions

The following is the certificate implemented by [negative.py](negative.py). The local finite steps are independent of any bound on the size of the full graph.

**Checking the $R$ costs.** Use reward zero for $b=1,2$. At $b=1$, half of every slot fits by dimensions alone. For $b=3$ with zero, one, two or three arms use respectively $8,9,11,13$. For $b=2,3$ enumerate the costs of one link at a time on each real representation, including the transfers. For $L$ copies of a representation use states $(i,a)$ for slots used and number of arms. Start with cost zero at $(0,0)$ and retain the maximum cost at each reached state, extending by every single link fitting the remaining slots. This suffices by induction on $i$. Take all sums over the different representations. In particular each $SO(8)$ eight gets its own cap. All 21 cases indexed by row and arm count satisfy the allowance. For the other exceptional and isolated rows, direct dimensions give rewards at most
$$
\begin{array}{c|rrrrrrrrr}
 b&1&2&3&4&5&6&7&8&12\\\hline
 y&0&0&8&28&52&78&105&133&248
\end{array}
$$
with the $F_4$ sharing rule above.

**Checking the payers.** Each possible positive extra at one factor defines an item, with size the number of defining slots consumed and value its extra payment. The check takes all multisets fitting that factor, including repeats, treating other contacts as free. For a doublet with an unusable leftover slot or half-slot charge the full capacity to the item and deduct the unavailable part of its extra cost. No other charge fits there. The unitary checks only need dimensions through ten because larger dimensions cannot contribute any of the extra payments. In the symplectic check use the minimum dimension $k+8$ of any remaining $H_s$ neighbor and hence a lower cost in slots. Beyond rank seven the only possible positive payment is $7k/2$ per such neighbor.

At a cut end of a classical path through $Z$, rank $k\le3$ and at most $k$ slots are left after paying for the half link to the removed head. No positive extra can fit there. At a direct path with an additional half link the end is $Sp(1)$ and the removed head has dimension 12 or 15. The [classical path computation](classical.md#cost-of-each-removed-path) has slack
$$
 1+\delta+(14-n)/2
$$
including the one-unit improvement from difference nine. This is three for $n=12$ with $P_3$ and $5/2$ for $n=15$ with $P_6$. At most four or $5/2$ slots remain, respectively, and the extra payments fit in that slack. The cut-end check omits other $H_s$ contacts because the path proof excludes them.

There are only four ways the symplectic extra payments can appear to exceed $7k$.

1. **Three $H_s$ neighbors.** Treat such a center first. The [junction constraints](junctions.md#what-the-null-charge-forces-near-a-junction) give $8\le k\le13$, with at most $k/2-4$ slots remaining. There is no higher product of this dimension or other possible shared link at the center. Each other symplectic vertex meeting those heads has only one $H_s$ neighbor. Use the [exact matter replacement](branching.md#an-exact-replacement-rule) before the arithmetic test. It preserves $\Delta$, leaves the other shared blocks and defining remainders unchanged, and allows one extra 28. No new triple of $H_s$ neighbors occurs. For current and graph tests always use the original vertices. Other symplectic vertices on these three heads have rank $j\le k-8\le5$ and at most $j$ slots left, since the shared head has dimension at least $k+j+8\ge16+2j$. They cannot meet any additional $b\ge3$ row. In particular a vector link to a spinor-bearing $b=3$ row would need $(j+7)/2>j$ slots, and a spinor or $G_2$ link has too few copies or needs too many slots. Thus the site argument at the original junction survives.
2. **Rank seven and two $H_s$ neighbors with one vector half link to $SO(13)$ at $b=2$.** The overrun is $1/2$. The two head dimensions are at least 15 each, with sum at most 31. At sum 30 the spare half-slot cannot participate in another link and covers the loss. Otherwise the head of dimension 16 has a remaining defining slot. It is unused or pays for another $Sp(1)$ on a half edge. If unused it provides $9/2$ slack. Otherwise the $Sp(1)$ can transfer an extra $1/2$, verified as the size-eight item of value four in the code. Only one rank-seven vertex can require this from that head.
3. **Rank two with three spinor half links to $SO(7)$ at $b=3$.**
4. **Rank five with three vector half links to $SO(12)$ at $b=3$.**

In each of the last two cases the overrun is exactly one. The three neighbors are distinct and have exhausted all shareable slots. The center has no other contacts with gauge rows. Directly, the component contributions are $38-3\cdot5-3\cdot16=-25$ and $125+3\cdot10-3\cdot60=-25$. Give one neighbor 9 and the others 8 each. The special 9 is assigned to an armless row, a possibility covered by the GR type.

## Assigning the sites

Use the [classical placements](classical.md#from-matter-costs-to-sites) for the heads and the full paths. In the remaining graph relabel vertical charged $b=1,2$ as $U,M$ respectively except for the specified arms. Their horizontal counterparts need no price, apart from the separate allowance for higher products. Use the ordinary $b\ge4$ types and prices for isolated gauge rows.

* For a $b=3$ vertex with zero, one, two or three arms use the [vertical table](attachments.md#numerical-test) with current in tenths $20,28,35,40$ and reward $8,9,11,13$. Use the appropriate variant for the number of arms that are vertical. The one additional armless row of reward 9 in each exceptional triple uses current 28. These are lower bounds on actual current. In particular two arms require at least $SO(7)$ and three require $SO(8)$. Horizontal central rows use price 20 with reward at most 11, or price 40 with reward 13. A vertical arm with horizontal center uses P2. **Allow P2 to serve price 40 as well as 20**, still at most one entry per site. The optional one-arm continuation described in the assumptions needs only price 20.
* At a true $U$ all charges have decreased or stayed the same. At a relabeled positive unitary row, there can be at most one incident charged row of $b\ge3$ outside a full path. Indeed each would consume at least seven of at most fourteen slots for $q\le5$ and no such link is possible for $q>5$. At $q=5$ two links still cannot fit. More directly, the only possible full links here consume at least nine, since the available multiplicities at dimensions seven and eight are too small. A terminal $P_a(4)$ sharing its alternating 6 sees an extra $U$ or $M$ of zero current. A symplectic cut end with remaining slots at most its rank $k\le3$ has no new heavy contact. In the direct-path case with $n=12$ it can have one additional $b=3$ link, which fits beside the price 40. No extra such link fits at $n=15$.
* At a relabeled symplectic vertex, three half-edge contacts to rows of $b\ge3$ are possible only in the three junction patterns already treated. This follows by testing triples of available representations satisfying $\sum d\le4k+16$ with at least $k$ copies of each, as in the last function of [negative.py](negative.py). For $k\ge8$ only ordinary $H_s$ contacts remain. Four cannot fit. Two contacts cost at most $2\cdot40$ after relabeling. The two spinor-bearing triple patterns require at most $28+20+20$ including external prices. The ordinary triple uses the separate junction argument below.

Thus every retained external price has a site in each support unless explicitly dropped by the junction argument. This follows by pairing its horizontal charge with the positive decomposition of $f$. The site rule for $E_8$ sections is unchanged.

## Enlarged current certificate

The second run in [attachments.cpp](attachments.cpp) enables price 40 on P2. It increases the reward at total price $p$, in tenths, by $\lfloor2(200-p)/15\rfloor$. This is exactly the extra allowance derived above. As in the [mixed calculation](attachments.md#certificate), the vertical score bound is unchanged and 74 nonexceptional prefixes pass, now with minimum strict margin $25/10$. The no-vertical-$E$ estimates still hold.

Here are the exceptional checks with this allowance. In the notation of the [score proof](sections.md#applying-the-scores),
$$
5m+58t\le488+2Y_h+S,\qquad m+t=T-1 .
$$
Assume $T\ge194$. With one price 80 alone, $Y_h\le264$ so $S\ge-51+53t$. All support scores are nonpositive and a score below zero is at most $-53$. Hence $t=0$, all residues are zero, and $193\le m\le203$, impossible. With two price-80 entries alone, $Y_h\le501$ so $S\ge-525+53t$. The same residue bounds apply, since neither uses a price-40 entry.

* Two supports containing $E$ or two additional supports would already make $S\le-549$. With one additional support the only possible residues are 11 and 1. Then $S\le-496$, giving $t=0$ and $193\le m\le198$, impossible. The same interval excludes a single residue-zero support.
* A single residue-11 support has $S\le-443$, so $t\le1$. At $t=1$ the interval is $192\le m\le197$. At zero it is $193\le m\le209$, leaving only 203. The [separation-24 calculation](sections.md#the-lattice-rules-out-the-last-case) excludes it, as before.

For an ordinary trivalent symplectic junction use [the corresponding score proof](junctions.md#scoring-the-exceptional-component). With a vertical junction the other prices plus the extra allowance still fit the total external bound 112 including the junction. In fact at most five units of current remain with one horizontal neighbor and at most four with two, worth at most 29 and 28 respectively. With a horizontal junction at most $32/5$ units remain. With no other prices their allowance is at most eight, giving $Y_h\le36$. The new single-site bound at slope $55/2$ is $2Y_s-55m_s\le-12$ on each of the three distinguished supports. Thus $3(T-1)\le488+72-36$, giving $T\le175$. With any other price the old $-55$ bound still works and the remaining prices plus allowance are worth at most 78. This retains $T\le179$ in the ordinary junction case.

The [known example](sharp193.py) satisfies the test with the stated one-arm continuations and gives equality at 193. No current is attributed to an auxiliary gauge charge in this calculation. The result leaves open the general string-cone and gluing assumptions, sectors with nonnegative squares, and a sharp rank bound.

## Reproduction

~~~sh
python3 research/l04/negative_pairs.py
python3 research/l04/negative.py
python3 research/l04/negative_audit.py
python3 research/l04/classical.py
python3 research/l04/branching.py
tmpdir=$(mktemp -d)
g++ -std=c++17 -O3 research/l04/attachments.cpp -o "$tmpdir/attachments"
"$tmpdir/attachments"
python3 research/l04/sharp193.py
~~~

The first script checks the representation and reality restrictions for the additional pair types. The second script carries out the exact local cost and contact calculations. As a second check, [negative_audit.py](negative_audit.py) maximizes the raw dimension costs directly over 102 row types after the path and ordinary-junction reductions, including orthogonal heads through dimension 48 and positive defining dimensions through 16. It implements the half-unit correction on all relevant edges of dimension 16 and recovers only the two stated one-unit losses. It reuses the higher-product payments, so this is an internal cross-check. The C++ checks use finite saturated recurrences for supports of arbitrary size. Keep assertions enabled.
