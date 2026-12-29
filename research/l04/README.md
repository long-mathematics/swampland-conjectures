# A sharp bound in the repeated ruled-surface family

**L04 research note.** Internal proof and exact computations, pending independent review. The [numerical anomaly problem](../../L04-ANOMALY-CERTIFICATES.md) remains open outside the stated model.

**Theorem.** Let $n>0$. Start with a complex Hirzebruch surface and make $11n-1$ point blowups, allowing infinitely near centers. On the smooth result suppose there are $n$ disjoint copies of the following configuration of distinct irreducible curves.

| Curve | Square | Meets within the configuration |
|---|---:|---|
| $E$ | $-12$ | none |
| $F$ | $-5$ | none |
| $G$ (two copies) | $-3$ | its own $A$ once |
| $A$ (two copies) | $-2$ | its own $G$ once |

Assume $-K\cdot C=2+C^2$ on each of these curves, and an effective integral divisor $D\sim-12K$ with coefficient **exactly ten** on every $E$. Then **$n\le2$**, or $T=11n\le22$. The [two-block example](example.md) attains equality, even with a Weierstrass discriminant having no $(4,6)$ point. No BPS completeness or classification of little string theories is needed.

This sharpens the [five-block estimate](../referee-l04.md) at the same scope. The theorem constrains a specific pattern of intersections at exactly eleven tensor units per copy. In particular it does not bound arbitrary families with more blowups per copy.

## The ruling and the blowup budget

By adjunction the selected curves are smooth rational. The coefficients of $D$ on $E,F,G,A$ are at least $10,8,5,3$, respectively. This follows by intersection with each curve, using $3d_G-d_A\ge12$, $2d_A\ge d_G$ on a pair.

We recall the short reduction from [the horizontal estimate](../vertical.md) and [the discriminant argument](../referee-l04.md). Mark every selected **vertical** component from the instant of its birth. Let $a,b$ count horizontal $E,F$ and $c$ count horizontal $G$ with vertical partner. The blowup identity gives
$$
\Delta=9a+2b+c-1=3r+\sum_{\text{marked exceptional }i}(2-t_i)+z,
$$
where $r$ counts marked original fibers, $t_i$ counts marked parents at the center, and $z$ counts centers meeting no mark. In particular $\Delta\ge3$ if there are any vertical marks. For $k$ disjoint selected horizontal curves of total degree $d\ge2$ and negative squares summing in magnitude to $S$, the estimate is
$$
(d-1)S+2d(d-k)\le M_d\Delta,\qquad
M_d=\max(\lfloor d^2/4\rfloor,d(d-1)/3).
$$
The degree of $D$ gives $10a+8b+5c\le24$.

* For $a=2$ the two sections require $24\le17$. Larger $a$ is impossible.
* For $a=0$ we have $\Delta\le5$. Two horizontal $F$ curves violate the estimate with $S=10,k=2$ for every $d\ge2$. One $F$ together with any other selected horizontal curve violates it with $S\ge7,k=2$. A lone horizontal $F$ gives $\Delta=1$ with vertical marks. With $b=0$ one needs $c\ge4$ by the blowup identity, since $c=0$ gives a negative value and $c>0$ supplies vertical marks. Taking those $c$ curves gives $S=3c$, $k=c$, $d\ge c$, again impossible.
* For $a=1$, $2b+c\le3$, so $\Delta\le11$. The $E$ has degree at most two and degree two would require $16\le11$. Any further selected horizontal curve has degree at most four by the residual degree $14$. Taking it together with the section violates the estimate with $S\ge14,k=2$ and $2\le d\le5$.

Thus the only horizontal selection is an $E$ section $H$. We have $\Delta=8$.

We can choose a blowdown presentation in which **no center is on $H$**. Indeed, the first center on the section in a given fiber is at a smooth point over its original intersection with that fiber. The earlier off-section modifications are over different points and commute past this blowup. Perform it first and contract the old fiber, an elementary transformation of the ruled surface. In the new presentation the inverse center is off the section. The surface after that one blowup is unchanged, so all later centers are retained. Repeat to remove all section hits. This procedure preserves the ruling. The resulting ruled surface has a section of square $-12$, hence is $\mathbb F_{12}$.

Every original fiber is now unmarked since it meets $H$. Also $D-10H$ is effective and disjoint from $H$. In a modified fiber the original component $O$ has coefficient zero in $D$ and meets $H$, so $12(2+O^2)\ge10$. Therefore $O^2=-1$ and no selected vertical curve meets $O$ since its coefficient would cost at least three. The first exceptional in this fiber is unmarked, since a marked one could only be separated from $O$ by hitting $O$ again.

Call a marked birth with no marked parent a root. Write $\rho$ for the number of roots, $w$ for the number of unmarked births with no marked parent, and $x$ for the number of marked births with one marked parent. Thus
$$
3\rho+w+x=8,\qquad \rho,w,x\ge1 .
$$
Here $x>0$ because all marked edges originate from such births before they can be subdivided, and there are final pairs. Hence $\rho=1$, $1\le x\le4$, or $\rho=2$ and $x=w=1$. In the latter case only one root grows a marked tree. The other is an isolated $E$ or $F$.

## A label that controls the entire history

Label every original fiber by $p=6$. At a blowup at a smooth point of the reduced fiber give the new component the parent's label minus one, and at a node give it the **sum** of the two labels. Labels remain fixed.

**Lemma.** At every stage a vertical component $i$ has coefficient $d_i\le 12-2p_i$ in the pushforward of $D$.

