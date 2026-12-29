# A conditional tensor cap from decompositions of a null probe

**L04.** Internal research argument and [exact arithmetic certificate](cap.py), pending independent audit. In the nonabelian anomaly relaxation below, adding an explicit decomposition and neighbor test to the null-string budget gives **$T\le1939$**. It applies to mixed spectra. The bound is sharp for the five aggregate inequalities used at the last step. We do not know the optimum of the full probe test.

The [older numerical examples](../../L04-ANOMALY-CERTIFICATES.md) show why a null lattice vector and its current budget alone leave $3003$ possible. The [two-block theorem](README.md) makes much more specific geometric assumptions. Here we assume neither a discriminant nor a surface, and we do not enumerate little string theories.

**Matter caveat.** The [chain audit](matter.md) gives two local counterexamples to the simple-row reading of (4.6) and an auxiliary-coordinate repair for isolated chains. Keep the four inequalities below as explicit premises.

## Exact input to the implication

Use the nonnegative integral counts $N$ from [Hamada–Loges v1, Table 2 and (2.12)–(2.14)](https://arxiv.org/abs/2507.20949v1), in column order
$$
12,\ 8,\ 7,\ 6,\ 5,\ 4,\ 3,\ 32,\ 322,\ 3222,\ 1^\perp.
$$
A cluster $32\cdots2$ has one charge of square $-3$ and the displayed number of attached charges of square $-2$. The last count is separate. Mark the distinct charges in the first ten counts. We use the following inequalities as **inputs**, taken from (3.36), Table 4 rows 1, 2 and 9 and (4.6)–(4.7) of that paper, together with the gravitational bound. In particular this implication does not certify their lens-space restriction or their estimate on matter with multiple charges.

| Row | 12 | 8 | 7 | 6 | 5 | 4 | 3 | 32 | 322 | 3222 | $1^\perp$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $Y$ |248|133|105|78|52|28|8|9|11|13|27|
| $L_1$ |9|5|4|3|2|1|0|0|0|0|1|
| $3L_2$ |26|14|11|8|5|3|1|1|1|2|3|
| $6L_9$ |51|27|21|16|11|6|2|2|3|4|6|
| $2P$ (derived below) |13|7|6|5|4|3|2|3|4|5|0|

The four input inequalities are $29T-Y N\le273$ and $L_j N\le T$ for $j=1,2,9$.

Add the following tests in the integral lattice of signature $(1,T)$ with gravitational vector $b_0$.

1. There is a primitive null $f$ with $b_0\cdot f=2$. Each mark $C$ of square $-b$ has level $f\cdot C\ge0$. Call it horizontal if the level is positive and vertical otherwise. The horizontal marks have current budget at most 20. Each horizontal $b=12$ costs at least 8, and each other horizontal mark costs at least $b-1$. These minima suffice for the proof.
2. Each vertical mark belongs to at least one finite decomposition $f=\sum_i m_i C_i$ with $m_i$ positive integers, $C_i^2=-b_i<0$, $f\cdot C_i=0$, and $b_0\cdot C_i\le 2-b_i$. Use a common set of charges with nonnegative pairings between distinct members across these decompositions and a single $J$ with $J\cdot C_i>0$, $J\cdot f>0$.
3. Every vertex adjacent to a vertical $b=12$ mark within such a decomposition has square $-1$, is unmarked, and meets no other vertical mark. Adjacency means strictly positive pairing.

The decomposition requirement is motivated by [Hamada–Kim–Xu v2, Table 1 and (2.13)](https://arxiv.org/abs/2610.10711v2). The first test weakens the current costs $k\dim\mathfrak g/(k+h^\vee)$ for the usual algebras, see [Hamada–Jeon–Kim, (2.7) and Table 2](https://arxiv.org/abs/2607.05496v1). For $b=12,8,7,6,5,4,3,2$ the level-one minima for the ordinary clusters are respectively $8,7,7,6,26/5,4,2,1$. The third test expresses the local isolation of an $E_8$ at a neighboring unpaired string. Its full level-one cost exhausts the eight units on an E-string. We **impose** the neighbor's type and the exclusion of other marks. Existence of such decompositions and the local restrictions do not follow from the four input inequalities. The stronger physical program in [Kim–Vafa–Xu v3](https://arxiv.org/abs/2411.19155v3) has different premises and gives 193.

## The tree follows from the charge test

Within a support let $n_{ij}=C_i\cdot C_j$ for $i\ne j$. Then $b_i m_i=\sum_{j\ne i}n_{ij}m_j$. Each connected component has a null sum proportional to $f$, since it lies in $f^\perp$ and has square zero. The positive pairings with $J$ and primitivity of $f$ make the component sums positive integral multiples of $f$. They sum to $f$, so the support is connected. Any other support sharing a vertex must contain every neighbor of that vertex, since a charge outside it pairs to zero with $f$ and has nonnegative pairing with every summand. Thus distinct supports are disjoint and mutually orthogonal. In the negative definite quotient $f^\perp/\mathbb R f$, a support of size $k$ has rank $k-1$, since the negative Gram after scaling by $m_i$ is a connected weighted graph Laplacian. For all distinct supports together,
$$
m:=\sum(k-1)\le T-1 .
$$

Here is a classification-free reduction of each support. The primitive positive weights obey
$$
S=\sum_i m_i(2-b_i)\ \ge\ b_0\cdot f=2 .
$$
As long as more than one vertex remains, each $b_i$ is positive and some $b_i=1$. Delete such an $i$, decrease each $b_j$ by $n_{ij}^2$, and increase each $n_{jk}$ for distinct surviving vertices by $n_{ij}n_{ik}$. The balance equations persist with the remaining weights and the graph stays connected. The gcd of the weights does not change since $m_i=\sum n_{ij}m_j$. The new value of $S$ increases by
$$
\sum_{j\ne i}m_j n_{ij}(n_{ij}-1)\ge0 .
$$
At the end the single vertex has $b=0$ and weight one, so $S=2$. Every deletion therefore had simple incident edges, and the original adjunction inequalities were equalities. In reverse order a new vertex attaches to one old vertex or subdivides one old edge. Indeed, its neighbors must have formed a clique before the insertion, and induction from the singleton gives a tree with no clique of size three. Each old parent gains one in $b$ and the new vertex starts at one. This proves the abstract blowup rule without any prescribed blowdown sequence.

## Charging the neighbors

Track the final vertical marks from birth through this construction. Let $q$ denote their number, $D$ the sum of their $b$ values, $e$ the final marked edge count and $a$ the number of vertical $b=12$ marks. Write $r$ for marked original vertices, $h$ for marked births with no marked parent, $w$ for unmarked births with no marked parent, $x$ for marked births with one marked parent, and $U$ for unmarked births with one marked parent.

There are $2(q-r-h)-x-e$ two-marked-parent births of either color, by counting creation and destruction of marked edges. Counting hits on marks gives $D-q+r$ hits in total. Hence
$$
\begin{aligned}
U&=D-5q+2e+5r+4h+x,\\
m&=D-3q+e+3r+3h+w+x .
\end{aligned}
$$
These identities remain true with any number of trees.

Let $A$ count the $b=12$ marks among the $r+h$ roots and $x_E$ the ones among the $x$ births. Each incidence with a marked parent at a $b=12$ birth costs a distinct event in $U$. Indeed follow the path back to that parent. Its first final neighbor must be a square $-1$ unmarked vertex meeting no other mark. It must have been inserted strictly between the marked endpoints at a node, and it was never hit afterwards. Its other parent was therefore unmarked. Distinct directions cannot merge and the neighbor cannot serve two marks. Each $b=12$ root also costs at least one such event. If it ever has a marked neighbor apply the same path argument, and otherwise all of its later hits are unmarked one-parent events on the marked graph. Thus
$$
U\ge 2(a-A)-x_E+A\ge2a-r-h-x .
$$
It follows that
$$
2m-(D-q+2a)=U+r+2h+2w+x-2a\ge h+2w\ge0 .
$$

The row $P$ sums $(b-1)/2+\mathbf 1_{b=12}$ per mark. The vertical part is at most $m$. If $j$ horizontal marks have $b=12$, then $j\le2$ and the horizontal part is at most $13j/2+(20-8j)/2\le15$. Consequently
$$
P N\le T+14.
$$

## Certificate and its precise limit

One can check entry by entry that
$$
128L_1+261L_2+162L_9+26P-20Y=(0,18,14,17,0,30,7,0,0,87,11).
$$
Call the right side $R$. Then
$$
\begin{aligned}
5824-3T={}&20(273-29T+YN)+128(T-L_1N)+261(T-L_2N)\\
 &+162(T-L_9N)+26(T+14-PN)+RN .
\end{aligned}
$$
All terms are nonnegative. Each positive term is at least seven by the denominators in the table and integrality. At $T=1940,1941$ the left side is four or one. Larger $T$ makes it negative. This proves the claim.

For $T=1939$ the vector
$$
N=(191,0,0,0,110,0,1,219,81,0,0)
$$
saturates all five scalar inequalities, with $RN=7$. This is a witness to the limit of **this aggregate certificate**. It need not pass the other Hamada–Loges cuts, the decomposition test, or the physical string constraints. Checking further cuts or forcing slack in the tree count could improve the cap.
