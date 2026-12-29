# Sharp six-dimensional rank and total bounds by a tree energy

**L03, conditional theorem pending independent audit.** In the classical charge model below,
$$
\operatorname{rank}\mathfrak g\le480,\qquad T+\operatorname{rank}\mathfrak g\le489 .
$$
Equality in either forces equality in both and the dimensions and charge graph of [Kim–Vafa–Xu (4.9), Appendix B.1](https://arxiv.org/abs/2411.19155v3). The numbers and example are known. This proof uses a quadratic inequality, derives all possible supports for its hypotheses, and treats all support multiplicities and external flavor allocations at once. It does not assume maximal gauging, one support, a classification of little strings, or the rank bounds being proved. See [energy.py](energy.py) and [saturation.py](saturation.py).

The [unpaired-vertex extension](unpaired.md) removes the extra slot condition at empty sites using a current test at uncharged type 1 vertices. It also includes two additional unitary matter choices.

The [minimal cluster theorem](clusters.md) treats a separate class with exceptional groups. It gives sharp bounds of 296 on rank and 489 on rank plus tensors in that class. The [joint result](joint.md) allows both families in the same system, on distinct supports without cross-family matter, using one anomaly budget.

## Test and scope

Use a primitive null charge $f$ with $b_0\cdot f=2$ and the [positive decomposition hypotheses and tree lemma](../l04/probe.md#the-tree-follows-from-the-charge-test). The ambient signature is $(1,T)$ and all distinct generator pairings are nonnegative integers. All gauge charges have nonnegative levels on $f$. Every vertical gauge factor (level zero) occurs in a support. The other factors are horizontal. The rank and dimension of a simple group count once each, independently of level. Impose
$$
29T+H_{\rm ch}-V\le273,\qquad
\sum_{\rm horizontal}\frac{l\dim\mathfrak g_i}{l+h_i^\vee}\le20 ,
$$
with $l=f\cdot C_i$ and the usual normalization of [Hamada–Loges, Table 1](https://arxiv.org/abs/2507.20949v1).

Take the following classical matter. Write $q$ for defining dimension, $b=-C^2$, $u=b_0\cdot C$, $L$ for defining slots, and $x=q/\lambda$ for a rescaled dimension. In the last row $q$ is even. Use $Sp(k)$ for defining dimension $2k$. The orthogonal and symmetric rows require $q\ge8$.

| Gauge row | $b$ | $u$ | $L$ | $\lambda$ | Other hypers |
|---|---:|---:|---:|---:|---|
| $SO(q)$ | 4 | $-2$ | $q-8$ | 2 | none |
| $SU(q)$ | 2 | 0 | $2q$ | 1 | none |
| $SU(q)$ | 1 | $-1$ | $q-8$ | 1 | one symmetric square |
| $SU(q)$, $q\ge3$ | 1 | 1 | $q+8$ | 1 | one alternating square |
| $Sp(q/2)$ | 1 | 1 | $q+8$ | 1 | none |

Allow full defining bifundamentals and half steps on orthogonal–symplectic links, with nonnegative remaining slots. The pairing at multiplicity $w$ is $\lambda_i\lambda_j w$. These are the ordinary [defining-matter rules](../l04/classical.md#input). The symmetric head can occur only horizontally, by the adjunction equality of the tree lemma. No other representation is shared. This includes the rank-maximizing spectra of the semiclassical calculation with the specified slot rules. At $SU(3)$ in the fourth row the alternating square must be available as a separate hyper. The exceptional $SU(6)$ matter with a half 20 is outside this table.

The main case has every vertex in the chosen supports charged. We also permit uncharged vertices at $b=1,2$ with $x=0$ and $u=2-b$, subject to the explicit condition (2) below. In that enlargement exclude edges $2$–$4$ and keep all $b=4$ vertices charged. This condition on edges is automatic in the charged model, since a $2$–$4$ bifundamental has pairing at least two. Supports with no gauge rows can be dropped.

## Two consequences of the slot counts

For a support $s$ put $n_s=\#\text{vertices}-1$ and let $m_i$ be its positive multiplicities. Then $\sum_s n_s\le T-1$. Let $A$ be its **negative** Gram matrix, with diagonal $b_i$ and off-diagonal entries $-1$ on edges. Thus
$$
 A m=0,\qquad m\cdot u=2.
$$
Let $D_s$ be the anomaly contribution of the vertical factors of $s$ calculated in isolation, counting their external bifundamentals as defining matter. A single charged factor contributes $b_i x_i^2/2+15u_i x_i/2$ plus one for a unitary factor. Each vertical edge costs exactly $x_i x_j$ when the shared copy is removed. Hence
$$
D_s=\tfrac12 x^T A x +\tfrac{15}2 u^T x+\# SU_s. \tag{1}
$$
Any hyper charged under both horizontal and vertical groups already contributes its full dimension in $D_s$. Write $V_h$ for the total horizontal vector dimension. With $t=T-1-\sum_s n_s\ge0$ we have
$$
\sum_s(D_s+29n_s)+29t\le244+V_h .
$$
The right side may overestimate the budget if there is matter charged only horizontally.

Define $r=Ax+8u$. Then for every vertex require
$$
 r_i\ge \sum_{h\ {\rm horizontal}}(C_i\cdot C_h)x_h. \tag{2}
$$
At every charged vertex this holds automatically. Before subtracting the horizontal contributions $r_i$ equals $\lambda_i$ times the number of defining slots left after the vertical links. At an uncharged vertex (2) is an extra numerical test. In particular an uncharged $-2$ next to a charged factor need not satisfy it. Multiplying (2) by the multiplicities gives, on any support,
$$
\sum_i m_i r_i=16,\qquad \sum_h l_h x_h\le16 . \tag{3}
$$
Thus the horizontal rank is at most 16 and $V_h\le496$. For the last inequality an orthogonal factor costs $q$ of the 32 doubled units and gives $q(q-1)/2$ vectors. A unitary or symplectic factor costs $2q$ and gives at most $q^2-1$. Each return is at most $\binom{\mathrm{cost}}2$. The case without any chosen support is harmless. Then all factors are horizontal, of total rank at most 20 by the current bound. Directly $V_h\le780$ by the same dimension estimates using level-one costs $q/2$, $q-1$ and $q(q+1)/(q+4)$ respectively. For example dimension divided by level-one cost is $1+h^\vee$, at most 39 for these costs at most 20. Gravity suffices in this case.

## Deriving the trees

Normalize $A$ to have diagonal two. The resulting weighted adjacency matrix has positive eigenvector $(\sqrt{b_i}m_i)$ with eigenvalue two. An edge of types $i,j$ has weight $2/\sqrt{b_i b_j}$. A proper connected subtree cannot itself have a positive eigenvector of eigenvalue two, as is seen by taking its inner product with the restriction of the full positive vector.

A $1$–$1$ edge already has weight two and gives only the two-vertex tree. All other edges have weight one except $1$–$2$ of weight $\sqrt 2$. Call these last edges heavy. A vertex of type 1 has degree at most two by the tree lemma. The list below uses digits for $b$, powers for repetition, and starts all free indices $j$ at zero. The labels D and E refer to affine diagrams and do not specify gauge algebras.

* **No heavy edges.** The colors alternate 1 and 4. A path of unit weights does not have eigenvalue two. A vertex of degree four already forces the four-leaf star. Two trivalent vertices with their connecting path and two leaves each already give eigenvalue two, with vector two along the path and one at the leaves. The branch vertices have type 4. The result is $D_n$ for even $n\ge4$, with $n+1$ vertices. For a single trivalent vertex the three arm lengths $d_i-1$ obey $\sum 1/d_i=1$ by linear interpolation to zero one step beyond the leaves. The possible triples are $(3,3,3),(2,4,4),(2,3,6)$. The first has $m\cdot u=0$ and the last two give $E_7,E_8$.
* **Two or more heavy edges.** The shortest path including two already has eigenvalue two. Its endpoints have eigenvector entry one and all internal vertices have entry $\sqrt2$. This gives $C_j=1\,2^j\,1$, including the separate $j=0$ case above, or $L_j=2\,1\,(4\,1)^j\,2$.
* **One heavy edge and a branch.** Use a closest branch, the path to and including the heavy edge, and two more leaves at the branch. The eigenvector takes value two along the ordinary path, one at the two leaves and $\sqrt2$ at the far end. The subtree must be the whole tree. The possibilities are $A_j=2\,2\,2^j\,1$ with another 2 at the second vertex and $B_j=1\,4\,(1\,4)^j\,1\,2$ with another 1 at the second vertex.
* **One heavy edge and no branch.** If the two sides have $p,q$ vertices, linear interpolation gives $(1+1/p)(1+1/q)=2$, so the lengths are two and three in either order. This gives $F_1=22214$ or $F_2=22141$.

In all cases the code constructs and checks the positive primitive $m$ and $m\cdot u=2$. The positive kernel is one-dimensional. No two vertices of type 4 can meet, since each would need more defining slots than its dimension minus eight. The list in particular gives $2s_4\le n_s$ for $s_4$ vertices of type 4.

Now $D_s\ge-28s_4$. Indeed $2D_s=x^T r+7u^Tx+2\# SU_s$. For a type 4 vertex of dimension $q$, set $R=q-8-\sum k$ over neighboring vertical $Sp(k)$ factors. Then its contribution to $2D_s+56s_4$ is $(q-7)R-7\sum k$. Each adjacent $Sp(k)$ has the positive term $14k$ and can be used at most twice. Thus $D_s+29n_s\ge15n_s$, and (3) and gravity give
$$
15\sum_s n_s+29t\le740 .
$$
This is the origin of the **49** cutoff in the verifier.

## Energy inequality

For an upper bound on the vertical rank $R_s$, use $\rho_i=1$ except $\rho_i=1/2$ at type 1 vertices touching a 4. Indeed their charged option is symplectic. Put
$$
 \beta=\frac{15}{m\cdot\rho},\qquad
 w=\tfrac{15}2u-\beta\rho,\qquad r^*=\tfrac12u+\beta\rho .
$$
Thus $R_s\le\rho\cdot x$, $m\cdot w=0$ and $m\cdot r^*=16$. For an edge $ij$ let $B$ be either side of the cut and write $[a]_B=\sum_{v\in B}m_v a_v$. Then
$$
D_s+29n_s\ \ge\
\beta R_s+c_s+\sum_{ij}\frac{[r-r^*]_B^2}{2m_i m_j},\qquad
c_s=29n_s-\sum_{ij}\frac{[w]_B^2}{2m_i m_j}. \tag{4}
$$
To see the identity behind (4), set $y_i=x_i/m_i$. The matrix $\operatorname{diag}(m) A\operatorname{diag}(m)$ is the weighted tree Laplacian with conductances $m_i m_j$. Orient each cut with $i\in B$. Summing its equations over $B$ gives $[Ax]_B=m_i m_j(y_i-y_j)$. Also $w\cdot x=\sum [w]_B(y_i-y_j)$ by telescoping from any root and $[w]_{\rm all}=0$. Complete the square in $\tfrac12 x^TAx+w\cdot x$ and use $Ax+w=r-r^*$. The only slack used here is the dropped unitary count and the rank majorant.

For a horizontal orthogonal factor of dimension $J\ge24$, (3) forces level one. In each support it must meet a multiplicity-one vertex exactly once. That vertex must have type 1 since a type 2 contact has pairing at least two, and an uncharged type 2 would violate (2). There are no orthogonal–orthogonal links. At that site $r_i\ge J/2$. Orient every cut with $B$ **away** from this distinguished vertex. Then $[r]_B\le16-J/2$. Thus we can keep the following lower bound on the nonnegative sum in (4),
$$
P_s(J)=\min_{\rm sites}\sum_{ij}
\frac{\max(0,[r^*]_B+J/2-16)^2}{2m_i m_j}.
$$
If there is no such site the support is excluded. Take $P_s=0$ when no large horizontal orthogonal factor occurs.

## Combining supports

Suppose that at least one of the two rank quantities reaches its claimed maximum. With $R_v=\sum R_s$ we have $R_v\ge464$ or $R_v+\sum n_s+t\ge472$ by (3). Pick a support with the smallest $\beta$. All other supports contribute at least $\beta R_s+c_s+P_s$ for this smaller slope. All slopes are below 29. The verifier checks $c_s-\beta_s n_s\ge43/2$ using each support's **own** slope $\beta_s$. Thus at the selected support, gravity requires
$$
V_h\ge \underbrace{\beta\min(464,472-n_s)+c_s+P_s-244}_{\text{selected support}}
+\tfrac{43}2(\#\text{other supports})+(29-\beta)t . \tag{5}
$$
For the rank-only target the unused tensor penalty could even be $29t$.

[energy.py](energy.py) enumerates 170 support shapes from the list through $n_s=49$. For the horizontal bound it uses an integer knapsack of 32 doubled units as in (3). In the first column there is no $J\ge24$, while in each later column we first allocate $J$ units to that factor. The last row is the **floor** of the smallest selected-support term of (5) across all admissible shapes.

| Largest such $J$ | none | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum $V_h$ |289|304|308|333|354|381|406|435|465|496|
| Floor of required minimum |289|401|410|419|428|439|449|460|472|484|

In the first column the exact minimum $15061/52$ exceeds 289. Only $J=32$ survives, and only on the $E_8$-shaped graph with $\beta=1$, $n_s=8$, $c_s=92$ and $P_s=172$. The gap of twelve excludes any other support and any $t>0$. Hence $T=9$.

## The equality case

The sole horizontal factor is now $SO(32)$. Label the $E_8$ tree starting at the trivalent vertex, followed in order by the three arms, moving outward. Their lengths are one, two and five. Then
$$
\begin{aligned}
 b&=(4,1,1,4,1,4,1,4,1),\\
 m&=(3,3,4,1,5,2,3,1,1).
\end{aligned}
$$
Only the last type-1 site has multiplicity one. Equation (3) forces $r=16e_{\rm last}$. One solution of $Ax=r-8u$ is
$$
 x_*=(88,80,112,32,144,64,96,40,48).
$$
All solutions are $x_*+\lambda m$. The horizontal factor supplies 24 defining slots, so the half link at the last vertex requires $(48+\lambda)/2\le24$. This gives $\lambda\le0$. The rank, including 16 horizontally, is at most $480+15\lambda$. Thus reaching either target requires $\lambda=0$, with every site charged. The defining dimensions are
$$
(176,80,112,64,144,128,96,80,48\,;\,32)
$$
in this order. They give precisely the known model. The statement identifies this spectrum and support configuration up to the indicated labeling. It makes no uniqueness assertion about quantum gravity completions.

[saturation.py](saturation.py) constructs the ten integral charges as a basis with the displayed intersections. It verifies the integral Gram inverse, $b_0=\sum_i x_i C_i/8$ including the horizontal factor with $x_h=16$, common positive timelike tension, all defining slots, $H_{\rm ch}=V=55040$ and 12 neutral hypers. The signature follows from the negative tree quotient and the horizontal pairing one with its radical. Horizontal current is 16.

~~~sh
python3 research/l03/energy.py
python3 research/l03/crosscheck.py
python3 research/l03/saturation.py
~~~

[crosscheck.py](crosscheck.py) also generates the trees by a second method. Root at a type 1. For a branch with top weight $b$ and child responses $r_i$, the multiplicity ratio to its parent is $1/(b-\sum r_i)$ by balance. Require a positive denominator, a ratio at most the parent weight, and response sum one at the root. Keep primitive weights with adjunction sum two. This finds the same 170 shapes through 49 and continues to all 238 through 68 for the extension, with at most two children at a type 1 and otherwise at most four neighbors by the weighted star test. The script also checks the coefficients of the completed square by solving the anchored linear system and evaluating the raw quadratic form. These are internal checks.

This does not yet bound rank for arbitrary enhanced exceptional clusters, charged matter beyond the table, or unrestricted unpaired $-2$ contacts. The broader [negative-square tensor result](../l04/negative.md) does not use (2).
