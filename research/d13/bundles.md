# D13 · Ruled threefolds and the fractional branch

29 December 2026. Research draft. Independent review pending.

[General volume theorem](polar.md) · [Scalar spectrum](spectrum.md)

## Statement

Let $S$ be a smooth connected projective surface over $\mathbb C$,
$E$ a rank-two vector bundle and $X=\mathbb P_S(E)$ its bundle of
line quotients. Suppose $K_X+\Delta\equiv0$ for some effective
rational boundary with all coefficients less than one. This holds
for the smooth bases in [the volume theorem](polar.md) by Ambro's
theorem. The bundle need not split. For the geometry motivating this
class of examples see [Anderson et al., v1](https://arxiv.org/pdf/2109.11534v1).

Let $H$ be ample and $e$ a nonzero rational numerical curve class.
Assume $J_t^2=H^2+t e$ has ample solutions for all sufficiently large
$t$. Set $B=J_t^3$ and $I=H^2J_t$. Then

$$
 B\sim B_0t^{n/2},\qquad I\sim I_0t^\rho,\qquad
 (n,\rho)\in\{(1,1/2),(2,1),(3,1/2)\}
$$

with positive leading coefficients. Thus the numerical weight of
$1/(IB)$ relative to $\mathcal T=(\log B)'$ is one or two.
This argument requires **no cone conjecture**. Relating this proxy
to individual eigenvalues requires the separate metric and limiting
class argument. The boundary hypothesis matters, as the example at
the end shows.

## The quadratic

Omit pullbacks by $\pi:X\to S$ and put
$h=c_1(\mathcal O_X(1))-c_1(E)/2$. Then

$$
 h^2=c_1(E)^2/4-c_2(E),\qquad \kappa=\int_X h^3,\qquad
 K_X=-2h+K_S.
$$

Write $J_t=yh+P$ and put $x=y^2$. We have $y>0$ and

$$
 C=yP=\tfrac12\pi_*J_t^2=C_0+tD,\qquad
 q=\tfrac12 hJ_t^2=q_0+t u .
$$

Here $C$ and $C_0$ are ample. Indeed $J_t^2$ and $H^2$ are strictly
positive on the closed cone of nonzero effective divisor classes
and pullback embeds the surface curve cone in this cone. The same
limit argument shows $D$ is nef, and $e$ is nonnegative on all
effective divisors. Both $D$ and $u$ are rational, not both zero.

Put $a=C^2$. Direct expansion gives

$$
 a=2qx-\kappa x^2,\qquad B=6\sqrt{x}(q-\kappa x/3).
$$

The intersection form with $J_t$ on the pullbacks from $S$ is
$y$ times the surface form. Its orthogonal complement is negative
definite by the Hodge index theorem. The Schur complement on $h$
is $\kappa y-P^2/y<0$, so $q-\kappa x>0$. Hence

$$
 x=\frac{a}{q+\sqrt{q^2-\kappa a}} .
$$

The denominator equals $a/x>0$, also when $\kappa=0$. We have
$B\ge I$ since $eJ_t\ge0$. On the nef cone the strictly positive
functional $H^2$ controls the norm, so
$I\asymp\sqrt{x}+\|C\|/\sqrt{x}$. The expressions are algebraic
functions on a tail, so every positive two-sided power estimate
here gives a positive leading coefficient and can be differentiated
via the Puiseux expansion.

## All cases before the boundary condition

* If $D=0$, then $u>0$. A negative $u$ would require $\kappa<0$
  and give $x\sim 2q/\kappa$ and $B<0$. Thus $x\asymp t^{-1}$,
  giving $(1,1/2)$.
* If $D^2>0$, then $a\asymp t^2$. For $\kappa=u=0$, positivity
  requires $q_0>0$ and $x\asymp t^2$, giving $(2,1)$. Otherwise
  $x\sim c t$ with $c>0$, giving $(3,1/2)$ unless the leading
  volume cancels. For $\kappa>0$ necessarily $u>0$, and for
  $\kappa=0$ here $u>0$ as well. Thus cancellation requires
  $u=\kappa c/3<0$ with $\kappa<0$. The discriminant then has
  strictly positive quadratic leading coefficient, so $x=ct+O(1)$.
  Now $B=O(t^{1/2})$ and $B\ge I\asymp t^{1/2}$ give $(1,1/2)$.
* If $D\ne0$ and $D^2=0$, then $a\asymp t$. A negative $u$ is
  impossible just as for $D=0$. Positive $u$ gives $x\asymp1$
  and $(2,1)$. For $u=0$ a positive $\kappa$ is impossible and
  $\kappa=0$ gives $x\asymp t$ and $(1,1/2)$.
  The remaining case is
  $$
    D\ne0,\qquad D^2=0,\qquad u=0,\qquad\kappa<0. \tag{*}
  $$
  Here $x\asymp \sqrt t$ and $B,I\asymp t^{3/4}$.
  The numerical weight would be $3/2$.

## Three sections rule out (*)

In (*) the class $yJ_t=xh+C_0+tD$ is ample, $x\to\infty$ and
$e=2hD$. After any dominant generically finite morphism $S'\to S$
from a smooth projective surface, retain the same notation for
pullbacks to $S'$ and $X'=\mathbb P_{S'}(E|_{S'})$. The displayed
class is now nef. Thus $h$ has nonnegative degree on any curve
over a curve orthogonal to $D$, or over a point.

