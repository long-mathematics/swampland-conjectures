# A blowup identity for the six-dimensional repeated block

This addresses L04 under a geometric hypothesis. It adds a constraint coupling a proposed null probe to **all** vertical gauge curves, without choosing a particular charge-lattice embedding. It uses no classification of little string theories.

Suppose the base is obtained by $m=T-1$ successive point blowups of a ruled Hirzebruch surface, and the null probe is the class of the general ruling fiber. Mark a selection of distinct irreducible vertical components in the final surface and regard their ancestors as marked for as long as they exist. Write $q$ for their number, $-d_i$ for their self-intersections, $e$ for the number of final marked-marked adjacencies, and $r$ for the number of original ruling fibers that are themselves marked. Each marked exceptional divisor is born at a center incident to $t_i=0,1,2$ already marked components. Put $z$ equal to the number of blowups at centers incident to zero already marked components, whether or not the new exceptional is marked.

**Identity.**

$$
m=\sum_i(d_i-3)+e+\Delta,\qquad
 \Delta=3r+\sum_{\text{marked exceptional }i}(2-t_i)+z.
$$

Indeed all fibers remain simple normal crossings in reduced support, with tree dual graph. Each blowup hits at most two marked components. Counting hits from self-intersections gives $\sum d_i-q+r$, since each marked exceptional starts at $-1$. Counting old marked edges destroyed gives the number of two-hit blowups as $\sum t_i-e$, because the initial marked vertices are disjoint and new edges arise exactly at marked births. Hence $m=\sum d_i-q+r-(\sum t_i-e)+z$, as claimed. Each fiber carrying marks costs at least three units of $\Delta$, from a marked original or its first marked birth including the zero-hit center.