Write $h_i$ for the intersection of $i$ with the horizontal part other than $10H$. This is nonnegative and at most $14$, by the degree on the total fiber with multiplicities. Let $s_i=12-2p_i-d_i$. Prove simultaneously that $s_i\ge0$ and that along each edge $ij$ one can order the endpoints so that $h_i\le s_j$. Initially $d_i=0$ and there are no edges.

At a center let $l$ be the multiplicity of the remaining horizontal divisor, so $l\le h_i$ at each parent. Each parent loses $l$ from $h_i$, and the new vertex $v$ has $h_v=l$. Since the divisor has class $-12K$, its new coefficient is the sum of the parental coefficients plus $l-12$. In the smooth case $s_v=s_i+14-l\ge h_i-l$. At a node ordered as above,
$$
s_v=s_i+s_j-l\ge h_i-l\ge0,\qquad h_v=l\le s_j.
$$
The two new edges satisfy the asserted condition, and older surviving edges retain it. This proves the lemma.

In particular a mark of type $E,F,G,A$ has label at most $1,2,3,4$ respectively. For the upper bound we may **decrease** the labels on the growing marked tree as follows.

1. Give the root label $x$.
2. A one-marked-parent birth takes that parent's label minus one.
3. A two-marked-parent birth takes the sum.

To check this relaxation with one root, let $w',x'$ count the corresponding events so far. Before the root all unmarked labels are at least $6-w'$. Thereafter the marked and unmarked lower bounds are respectively $5-w'-x'$ and $4-w'-x'$. These follow by induction from the two label rules. Before any event increasing $w'+x'$ the unmarked lower bound is nonnegative, and until the end the marked lower bound is nonnegative. Thus the root has label at least $5-w=x$ and using a node with an unmarked parent cannot lower a one-parent label below the smooth rule.

With two roots the sole $w$ occurs first, giving label five. The first root has label at least four. If the second root precedes the unique one-parent birth, the unmarked labels before this root are at least three, so the second root has label at least two. Thus whichever root is active has label at least one, with nonnegative unmarked labels before that birth. The inactive root has nonpositive score below.

## A finite inequality independent of the number of blocks

Give $G$ weight four and $E$ weight minus seven. All other weights are zero. After its birth a marked curve can be hit at most $11,4,2,1$ times for $E,F,G,A$ respectively. Its required final marked degree is $0,0,1,1$, with only $G$–$A$ edges allowed.

Here are the maximum scores with one active root of the indicated type and exactly $x$ one-parent births, in the relaxed problem. A dash denotes impossibility.

| $x$ | $E$ | $F$ | $G$ | $A$ |
|---:|---:|---:|---:|---:|
| 1 | 1 | 4 | 4 | 4 |
| 2 | – | 5 | 5 | 4 |
| 3 | – | – | – | 8 |
| 4 | – | – | – | 9 |

The following recurrence specifies the whole finite calculation. [potential.py](potential.py) evaluates it with exact integers. Keep the highest interior score separately for each combination of endpoint hits and final marked degrees. An endpoint's own weight is omitted until that vertex is internalized.

* A live marked edge can survive as a final $G$–$A$ edge, at cost zero hits and one neighbor per endpoint. It can disappear through an unmarked subdivision, at cost one hit and zero neighbors per endpoint. Neither case permits interior branches.
* Otherwise the first marked subdivision consumes one hit at both ends. Choose an allowed middle type with label the sum of the endpoint labels. Resolve the two subedges and any branches born on the middle vertex. Add its weight once and enforce its total hit cap and final degree. Divide the available one-parent births among the three calls in all ways.
* A list of branches at a vertex is empty if no one-parent births remain. Otherwise create a new vertex of label one less, spending one birth and one hit on the old vertex. Resolve their edge, the branches of the new vertex, and the remaining branches of the old vertex. Check the new vertex as above. At the root check its final degree and add its own weight.

Hits involving no change to the marked graph may be discarded, so all genuine histories occur in this relaxation. In particular a one-marked-parent birth on a node is counted as a branch, even if this reuses an old direction in the full graph. Subdivisions never join two previously disconnected marked trees. After the first subdivision the interior programs interact only through the counted endpoint budgets. The recursion terminates. Each branch creation reduces $x$. Labels are nonnegative and adjacent labels cannot both vanish, since the starting label is $x$ and each unit decrease spends one birth. A positive pair strictly increases its sum on subdivision. With one zero, a subedge retaining that zero spends a hit there and the other subedge has two positive labels. All new labels must be at most four.

Thus for the vertical counts $g=2n$, $e=n-1$ we get
$$
n+7=4g-7e\le9.
$$
This proves the upper bound. The equality case needs $x=4$, $w=\rho=1$ and an $A$ root. In particular the extremal marked fiber is the only modified fiber.

## Scope and related work

The block and its anomaly-only bound come from [Hamada–Loges, v1, abstract and §4.2](https://arxiv.org/abs/2507.20949v1). We follow the $(3,2)$ cluster and the abstract for the $SU(2)$ factor. [Morrison–Taylor, Tables 1–2 and §3](https://arxiv.org/abs/1201.1943v3) give the relevant Kodaira and residual tests. [Hamada–Jeon–Kim, §3 and Appendix B](https://arxiv.org/abs/2607.05496v1) enumerate non-Higgsable blocks under additional inputs. The example's fiber **already occurs** in their data. The proof of the upper bound uses none of their enumeration. [Hamada–Kim–Xu, v2](https://arxiv.org/abs/2610.10711v2) address the distinct question of BPS cone reconstruction.

The calculation does not turn lattice probes into physical strings or exclude other spectra near the anomaly bound. The proof, example and prior-work comparison all need independent specialist audit.
