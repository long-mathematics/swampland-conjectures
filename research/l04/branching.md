# A matter identity for orthogonal and symplectic gauge factors

**L03/L04, pending independent audit.** A three-way junction can cost 28 more anomaly units than the simple-row estimate. The discrepancy can recur an arbitrary number of times in local matter systems. We give an exact replacement rule, a lattice count and a [separate tensor bound](junctions.md) with explicit string tests. None of the examples asserts global consistency.

## Local hypotheses

Use the normalization of [Hamada–Loges, (2.4)–(2.6) and Table 1](https://arxiv.org/abs/2507.20949v1). Consider an isolated matter sector with factors $Sp(k_i)$, $SO(n_j)$, where the defining dimensions are $2k_i,n_j$ and $k_i\ge1,n_j\ge8$. Use one half-hypermultiplet in the product of the two defining representations on each edge $M_{ij}=1$ of a simple bipartite graph. Only defining hypers fill the remaining slots
$$
F_i=2k_i+8-\tfrac12\sum_j M_{ij}n_j\ge0,\qquad
R_j=n_j-8-\sum_i M_{ij}k_i\ge0 .
$$
Here $2F_i$ and $R_j$ are integers. At low symplectic rank use this same matter prescription. We make no classification claim about general irreducible sectors.

The charges $p_i,s_j$ have squares $-1,-4$, respectively, and pairings $1,-2$ with $b_0$. Distinct rows in each part are orthogonal, and $p_i\cdot s_j=M_{ij}$. Indeed the adjoint trace coefficients $(A,B,C)$ are $(2k+2,2k+8,3)$ and $(n-2,n-8,3)$, with normalization factors $1,2$. These are the symmetric and alternating squares, obtained by summing over pairs of weights of the defining representations. The trace identities still suffice where a quartic invariant is dependent. The bifundamental gives $1\cdot2\cdot\tfrac12=1$.

Write $d_i=\sum_j M_{ij}$, $s=\#\{j\}$ and $\Delta=H_{\rm ch}-V$. Adding the dimensions for the defining slots and removing one copy of every shared contribution gives
$$
\Delta=\sum_i(2k_i^2+15k_i)+\tfrac12\sum_j n_j(n_j-15)-\sum_{ij}M_{ij} k_i n_j .
$$
In particular,
$$
2(\Delta+28s)=
\sum_j(n_j-7)R_j+2\sum_i k_iF_i+7\sum_i(2-d_i)k_i. \tag{1}
$$
When every $d_i\le2$, the reward of 28 per orthogonal row suffices. This calculation requires no sequence of Higgsings.

## The failure at a junction

Since every neighbor has $n_j\ge k_i+8$, we have $d_i(k_i+8)\le4k_i+16$. Thus $d_i\le3$, with $k_i\ge8$ for equality in the degree bound. Take $Sp(8)$ meeting three $SO(16)$ factors. All remaining slots vanish,
$$
H_{\rm ch}=3\cdot16\cdot16/2=384,\qquad V=136+3\cdot120=496,\qquad \Delta=-112.
$$
The simple-row reading of [Hamada–Loges, (2.12)–(2.14), (4.6)](https://arxiv.org/abs/2507.20949v1) gives $-84$. The symplectic row has $b_0\cdot p=+1$ and supplies no $\hat1$ count. This is a further local obstruction to that reading, distinct from the [two frozen chains](matter.md). It does not refute the tensor cap 3003.

Here is a geometric distinction. Suppose the rows are distinct irreducible curves on a smooth base and $b_0=-K$. For an effective divisor in $|-aK|$ let the central coefficient be $t$ and the three end coefficients $u_j$. The residual divisor meets each selected curve nonnegatively. Thus $4u_j\ge 2a+t$ and $a+t\ge\sum_j u_j$. Consequently $t\ge2a$. Taking $a=4,6$ forces a nonminimal divisor in a Weierstrass model, even if one section is identically zero. This geometric exclusion uses extra information. Compare the residual method in [Morrison–Taylor, §3](https://arxiv.org/abs/1201.1943v3).

## An exact replacement rule

Pick any $i$ with $d_i=3$, write $a=k_i$ and let $J$ be its three neighbors. For $b\ne i$ put $\ell_b=\sum_{j\in J}M_{bj}$. The slots give
$$
a=8+2F_i+\sum_{j\in J} R_j+\sum_{b\ne i}\ell_b k_b . \tag{2}
$$
Every $\ell_b$ is at most one. Indeed, sharing two neighbors would give $4k_b+16\ge2(a+k_b+8)$, hence $k_b\ge a$, contradicting (2).

Delete $p_i$, replace $n_j$ by $n_j-a$ on $J$ and append an orthogonal factor of defining dimension $n_*=a$ with
$$
s_*=4p_i+\sum_{j\in J}s_j,\qquad M_{b*}=\ell_b .
$$
All new dimensions are at least eight. The auxiliary row has square $-4$, gravitational pairing $-2$, zero pairing with every old orthogonal row and pairing $\ell_b$ with each remaining symplectic row. It is orthogonal to everything orthogonal to the original sector. Each surviving $F_b$ is unchanged, as are the original $R_j$. The new remainder $R_*=a-8-\sum_b\ell_b k_b=2F_i+\sum_{j\in J}R_j$ is nonnegative.

**The value of $\Delta$ is unchanged.** Subtract the old right side of (1) from the new one. The difference is
$$
-a\sum_{j\in J}R_j+(a-7)R_*-2aF_i+7a-7\sum_{b\ne i}\ell_b k_b=56
$$
by (2). This is precisely the increase in $56s$. After $h$ steps there are no trivalent rows left, since each step removes one symplectic factor. Hence
$$
\Delta\ge -28(s+h).
$$
This proof uses neither definiteness nor a coordinate hypothesis. The replacement is an algebraic identity for local matter and pairings. It supplies no physical string or Higgs branch for an auxiliary row.

### Sharp families

For any $r\ge1$ take $r$ symplectic factors of ranks $8r,8(r-1),\ldots,8$ in order. Put a distinct orthogonal factor between each consecutive pair and one more after the last factor. Put two additional orthogonal factors before the first. All orthogonal dimensions equal eight plus the sum of adjacent symplectic ranks. The slots vanish. Starting at the first factor, the replacement gives $r$ successive junctions and ends with $2r+2$ copies of $SO(8)$. The reward $28(2r+2)$ exceeds the original count by $28r$.

An integral embedding uses $T=2r+2$, $b_0=(3;1,\ldots,1)$ in $I_{1,T}$ and purely spatial rows. Index orthonormal coordinate pairs $(x_i,y_i)$ modulo $r+1$. Set
$$
A_i=x_i+y_i+x_{i+1}-y_{i+1},\qquad B_i=x_i+y_i-x_{i+1}+y_{i+1}.
$$
These $2r+2$ rows are pairwise orthogonal of Euclidean square four, including for $r=1$. Take $A_0,B_0,A_r,A_{r-1},\ldots,A_1$ and the symplectic rows $-x_0,-x_r,-x_{r-1},\ldots,-x_2$ (only $-x_0$ for $r=1$). The replacement inserts $B_r,\ldots,B_1$ in order. Each step is an invertible real change of spanning set. Thus the original rows are independent and one can assign positive kinetic pairings by duality, then add a large time component. The neutral count is $273-T$, nonnegative up to $r=135$. This parameter limit is for the local gravitational test on the isolated family.

## Consequence for the 1939 certificate

Now assume the purely spatial integral forms of [Hamada–Loges, §3.2](https://arxiv.org/abs/2507.20949v1) for this sector, in common coordinates with the other counted rows. The symplectic rows are distinct negative coordinate units. Every orthogonal row has squared length four and coordinate sum two, hence is $2e$ or a permutation of $(-1,1,1,1)$ with zeros. This applies to each new row as well. At most three original symplectic factors can meet each original orthogonal row. An isolated symplectic factor stays isolated. Thus $h\le3s$.

In the [certificate](probe.md#certificate-and-its-precise-limit) use the three lattice inequalities for the enlarged counts, with $h$ additional four-rows. They have the same orthogonal spatial forms as required for those column counts. Use the matter bound just proved, and retain the other sectors' inequalities as hypotheses. The probe inequality still counts only the **actual** marks, so the coefficient $3/2$ in $P$ is zero on each auxiliary row. The residual term for this sector becomes
$$
30s+(30-26\cdot 3/2)h=30s-9h\ge3s.
$$
If $h>0$ then $s\ge3$, so this term is at least nine. Otherwise it is zero or at least 30. All the other gaps remain unchanged. Thus $T\le1939$ still follows with this matter correction and the specified lattice and probe inputs. The stronger [junction test](junctions.md) uses no spatial hypothesis.

## A charge example surviving the current tests

In $I_{1,13}$ use a time unit $L$ and spatial units $p,e_{jt}$ for $1\le j\le3$, $1\le t\le4$. Set
$$
f=L-p,\quad s_j=f-\sum_t e_{jt},\quad b_0=3L-p-\sum_{jt}e_{jt}
=2p+\sum_j s_j .
$$
Take the $Sp(8)$ charge $p$ and the three $SO(16)$ charges $s_j$. These realize all the local pairings of the first example, $b_0^2=-4$, and eight neutral hypers. The vector $20L-10p-\sum e_{jt}$ is positive timelike with positive tensions. The primitive $f$ has the three decompositions $s_j+\sum_t e_{jt}$. Every leaf has square $-1$ and sees one $SO(16)$ at level one, of current eight. The $f$ probe sees only $Sp(8)$ at level one, of current $68/5$.

More generally any integral charge $q$ with nonnegative gauge levels satisfies
$$
2(q\cdot p)+\sum_j q\cdot s_j=b_0\cdot q.
$$
For right side one, the current is eight. For right side two it is $68/5$, 15 or 16. Thus **all** such checks at gravitational pairings one and two pass their respective budgets eight and twenty. This example tests the stated numerical conditions alone. Replacing the central $Sp(8)$ by an unpaired vertex with three minimum $SO(8)$ neighbors would wrongly charge twelve units to an eight-unit site.

[branching.py](branching.py) checks the matter identities, integral rows, all replacements on the 135 gravitationally admissible chain lengths, additional nonzero slot cases and the probe example.
