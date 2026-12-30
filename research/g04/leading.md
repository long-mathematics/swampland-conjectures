# G04 · Coefficients of the ball volume

30 December 2026 · Research draft awaiting independent review

[Exponent test](README.md) · [Examples and tests](examples.md) ·
[Height estimates](../d08/quotient.md)

## The statement

Take either quotient of the [exponent test](README.md) under its
finite covering hypotheses, with the length metric of
$-3P V^2$ on $P^3=1$. The assertion also holds in the open interior
of one full-dimensional rational simplicial nef cone with its
intrinsic distance, without any covering hypothesis. More generally
one can glue finitely many such chambers along internal flop walls
in the movable interior, taking the intrinsic length and no further
identifications. Use the corresponding lists of charts, disjoint
in measure. Assume path connectivity and a fixed center $O$.

For the exponent $d$ of the test there are the following asymptotics
as $R\to\infty$.

| $d$ | Volume of the ball |
|---|---|
| 0 | $V_\infty-O(e^{-cR})$ for some $c>0$ |
| 1 | $A R+B_O+o(1)$ |
| 2 | $k\pi R^2/6+B_O R+o(R)$ |

Here $V_\infty$ is the total volume, $k$ counts ordered sectors
passing the two-gap test, and $A>0$ is a **sum of hyperbolic simplex
volumes** specified below. Use one point of volume one at Picard
rank one. The formulas apply to the numerical group specified in
the exponent test. They do not identify physical dualities, include
additional multiplets or replace a particle mass cutoff by distance.

