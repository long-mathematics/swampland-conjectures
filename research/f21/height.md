# A short derivation of the linear bound for self-dual labels

This recovers the coordinate assertion in
[Long, Theorem 6](https://hexagonmath.org/2612.02826v1). The sharper
count there uses the rational Witt index. Only a polynomial bound
for fixed rank is needed for the [product result](README.md).

Take a polarized integral variation of even weight and rank $N$,
with $h(x,y)=Q(x,Cy)$ positive definite. On the finitely many
flat sectors of [Bakker, Klingler and Tsimerman, Theorem 1.5 and
§4](https://arxiv.org/abs/1810.04801), the Weil operators are
covered by finitely many Siegel sets as in
[Bakker, Grimm, Schnell and Tsimerman, proof of Proposition 5.1](https://arxiv.org/abs/2112.06995v3).
By §3.10 and Theorem 3.3 of the latter paper one of finitely
many rational bases $e_i$ makes the metric reduced with a fixed
constant $t\ge1$. Clearing common denominators in each basis
preserves those inequalities. In particular we can use integral
vectors $e_i$ forming a rational basis.

Put $h_{ij}=h(e_i,e_j)$, $d_i=h_{ii}$ and $A_{ij}=h_{ij}/d_i$.
The reduction inequalities give

$$
 d_i\le t d_{i+1},\qquad
 2|h_{ij}|\le t d_i\quad(i<j),\qquad
 \prod_i d_i\le c_N t\det(h_{ij}).
$$

Every entry of $A$ is bounded in terms of $N,t$, using symmetry
and the first inequality below the diagonal. Its determinant
is at least $1/(c_Nt)$, hence its inverse is uniformly bounded.

For $Cv=v$, $v=\sum x_i e_i$ integral of square at most $L$, let
$n_i=Q(e_i,v)=h(e_i,v)\in\mathbb Z$. Then $(Ax)_i=n_i/d_i$ and

$$
 |n_i|\le\sqrt{Ld_i},\qquad
 n_i\ne0\ \Longrightarrow\
 \frac{|n_i|}{d_i}\le\frac{L}{|n_i|}\le L.
$$

Zero entries cause no problem, even when $d_i$ tends to zero.
It follows that $\|x\|_\infty\ll_V L$. Returning to the fixed
integral marking costs a bounded matrix. Fixed rational shifts
and fixed-denominator lattices are handled by scaling first.

This also gives a simple conditional reduction for general F21.
Suppose one sharp expansion defines, at fixed cost on each chosen
chart, the real self-dual incidence for unrestricted real labels
and the map to the algebraic flat bundle. In fixed integral
coordinates add the single polynomial equation

$$
 \sum_{i=1}^N\left(\prod_{j=-M}^{M}(x_i-j)\right)^2=0,\qquad
 M=\lceil c_V(1+L)\rceil .
$$

It cuts out precisely the integral box and has degree $4M+2$.
Impose the quadratic bound and project. In that structure this
gives degree $O_V(1+L)$ at fixed format, before any reduction
of filtrations. This is an implication about sharp incidence.
The ordinary definability of the period map supplies no such
sharp hypothesis. There is also no bound here for how the format
of a general real incidence varies from one family to another.