Suppose there are three generically distinct sections on such a
cover with $M_i$ the restriction of $h$ to the $i$-th section,
and $D M_i=0$. For each pair the coincidence divisor has class
$M_i+M_j$. Indeed it is cut out by the determinant of the two
quotient maps. It is effective, possibly empty, and each component
is orthogonal to $D$. Both $M_i$ and $M_j$ have nonnegative
intersection with every such component by the preceding paragraph.
Hence $(M_i+M_j)^2\ge0$. The Hodge index theorem on $D^\perp$
forces every sum to be proportional to $D$. The three pair sums
give each individual $M_i$ proportional to $D$. This contradicts

$$
 M_i^2=\deg(S'/S)\,\kappa<0,
$$

obtained by restricting the projective bundle identity for $h^2$.

It remains to obtain these sections. Since $\Delta\equiv2h-K_S$,
we have $0\le e\Delta=-2D K_S$.

1. If $D K_S=0$, the restriction of $\Delta$ to the geometric
   generic line has degree two. Every coefficient is less than one
   and characteristic is zero, so there are at least three distinct
   points. Take a finite splitting extension of the surface function
   field, normalize and resolve, and resolve the three rational
   sections simultaneously. The pullback boundary contains the three
   sections. Its intersection with the pullback of $2hD$ is zero.
   The latter is nonnegative against every effective divisor since it
   is a limit of nef squares divided by $t$. Each of the three
   intersections therefore vanishes, giving $D M_i=0$.
2. If $D K_S<0$, take an integral divisor on the positive ray of $D$.
   Riemann–Roch gives at least linear growth of its spaces of sections
   for large multiples, since the Serre-dual spaces vanish by ample
   intersection. Remove the common fixed part of a pencil. The moving
   class has nonnegative square and is orthogonal to $D$, hence is
   proportional to $D$ and has square zero. The pencil is base point
   free since its two members have no common component and zero
   intersection. After Stein factorization the general connected
   fiber is proportional to $D$ and is a smooth rational curve by
   adjunction. The normalized $h$ is nef on the ruled surface over
   each general fiber. Over the geometric generic fiber the two
   splitting degrees of $E$ must therefore coincide, since the
   smaller quotient has normalized degree at most zero. Equivalently
   one can restrict $xh+C_0+tD$ to that fiber bundle and let $x$
   tend to infinity. Three distinct constant quotients of the equal
   summands define sections with normalized degree zero. They and
   the splitting descend to a finite extension of the function field
   of the base curve. Take the resulting surface cover and resolve
   indeterminacies as above. The pullback of $D$ is proportional
   to the general fiber class on this surface, so $D M_i=0$.

This finishes the exclusion.

## A direct check for split Weierstrass models

For $E=\mathcal O\oplus\mathcal O(R)$ one can replace the boundary
hypothesis by the existence of Weierstrass coefficients avoiding
simultaneous orders $(4,6)$ or worse on each of the two sections.
Indeed in (*) we have $R^2=4\kappa<0$, $D R=0$ by nonnegativity
of $e$ on both sections, and $R$ is orthogonal to every effective
curve orthogonal to $D$ by restricting $h$ to the two sections.
By [Anderson and Taylor, v4, (4.4)–(4.6)](https://arxiv.org/pdf/1405.2074v4#page=24)
there must be effective classes $-mK_S+jR$, with $m=4$ or $6$,
for some $j>0$ and some $j<0$. They give $D K_S\le0$.
If $D K_S=0$, each class is orthogonal to $R$, contradicting
the two different signs of $j/m$. If $D K_S<0$, Riemann–Roch
makes $aD+R$ effective for large divisible $a$, as the Euler
characteristic grows linearly and the second cohomology vanishes.
Orthogonality to $R$ then contradicts $R^2<0$.

## Example without the boundary

Let $S$ be the product of an elliptic curve with itself, $F,G$
the two fiber classes and $R$ the diagonal minus $F+G$. Then
$F G=1$, $R F=R G=0$, $R^2=-2$. Take the preceding split bundle
and $H=h+F+G$. Set

$$
 C=(1+t)F+G,\quad q=3/4,\quad \kappa=-1/2,\quad
 x=\frac{-3+\sqrt{25+16t}}{2},\quad J_t=\sqrt x\,h+C/\sqrt x .
$$

Indeed $x^2+3x=4(1+t)$. The restrictions
$C/\sqrt x\pm\sqrt x R/2$ have square $3/2$ and are positive
against $F+G$, hence ample on the abelian surface. This implies
ampleness of $J_t$. For a curve dominating a curve in the surface,
the degree of a quotient of the pulled back split bundle on its
normalization is at least the smaller summand degree. Together with
positivity on vertical curves this proves nefness, and the same
argument works after subtracting a sufficiently small multiple of
an ample divisor. At zero we recover $H$. We have
$J_t^2=H^2+2t h F$ with integral nonzero slope and exactly the
exceptional growth in (*). By the theorem this threefold admits no
boundary as in the statement. The example disproves the numerical
extension to arbitrary smooth projective threefolds and gives no
counterexample to the physical conjecture.
