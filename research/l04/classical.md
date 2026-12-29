# Classical enhancements with defining bifundamentals

**L03/L04 theorem, pending independent audit.** In the [null-decomposition and attachment model](attachments.md), the sharp tensor maximum remains **193** with the following enlargement. It allows arbitrary connected graphs of the indicated classical factors subject to the slot, level and incidence rules. We derive the gravitational estimate for the added factors without a simultaneous Higgsing assumption. No rank or component-size limit is imposed in this theorem.

The [negative-square extension](negative.md) adds spinors, exceptional rows and products on more than two factors.

## Input

Keep the [junction model's hypotheses](junctions.md#added-hypotheses) on null decompositions, sites and actual currents, replacing the added sectors by the ones below. They exchange no charged matter with the preexisting sectors. Apply $29T\le273+Y_{\rm old}-\Delta$ with their **full** $\Delta=H_{\rm ch}-V$. The previous sectors keep their stated reward assumptions. Current on the null charge totals at most 20 and incident current at a genuinely unpaired $-1$ at most eight. Use
$$
c_{SU}(n,l)=l(n^2-1)/(l+n)
$$
and the earlier orthogonal and symplectic costs at actual intersection levels. As before a horizontal charge pairs positively with $f$ and a vertical one has level zero and occurs in a support. All levels are nonnegative, and there is a common system of distinct generators with nonnegative off-diagonal pairings.

Here $n$ is defining dimension, $b=-C^2$, $u=b_0\cdot C$, $L$ counts defining hypers **before sharing**, and $\Delta^0$ is the single-factor contribution including all $L$ and any additional representation. Write $D_\pm(n)=n(n\pm15)/2$. Compare [Hamada–Loges, Tables 1 and 3](https://arxiv.org/abs/2507.20949v1).

| Type | Factor | $b,u$ | $L$ | Additional matter | $\Delta^0$ |
|---|---|---|---:|---|---:|
| $H_s$ | $SO(n)$, $n\ge8$ | $4,-2$ | $n-8$ | none | $D_-(n)$ |
| $H_a$ | $SU(n)$, $n\ge8$ | $1,-1$ | $n-8$ | symmetric square | $D_-(n)+1$ |
| $Z$ | $SU(n)$, $n\ge2$ | $2,0$ | $2n$ | none | $n^2+1$ |
| $P_s$ | $Sp(n/2)$, even $n\ge2$ | $1,1$ | $n+8$ | none | $D_+(n)$ |
| $P_a$ | $SU(n)$, $n\ge4$ | $1,1$ | $n+8$ | alternating square | $D_+(n)+1$ |
| $P_3$ | $SU(3)$ | $1,1$ | 12 | none | 28 |
| $P_6$ | $SU(6)$ | $1,1$ | 15 | half of the 20 | 65 |

Use $P_s$ for the square $-1$ case of $SU(2)$. The letters here label matter rows, independently of site names in the verifier. Write $H$ for either head, $P$ for any of the four positive rows. Each $P(q)$ has $L=q+8+\epsilon$ with $\epsilon=0$ or $1$, and $\Delta^0=D_+(q)+\delta$ with $\delta\ge0$.

Allow arbitrary integral multiplicities of **full** defining bifundamentals and half steps on $H_s,P_s$ edges. No other shared matter is assumed. A half step on $H_s,Z(2)$ would require $n/2\le4$ and $n-8\ge1$, impossible. Write $w_{ij}$ for the multiplicity, with value $1/2$ for a single half. Require
$$
F_i=L_i-\sum_j w_{ij}n_j\ge0,\qquad
C_i\cdot C_j=\lambda_i\lambda_j w_{ij}\quad(i\ne j)
$$
where $\lambda=2$ at $H_s$ and one elsewhere. Use physical multiplicities for the remainders. Direct dimension counting gives
$$
\Delta=\sum_i\Delta_i^0-\sum_{i<j}w_{ij}n_i n_j. \tag{1}
$$

The only contacts among added gauge rows are the stated pairings. Besides these, allow contacts with genuinely unpaired $U$ sites. A $P$ can also meet uncharged vertices where the old table permits $U$, and a $Z$ with no head neighbor can meet ordinary uncharged $M$ vertices. In particular a head and a $Z$ directly joined to a head cannot meet uncharged $-2$ vertices. Keep the old placements along actual contacts with simultaneous current accounting. These are hypotheses about gluing, including across the horizontal and vertical sectors. The table does not include orthogonal spinors, shared higher representations or general Abelian sectors.

## Full edges at heads

Two heads cannot meet since each has fewer slots than its own dimension. A full edge out of $H(n)$ has one of two forms.

**Direct to $P(q)$.** The slots force $8\le n-q\le8+\epsilon$. Each endpoint has at most one spare slot, excluding another full edge at either end. The only possible extra contact is a single half edge from $H_s$ to $P_s(2)$ when $n-q=9$. In particular a full edge to $P_s$ cannot have multiplicity greater than one, even with half steps.

**Via $Z(m)$.** Here $m+8\le n\le2m$. This excludes a second full edge at the head. Indeed another $Z$ would require at least $n/2$ more slots and a $P$ at least $n-9$. The given edge also cannot be repeated. The string tests imply
$$
16\le n\le22,\qquad 8\le m\le13. \tag{2}
$$
For $H_a$, the tree lemma forces the head horizontal since its adjunction is strict. Hence $n-1\le20$ and the two vertices cannot both be horizontal. For $H_s$, the double edge excludes two vertical endpoints. If exactly one endpoint is horizontal, its level is at least two by the decomposition at the other. This gives $n-1\le20$ for horizontal $H_s$, or $2(m^2-1)/(m+2)\le20$ and $m\le11$ for horizontal $Z$. If both are horizontal use $n/2+m-1\le20$ and $n\ge m+8$ to get $m\le11$. This proves (2).

At $Z(m)$ the remaining $2m-n\le m-8<m/2$ slots exclude another $Z$, which would need at least $m/2$. They also exclude any other head and permit at most one $P(q)$, since $q\ge\max(2,m-9)$ and twice this minimum exceeds $m-8$ in (2). If such an endpoint occurs,
$$
8\le n-m\le m-q\le8+\epsilon.
$$
This leaves at most one slot on $Z$ and on $P$, hence no more links there. A spare half edge at the head would require both differences nine and $q=3$ or 6. Then $n\ge21$ and the only allowable extra row $P_s(2)$ cannot pay $n/2$ out of ten slots.

Consequently all these paths are disjoint in vertices. Cut them out, also cutting their possible half edges to outside $P_s(2k)$. The latter endpoints cannot have a second orthogonal neighbor. For a direct path the only possible extra endpoint has $k=1$, $n=12$ or 15, and $4k+16<n+k+8$. For a path $H_s,Z$ with no terminal $P$, the slots give $n\ge16+2k$ from $n\ge m+8+k$ and $n\le2m$. A second neighbor would force $4k+16\ge n+k+8$, hence $k\ge8$, contradicting (2).

## The remaining factors

Temporarily restore all defining slots at cut ends in the remaining graph. Write $F_i'$ for its remainders, $\Delta'$ for its contribution and $s$ for its number of remaining $H_s$ rows. Count isolated $H_a$ separately with reward at most 27 since $D_-(n)\ge-28$. The only edges at remaining $H_s$ are half edges to $P_s$. Write $d_i$ for their number at $P_s(2k_i)$ and $R_j=F_j'$ at $H_s(n_j)$. Equation (1) gives
$$
\begin{aligned}
2(\Delta'+28s)={}&\sum_{H_s}(n_j-7)R_j
+\sum_{P_s}\big[2k_iF_i'+7(2-d_i)k_i\big]\\
&+\sum_{Z,P_a,P_3,P_6}\big[n_iF_i'+2\Delta_i^0-n_iL_i\big]. \tag{3}
\end{aligned}
$$
To verify it, write twice (1) as the sum of $n_iF_i'+2\Delta_i^0-n_iL_i$ and use $n_j=8+R_j+\sum_{i\sim j}k_i$ at each $H_s$. The last line is nonnegative term by term. Nothing in this argument limits the number, multiplicities or topology of the full edges in the remaining graph.

Equation (3) gives the desired correction of 28 per remaining $H_s$ unless a $d_i=3$ occurs. The [slot and current argument for a junction](junctions.md#what-the-null-charge-forces-near-a-junction) applies with degrees counted **only on half edges**. Extra full edges merely decrease available slots. In detail, $d_i\le3$, and at degree three, $k_i\ge8$ and at most $k_i/2-4$ slots remain. A full neighbor would require at least $k_i$ slots for $Z$ or $2k_i-9$ for $P$, both impossible. Thus the center has only those three contacts. Its rank is at most 13 by the same current argument. Other symplectic vertices meeting these three heads have half-edge degree one. There is at most one junction, since different ones have disjoint sets of these charges and each costs at least $68/5$ on $f$.

Make the [exact replacement](branching.md#an-exact-replacement-rule) at this one center. The proof of the identity is unchanged by other full edges. Their contributions in (1) are unchanged, as are the surviving $F_i'$. Half-edge degrees are now at most two. This allows one further 28 in the matter bound. The symplectic vertices at cut ends had half-edge degree zero in the remaining graph and are unaffected. Reserve their contributions in (3). A cut from $H_s(n)$ to $P_s(2k)$ gives $F_i'\ge n/2$, hence at least $(n+14)k$ in twice the remaining contribution. Restoring the shared edge subtracts $2nk$ in twice (1). The net lower bound available to the removed path is therefore $(14-n)k$.

## Cost of each removed path

Let $K$ be the sum of ranks at its cut ends. Give the head 28 for $H_s$ or 27 for $H_a$ and give an additional 27 if the path has a $Z$. This always suffices.

* With terminal $P(q)$, the path contribution by (1) is the sum of $D_-$ of the successive dimension differences, plus one for each $Z$, one for $H_a$ if present, and $\delta$ for $P$. This follows by telescoping the linear terms and expanding the squares. Each difference is eight or nine and hence costs at most 28. The only case with a cut has one difference nine, $K=1$, and $n\le15$. The improvement $D_-(9)-D_-(8)=1$ more than covers the possible half-unit loss $(14-n)/2$.
* For $H(n), Z(m)$ without a terminal $P$, put $A=n-m-8$ and $B=m-8$. Then $B\ge A\ge K$. The path contribution contains $D_-(n-m)+D_-(m)$ and the same unit adjustments. Twice the excess over the proposed lower bound, including the reserved cut terms, is at least
$$
 A(A+1)+B(B+1)+(14-n)K
 =(A-K)(A+1)+(B-K)(B+1)\ge0.
$$

This calculation includes edges that consume only part of a neighbor's defining matter. The estimate would not follow by summing isolated contributions for overlapping sectors.

## From matter costs to sites

Use the [mixed table and site rules](attachments.md#numerical-test) with currents in tenths. The following is a relabeling for an inequality. All level-zero vertices stay in place.

* Treat vertical $P$ as $U$, and vertical $Z$ with no head as $M$. Omit their horizontal counterparts from the price list. They carry zero reward, and contacts among the vertical ones are allowed after relabeling.
* For a head without $Z$, give a vertical $H_s$ type $D_4$ or a horizontal head price 40, with reward at most 28. Horizontal heads must meet some vertex of each support. In the absence of a junction this can only require $U$ after relabeling. At a true $U$ these new costs do not exceed the actual ones. A relabeled $P$ has at most two such 40 charges from half edges, or a single obligation from a direct full edge. A full terminal $P$ cannot be a cut end elsewhere.
* For $H,Z$ with only $H$ horizontal, give it price 60 with the whole path reward at most 55. Use P7 for the vertical $Z$. This is possible because $m\ge8$. The site is dedicated to this head and otherwise has only $U$ neighbors, including a possible relabeled terminal $P$. If that site lies in another support, the horizontal head meets a true $U$ or a relabeled cut end with no other obligation. For $H_s$ the actual level-one current is at least eight and for $H_a$ at least fifteen.
* For $H_s,Z$ with only $Z$ horizontal use price 40 and reward 27 on $Z$, and vertical SO4 with reward 28 on $H_s$. This site can serve the price 40 and uses current 80 on its neighboring $U$ sites, valid since $n\ge16$ and any cut end has no other obligation. In other supports the price 40 can use a true $U$ or the relabeled terminal $P$.
* With both horizontal use two prices 40 and rewards 28 and 27. Contacts on true $U$ sites have enough capacity by the actual costs. Relabeled terminal vertices and cut ends each have at most one such obligation.

All path prices fit the horizontal budget even when a charge meets a support at level greater than one. Every nonzero placement has been accounted for on an actual contact. At zero price the dropped positive rows and relabeled $Z$ cannot create extra obligations. In particular a relabeled symplectic vertex with other full contacts in the remaining graph sees zero current from those contacts. The restrictions on uncharged neighbors ensure that every new $M$, P7 and SO4 satisfies the vertical table.

With no trivalent vertex the mixed certificate now gives $T\le193$. If there is a trivalent vertex, treat its three heads and the extra reward 28 by the [exceptional-component scoring argument](junctions.md#scoring-the-exceptional-component). They are outside all removed paths. Every other symplectic vertex incident to these heads has no remaining current obligation after removing its one half-edge contact. Thus the same three dedicated sites in the horizontal case or the same price-80 test outside the junction support in the vertical case apply. Other external prices and their placements survive as above. This gives $T\le179$ in that case. The [original equality example](sharp193.py) still applies without enhancements.

## Checks and limits

[classical.py](classical.py) calculates isolated dimensions, level costs, path rewards and the lower bound after cuts. It checks 278 local choices in an oversized test range, with 83 tight, and 4,975 mixed assignments for (3). Direct paths with ordinary positive endpoint and unbounded dimensions are covered by the identity for difference eight. The proof for general graphs is algebraic. The support certificates remain those in [attachments.cpp](attachments.cpp).

This is an implication for the explicit matter and site tests. A reduction from arbitrary anomaly data still needs hypotheses about the spectrum and strings. In particular, allowing spinor edges or charges with nonnegative square takes one outside this argument.
