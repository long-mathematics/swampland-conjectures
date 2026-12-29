# A caveat about counting charged matter in the anomaly estimate

**L03/L04 audit, pending independent review.** Equation (4.6) of [Hamada–Loges, arXiv:2507.20949v1](https://arxiv.org/abs/2507.20949v1) fails as a local matter inequality for the two examples below when (2.12) and $N^{(1^\perp)}$ count the simple gauge rows of the irreducible model. We give a repair for a class of isolated chains. These checks neither disprove the numerical cap 3003 nor certify its full derivation. No claim of global consistency is needed for the local test.

The [branching audit](branching.md) gives a different discrepancy and an exact matter identity for symplectic junctions.

## Two checks

Write $\Delta=H_{\rm ch}-V$, counting each full bifundamental once by its dimension. Use the normalization of equations (2.4)–(2.6). The two gauge algebras here occur in the additional cluster list of [Hamada–Jeon–Kim, equation (3.12)](https://arxiv.org/abs/2607.05496v1). We use dimensions to label the defining representations.

| Factors | Full hypers | $H_{\rm ch}$ | $V$ | $\Delta$ | RHS of (4.6) |
|---|---|---:|---:|---:|---:|
| $SU(16), SU(8)$ | $(136,1)+(16,8)$ | 264 | 318 | $-54$ | $-27$ |
| $SO(16), SU(8)$ | $(16,8)$ | 128 | 183 | $-55$ | $-28$ |

In the first row 136 is the symmetric square. The two Gram matrices and gravitational pairings are
$$
\begin{array}{c|cc}
 & (b_i\cdot b_j)&(b_0\cdot b_i)\\ \hline
SU &\left(\begin{smallmatrix}-1&1\\1&-2\end{smallmatrix}\right)&(-1,0)\\
SO &\left(\begin{smallmatrix}-4&2\\2&-2\end{smallmatrix}\right)&(-2,0).
\end{array}
$$
Each is connected and negative definite. Neither second row of square $-2$ belongs to a $(3,2,\ldots)$ cluster. Thus the first example has just $N^{(1^\perp)}=1$, and the second has just $N^{(4)}=1$. Both miss 27.

For a direct trace check the fundamental has $(A,B,C)=(1,1,0)$. The symmetric and alternating squares have $(n\pm2,n\pm8,3)$, from summing $(x_i+x_j)^2$ and $(x_i+x_j)^4$ over the corresponding index pairs for traceless eigenvalues. The special unitary adjoint has $(2n,2n,6)$ by the differences $x_i-x_j$. The orthogonal adjoint is the alternating square, with normalization $\lambda=2$ in the anomaly equations. Thus eight defining representations on the left, supplemented by the symmetric square only in the first case, and sixteen fundamentals on the right give precisely the displayed data. The **same** bifundamental supplies both sets of fundamentals.

The simple-row forms themselves present no obstacle. In $I_{1,2}$ take $b_0=(3;1,1)$ and purely spatial rows $(\lambda,0),(-1,1)$, with $\lambda=1,2$ respectively. They have the required Gram and standard spatial form. Positive kinetic pairings follow by choosing a spatial part $(-1,-2)$ and a sufficiently large positive time coordinate for $J$. The gravitational equation at $T=2$ leaves 269 and 270 neutral hypers. This tests the local equations and the integral embedding, without asserting the remaining string or global anomaly conditions.

## A replacement count on isolated chains

Let the first factor be $SU(n_0)$ with a symmetric square or $SO(n_0)$, followed by $SU(n_1),\ldots,SU(n_{r-1})$. Put $n_r=0$. Use one full bifundamental on each consecutive edge. Fill the remaining fundamental slots to $n_0-8$ at the head and $2n_i$ at each tail, counting the adjacent bifundamentals toward these totals. Assume the slots are nonnegative and this is an isolated matter component. Set $d_i=n_i-n_{i+1}$. The slot constraints give $8\le d_0\le\cdots\le d_{r-1}$.

Direct summation gives
$$
\Delta=\frac12\sum_{i=0}^{r-1}d_i(d_i-15)+r-\mathbf1_{\rm SO}
\ \ge\ -27r-\mathbf1_{\rm SO}.
$$
Indeed the quadratic part is $n_0^2/2+\sum_{i>0}(n_i^2-n_{i-1}n_i)$, and the linear term is $-15n_0/2$. Equality holds when all differences equal eight. One must allow up to **27 additional units per tail vertex** relative to the head-only row. This is relevant even to local gravitationally admissible spectra. For $T=r$ and differences eight the neutral count is $273-2r+\mathbf1_{\rm SO}$.

## Reserving the same number of spatial coordinates

For the lattice estimate assume the integral, purely spatial simple-row forms used in §3.2 of Hamada–Loges. Use Euclidean products on the spatial coordinates. We show that the chain can be charged to its head count and $r-1$ **auxiliary** unit columns. These columns need not correspond to simple gauge factors.

For a unitary head the first row is $e_1$. Each square $-2$ row has one $+1$ and one $-1$. Pairings force successive tail rows $e_{i+1}-e_i$ up to renaming unused coordinates. Every outside counted row orthogonal to this component vanishes on all $r$ columns.

For an orthogonal head with a nonempty tail the row is $2e_1$ or $u=(-1,1,1,1)$ on four coordinates. In the first case the same conclusion follows. In the second, the first tail is $v=(1,-1,0,0)$ after permuting the last three coordinates, since $u\cdot v=-2$. On the four coordinates use the rational orthogonal involution
$$
x\longmapsto \tfrac12(\textstyle\sum_i x_i)\mathbf1-x .
$$
It fixes the all-ones vector and sends $u$ to $2e_1$, $v$ to $e_2-e_1$. On a row orthogonal to $u,v$ the four entries have the form $(a,a,c,-c)$, so the image is integral with its first two entries zero. For the second tail, if present, orthogonality to $u$ and product $-1$ with $v$ force $e_2-e_j$ for $j=3$ or $4$, which maps to $e_j-e_2$. Subsequent rows are orthogonal to $u,v$. Their norms and sums are unchanged, so the same forced chain argument applies. This is a re-embedding of the counted rows for a column estimate. The involution need not preserve the ambient integral lattice on arbitrary vectors.

The procedure can be iterated over orthogonal components, leaving previously reserved coordinates alone. Keep the head row and remove the tail rows and the $r-1$ columns unused by all other rows. Thus in the linear counts for the remaining rows one may replace the last count by
$$
\widetilde N^{(1^\perp)}=N^{(1^\perp)}+\sum_{\rm chains}(r-1)
$$
provided the original head counts include the heads once each. The unitary heads themselves still each reserve one unit column. For an isolated $SO$ head with no tail, just retain its original row.

This repairs the discrepancy for these chains in both the matter and lattice ledgers. In the [1939 certificate](probe.md) the last coordinate has zero probe weight. With the corrected matter estimate and the three lattice rows as inputs, the certificate is unchanged. This argument does not verify (4.6) for all other irreducible matter systems. A convention in which the last count already includes auxiliary columns must establish their availability and account for them in the matter estimate.

[Exact checks](matter.py) include the trace and Gram calculations, both two-node examples, chains with varying ranks, and the four-coordinate transformation.