Apply this to the [catalog's repeated block](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/L04-ANOMALY-CERTIFICATES.md) with $T=11n$. Assume all gauge factors are realized by distinct irreducible curves with the given intersection data, and mark precisely the vertical ones. A full block contributes

$$
(12-3)+(5-3)+2(3-3)+2(2-3)+2=11.
$$

Let $a,b$ count horizontal $E_8,F_4$ and $c$ count pairs with horizontal $G_2$ and vertical $SU(2)$. Removing both members of a pair, or just the $SU(2)$, costs zero. Removing just the $G_2$ costs one. Therefore

$$
3\,\#\{\text{fibers carrying marks}\}\ \le\ \Delta=9a+2b+c-1 .
$$

In particular a neutral ruling probe is impossible for every positive $n$, including the numerical neutral probes available for $n\ge134$. If the critical string budget is imposed, the positive levels on horizontal groups cost at least $8a+26b/5+14c/5\le20$. Thus $9a+2b+c\le19$ (for $a=2$, only one $c$ can be added, and for $a\le1$ the bound is smaller). At most six fibers can carry all vertical gauge curves, regardless of $n$. For $n>0$ a positive-level $E_8$ or $F_4$ or a split pair of the indicated orientation is compulsory.

**A further restriction.** In fact $a=2$ is impossible in this ruled geometry with the string budget. Both horizontal $E_8$ levels must be one, since $496/32+8>20$. They are disjoint sections in the final surface. Their images in the Hirzebruch surface are smooth distinct sections with intersection $k\ge0$, whose self-intersections sum to $2k$ by the ruled intersection form. To reach $-12,-12$ requires $24+2k$ incidences of blowup centers with these two sections, counting twice at common centers. The count is exact since a section and its strict transforms are smooth.

Here is a careful accounting that charges these incidences to $\Delta$. Each section meets each total fiber at one smooth point on a unique multiplicity-one component, by intersection number one. For a fixed original fiber, keep a token on each section currently meeting a marked component. At the start at most two tokens are needed if the fiber is marked, paid by its three units. Each blowup on at least one section has a single vertical parent, marked or unmarked. If its child is unmarked and its parent marked, pay one incidence per involved section from the tokens lost. If both are unmarked the center contributes one unit of $z$. If both are marked the child contributes one unit of $2-t_i$. If only the child is marked the center and child contribute three units, paying for one hit and up to two additional tokens. In cases where only one hit has been paid despite two involved sections, count the common center once instead of twice. Equivalently the argument proves that the number of **distinct** centers on the union of the two sections is at most $\Delta$. Exactly $k$ centers are common by disjointness in the end, so $24+k\le\Delta$, contradicting $\Delta\le18$.

Consequently $a\le1$. With $a=1$, the residual budget is 12, giving $2b+c\le4$ since $26b/5+14c/5\le12$. With $a=0$ the same argument gives $2b+c\le7$. Thus $\Delta\le12$, and **at most four ruling fibers** carry vertical gauge components. For $a=0$ the maximum is two. These are necessary conditions for such a geometric realization. They do not supply a general bound on the length of one fiber or lower the universal anomaly-only tensor cap. The stronger physical program with classification assumptions is [Kim–Vafa–Xu, §§3–4](https://arxiv.org/abs/2411.19155v3). For the anomaly relaxation see [Hamada–Loges](https://arxiv.org/abs/2507.20949). A related proposal using additional completeness assumptions is [Hamada–Kim–Xu](https://arxiv.org/abs/2610.10711).

## A stronger restriction from horizontal curves

Assume also the canonical pairings in the block, so that a gauge curve of self-intersection $-s$ has anticanonical degree $2-s$. **Exactly one $E_8$ is horizontal, and it is a section. No $F_4$ is horizontal. At most three fibers carry all vertical gauge curves.** If there is any horizontal $G_2$, there is exactly one, of degree at least twelve, and all $SU(2)$'s are vertical. If instead any $SU(2)$ is horizontal, it has degree at least seventeen.

Here is an intersection estimate allowing high-degree and singular horizontal images. Select any $k$ pairwise disjoint horizontal gauge curves of total ruling degree $d\ge2$ and sum of negative self-intersection magnitudes $S$. Write $H$ for their sum and $l_j$ for the multiplicity of its then strict transform at blowup center $j$. The image $H_0$ on the original Hirzebruch surface satisfies

$$
-K_0\cdot H_0=H_0^2/d+2d,\quad
 H_0^2=\sum_j l_j^2-S,\quad -K\cdot H=2k-S.
$$

The first identity follows from the usual section and fiber basis. Thus

$$
(d-1)S+2d(d-k)=\sum_j l_j(d-l_j)\le M_d\Delta,\qquad
 M_d=\max\{\lfloor d^2/4\rfloor,d(d-1)/3\}.
$$

For the inequality let $P$ be $d-1$ times the current intersection of the horizontal divisor with the reduced sum of all marked components. It starts at $d(d-1)r$, and ends nonnegative. At a center of multiplicity $l$ incident to $t$ marked parents with new mark indicator $u$, it changes by $(d-1)l(u-t)$. Here $0\le l\le d$ by meeting a fiber. The increment to $\Delta$ beyond the initial $3r$ is $u(2-t)+\mathbf{1}_{t=0}$. If $u<t$, the decrease in $P$ pays at least $l(d-l)$. For $u=t$ the increment to $\Delta$ is one and $l(d-l)\le M_d$. In the last case $u=1,t=0$, the combined cost is $l(2d-1-l)\le d(d-1)\le3M_d$. Summing proves the estimate.

If $a=0$, then $\Delta\le6$. Any pair of disjoint horizontal curves with $S\ge7$ is impossible. For $d=2,3$ substitution proves this, and for $d\ge4$ the cost exceeds $2d(d-1)$. Thus if there is a horizontal $F_4$ it must be the sole horizontal factor, giving $\Delta=1$, impossible since there are marks. Otherwise $b=0$. If $c=0$ this gives negative defect. If $1\le c<4$, a vertical $SU(2)$ is present but $\Delta<3$. For $c\ge4$ select the $c$ horizontal $G_2$'s of these split pairs. Now $d\ge c,\ S=3c$, and the cost $2d^2+cd-3c$ exceeds $2d(d-1)$. This contradiction forces $a=1$.

The $E_8$ level is at most two by the current budget. Level two alone would have $d=2,S=12,k=1$, costing 16, above $\Delta\le12$. The section is therefore forced. Any other horizontal gauge factor is disjoint from it. Taking the two together gives $S\ge14$. The bound with $\Delta\le12$ excludes $2\le d\le5$, since $14(d-1)+2d(d-2)>12M_d$ on this interval. Thus the additional level is at least five. In particular there is no horizontal $F_4$, since $52\cdot5/(9+5)>12$. Two horizontal $G_2$'s would cost at least $2\cdot14\cdot5/(4+5)>12$. Thus $c\le1,\ \Delta\le9$, proving the three-fiber assertion.

Pairing the section with a horizontal $G_2$ gives $S=15$ and $2d^2+11d-15\le9M_d$, forcing $d\ge13$. Its level at least twelve leaves at most $12-14\cdot12/16=1.5$ units for other factors. Even one horizontal $SU(2)$ of level at least five would cost $15/7$. In the absence of horizontal $G_2$'s, $\Delta=8$. Pairing the section with any horizontal $SU(2)$ gives $2d^2+10d-14\le8M_d$, forcing $d\ge18$. This proves the assertions.

**Discriminant corollary.** Suppose in addition that an effective divisor of class $-12K$ contains each gauge curve to multiplicity at least two, as in the ordinary Kodaira discriminant test for nonabelian factors ([Morrison–Taylor, §2](https://arxiv.org/abs/1201.1943)). Its degree on a ruling fiber is 24. After the mandatory $E_8$ section this leaves degree at most 22, so no further horizontal gauge curve can have degree twelve or above. Therefore the **only** horizontal gauge curve is one $E_8$ section and all remaining gauge factors lie in at most two fibers. This last conclusion uses effectivity and multiplicities beyond anomaly cancellation.

[Sharp bound](l04/README.md). A later calculation gives a maximum of two blocks, attained by a Weierstrass discriminant.

[Earlier bound](referee-l04.md). With the exact order-ten condition on every $E_8$ curve the count tightens to one marked fiber and at most five blocks. The proof in the report also dispenses with the current budget under those geometric hypotheses.
