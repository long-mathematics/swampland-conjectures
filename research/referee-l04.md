# L04 referee report and a stronger geometric bound

**Subsequent result.** The [sharp bound and construction](l04/README.md) give $n\le2$ under the same hypotheses. The intermediate estimates below are retained for their proofs.

**Verdict.** The identity, the horizontal estimate and the numerical consequences in [vertical.md](vertical.md) check out. With the additional ordinary Kodaira order on the $E_8$ curves one obtains a stronger family-specific bound. It needs no assumption about the existence or unitarity of a probe string. The first count gives $n\le8$. A second count using directed adjacencies sharpens this to **$n\le5$, hence $T\le55$** in this family.

## A discriminant argument without the current budget

Keep the ruled blowup geometry, the given irreducible gauge curves, canonical pairings, and repeated-block data with $n>0$. Assume an effective integral divisor $D\sim-12K$. Intersecting a gauge curve with the effective remainder after removing its full coefficient gives lower bounds 10 and 8 on the $E_8,F_4$ coefficients. In a $G_2,SU(2)$ pair the coefficients $g,s$ satisfy $3g-s\ge12$ and $2s\ge g$, hence $g\ge5,s\ge3$. Intersect with a general fiber to get $10a+8b+5c\le24$ in the notation of the note.

For $a=2$ both curves are sections, and $b=c=0$ gives $\Delta=17$. The horizontal inequality with $(d,k,S)=(2,2,24)$ requires at least 24. For $a=0$, $2b+c\le6$ gives $\Delta\le5$, and the exclusion in the note applies unchanged. Thus $a=1$, $2b+c\le3$, $\Delta\le11$. Degree two for this curve would cost 16, so it is a section $H$. The note's two-curve estimate forces any other horizontal factor to have degree at least five, contradicting $10+3\cdot5>24$. This proves the one-section conclusion from effectivity alone.

## Exact order ten forces one marked fiber and $T\le88$

