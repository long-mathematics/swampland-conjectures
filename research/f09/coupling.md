# The minimum string coupling at every flux charge

[Self-contained manuscript](../../papers/untwisted-coupling.pdf) · [Source bundle](../../papers/untwisted-coupling-source.zip)

**F01 research theorem, pending independent review.** This is
the untwisted problem of [Antoniadis, Guillen and Lacombe,
§§4.2–4.4](https://arxiv.org/pdf/2404.18995v3#page=28).
We prove their proposed formula [(4.34)](https://arxiv.org/pdf/2404.18995v3#page=35)
and the symmetry prediction following Table 14. We get an
exact answer for every other charge too, with no bound imposed
on any of the 16 flux integers. The [small charges](small.md)
use a separate inequality. The proofs need no computer search.

Use their $N=N_{\rm flux}$, equations (4.7)–(4.9) and
$S=C_0+i/g_s$. Keep the three tori independent. At fixed
flux require an isolated solution in the four complex variables.
In fact the same answer holds if one only requires that $S$
be locally fixed, or imposes permutation symmetry on the fluxes
and solves on the corresponding diagonal. No condition $W=0$
is imposed. The charge uses the unrestricted integers of §4.3
before the orientifold conversion. This is a result on the
specified equations. It does not assert the availability of
sources for arbitrary $N$ or stabilization of other fields.

For the additional condition $W=0$ see the [different sharp
maximum](zero.md) and the [isotropic case](symmetric.md).
The [joint height threshold](threshold.md) compares the least
charges needed to make all four imaginary parts large.

## The answer

There are no isolated solutions for $N<3$. For $N\ge3$ write
$Y(N)=\max\operatorname{Im}S=1/g_{s,\min}$. Then
$$
 \boxed{\begin{aligned}
 Y(N)&=\tfrac12\sqrt[4]{(N-2)^3(N+6)} &&(3\le N\le7),\\
 Y(N)&=\sqrt{(N-3t)t^3} &&(N\ge8),\\
 t^2(N-2t)&=\left\lfloor\frac{N^3+16}{32}\right\rfloor,
             \qquad 0<t<N/3 &&(N\ge8).
 \end{aligned}}                                                   \tag{1}
$$
There is exactly one such $t$. For $N\ge8$ this gives
$Y(N)\le N^2/16$, with equality exactly at multiples of four.
For $N=4p$, $p\ge2$, a particularly simple example is
$$
 W=p S-S\sum_i U_i+p\sum_{j<k} U_j U_k+U_1U_2U_3,
 \qquad S=i p^2,\quad U_i=-i p .
$$
At every charge with a solution the maximum is attained with
three identical torus moduli and permutation-invariant fluxes.
The first values agree with the stabilized entries in Tables 13
and 15 to the precision printed there.

| $N$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $Y(N)$ | 0.8660 | 1.495 | 2.076 | 2.632 | 3.175 | 4 | 5.061 | 6.249 |

There is at most one isolated solution upstairs for fixed flux.
For **all** solutions of positive charge, even in the presence
of flat directions, reduction of the four periods bounds every
flux integer strictly in magnitude by $2N$. This addresses the
hierarchy issue raised in [§4.4](https://arxiv.org/pdf/2404.18995v3#page=39).
In particular there are only finitely many isolated solutions
modulo dualities at bounded charge.

The exact checks substitute both example families directly
in the source equations. With $S,U_i$ and their conjugates
treated as independent, the eight-row Jacobian determinant
for the cubic family is $4096t^{14}w^{10}$ for
$w=i\sqrt{(N-3t)/t}$. For the small-charge family, writing
$w=U_i$, it is
$(w-1)^{18}(w+1)^{10}(w^2-4w+1)/(w^{12}(w^2+1)^3)$.
Here $w$ lies strictly in the fourth quadrant on the unit
circle. Both determinants are nonzero.

[Small-charge proof](small.md) · [Exact checks](coupling.py) · [Related threefold lattice](threefold.md) · [Counts](../f02/threefold.md)

## 1. Real tensor form of the equations

Set $z_0=S$ and $z_i=-U_i$ for $1\le i\le3$. All are in the
upper half-plane. Write $z_i=x_i+i y_i$ and put $y=y_0$.
The independent integral coefficients of
$$
 W=n_0+\sum_i n_i U_i+\sum_i m_i U_jU_k-m_0 U_1U_2U_3,
 \qquad m_a=m_a^F+S m_a^H,\quad n_a=n_a^F+S n_a^H
$$
give an arbitrary integral tensor $v$ in four copies of
$\mathbb R^2$ by the identity
$$
 W=\left(\bigotimes_{\nu=0}^3(1,-z_\nu)\right)v .
$$
Here $i,j,k$ are complementary in $\{1,2,3\}$ in the pair
sum. Index a tensor word by the set of its first letters
$+$, using $-$ for the second letter.

Use
$$
 B=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
 G(z)=\frac1{\operatorname{Im}z}
 \begin{pmatrix}1&-\operatorname{Re}z\\-\operatorname{Re}z&|z|^2\end{pmatrix},
 \quad J(z)=B G(z).
$$
The row $(1,-z)$ has eigenvalue $i$ for right multiplication
by $J(z)$. Its conjugate has eigenvalue $-i$. The four
equations (4.8) and their conjugates kill exactly the eight
evaluations with an odd number of conjugations. Thus, writing
$G_i=G(z_i)$ and $J_i=J(z_i)$,
$$
 (\bigotimes J_i)v=v,\qquad
 \tfrac12 v^t B^{\otimes4}v
 =\sum_{a=0}^3(m_a^H n_a^F-m_a^F n_a^H)=N .                      \tag{2}
$$
The pairing identity follows by matching complementary words,
using [the sign convention in (2.15)](https://arxiv.org/pdf/2404.18995v3#page=11).
On solutions twice this charge equals the squared norm for
$\bigotimes G_i$. Zero flux fixes nothing.

The equations are equivariant for four separate determinant-one
real basis changes, acting by fractional linear transformations
on the periods. Indeed $J(gz)=gJ(z)g^{-1}$. Integral changes
preserve the lattice. Write $v=e_+\otimes F+e_-\otimes H$,
where $F,H$ are the two tensor slices in our convention.
Taking the second row of $J_0$ in (2) and using the square
$-1$ of $J_1\otimes J_2\otimes J_3$ gives the equivalences
and charge identity
$$
 F=x_0 H+y(J_1\otimes J_2\otimes J_3)H,\qquad
 N=y H^t(G_1\otimes G_2\otimes G_3)H.                          \tag{3}
$$

## 2. A finite range, with or without isolation

Reduce each period to $|x_i|\le1/2$, $|z_i|\ge1$.
Every $G_i$ has both diagonal entries at least twice the
absolute value of its off-diagonal entry. It is a nonnegative
linear combination of $w w^t$ for $w=e_+,e_-,e_+\pm e_-$,
by first accounting for the off-diagonal entry. Their tensor
products have the same decomposition with vectors whose
entries are $0,\pm1$. For an integral vector $H$ and such
a product metric $G$ this gives
$$
 |(GH)_T|\le H^t G H
$$
in each coordinate, since $|w^t H|\le(w^t H)^2$.

Select any word of maximal absolute entry $M$. Take any slot
first, interchanging its two letters by a determinant-one
signed swap if needed to put the word in $F$. In the swapped
slot the new real part is $-x_i/|z_i|^2$, still of magnitude
at most $1/2$. The other metrics are unchanged. Equation (3)
now gives $M\le M/2+N$, since $B^{\otimes3}$ is a signed
permutation. At equality every neighbor differing in one
letter must have the same magnitude $M$. Repeating this on
the connected cube would make all entries multiples of $2N$,
forcing $(2N)^2\mid N$ by (2). This proves $M<2N$.

## 3. What isolation means

Move a solution to $(i,i,i,i)$. Another solution can be
reached by $\exp X$, where $X$ is a tuple of real symmetric
traceless two-by-two matrices. This follows in each slot by
polar decomposition. Let $\widehat X$ be the sum of their
actions on the tensor. It anticommutes with $B^{\otimes4}$,
so (2) at the two solutions gives
$\exp(2\widehat X)v=v$. Symmetry implies $\widehat Xv=0$,
and the full path $\exp(tX)$ consists of solutions. A nonzero
$X$ gives a nonconstant path. This proves the uniqueness
assertion and also shows that a solution is isolated exactly
when there is no such nonzero infinitesimal symmetry.

Suppose a nonzero symmetry has zero component in slot 0.
Rotate the remaining three frames to diagonalize its entries.
Every word in the support satisfies a signed sum of at most
three positive numbers equal to zero. There must be at least
two numbers. For two they are equal, and for three the largest
equals the sum of the others. Hence some pair of slots has
fixed relative sign throughout the support. After a rotation
by a right angle if necessary their support lies in the span
of $++$ and $--$.

On that pair the involution $R=B\otimes B$ has one positive
and one negative eigenline in this span. By self-duality the
coefficients on the other pair, containing slot 0, lie in at
most one line of each sign as well. In each of the two
two-dimensional eigenspaces on the other pair choose a unit
vector perpendicular to that support. Exchanging the two
chosen vectors and killing their orthogonal complement gives
a symmetric map anticommuting with $R$ and killing the support.
Every such symmetric map has the form $X_0\otimes I+I\otimes X_i$
for symmetric traceless factors. Inclusion is immediate,
injectivity follows by partial traces and both dimensions are
four. Both factors here are nonzero, since a single nonzero
one would give an invertible map. This supplies a symmetry
moving slot 0.

Consequently a nonisolated nonzero flux solution always
admits a deformation moving $S$. The same holds on a diagonal
of equal tori if the label is invariant under the corresponding
permutations. Use common frames on identical slots and average
the infinitesimal symmetry over the permutation group. Its
central component survives. In particular a solution isolated
in that symmetric problem is isolated in the full problem.

## 4. The discriminant of the spatial slice

In each of the three slots $H$ must have rank two as a
flattening at an isolated solution. Otherwise choose a basis
in that slot making $H$ supported on $+$ there. Write
$$
 v=n_x u=n_x a_y h,\quad
 n_x=\bigotimes_\nu\begin{pmatrix}1&x_\nu\\0&1\end{pmatrix},
 \qquad a_y=\bigotimes_\nu\operatorname{diag}
                  (\sqrt{y_\nu},1/\sqrt{y_\nu}).
$$
The same support restriction on the central minus slice
holds for $h$. Its complementary words agree up to sign
by (2) at the center, so the two slots have opposite signs
on every supported word. Simultaneous diagonal scaling
fixes $h$, contradicting isolation.

Let $L_+,L_-$ be the two spatial matrix slices of $H$ in
its first slot. Use the integer discriminant
$$
 \Delta=\operatorname{disc}\det(X L_++Y L_-).
$$
It is invariant under the three spatial determinant-one changes.
It equals minus the determinant of the Gram matrix of
$L_+,L_-$ for $R$, since the quadratic form of $R$ is twice
the determinant. In spatial orthonormal frames $R$ is
orthogonal. Cauchy–Schwarz on the exterior square gives
$|\Delta|\le\|L_+\wedge L_-\|^2\le\|H\|^4/4$. By (3),
$$
 y\le \frac N{2\sqrt{|\Delta|}}\qquad(\Delta\ne0).                \tag{4}
$$
Here and below the periods of the tori may be changed with
the basis. This never alters the central height.

A nonzero discriminant is $1$ or has absolute value at least
three, by reduction modulo four. The case $1$ is treated
[separately](small.md). For zero, the pencil cannot vanish
identically. Two independent rank-one matrices whose entire
pencil is singular share a row or column factor, violating
the rank condition. Take the primitive rational double root
as first basis vector, completing to determinant one, then
put its rank-one matrix on $++$ by integral changes in the
other two factors. The zero linear coefficient in the pencil
forces the other slice to have zero $--$ entry. We have
obtained exactly the support condition
$$
 H_{\{j,k\}}=C_i,\qquad H_{\{1,2,3\}}=d ,
$$
with all other entries zero. Each $C_i$ is nonzero by the
rank condition.

## 5. The zero discriminant

Translation to $u$ leaves the empty word and the three
spatial singletons zero, hence also their opposites. This
gives exactly the pattern of the [four-cusp calculation](../f02/boundary.md#2-the-fixed-integer-calculation),
now without any height restriction. Write
$$
 u_{\{0\}}=A,\quad u_{\{j,k\}}=C_i,\quad
 u_{\{0,i\}}=B_i,\quad u_{\{1,2,3\}}=D .
$$
The entries $A,C_i$ stay integral since their proper subsets
vanish. If $A=0$ then $D=0$, and common diagonal scaling in
all four slots fixes $h$. In the isolated case set
$$
 t_0=-AD,\qquad t_i=C_i B_i,\qquad P=|AC_1C_2C_3| .
$$
Complementary words in $h$ now give
$$
 t_\nu>0,\quad \sum_{\nu=0}^3 t_\nu=N,\quad
 y_i=\frac{\sqrt{t_0 t_i}}{|A C_i|},\qquad
 y=\frac{\sqrt{t_0t_1t_2t_3}}P\le\frac{N^2}{16P}.               \tag{5}
$$
Conversely these data and any real $x_\nu$ give a solution
for the resulting tensor. It is isolated. Indeed for fixed
$A,C_i$ the eight other potentially nonzero entries of $v$
as functions of $B_i,D,x_\nu$ have absolute Jacobian
$2|D B_1B_2B_3|$ by the linked calculation. The same
zero pattern for $u$ is forced at every solution for this
$v$, and (5) then determines the imaginary parts.

At $N=4p$, $p\ge2$, take $A=C_i=1$, $t_\nu=p$ and $x=0$.
This gives the stated example, optimal by (4) and (5).
For $N\le7$ combine (4), (5) and the [small-charge proof](small.md).
It remains to settle $N\ge9$.

## 6. Rounding the optimal parameter

Put $X=N/4\ge9/4$. Define
$$
 f(t)=t^2(N-2t),\qquad H(t)=(N-3t)t^3,\qquad 0<t<N/3.
$$
The first is strictly increasing. Whenever $k=f(t)$ is
integral we obtain an integral isolated example from (5) by
taking $A=C_i=1$, $t_i=t$, $t_0=N-3t$, $x_i=-t$ and $x_0=t^2$.
Indeed the resulting polynomial is
$$
 W=-k+NS-S\sum_i U_i+U_1U_2U_3,
 \qquad S=t^2+i\sqrt{H(t)},\quad
 U_i=t-i\sqrt{(N-3t)t}.
$$

Let $k_*$ be the nearest integer to $f(X)=N^3/32$.
There is no half-integer tie since a cube cannot have
2-adic valuation four. To bound the loss use $d=t-X$,
$r=d/X$ and the identities
$$
 f(t)-f(X)=2X^2 d(1-r-r^2),\qquad
 X^4-H(t)=X^2d^2(6+8r+3r^2).                                \tag{6}
$$
At $d=\pm d_0$, $d_0=4/(15X^2)$, we have $|r|<1/40$
and the change of $f$ has magnitude greater than $1/2$.
There is therefore a unique $t_*$ with $f(t_*)=k_*$
and $|t_*-X|<d_0$. Its height $y_*=\sqrt{H(t_*)}$
satisfies
$$
 X^2-y_* < \delta^2,\qquad \delta=\frac{12}{25X^2}.
                                                                    \tag{7}
$$
Indeed $6+8r+3r^2<25/4$ and $y_*>0.99 X^2$. Divide the
second deficit in (6) by $X^2+y_*$ and use $\delta=9d_0/5$.

This height exceeds both $N/2$ and $X^2/2$ already at
$X=9/4$, with the margins increasing. Thus every competitor
of height at least $y_*$ has $\Delta=0$ and $P=1$.
By integral translations in the three spatial slots arrange
$v_{\{0,i\}}=B_i+A x_i=0$. Then $x_i=-A C_i t_i$.
Expanding $v=n_x u$ gives
$$
 \begin{aligned}
 v_{\{1,2,3\}}&=-A N,\\
 v_{\{0,j,k\}}&=C_i x_0-A x_j x_k,\\
 v_{\{0,1,2,3\}}&=-A N x_0+2C_1 C_2 C_3 t_1 t_2 t_3 .
 \end{aligned}                                                     \tag{8}
$$
In particular $x_0\equiv A C_1 C_2 C_3 t_j t_k\bmod1$
for all spatial pairs.

For any two of the four $t_\nu$, let $m$ be their mean.
Taking geometric means on this pair and its complement
bounds $y$ by $m(2X-m)=X^2-(m-X)^2$. Thus $|m-X|<\delta$.
Taking differences gives $|t_i-t_k|<4\delta$, and adding
two pair means and subtracting a third gives $t_j<X+3\delta$.
Since $4\delta(X+3\delta)<1$ at $9/4$ and decreases,
the integer $t_j(t_i-t_k)$ from (8) must vanish. All three
spatial $t_i$ equal a common $t$. The last line of (8)
now forces $f(t)\in\mathbb Z$.

It remains to compare different integers on the two sides
of $f(X)$. For any competitor $H(t)\ge H(t_*)$, the second
identity in (6) first gives $|r|<1/16$ since
$6+8r+3r^2\ge1$ for $-1<r<1/3$. In this smaller interval
the same polynomial is greater than five, giving
$|r|<1/32$ by another application. In this range
$$
 \frac{27}{20}<\frac{6+8r+3r^2}{4(1-r-r^2)^2}<\frac{17}{10}.
$$
These bounds follow by bounding numerator and denominator
separately. The middle term times $(f(t)-f(X))^2/X^2$
is the loss $X^4-H(t)$. The nearest integer has distance
at most $15/32$ and every other integer has distance at
least $17/32$. Since $(17/10)15^2<(27/20)17^2$, only $k_*$
can maximize. This proves (1).

Finally equality $Y(N)=X^2$ for $N\ge9$ requires $t=X$,
equivalently $32\mid N^3$, or $4\mid N$. The already settled
case $N=8$ completes the claim.
