# D14 · Hessian ranks and inverse norms in a nef flag

29 December 2026. Proof for [the four-dimensional formula](flags.md).
Independent review pending.

Use $H_P(U,V)=PUV$, $F(X)=X^3/6$ and the ordered nef classes of
the statement. We prove three limits. Write $d_i$ for the increments
of numerical dimension and $b_i$ for those of the corrected Hessian
rank $\mu$. The constants in the first two limits are positive.

$$
 F(X)\sim c_F\prod s_i^{d_i},\qquad
 |\det H_X|\sim c_H\prod s_i^{b_i},\qquad
 |d\log L_i|^2\to 2/d_i\quad(d_i>0).
$$

This argument works with singular leading Hessians and arbitrarily
many lower scales. At no step may a small matrix term be discarded
solely because its entries tend to zero.

## 1. Comparison of monomials

A homogeneous polynomial has the desired dominant monomial $s^a$
if its coefficient is nonzero and every exponent $v$ occurring in
the polynomial satisfies

$$
 v_1+\cdots+v_j\le a_1+\cdots+a_j
 \qquad(1\le j\le m).
$$

Indeed $s^v/s^a$ is the product of $(s_{j+1}/s_j)$ to the powers
given by the slack at cuts $j<m$. To bound a prefix degree it
suffices to substitute $X=tP+A$, where $P$ is any positive combination
of the first $j$ generators, and bound the degree in $t$ for all
ample $A$. One can specialize $A$ to the remaining generators by
polynomial continuation, since the ample cone is open in the full
space. The same reasoning applies to a polynomial obtained after
fixing a covector.

We use the following intersection facts. For nef $P\ne0$,
$H_P$ has exactly one positive eigenvalue by approximation and
$P A^2>0$ for ample $A$. On a space modulo its kernel the form
has Lorentz signature. Two nonzero nef classes with zero mixed
product are proportional by Hodge index with $A$, and both then
have square zero. All triple intersections of nef classes are
nonnegative.

* In a prefix of dimension one all classes are proportional, by
  applying this last observation to the square of their sum.
* In a prefix of dimension two write $P$ for a positive combination.
  All nonzero products of two prefix classes are proportional to
  $\ell=P^2$. Indeed any prefix generator $U$ is null and orthogonal
  to the nonradical null vector $P$ for $H_P$, whence $PU$ is a
  multiple of $P^2$. The multiple is positive by the preceding
  paragraph. Apply the same observation to $P+\epsilon V$ for
  another generator $V$. Its square is proportional to $P^2$ since
  $P(P+\epsilon V)$ is proportional to both. Subtract to obtain
  the assertion for $UV$.
* For big nef $P$, $P^2 U>0$ for every nonzero nef $U$. Decompose
  $P$ as an ample class plus an effective class and use nefness
  successively. Likewise $P U^2>0$ whenever $U^2\ne0$ is a nef
  square.

Thus the numerical dimension is independent of the positive
coefficients in a prefix. Its value bounds the prefix degree of
$F$, by expansion. Let $z$ be the first index giving dimension
three. If $z=1$ the first cube is positive. If the preceding
dimension is one, $D_1D_z^2>0$ by expansion or bigness of $D_z$.
If the preceding dimension is two, $P^2D_z>0$ for the preceding
positive sum $P$. Otherwise $P D_z^2=0$ by Hodge index for $H_P$,
and $D_z^3=0$ since a big $D_z$ would give $P^2D_z>0$.
The first two slots in this last case are either two copies of
$D_1$, or $D_1$ and the first direction raising dimension to two.
Their product is a positive multiple of $P^2$. In all cases the
greedy triple has positive intersection. This proves the first limit.

## 2. One large class

Fix a nonzero nef $P$, ample $A$, $K=\ker H_P$ and
$h=\operatorname{rank}H_P$. The degree of $\det H_{tP+A}$
in $t$ equals $h$ for numerical dimension at least two, and
$h-1$ in dimension one.

If $P^2\ne0$, $H_A|_K$ is negative definite since $K$ is perpendicular
to the positive vector $P$ for $H_A$. Inverting in blocks along
any complement of $K$ proves the degree claim and
$H_{tP+A}^{-1}=O(1)$ with limit the inverse on $K$ extended by
restriction of covectors.

