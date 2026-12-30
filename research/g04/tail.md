# G03 and G04 · Rate of convergence to finite volume

30 December 2026 · Research draft awaiting independent review

[Ball expansion](leading.md) · [Examples](examples.md)

In the case $d=0$ of the ball expansion there is an exact decay
rate. Either the diameter is bounded or

$$
 V_\infty-\operatorname{Vol}(B_R)
  \sim C_O e^{-\sqrt3\,mR/2},\qquad m\in\mathbb Z_{>0},\quad C_O>0 .
$$

The rate depends only on the intersection cubics and coverage
data. In particular there is no extra polynomial factor in $R$.

## Determining the integer

Use the same charts, orders and gaps, and put $M=\det F''$.
For every gap compute

$$
 \nu_j=rq_j-2j-\max_{\beta\in\operatorname{supp} M}
 \sum_{i\le j}\beta_i.
$$

Minimize $\nu_j$ over all charts, orders and gaps with $q_j<3$
to obtain $m$. If the list is empty then (1) of the ball expansion
bounds the diameter. If the list is nonempty, increasing just that
gap gives unbounded distance by the same estimate.

Indeed the volume density $W$ satisfies

$$
 W^2=\frac{(-1)^{r-1}}{6\cdot 2^{r-1}}
 \frac{(\prod_i x_i)^2 M(x)}{F^r}.
$$

To see this, adjoin the all-ones vector to the tangent lifts of
the gap basis in log coordinates. The resulting matrix has
absolute determinant one by taking successive differences. For
the matrix $A$ of the [gap calculation](README.md) the new vector
is orthogonal to the lifts and has square six, proving the formula.
Factoring out the dominant monomial of $F$ leaves the denominator
$H^r$, positive even on the closed cube. In the numerator the
power of $t_j$ for a monomial indexed by $\beta$ is
$rq_j-2j-\sum_{i\le j}\beta_i$. Different monomials give distinct
vectors of powers by homogeneity. No negative powers occur by
boundedness, and the minimum for each $j$ is positive because
$d=0$ and the density vanishes on that face. Thus

$$
 W=e^{-\sum_j\nu_j u_j/2}U(t)
$$

for a continuous nonnegative function on the cube, nonzero
somewhere in the relative interior of each individual face.
No assertion about simultaneous nonvanishing at corners is needed.

## Why only one long gap per direction contributes

Group the gaps with $q_j<3$ by the two possible values of $q_j$.
A nonzero nef generator pairs positively with the square of an
ample class, so no prefix has $q_j=0$. In each nonempty group the
**last** gap has strictly smallest $\nu_j$. In fact the prefix
maxima for $M$ cannot decrease with $j$, and the $-2j$ term
strictly decreases. This prevents a polynomial loss when several
gaps point in the same direction.

Partition the sector according to which group's sum is larger,
ignoring the null tie set, and using only nonempty groups. If
neither group occurs the sector is bounded in distance. Write
$A$ for the dominant sum and $B$ for the other sum, possibly
zero. On this part we have

$$
 \sqrt3\,\rho=\sqrt{A^2+AB+B^2}\le A+(\sqrt3-1)B.
$$

This follows from the chord bound for the convex function
$\sqrt{1+x+x^2}$ on $[0,1]$.

Let $w=u_j$ be the last gap of the dominant group, with all
others denoted $y$. For **every** gap with $q_j=1$ or 2 the
along-gap speed calculation of [Step 3](leading.md) still holds.
It uses only the constant prefix sum, even if the full limiting
metric is singular. Thus $D-w/\sqrt3\to b_j(y)$.
For fixed $y$ dominance is automatic at large $w$.
On $D>R$ in this region, (1) of the ball expansion gives

$$
 w>\sqrt3(R-C)-(A-w)-(\sqrt3-1)B .
$$

Integrate $W$ in $w$ on this part of the tail and multiply by
$e^{\sqrt3 m R/2}$. For fixed $y$ the result tends to zero when
$\nu_j>m$. When $\nu_j=m$ it tends to

$$
 \frac2m e^{\sqrt3\,m b_j(y)/2}
 \lim_{w\to\infty} e^{m w/2}W(w,y).
$$

This follows by squeezing the threshold between
$\sqrt3(R-b_j(y)\pm\epsilon)$ as in Step 3, and by continuity of
$U$. To dominate both cases, bound $U$ by a constant and replace
the $w$ decay by $e^{-mw/2}$ before integration. The normalized
result is bounded by

$$
 C'\exp\left[-\tfrac12\left(
 \sum_{i\ne j}\nu_i u_i-m(A-w)-m(\sqrt3-1)B\right)\right].
$$

Every coefficient in parentheses is strictly positive by the
last-gap property, $\sqrt3-1<1$ and positivity for $q_i=3$.
This is integrable in $y$. Summing the integrals of the limits
gives $C_O$. At least one term has $\nu_j=m$ and contributes
positively on an open set by the individual-face statement.
