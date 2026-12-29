# A splitting condition and the monomial search on the sextic

**Research theorem, pending independent review.** Work on the
product-one quotient $Y_m$ with $m\ne0$, $m^6\ne6^6$ as in
[the elliptic calculation](triples.md). Here and below Chow
groups have rational coefficients.

Choose a partition into triples with sums $t,t'=m-t$. Off
their zeros let $p_i$ and $p'_i$ denote the coordinates
divided by the corresponding sum, in any order. Write

$$
 a=p_1,\quad b=p'_1,\quad R=p_1p_2p_3,\quad R'=p'_1p'_2p'_3,
 \quad T=tt',\quad RR'=Q=T^{-3}.
$$

Consider an irreducible surface. It already has zero class in
$\mathrm{CH}^2(Y_m)$ unless $(t,R)$ is dominant, by
[vertical vanishing](triples.md#5-vertical-cycles-vanish-in-the-affine-chow-group).
Under dominance, fix generic $t$ and work over
$k=\overline{\mathbb C(t)}$. The following is another
sufficient condition for **zero class**.

On a geometric component of the curve at this $t$, the
projection to $(R,a,b)$ is parametrized by

$$
 R=C w^h,\qquad a=A w^n,\qquad b=B w^{-l},
 \quad A,B,C\in k^*,\quad h>0,\quad n,l\in\mathbb Z.
 \tag{1}
$$

Equivalently the projected curve is a translate of a
one-dimensional subtorus. This includes all powers and all
finite root substitutions in the product variable, with
arbitrary algebraic dependence of the coefficients on $t$.
No parametrization of the **whole** curve by $w$ is required.
The result applies in every ordering and every partition.

There are two issues. First the two quadratic discriminants
must match, by the permutation sign. Second, when they do
match, forgetting which sum goes on which normalized triple
must split the surface. Conditions (1) fail at least one test.
For the ordinary monomial search with rational coefficients
and $h=1$, the two discriminants never even have square product,
as shown in §5.

## 1. A splitting test for unrestricted surfaces

Let $W$ have coordinates $(T,p,p')$ in the torus with both
normalized triples of sum one and $T^3 RR'=1$. Before imposing
the sum $m$, the product-one torus on the open of nonzero
triple sums is isomorphic to $W\times\mathbb G_m$. The free
coordinate is $t$ and the other sum is $T/t$. Thus
$\mathrm{CH}^2(W)=0$, by vanishing on opens in affine space
and restriction to a section of this product. The open of
$Y_m$ is a finite flat double cover of $W$ given by

$$
 t^2-mt+T=0 .
$$

Its involution fixes the normalized coordinates and exchanges
only the scales. On the open Chow group it acts by $-1$, by
pushforward followed by pullback. The same sign holds for
each transposition within the triples by
[the coordinate quotient](triples.md#separating-the-two-graph-classes).
Removing the zero sums does not change $\mathrm{CH}^2(Y_m)$,
since all removed surfaces are vertical.

Consequently if a dominant surface has nonzero class and
$Z$ is the closure of its image in $W$, then

$$
 c-T\text{ is a square in }\mathbb C(Z),\qquad c=m^2/4.
 \tag{2}
$$

Indeed otherwise the inverse image is generically integral
and the surface is fixed by the involution. This test has no
restriction on the shape of $Z$.

For (1), write $C'=Q/C$ so that $R'=C'w^{-h}$. The remaining
two coordinates in each triple are given by their sum and
product, with discriminants

$$
 D=(1-a)^2-4R/a,\qquad D'=(1-b)^2-4R'/b .
$$

These are nonzero Laurent polynomials. If $DD'$ is nonsquare
in $k(w)$, either the two quadratic extensions are independent
or just one discriminant is nonsquare. In either case a
transposition of one remaining pair preserves the component.
Indeed the root of at least one discriminant can change sign
with the other fixed, also after passing to the parametrization
if it is not birational. Its image is therefore stable. The
transposition is defined before base change, so the integral
surface is stable as well, by conjugacy of its components.
Its class vanishes. Also, if $n=0$ or $l=0$, a singleton and
the sum of its triple are algebraically dependent. The
[three-block test](blocksums.md) of type $(3,2,1)$ kills the
surface regardless of $DD'$.

## 2. A discriminant calculation for nonzero exponents

Assume $n,l\ne0$ and $DD'$ square. Call the first normalized
coefficient constant if $A^h/C^n\in\mathbb C$, and likewise
on the other side with $B^h/(C')^l$. This condition is
independent of the scaling of $w$. Put $v=C^{1/h}w$ so
$R=v^h$ and $a=\alpha v^n$. Constancy is just
$\alpha\in\mathbb C$. Use $v'=(C')^{1/h}/w$ for the other
side, with $(vv')^h=Q$.

For the first side divide $n,h$ by their positive gcd $e$,
giving $p,H$ respectively. In $z=v^e$ the nonzero roots of
$D$ satisfy

$$
 z^H=f(\alpha z^p),\qquad f(x)=x(1-x)^2/4 .
$$

At a multiple root logarithmic differentiation gives
$H=p(1-3a)/(1-a)$, so $a=(p-H)/(3p-H)$, with no solution
for $3p=H$ or $p=H$. This forces $z$ and $\alpha$ constant.
There is at most one such root in $z$ by coprimality, and
it is exactly double since the indicated logarithmic
derivative has nonzero derivative at the root.

For nonconstant $\alpha$ there are at least two distinct
nonzero roots in $z$, and no two have constant ratio.
Indeed the Laurent exponents are $0,p,2p,H-p$ with no
coefficient cancellation at coincidences. Their span is at
least two. For roots in ratio $\rho\in\mathbb C^*$ one has
$f(\rho^p a)=\rho^H f(a)$ with $a$ nonconstant, as a constant
$a$ forces constant $z,\alpha$. This is a polynomial identity,
forcing $\rho^p=\rho^H=1$, hence $\rho=1$.

For constant $\alpha$ the only way to have **no** odd-order
nonzero root is
$H=2,p=1$ and $R/a^2=-1$. Indeed unless a coefficient cancels
one needs exponent span at most two as there is at most one
double root. This forces $p=1$ and $H=1,2,3$. Cancellations
are possible only in these three cases as well. For $H=1,3$
there is no double root and there is still a nonzero root
even after cancellation. For $H=2$ the discriminant is
$1-(2+4R/a^2)a+a^2$, which is a square precisely for the
stated ratio, since $R/a^2$ is nonzero.

If exactly one normalized coefficient is constant, equality
of the two odd root sets in $w$ would force all the roots
in the other primitive coordinate to have constant ratios,
which was excluded. If both are constant, a common nonzero
root would force $Q$ constant. Thus both sides have no odd
nonzero roots, giving
$R=-a^2,\ R'=-b^2$ and $D=(1+a)^2,\ D'=(1+b)^2$.
We treat this possibility in §4.

## 3. Comparing the two nonconstant sides

All nonzero roots are simple. Thus $D,D'$ must be proportional
up to a Laurent monomial in $w$. If there are four distinct
exponents then $0,n,2n$ are the unique three in arithmetic
progression for which the middle coefficient squared is four
times the product of the end coefficients. Indeed rescale
$w$ to make the coefficient of $a$ in (1) equal to one.
Then the extra coefficient $-4C A^{-h/n}$, with a consistent
root choice, is nonconstant while all other coefficients are
constant. The criterion is invariant under scaling and shifting
the Laurent polynomial. Matching progressions leaves either

* $l=n$ and exponent shift $2n$ from $D'$ to $D$, requiring
  $3n-h=h-n$, or
* $l=-n$ and shift zero, requiring $-n-h=h-n$.

The first gives only three exponents and the second is
impossible.

Thus each side has three exponents. They must have the same
spacing, so $l=n>0$ and $j=h/n$ is 1, 2 or 3. Put

$$
 L=ab,\qquad X=R/a^j,\qquad Y=R'/b^j,\qquad XY L^j=Q .
$$

These parameters are independent of $w$. Comparing the
coefficients of $1,a,a^2$ in
$D=(1-a)^2-4X a^{j-1}$ and
$a^2D'=(a-L)^2-4Y L^{j-1} a^{3-j}$ gives the complete list.
The [symbolic check](monomial.py) verifies the coefficient
comparisons and the substitution below using SymPy 1.14.

| $j$ | Relations | $Q$ | $a^2D'/D$ |
|---|---|---|---|
| 1 | $X=Y=(1-L)/4$ | $L(1-L)^2/16$ | $L$ |
| 2 | $L=1,\ X=Y$ | $X^2$ | $1$ |
| 2 | $L=-1,\ X+Y=-1$ | $XY$ | $1$ |
| 3 | $X=Y=(1-1/L)/4$ | $L(1-L)^2/16$ | $L$ |

## 4. None of these families split

Write $d_1=p_2-p_3$ and $d_2=p'_2-p'_3$, so
$d_1^2=D,d_2^2=D'$. The field of $Z$ in (2) is generated
by $T,a,b,d_1,d_2$. We can now write this field as the
function field of a geometrically integral curve over a
one-variable field $M$.

In the table take
$M=\mathbb C(T,L,X,Y,a d_2/d_1)$. These generators really
belong to the image field and are algebraic over $\mathbb C(T)$.
The remaining field is $M(a,d_1)$ with $a$ transcendental
over $M$ and $d_1^2=D$. This quadratic is geometrically
irreducible because $D$ has simple nonzero roots as a
polynomial in $a$. In the constant case of §2 take
$M=\mathbb C(T,L)$ with $L=ab$, $L^2=Q$. The two signs
in $d_1=\pm(1+a)$ and $d_2=\pm(1+b)$ are fixed on the
component and the field is just $M(a)$. Thus it suffices
to disprove (2) in $M$ itself, since $M$ is algebraically
closed in a geometrically integral function field over it.

* In the constant case or the first $j=2$ case the only
  extension of $\mathbb C(T)$ is by $\sqrt{T^{-3}}$. The
  function $c-T$ has a simple zero at $T=c\ne0$, unramified
  in this extension.
* For the other $j=2$ case the extension is by
  $\sqrt{1-4/T^3}$. The simple pole of $c-T$ at infinity
  is unramified there.
* For $j=1,3$ one has $M=\mathbb C(T,L,\sqrt L)$ with
  $T^3=16/(L(1-L)^2)$. Choose $\delta^3=16$ and put
  $v=\delta/(T(1-L))$. Then
  $L=v^3/(1+v^3)$ and $T=\delta(1+v^3)/v$.
  In $\mathbb C(v)$ the simple pole of $c-T$ at zero
  prevents squareness. Neither is $(c-T)/L$ square, by
  its simple zeros at $1+v^3=0$ since $c\ne0$. These
  are the only two square classes which could give a
  square after adjoining $\sqrt L$, by expanding the
  square of $u_1+u_2\sqrt L$.

Thus all cases violate (2), proving the theorem. The
distinction between the tests matters. For instance
$R=-a^2,\ R'=-b^2$ really gives points over a cover with
$(ab)^2=T^{-3}$. Their surface classes vanish nevertheless.

## 5. The ordinary monomial search

Take $h=1$ and $A,B,C\in\mathbb C(t)^*$.
For $n,l\ne0$ the only remaining row of §3 could be $j=1$.
It requires $L(1-L)^2=16/T^3$. A rational $L$ would have
degree two, by degrees of maps to the projective line.
The right side has a zero of order six at infinity, whereas
a composition with the cubic $L(1-L)^2$ has zeros of order
at most four. This is impossible.

If one exponent vanishes, say $n=0$, use $R$ itself as the
variable. For $a\ne1$ there is one simple nonzero root and
a simple pole at infinity. A nonzero $l$ must therefore give
just one odd nonzero root. By §2 with $H=1$ this can occur
only for $l=1$ with cancellation at zero in the $R'$ variable.
Indeed for $p\ge2$ or $p<0$ the exponent span is at least
four, with at most one double root. Hence $b=4R'$.
Matching the root $R'=1/2$ requires $a(1-a)^2=8/T^3$,
impossible as above. With $a=1$ there is no odd nonzero root,
again impossible for nonzero $l$. Finally if both exponents
vanish, the orders at zero and infinity force $a=b=1$.
Then $DD'=16/T^3$ is nonsquare by the order at $t=0$.

This rules out an unrestricted range of integer exponents,
but the [general quadratic test](triples.md#first-remaining-possibility)
also allows arbitrary rational functions of $R$, for which
the Laurent coefficient argument does not apply.