If $P^2=0$, the same restriction has radical exactly $\mathbb RP$.
Take a complement of $K$ containing $A$, possible because $PA^2>0$.
In the Schur complement on $K$ the entry on $P$ is
$-PA^2/t+O(t^{-2})$ since $H_A P=H_P A$. Off-diagonal entries
from $P$ are $O(t^{-1})$ and the remaining block has invertible
limit. Thus the determinant loses one degree and

$$
 H_{tP+A}^{-1}=-\frac{t\,P\otimes P}{PA^2}+O(1).
 \tag{1}
$$

## 3. Simultaneous maximal prefix degrees of the determinant

It remains to check that the maximal degrees occur in the **same**
monomial. Positivity of the determinant up to a fixed sign on the
ample cone would not suffice.

### Big prefixes

For $j\ge z$ the kernel $K_j$ of $H_P$ is the common kernel of
the prefix forms, independent of their positive coefficients.
Indeed if $v\in K_j$ then $P D_i v=0$ and $P^2D_i>0$ for each
$i\le j$. Hodge index for $H_{D_i}$ gives $D_i v^2\le0$.
Their positive weighted sum is zero, so $v$ is in each kernel.

Take the determinant on the quotient by $K_j$, in any fixed basis.
For $j>z$, the largest total degree in the preceding variables is
$\dim(V/K_{j-1})$ where $V$ is the full divisor space.
The coefficient polynomial of that degree is a nonzero constant
times the preceding reduced determinant times
$s_j^{\dim K_{j-1}-\dim K_j}$. To see this, expand in blocks
with $K_{j-1}/K_j$ last. The restriction of $H_{D_j}$ there is
negative definite by the same positive-vector argument with the
preceding big sum. At the last step $K_m=0$. This proves the
assertion after the first big prefix once we verify that prefix.

### First big prefix

Work on $V/K_z$ of dimension $r'$, where all the first $z$ forms
are defined and have zero common kernel. If $z=1$ there is nothing
to check. Set $E=D_z$, $P=\sum_{i<z}s_iD_i$. If $P^2=0$,
the prefix directions before $z$ are proportional. The computation
in Step 2 works on the quotient with $E$ in place of $A$. Indeed
$H_E(P,-)=H_P(E,-)\ne0$, $PE^2>0$ and $P$ is null for $H_E$.
On $\ker H_P$ the radical of the restriction of $H_E$ is exactly
$\mathbb R P$ since the common kernel on the quotient is zero.
The leading term has degree $\operatorname{rank}H_P-1$ in the
single combined preceding scale. Taking its entire power from
$s_1$ gives the required exponents.

Suppose next that $P^2\ne0$. We keep a **fixed** covector
$\ell$ on the ray of $P^2$ and put $Q=\ker\ell$. For every
$i<z$, the restriction of $H_{D_i}$ to $Q$ is negative semidefinite,
since $P$ is a nonradical null vector for that form and its
orthogonal is $Q$. The rank of the restriction to $Q$ of any
positive sum of those forms, including a shorter prefix, is its
full rank minus two. Indeed $P$ is still a nonradical null vector
for the sum. The restricted kernels are intersections of the
individual restricted kernels. This also proves constancy of the
full rank for the dimension-two prefixes, as needed in Step 2.

Let $N$ be the common radical of the restrictions to $Q$ for
$i<z$, and $W$ a fixed complement in $Q$. Then $P\in N$,
$H_P|_W$ is negative definite, and
$V/K_z=\mathbb R E\oplus W\oplus N$ since $P^2 E>0$.
The block $G=H_E|_N$ is nondegenerate. It has the positive vector
$P$ and any radical vector $v$ must therefore belong to $\ker H_E$.
Also $H_P(v,E)=H_E(v,P)=0$ and $H_P(v,Q)=0$. Thus $v$ is in
$\ker H_P\cap\ker H_E$, zero on our quotient by the big-prefix
argument.

With $a=\dim N$, the lowest-degree term in $\epsilon$ of the
reduced determinant of $H_P+\epsilon H_E$ is

$$
 -\epsilon^{a-1}\det(H_P|_W)\det(G)\,H_E(P,P)
 \tag{2}
$$

up to fixed basis scaling. In fact the unperturbed $N$ block
and its coupling to $W$ vanish. Its coupling to $E$ is $G(P,-)$.
Eliminate the invertible $W$ block and then use the inverse
of $\epsilon G+O(\epsilon^2)$ on $N$. The leading scalar on $E$
is $-H_E(P,P)/\epsilon$. This proves (2).

