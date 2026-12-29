# W03 · Rectangular momentum boxes in any rank

[Physical scope](README.md) · [Numerical facet checks](box.py)

Let $0<a_1\le\cdots\le a_k$ be inverse radius scales, $k\ge2$,
and put $A=\operatorname{diag}(a_i)$. Let $\rho_L$ be the centered
inradius of the convex hull of $Aq/\|Aq\|$ over nonzero integer
$q$ with $\max_i |q_i|\le L$ for an integer $L\ge1$. These are the
normalized directions in a rectangular momentum sector with saturated
Euclidean extremality. For a uniform enhancement factor $Z$ the
unit ball condition is $Z\rho_L\ge1$.

Define $r_0=La_1$ and $r_j^2=r_{j-1}^2+a_{j+1}^2$ for
$1\le j\le k-1$. Put
$$
B_L=\left(1+\sum_{j=1}^{k-1}
       \frac{a_{j+1}^2}{(r_j+r_{j-1})^2}\right)^{-1/2}.
$$

**Theorem.** One has $\rho_L\ge B_L$ with equality **if and only if**
$$
L=1\qquad\text{or}\qquad r_{k-1}\le 2r_0+r_1.
$$
When equality holds a limiting support normal is proportional to
$(1,a_2/(r_1+r_0),\ldots,a_k/(r_{k-1}+r_{k-2}))$.
For an equal-radius lattice the condition holds in particular for
$k-1\le8L^2$.

## A lower bound from the corners of each grid cell

Reflect a target direction into the positive orthant. Choose a
coordinate where its preimage under $A$ is largest, scale that
preimage to have this coordinate $L$ and call this axis the first
axis temporarily. Write $x$ for $L$ times its scale. The target
is in the cone on a chain of $k$ grid points $q_0,\ldots,q_{k-1}$.
The first point has first coordinate $L$ and transverse coordinates
given by lower endpoints of unit intervals containing the scaled
point, using $L-1$ if a coordinate is $L$. Add one to the transverse
coordinates successively in decreasing order of fractional position
in these intervals. The differences of these fractions give the
convex weights, with endpoints one and zero appended to the list.

Write $b_1,\ldots,b_{k-1}$ for the transverse scales in this order,
$R_0=x$ and $R_j^2=x^2+\sum_{i\le j} b_i^2$. Compare with the same
chain starting on the axis, whose normalized vectors are $w_j$.
For $i<j$ write $Aq_j=Aq_i+D$. We have $D\cdot Aq_i\ge0$,
$\|Aq_i\|\ge R_i$ and $\|D\|^2=R_j^2-R_i^2$. Thus
$$
\frac{Aq_i\cdot Aq_j}{\|Aq_i\|\|Aq_j\|}
\ge\frac{\|Aq_i\|}{\sqrt{\|Aq_i\|^2+\|D\|^2}}
\ge\frac{R_i}{R_j}=w_i\cdot w_j.
$$
The first inequality follows by squaring, or by monotonicity in
$D\cdot Aq_i$. Hence the norm of any convex combination of the
normalized grid points is at least that for the same weights on
the axis chain. Some such combination lies on the target ray by
rescaling positive coefficients.

The axis chain lies in the plane with scalar product one against
$$
p=(1,b_1/(R_1+R_0),\ldots,b_{k-1}/(R_{k-1}+R_{k-2})).
$$
This follows by telescoping. Its minimum norm is $1/\|p\|$.
Indeed, the foot $p/\|p\|^2$ is in the relative interior of that
simplex. To express $p$ in the unnormalized chain basis, take
successive differences of the strictly decreasing list
$1/x,1/(R_1+R_0),\ldots,1/(R_{k-1}+R_{k-2}),0$.
All coefficients are positive.

## Worst choice of axis and order

The squared norm of $p$ minus one is the sum of
$(R_j-R_{j-1})/(R_j+R_{j-1})$. For fixed axis this sum is largest
with smaller transverse scales first. To compare adjacent steps
write $X,Y,Z$ for three successive radii. Their two contributions
are
$$
\tanh(\log(Y/X)/2)+\tanh(\log(Z/Y)/2).
$$
For fixed $X,Z$ this is symmetric about $\log Y=\log(XZ)/2$
and decreases strictly away from that point by concavity on positive
arguments. The two possible middle radii $Y,Y'$ satisfy
$Y^2Y'^2=X^2Z^2+b_j^2 b_{j+1}^2$. Hence the smaller middle radius
is strictly closer on this log scale when the steps differ.