Assume in addition that every $E_8$ curve $C$ has coefficient **exactly ten** in $D$. This is ordinary Kodaira type $II^*$, as in [Morrison–Taylor, Table 1 and §2](https://arxiv.org/pdf/1201.1943). The effective remainder $D-10C$ has zero intersection with $C$, hence is disjoint from it. Every neighboring vertical component $B$ in a reducible fiber is absent from $D$. If $B^2=-b$, then

$$
12(2-b)=D\cdot B\ge10.
$$

It follows that $B^2=-1$, and $B$ meets no other gauge curve since all coefficients are at least three.

Let $f$ count original fibers carrying marks, $h$ count marked exceptional births with zero marked parents, $w=z-h$ count unmarked zero-hit births, and $x$ count marked one-hit births. Then

$$
8=\Delta=3(r+h)+w+x,\qquad r+h\ge f.
$$

In each marked fiber the component meeting $H$ is a $(-1)$-curve meeting no mark. If exceptional, it was never hit after birth and was born at an unmarked center. If original, its only blowup created an unmarked child, since otherwise that mark would still meet it. Hence $w\ge f$. Two marked fibers would force $r+h=2$ and $x=0$. With no one-hit marked birth no marked edge can ever arise, hence no marked two-hit birth is possible either. This contradicts $q=6n-1\ge5$. Thus $f=1$.

Write $U$ for the number of unmarked one-hit births and $\delta=2h+x=8-3r-z$. Since $q=6n-1$, $e=2n$ and $\sum d_i=27n-12$, the two-hit count is $2(q-r)-\delta-e$, and the total hit count is $\sum d_i-q+r$. Subtract twice the two-hit count and then $x$ to get

$$
U=n+1+2r-z+2h=n+1+2r-w+h.
$$

For a vertical $E_8$ and each marked parent present at its birth, follow the path between the two in the fiber tree. Subsequent blowups can only subdivide that path or attach branches. The final immediate neighbor in that direction is an unmarked $(-1)$-curve meeting no other mark. It must have been inserted at a node between the $E_8$ and an unmarked component, since it lies strictly between the two original vertices and has never been hit since its birth. This uses one event in $U$. These charges are distinct for different directions and different $E_8$'s, since no neighbor touches two marks.

Each original or zero-hit vertical $E_8$ also costs at least one event in $U$. If it ever acquires a marked neighbor use the same path argument. If it never does, all its subsequent hits, at least eleven, are unmarked one-hit births. Finally, for each marked original fiber the section starts on a mark and ends off all marks, so it must exit via an unmarked one-hit birth at a smooth point of the fiber. A section meets the total fiber with degree one and cannot pass through a node. These charges are distinct from all node charges. In the exceptional counting case with eleven or more choices pick a different hit from the one reserved section exit.

Let $r_E,h_E$ count the original and zero-hit vertical $E_8$'s, and $\delta_E$ their total exceptional birth deficit summed over all vertical $E_8$ births. The charges imply

$$
U\ge2(n-1-r_E)-\delta_E+r_E+h_E+r
\ge 2(n-1)-\delta+h,
$$

using $r\ge r_E$ and $\delta-\delta_E\ge2(h-h_E)$. Substitution now gives

$$
n\le11-r-h-2w\le8,\qquad T=11n\le88.
$$

This is a necessary condition for the specified geometric family. Attainment and any improvement to the universal anomaly-only bound remain open here.

## Counting hits on the vertical $E_8$ curves gives $n\le5$

Continue under the exact-order-ten hypothesis and use the notation of the preceding proof. In particular $f=1$ counts marked fibers, $U$ counts unmarked one-hit births, $w$ counts unmarked zero-hit births and $x$ counts marked one-hit births. Put

$$
\rho=r+h,\qquad N=n-1,\qquad A=r_E+h_E.
$$

There are $\rho$ marked roots, meaning marked originals and marked zero-hit births. Write $x_E$ for the number of marked one-hit births whose child is an $E_8$. The number of marked two-hit births is $L=6n-1-\rho-x$. We have

$$
3\rho+w+x=8,\qquad w\ge1,\qquad
U=n+1+2r+h-w .
$$

Put $P=2N-2A-x_E$, the number of incidences with marked parents at all vertical $E_8$ births. The preceding distinct charges gave

$$
U\ge P+A+r,\qquad n\le 3+\rho-w+A+x_E. \tag{1}
$$

### Two marked roots

Since $1\le\rho\le2$, first suppose $\rho=2$. Then $x=w=1$. Indeed $x=0$ would prevent any marked adjacency and hence all marked two-hit births. With just one marked one-hit birth, one root never acquires a marked neighbor. The one-hit birth can attach to only one root, and a marked two-hit birth can only subdivide a preexisting marked edge. The isolated root must be an $F_4$ or an $E_8$, since each of the other types has a marked partner in the final graph. All hits on it are unmarked one-hit births, at least four for $F_4$ and at least eleven for $E_8$. At most one of these is a reserved section exit, and at most one is the root charge in (1), the latter only for $E_8$. No charge at another $E_8$ is a one-hit event on this root. Thus (1) improves by three units, giving

$$
n\le 3+\rho-w+A+x_E-3\le \rho-w+\rho+x=4.
$$

### One marked root

Assume now $\rho=1$. Let $Y$ count marked one-hit births with an old vertical $E_8$ as their marked parent, and $Y_E$ those among them whose child is also an $E_8$. We claim

$$
U\ge P+Y_E+r,\qquad Y\le x-x_E+U-P-r. \tag{2}
$$

For the first inequality, retain the $P$ node charges and the $r$ smooth section exits, dropping the root charges of (1). Each of the $Y_E$ births produces an additional node charge.

* At a smooth point of the fiber, the birth creates a fresh branch at the old $E_8$ toward the new $E_8$. Its final immediate neighbor on this branch costs an unmarked one-hit birth at a node, by the preceding path argument.
* At a node the new $E_8$ has a second parent, unmarked. That parent already lies in a reducible fiber and has self-intersection at most $-1$ just before the birth, hence at most $-2$ afterward. It cannot be the final immediate neighbor of the new $E_8$. The final neighbor in its direction must therefore have been inserted at a node. Being an untouched $(-1)$-curve meeting the $E_8$ and no other mark, it was born at an unmarked one-hit event.

The fresh branches on old vertices and the extra directions on new vertices are all distinct from directions counted in $P$. Directions at a fixed vertex remain distinct under subdivision, and no final neighbor in question can serve two $E_8$'s. This proves the first inequality. The second follows from $Y-Y_E\le x-x_E$.

Track directed adjacencies from a vertical $E_8$ to any mark during construction, counting both directions on an $E_8$–$E_8$ edge. None exist initially or finally. The new $E_8$'s introduce $P$ outgoing adjacencies at birth. At old $E_8$'s a marked one-hit birth adds one in the $Y$ cases counted, a marked two-hit birth replaces each lost adjacency by another, and an unmarked two-hit birth destroys one per incident $E_8$. No other event changes the count at old $E_8$'s. Hence unmarked two-hit births contribute exactly $P+Y$ hits to vertical $E_8$'s.

A marked two-hit birth contributes at most one such hit unless it destroys an $E_8$–$E_8$ edge. At most $P$ such edges are ever created, since one endpoint must be a new $E_8$ with the other as a marked parent. More precisely the number is at most $P-x_E+Y_E$, since only $Y_E$ of the $x_E$ one-hit $E_8$ births create such an edge. The required $11N+r_E$ hits on vertical $E_8$'s therefore satisfy

$$
\begin{aligned}
11N+r_E
&\le U+(P+Y)+Y+(L+P)\\
&\le 3U-2r+2x-2x_E+L\\
&=9n+10-h-4w-2x_E .
\end{aligned}
$$

The first line groups unmarked one-hit, unmarked two-hit, marked one-hit and marked two-hit births. The second uses (2). Thus $2n\le21-h-4w-2x_E-r_E$. Adding twice (1) gives

$$
4n\le 27+2r+h-6w+r_E+2h_E\le24,
$$

because $r+h=1$, $r_E\le r$, $h_E\le h$ and $w\ge1$.

Equality at $n=6$ would require $w=1$, $A=1$, and equality in (1), so $x_E=2$. Then $P=6$ and $U=P+A+r$. By (2), $Y_E\le1$. The sharper edge count $P-x_E+Y_E\le P-1$ saves at least one in the first line of the hit bound, a contradiction. This proves $n\le5$ and $T=11n\le55$ under the stated hypotheses. This necessary condition leaves attainment open.

## Checks of the original argument

The marks must follow the strict transforms of the selected final components throughout their lives. A blowup at a node removes one old adjacency and adds two new adjacencies in the reduced fiber tree. Counting only marked endpoints gives exactly the two-hit formula, including when the child is marked. Multiple fibers in the scheme-theoretic sense need not be assumed reduced. The section argument uses multiplicities in the total fiber, while the combinatorial count uses its reduced support.

For the horizontal inequality use the class $dS_0+bF$ in the section and fiber basis. Then $-K_0\cdot H_0=H_0^2/d+2d$ independently of the Hirzebruch index. A center of multiplicity $l$ subtracts $l^2$ from self-intersection and $l$ from anticanonical degree. Thus the equality in the note is exact even for singular images. In the potential estimate, the increase of $P$ is $(d-1)l(u-t)$. Adding this to $l(d-l)$ gives at most zero when $u<t$, at most $M_d$ when $u=t$, and at most $d(d-1)$ when $u>t$ by integrality of $l$. The starting potential is at most $3M_dr$. This proves the bound. It also replaces the separate token proof for two horizontal sections immediately by taking $d=k=2$, $S=24$ and $\Delta\le18$.

The stated current costs use $k\dim G/(k+h^\vee)$, with level equal to ruling degree. The minimum positive costs are $8,26/5,14/5,1$. For $d\ge4$, $M_d=d(d-1)/3$. The last two threshold inequalities then reduce to $d^2-14d+15\ge0$ and $2d^2-38d+42\ge0$. They first hold on the relevant range at 13 and 18, giving the stated additional levels 12 and 17. The earlier current argument assumes a physical unitary worldsheet with the indicated current realization. The geometric discriminant argument above is independent of this assumption.

## Prior work and limits

* [Hamada–Loges](https://arxiv.org/pdf/2507.20949) identify the extremal anomaly spectrum and the bound 3003. The [pinned numerical probe note](https://github.com/long-mathematics/swampland-conjectures/blob/e2178d14e3e54ba6936512a6d31ce5a0ca467a7a/L04-ANOMALY-CERTIFICATES.md) fixes the block conventions. Its threshold 134 concerns one embedding. There is no implication that a numerical null charge has a ruling representative.
* [Kim–Vafa–Xu, equations (2.9)–(2.14) and §4](https://arxiv.org/pdf/2411.19155v3) give the current constraints and a larger program using BPS cone and classification input. Their equation (4.1) has twelve tensors per full repeating $E_8$ conformal-matter unit, counting shared endpoints. The present condition $T=11n$ is essential. The estimate here cannot be applied to their model with 193 tensors.
* [Morrison–Taylor, §§3–4 and Tables 1–3](https://arxiv.org/pdf/1201.1943) already develop residual intersection tests, restrictions on connecting $(-1)$-curves and repeated chains. Their [toric classification](https://arxiv.org/pdf/1204.0283) is relevant overlap. [Birkar–Lee, Theorem 1 and §§2–3](https://arxiv.org/pdf/2507.06317) use a tree of blowups to study a Picard bound of 568 for a rational surface with an appropriate log Calabi–Yau boundary. These are important precedents for graph counting.
* [6d Supergravity Blocks, §§3–4](https://arxiv.org/abs/2607.05496) develops a classification and gluing approach for non-Higgsable gravity blocks. I inspected the [available text](https://www.researchgate.net/publication/408572059_6d_Supergravity_Blocks) but did not enumerate the associated data or certify which subcases they may exclude. [Hamada–Kim–Xu](https://arxiv.org/abs/2610.10711) study reconstruction of the BPS cone. I could verify its topic from indexed material, without checking its full argument. Neither work is an input to this proof.

Searches for the repeated anomaly block, ruled-surface blowup counts, explicit tensor bounds, and recent Hexagon work did not reveal the same marked-fiber inequality at this scope. An exclusion could also follow from a broader classification with additional hypotheses. This is a bounded priority check. The counting result is an internal research argument requiring independent review.
