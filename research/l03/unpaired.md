# Removing the slot test at uncharged vertices

**L03 conditional theorem, independent audit pending.** The [sharp rank, total and equality theorem](README.md) holds with the following changes. In particular, an uncharged $-2$ can touch a large unitary group without an artificial slot budget.

* Drop (2) at every uncharged vertex. Write $U,M$ for uncharged vertices of types 1 and 2 respectively. At each $U$ require total current at most eight from the gauge groups meeting it, at their actual intersection levels. Require no current test at $M$. Exclude $M$ contacts with orthogonal gauge groups, including horizontal ones.
* Use all the [classical rows and sharing rules here](../l04/classical.md#input). Thus $SU(3)$ at type 1 can share any of its twelve defining hypers. At type 1 also allow $SU(6)$ with fifteen defining hypers and a separate half 20. Only the specified defining products are shared. All type 4 vertices remain charged.

Keep the null decomposition, current on $f$, anomaly and other charge assumptions of the [first proof](README.md#test-and-scope). Use its $b,m,x,u,\rho,r,r^*,\beta,c$ and tree labels below. A **type** is the positive number $b=-C^2$. Write $P$ for a charged vertical 1 and $Z$ for a charged vertical 2. Denote the sum of cut squares in (4) by $P_s$ with support subscript $s$. Write $W=V_h-H_{\rm pure}$ where $H_{\rm pure}$ counts the dimensions of hypers charged only under horizontal factors.

## Costs without a sign assumption at empty sites

At charged sites (2) holds with an extra $-\epsilon_i$ on the right, with $\epsilon_i=1$ for the above two additional choices and zero otherwise. Equation (1) gains one unit at each $SU(6)$ with the half 20. In particular (4) holds unchanged. We still have $D_s\ge-28s_4$. In the proof using $2D_s$, each site with $\epsilon_i=1$ meets no vertical 4 and has $r_i+7u_i\ge6$. An uncharged site contributes zero to $x^Tr$ regardless of sign. This argument uses only the actual slot counts at charged sites.

With the rank and dimension bounds 20 and 780 from the current on $f$ we get
$$
15\sum_s n_s+29t\le1024 .
$$
The case of no supports follows immediately. Otherwise the same trees suffice through $n_s=68$. The following finite comparisons are made over the rationals in [unpaired.py](unpaired.py). The [leaf elimination check](crosscheck.py) also works at this limit.

Suppose the rank is at least 480 or the rank plus $T$ at least 489. Select a support $s$ of minimum slope $\beta=\beta_s$. Then
$$
\begin{aligned}
G_s&=\beta\min(460,468-n_s)+c_s-244,\\
W&\ge G_s+P_s+(29-\beta)t+
\sum_{j\ne s}\big(c_j-\beta n_j+P_j+(\beta_j-\beta)R_j\big).
\end{aligned}\tag{6}
$$
Indeed the vertical rank is at least $460$ or at least $468-\sum n_j-t$. Here $R_j$ is the vertical rank in support $j$. As in (5) each other support adds at least $43/2$. For the 238 shapes the minimum of $G_s$ is $14941/52>287$, attained at $A_{10}$.

## Selected D or E

There are no $M$ sites. At $U$ the vertical neighbors are all orthogonal with current cost $x_i$ each. Thus $r_U=8-\sum_{i\sim U}x_i\ge0$ covers the horizontal current there. Each such site spends at least four on a vertical neighbor. At every charged site $r_i\ge0$ by (2) since no extra choice meets an orthogonal vertex.

For a horizontal factor let $a$ be its level-one current and put $y=x$ if $a>4$, $y=\min(x,a)$ otherwise. If $a>4$ it cannot touch $U$. If $a\le4$ a single incidence at $U$ costs at least $y$ even if the level is larger. Summing against $m$ gives
$$
16=\sum m_i r_i\ge\sum_h y_h.
$$
Here $y$ dominates the rank and $2y$ is integral. For an orthogonal factor of dimension $J\ge24$ its full cost $lJ/2$ must be included, so $J\le32$ and $l=1$. Its site is a charged 1. Thus the cut estimate and (5) of the first proof apply, now using a knapsack in units of $2y$.

| $J$ | none at least 24 |24|25|26|27|28|29|30|31|32|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Upper bound for $V_h$ |289|304|315|340|361|386|409|438|465|496|
| Floor of minimum required |309|401|410|419|428|439|449|460|472|484|

Again only the single $E_8$ shape with $SO(32)$ survives. Nonnegativity of $r$ on this support forces the same $r=16e_{\rm last}$ and the same [equality analysis](README.md#the-equality-case).

## What can pay for the other shapes?

Take a horizontal factor of largest Lie algebra dimension $v$. Charge it at level one or at level two as a lower bound for any higher level. Give the remaining factors dimensions at most $v$ and charge them level-one current, rounding **all** costs down to tenths. Maximize dimension by the unbounded integer knapsack of capacity 200. For $SO(q),SU(q),Sp(q/2)$ use dual Coxeter numbers $q-2,q,q/2+1$. The condition $V_h>287$ leaves only these possibilities for the chosen factor, always at level one.

* $SO(q)$ with $18\le q\le40$.
* $SU(q)$ with $q=13$ or $15\le q\le21$. At type 1 the unshared square already costs at least $q(q-1)/2$ and leaves $W\le287$. Thus this factor must have type 2.

Call the dimension bound for the particular case $V$. Each support meets the chosen factor once at a site $i$ with $m_i=1$, by nonnegative integral intersections. We use two ways of charging for such a contact. For a cut with side $B$ containing $i$ and $[r]_B\ge h$, keep
$$
\frac{(h-[r^*]_B)_+^2}{2m_a m_b}\tag{7}
$$
in $P_s$ for the cut edge $ab$, where $z_+=\max(z,0)$. Alternatively, if only $r_i\ge h$ is known, use all incident cuts together. Cauchy–Schwarz and $\sum_{j\sim i}m_j=b_i$ give
$$
P_s\ge\frac{(h-r_i^*)_+^2}{2b_i}.\tag{8}
$$
Indeed the cuts oriented outwards have residuals adding to $-(r_i-r_i^*)$. For a leaf (7) on the singleton gives (8).

## Large horizontal orthogonal group

Set $h=q/2>8$. The contact cannot be $U$ by its current bound, or $M$ by hypothesis. A pairing of one requires a half step to a symplectic $P$, with $r_i\ge h$. The available selected shapes are $B_j,C_j,F_2$. Their possible contacts are leaves, interchanged by symmetry if there are two.

Use (7) on the leaf. On $B_j$ include also the cuts with the contact, its sibling and successive initial segments of the path starting at the fork, up through the last type 4. Each additional vertex included has $r\ge0$. In fact any empty one has only orthogonal neighbors and is covered by the $U$ current bound. On $C_0$ the contact has $x_i\ge h-8$. For $q\ge37$ this requires even $x_i\ge12$, so its neighbor cannot be $U$ by the level-one symplectic current $x_i(x_i+1)/(x_i+4)>8$. A charged neighbor would have $r\ge-1$, impossible since $r_i+r_{\rm neighbor}=16$.

The resulting $G_s+P_s$ exceeds $V$ except possibly for $C_j$, $j\ge1$, with $36\le q\le40$. If the next vertex is charged, it is a $Z$ with $r\ge0$. Adding the second cut in (7) suffices. If there is any other support, it too must have the prescribed contact. Its $c_j-\beta_j n_j$ plus just the contact leaf cut suffices, even minimizing over all possible other shapes. In this range no D or E is possible because it would force $q\le32$.

It remains to check a single $C_j$ with the next vertex empty. The symplectic leaf contributes $x_i(x_i+15)/2$ to $D_s$ with no internal edge subtraction. The rest is nonnegative by (1), since there are no 4's and the remaining principal matrix is positive semidefinite. At least $q(q-8-x_i/2)$ dimensions of matter on the horizontal orthogonal group are pure horizontal, as the contact uses only $x_i/2$ of its slots. The other horizontal vectors have total dimension at most eight. Completing a square gives
$$
D_s-W\ \ge\ \frac{q(q-15)}2-\frac{(q/2-15/2)^2}{2}-8\ >273.
$$
This contradicts gravity.

## Large horizontal unitary group

Call a support active if its contact with this factor is charged. At least one is active, since otherwise $H_{\rm pure}\ge2q^2$ and $W\le287$. At an active contact we have a full defining product to $P$ or $Z$. Use (8) with $h=q$ except that at a 1 with $q\le15$ use $h=q-1$ for the extra slot. The rank contribution is at least $q/2-1$ at $Z$ and at least $(q-8)/2$ at $P$ for $q\ge16$, by the slots. For smaller $q$ at $P$ simply use zero.

Two exclusions for $q\ge19$ sharpen the calculation. On $C_0$ an active site would need $x_i\ge11$, exceeding the current allowed at an adjacent $U$ for either unitary or symplectic matter. A charged neighbor gives $16\ge q-1$, also impossible. On $C_1$ an active central $Z$ has $x_i\ge10$, again excluding adjacent $U$. Two charged neighbors give $16\ge q-2$, impossible.

For every selected shape other than D or E with $G_s\le V$, test an active **other** support $j$ of slope at least $\beta$. The lower bound
$$
G_s+c_j-\beta n_j+\frac{(h-r_i^*)_+^2}{2b_i}+(\beta_j-\beta)R_{j,\rm lower}
$$
exceeds $V$ in every case. The minimum difference is $1395/832$ at $q=21$ with selected $A_{10}$ and other $L_0$. Thus the selected support is the only active one.

For the selected support alone, (8) suffices except at $q=20,21$ on $A,B,L$, always at a type 2 leaf with neighbor of multiplicity two. The following extra cuts give strict inequalities in these cases.

* On $B,L$ the next vertex is a 1 with a type 4 beyond it. The contact $Z$ has $x_i\ge10$, excluding an empty 1 by current. Thus the next vertex is symplectic with $r\ge0$. Include (7) for the first two vertices, with $h=q$.
* On $A$ write $f'$ for the fork, $k$ for the sibling leaf and $d$ for the first vertex of the trunk. All have type 2, of multiplicities $2,1,2$ respectively. If all three are charged, include (7) for $\{i,f',k\}$ and $\{i,f',k,d\}$, with $h=q$.

For the latter case with an empty vertex, uniqueness of the active support gives $H_{\rm pure}\ge q(2q-x_i)$. Thus $x_i>2q-(V-287)/q>34$. Put $F=x_{f'}$. In all remaining cases $\beta\le1$. The first cut contributes $(2x_i-F-\beta)^2/4$. If the fork is empty set $F=0$. If the sibling is empty add $(F+\beta)^2/4$ from its cut, giving a sum at least $x_i^2/2$. If the first trunk vertex is empty add $(2F-4\beta)^2/8$ from the cut after the fork, giving a sum at least $(2x_i-3\beta)^2/6$. Each of these bounds suffices. This finishes the implication.

~~~sh
python3 research/l03/unpaired.py
python3 research/l03/crosscheck.py
python3 research/l03/saturation.py
~~~

The [negative-square tensor calculation](../l04/negative.md) permits more general matter and graph types. A rank bound on its full table and the physical reduction to the hypotheses here are separate questions.