[Gendler, van de Heisteeg and Wu](https://arxiv.org/pdf/2612.13855v1)
analyze the powers, compute the STU ball explicitly and estimate
volumes numerically in other examples. Here we obtain the coefficients
from the end metrics. To do this we first need an additive distance
estimate that remains uniform as the dominant type changes.

## 1. Distance up to a bounded error

Take the ordered gap coordinates of the exponent test. Write

$$
 a=\sum_{q_j=1}u_j,\qquad b=\sum_{q_j=2}u_j,\qquad
 \rho=\sqrt{(a^2+ab+b^2)/3}.
$$

Then throughout the charts, with $D(P)$ the distance from $O$,

$$
 |D(P)-\rho|\le C. \tag{1}
$$

In particular the constant is independent of how large the gaps
with $q_j=3$ become. To prove this, write $\xi_i=\log x_i$ and
choose a monomial realizing every prefix maximum. Let $(X,Y,Z)$
be its three log factors in decreasing order with repetitions.
Then $X-Y=a$, $Y-Z=b$, and $X+Y+Z=O(1)$ by the positive leading
coefficient and the finite support. Subtracting their mean gives
a triple of squared norm $2\rho^2$.

For the upper bound normalize the path with coefficients $e^{s\xi_i}$
for $0\le s\le1$. Its initial point is one of finitely many chart
centers. By the gap metric, twice its squared speed is at most
$\mathbb E_s\sum_i\alpha_i\xi_i^2$ with the monomial probabilities
at parameter $s$. Indeed the nonpositive terms are minus the variance
of $\alpha\cdot\xi$ and minus one third the square of its mean.
For each monomial its ordered log triple is coordinatewise bounded
above by $(X,Y,Z)$ by prefix dominance. Its distance from this
triple is at most $\delta_\alpha=X+Y+Z-\alpha\cdot\xi$, since the
three differences are nonnegative. Its probability is at most
$C e^{-s\delta_\alpha}$. The triangle inequality in weighted
Euclidean norm now bounds the speed by

$$
 \sqrt{(X^2+Y^2+Z^2)/2}
 + C\sum_\alpha\delta_\alpha e^{-s\delta_\alpha/2}.
$$

Every summand has bounded integral even if its exponent varies
with the target point. This proves $D\le\rho+C$ by paths wholly
inside the chosen open charts after reaching their centers.

For the lower bound let $v$ and $h$ be the invariant heights called
$v$ and $u$ in [Steps 2–4 of the quotient proof](../d08/quotient.md).
Explicitly take $v$ to be the minimum of $\log(P^2H)$ for all
translates of the chosen very ample classes on the models. Take $h$
to be the maximum of $v/2$ and all $-\log(P^2L)$ for the translates
of primitive square-zero generators. Use the local cup product and
the common volume derivative at a wall. With no group omit the
translates and use just the indicated models and their charts.

Here are the inputs from that proof. They are pointwise estimates,
independent of the geodesic hypotheses for its later conclusions.

* $h=X+O(1)$ and $v=-Z+O(1)$. Thus $2h-v=a+O(1)$ and
  $2v-h=b+O(1)$. In a sector with the first generator big, all
  three leading factors are bounded above and below, as are the
  relevant minima of intersection products by integrality.
* Active derivatives along a rectifiable path parametrized by
  length can be taken from smooth branches almost everywhere.
  Both squared dual norms are at most $4/3$. For
  $z=h-v/2$ sufficiently large one can choose the active branches
  to have
  $\langle dh,dv\rangle=2/3+O(e^{-2z})$.

Indeed the families are locally finite at the minimum or maximum,
and at ties the along-path derivatives of active branches agree
almost everywhere by differentiating on equality sets. For the
mixed estimate one takes a bounded minimizing representative for
$v$ in the reduced coordinates by componentwise minimization of
the nonnegative integers $D_iD_jH$. With $P=x_1L+U$ in this
regime, the identity $3x_1P^2L=1-U^3$ and
$P^2H=2x_1LUH+U^2H$ give $P LH/((P^2L)(P^2H))=3/2+O(x_2/x_1)$.
These same arguments work for the finite list with no group.

The norm $N=\sqrt{h^2-hv+v^2}$ equals $\rho+O(1)$.
Directly integrating a bound $1+O(1/N)$ on the gradient would lose
a logarithm. Instead for large $v$ put $\ell=\log(1+v)$ and use

$$
 T=\sqrt{3v^2/4+(z^2-\ell^2)_+}.
$$

Here $v\asymp N$, $T=N+O(\ell^2/v)$, and $T$ has slope at most
one when $z\le\ell$, using the $v$ branch. For $z>\ell$ the
partials in $(h,v)$ are $(2h-v,2v-h-2\ell\ell')/(2T)$.
They are bounded. Contract them with the Gram matrix of the
active branches. Replacing its diagonal entries by $4/3$ gives an
upper bound. Replacing the mixed entry by $2/3$ costs at most
$C/(1+v)^2$. The resulting matrix is dual to $N^2$.
Without the $\ell\ell'$ term the contraction with that matrix
is exactly $N^2/T^2$. Restoring the term costs $O(\ell/v^2)$.
Consequently

$$
 \|dT\|\le 1+C\log^2(T)/T^2
$$

on the large end, in the along-path sense above. For a sufficiently
large fixed $T_0$, replace $T$ by the integral from $T_0$ to
$\max(T,T_0)$ of $(1+C\log^2 w/w^2)^{-1}\,dw$. Set this function
to zero where $v$ is small. Choose $T_0$ so it already vanishes
on the overlap, possible by the height estimates. This is
1-Lipschitz for the length metric and invariant under the group.
It differs from $\rho$ by a bounded amount because the correction
is integrable. Applying it at the endpoints proves (1), including
for paths that leave a chamber or use infinitely many wall crossings.

## 2. An integrable decomposition of the density

In one ordering let $I$ be the set of gaps and let $W=\sqrt{J}$
be the volume density with respect to $\prod_j du_j$. It is
Hölder of exponent $1/2$ in $t_j=e^{-u_j}$ on the closed cube
since $J$ is analytic and nonnegative there. Write $W_T$ for its
restriction setting the $t_j$, $j\in T$, equal to zero and extending
constantly in those directions. Decompose

$$
 W=\sum_{S\subseteq I}\phi_S,\qquad
 \phi_S=\sum_{T\supseteq S}(-1)^{|T|-|S|}W_T .
$$

A failed face has $W_S=0$, hence all $W_T=0$ for $T\supseteq S$.
The function $\phi_S$ only depends on the transverse gaps
$y=(u_j)_{j\notin S}$. Pair terms with and without any one
$j\notin S$ to obtain

$$
 |\phi_S(y)|\le C\exp(-\max y/2)
$$

when the complement is nonempty. This gives every polynomial
moment. In zero transverse dimensions use counting measure at a
single point. The empty-set term contributes its total integral
with exponentially small error by (1), since $D>R$ forces some
gap to exceed $cR$ for large $R$. This proves the finite-volume
case. The other terms can be integrated separately, since the
long directions of a passing face have $q_j<3$ and are therefore
bounded on a ball.

## 3. The one-gap terms

For $S=\{j\}$ passing, fix $y$ and write $w=u_j$. The speed on
the path varying $w$ is

$$
 \frac1{\sqrt3}+O(e^{-w})
$$

uniformly in $y$. Indeed on the limiting face the sum of exponents
of the first $j$ variables has the constant value $q_j$.
The normalized path formula in Step 1 gives squared speed
$q_j(3-q_j)/6=1/3$ there. Analytic extension gives the error.
The triangle inequality therefore implies existence of

$$
 b_j(y)=\lim_{w\to\infty}(D(w,y)-w/\sqrt3).
$$

In detail, distance minus accumulated path length is nonincreasing,
and the displayed difference is bounded below by (1).
By (1) and the triangle inequality for $\rho$ we have

$$
 -C\le D(w,y)-w/\sqrt3\le C+\sum_i y_i/\sqrt3 .
$$

The length in the coordinate $w$ cut out by $D\le R$ thus differs
from $\sqrt3 R$ by $O(1+\sum y_i)$ uniformly. For fixed $y$
this difference tends to $-\sqrt3\, b_j(y)$. To see this, beyond
a fixed threshold squeeze $D$ between $w/\sqrt3+b_j(y)\pm\epsilon$,
while the initial interval is eventually all included. Monotonicity
of the distance is unnecessary. Dominated convergence gives the
contribution

$$
 \sqrt3 R\int\phi_{\{j\}}(y)\,dy
 -\sqrt3\int b_j(y)\phi_{\{j\}}(y)\,dy+o(1). \tag{2}
$$

## 4. The two-gap terms

By the [signature test](README.md) this happens only at rank three
with $a=u_1$, $b=u_2$ and initial cubic proportional to $x_1x_2x_3$.
The corresponding $\phi_I$ is a constant $1/(2\sqrt3)$.
In fact the limiting gap metric is

$$
 \frac13\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix},
$$

so the sector has angle $\pi/3$ and this constant times $du_1du_2$
is the Euclidean polar area $\rho\,d\rho\,d\theta$. On each
fixed strictly interior polar ray the actual speed in $\rho$
tends to one with exponentially small error by analytic extension.
As in Step 3, $D-\rho$ tends to a value $b_*(\theta)$, bounded
uniformly by (1). The angular decay rate need not be uniform.

Subtract the ideal wedge of radius $R$. The difference of indicators
is supported in $|\rho-R|\le C$. Substitute $\rho=R+w$ in this
shell and divide the difference of areas by $R$. Its integrand
tends almost everywhere to
$\mathbf1_{w\le-b_*(\theta)}-\mathbf1_{w\le0}$ and is bounded.
Thus the two-gap contribution is

$$
 \frac{\pi}{6}R^2-R\int_0^{\pi/3} b_*(\theta)\,d\theta+o(R). \tag{3}
$$

Equations (2) and (3) and the empty-set integral prove the claimed
expansions after addition over the finite list. In particular the
linear correction in the quadratic case uses the **subtracted**
one-gap densities, which can be signed.

## 5. Hyperbolic volumes in the linear case

Suppose $d=1$. Then $\phi_{\{j\}}=W_{\{j\}}$ for each passing
gap. For each chart take every variable $x$ with maximum exponent
one or minimum exponent one, retaining the corresponding $xQ(Y)$
as in the [rank algorithm](README.md). Keep only full-rank
quadratics. Treat a maximum as a first variable and a minimum as
a last variable, counting both roles when both apply. Each role
contributes to $A$ the volume of the simplex

$$
 \{P: Q(P)=1,\ P_i>0\}
$$

with the negative of the polar form of $Q$ on its tangent space.
The signature of $Q$ is $(1,r-2)$ by the limiting metric and
nondegeneracy. The region is a hyperbolic simplex with possibly
ideal vertices, since the coordinate rays have nonnegative square
in the closure of the same positive component. In dimension zero
count one. There are no double counts at rank two, since the
single gap in each ordering has a unique value of $q_j$.

Indeed on the slice $xQ(Y)=1$ put $Y=e^sP$ and $x=e^{-2s}$.
The metric $-\tfrac12\operatorname{Hess}\log(xQ(Y))$ restricts
to $3\,ds^2+g_{\mathbb H}$. At fixed $P$ the gap is
$-3s-\log\max P_i$ for the first variable, or
$3s+\log\min P_i$ for the last. Thus $\sqrt3$ times the limiting
density in the transverse log ratios gives precisely hyperbolic
volume. The orders of the other variables partition this simplex
up to null sets. Finiteness follows already from Step 2.
Some passing face is nonempty with positive density on an open
set, so $A>0$. In particular the sum is independent of the
triangulation, as is $k$ in the quadratic case.