The determinant on $W$ is that of a sum of negative semidefinite
forms with zero common kernel. Its dominant monomial has exponents
the successive increments of their prefix ranks. For example write
the negatives as sums of rank-one squares and apply Cauchy–Binet,
greedily extending an independent set of columns at each step.
These prefix ranks are the preceding full ranks minus two.
The other factor $H_E(P,P)$ has dominant exponents the first two
volume slots by Step 1. Adding the prefix degrees gives exactly
$\operatorname{rank}H_{A_j}-1$ in dimension one and
$\operatorname{rank}H_{A_j}$ in dimension two. The power of
$\epsilon=s_z$ gives total degree $r'$. This proves the simultaneous
degree assertion and the second limit.

## 4. The inverse quadratic form of a curve volume

Let $\ell=BC$ be the fixed linear functional defining $L_i$.
We now reuse the letter $\ell$ independently of Step 3. Put
$R_X=H_X^{-1}$. Then

$$
 |d\log L_i|^2=1-\frac{2F R_X(\ell,\ell)}{L_i^2}.
 \tag{3}
$$

The denominator after clearing the inverse is $\det H_X\, L_i^2$.
The linear form $L_i$ has leading variable $s_i$ by Step 1, since
replacing $D_i$ by an earlier slot would contradict the volume
prefix bound.

We claim the polynomial $F\,\operatorname{adj}(H_X)(\ell,\ell)$
obeys every prefix bound of this denominator. For a cut $j$,
substitute $tP+A$ as in Step 1. With
$\delta={\bf1}_{i\le j}$ we need

$$
 R_{tP+A}(\ell,\ell)=O(t^{2\delta-\nu_j}).
$$

* If $\nu_j=3$ then $\delta=1$. The covector kills the common
  kernel, so the block inverse gives $O(1/t)$.
* If $\nu_j=2$ and $\delta=1$ use $O(1)$ from Step 2.
  If $\delta=0$ then $\ell$ is proportional to $P^2$ by Step 1.
  The identity
  $$
   R_{tP+A}P^2=P/t-A/t^2+R_{tP+A} A^2/t^2
   \tag{4}
  $$
  follows by multiplication. Pair with $P^2$ and use $P^3=0$
  to get $O(t^{-2})$.
* If $\nu_j=1$ and $\delta=1$, use (1). Otherwise one selected
  factor is proportional to $P$, so $\ell=H_P U$ for some $U$.
  The identity
  $$
   H_P R_{tP+A} H_P
   =H_P/t-H_A/t^2+H_A R_{tP+A} H_A/t^2
   \tag{5}
  $$
  and (1) give $O(1/t)$.

Thus after dividing out the dominant monomial both numerator and
denominator extend polynomially in the adjacent ratios to their
joint origin, with nonzero denominator. We can compute the limit
by **successive** limits. The bounds just proved are the reason
such a calculation suffices even when the scales vary simultaneously.

## 5. Computing the leading coefficient

First let $t=s_1\to\infty$ holding the other coefficients fixed,
and put $P=D_1$. To use the preceding expansions with ample $A$,
one may add a fixed positive multiple of $D_1$ to the remaining
sum and shift $t$ by that constant. This changes no limits.

* If $P^3>0$, then $\ell=P^2$. From (4),
  $R_{tP+A}(\ell,\ell)\sim P^3/t$, so (3) gives $2/3$.
* If the dimension of $P$ is two and $\ell=P^2$, the last term
  of (4) pairs to $O(t^{-3})$ with $P^2$ by the same identity
  and boundedness. Thus $R_{tP+A}(\ell,\ell)\sim-P^2A/t^2$,
  giving limit two. If $\ell=P U$ with $U$ the third factor then
  $L_i$ grows linearly, $F=O(t^2)$ and (5) gives limit one in (3).
* If $P^2=0$ and $P$ is the deleted slot, $\ell(P)>0$ and (1)
  gives limit two. If $\ell=PU$, (1) and (5) give the first limit
  $$
    2-\frac{(P A^2)(P U^2)}{(P A U)^2}.
  $$
  When the other two slots are equal to $U$, the remaining
  leading scale modulo $P$ is $U$ with $P U^2>0$. The answer
  is one. When the slots are distinct, call them $V,U$ in order
  of size. We have $PV^2=0$ and $PVU>0$. If $V$ is the retained
  slot the fraction vanishes immediately, and if $U$ is retained
  it tends to zero by taking the $V$ scale large first. The
  classes between $D_1$ and $V$ are proportional to $P$ and
  do not contribute.

This proves the limit $2/d_i$ in every case.