Choosing the smallest scale for the first axis also maximizes the
sum. Exchange a larger first scale with a smaller transverse one,
retaining transverse order for this comparison. Before the exchanged
step all squared radii decrease by $L^2$ times the difference of
the squared scales. After that step they decrease by $L^2-1$
times this difference. The exchanged numerator $b_j^2$ in
$b_j^2/(R_j+R_{j-1})^2$ strictly increases. Thus the optimizing
choices are determined up to equal scales. This proves the bound.

## When the axis chain supports the full hull

Return to the given sorted order. For support by the displayed
normal it suffices to consider nonnegative charges. For fixed
transverse integer coordinates $z_i$, increasing the first momentum
to $x=r_0$ makes the inequality hardest, since
$\sqrt{x^2+u}-x$ decreases in $x$ for $u\ge0$.

Write $f(u)=\sqrt{x^2+u}-x$, $d_i=b_i^2$ and
$\delta_i=R_i-R_{i-1}$. For any subset $J$,
$\sum_{i\in J}\delta_i\le f(\sum_{i\in J}d_i)$ by decreasing
increments of $f$, with equality for prefixes. Put
$U_h=\sum_{z_i\ge h}d_i$, $F_h=f(U_h)$. Then
$$
\sum_i\delta_i z_i\le \sum_h F_h,\qquad
\sum_i d_i z_i^2=\sum_h(2h-1)U_h .
$$
On squaring the required support inequality it suffices to have
$F_i F_j\le U_j$ for all $i<j$, because
$2xF_h+F_h^2=U_h$. This always holds for $L=1$. Otherwise use
$F_i\le r_{k-1}-x$ and, for nonempty layers,
$U_j/F_j=2x+F_j\ge x+r_1$. This proves the stated sufficient test.

If the test fails and $L\ge2$, take transverse coordinates
$(2,1,\ldots,1)$. Both layers are prefixes, and the unique cross
term gives $F_1F_2>U_2$. Thus the proposed plane is violated.
To see strictness of the radius bound, suppose some unit direction
had support exactly $B_L$. The grid combination on that ray must
have norm exactly $B_L$. Equality in the comparisons requires an
optimizing axis and order and the relative interior foot, so all
weights are positive. The first-to-last pair comparison is strict
unless the chain starts on the axis. Therefore the direction is
the normal just tested up to signs and ties, which is impossible.
Compactness gives strict inequality.

## Mass rather than charge cutoff

Let $\rho(M)$ use all $0<\|Aq\|\le M$, with $q$ integral. For
fixed scales and dimension, set $B^2=\sum_{i=2}^k a_i^2$. Then
$$
1-\rho(M)=\frac{B^2}{8 M^2}+O_A(M^{-3}).
$$
Indeed the mass set lies in the box with $L=\lfloor M/a_1\rfloor$.
The sharp case of the theorem and expansion of $B_L$ give the
lower bound on the loss. Conversely, for a unit direction $u$ choose
$j$ maximizing $|u_j|/a_j$. Choose the largest $t\le M-B/2$ with
$t u_j/a_j$ integral. The step size is at most
$C=(\sum_i a_i^2)^{1/2}$ since $u$ has norm one. Round the other
coordinates of $tA^{-1}u$ to the nearest integers, obtaining a
momentum within $B/2$ of $tu$ and of norm at most $M$. For large
$M$ its angle to $u$ is acute with sine at most
$B/(2t)\le B/(2(M-B/2-C))$. Expanding the cosine gives the matching
upper bound.

[box.py](box.py) tests the sharpness criterion by integer arithmetic
on integer scales. With NumPy and SciPy it compares the formula
against explicit numerical facets for 200 boxes in ranks two to
four. There are 181 equalities and 19 strict cases. This numerical
cross-check is separate from the proof.
