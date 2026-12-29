# Asymptotics and simultaneous height cuts on the symmetric torus

Use the [finite orbit calculation](torus.md), including
the definitions of $R,F,q,D,t_q,w_q$ and $X$.
The scale here is $x=Q^0/192$ with $x\le X$.

## 1. The secondary term

Let $A(T)$ count the primitive reduced forms with $t_q\le T$.
Then
$$
 A(T)=a T^{3/2}+O(T\log(2T)),\qquad
 a=\frac{\pi}{18\zeta(3)}\frac{9+12\sqrt3}{13}
 \qquad(T\ge1).                                                 \tag{1}
$$
To see this, first count all forms, including imprimitive
ones, with $D\le T$. The volume in $(A,B,C)$ of
$|B|\le A\le C$, $4AC-B^2\le T$, $A>0$ is
$$
 \int_{-1}^1\int_0^{\sqrt{T/(4-r^2)}}
 \frac{T-(4-r^2)A^2}{4}\,dA\,dr=\frac{\pi}{18}T^{3/2},
$$
using $B=Ar$. In any fixed residue class modulo three
the main term is $1/27$ of this, with error $O(T\log(2T))$.
Indeed for integral $A\le\sqrt{T/3}$, counting $C$ in
the progression costs $O(1)$ per $B$. Summing the allowed
length $\max(0,(T+B^2)/(4A)-A)$ over the progression in
$B$ costs $O(T/A)$ beyond its integral divided by three,
by monotonicity on each half. The integral in $B$ is
decreasing in $A$ by the displayed expression, giving a
final $O(T)$ error. Edge conventions fit these estimates.

Modulo three there are nine triples with $AC=B^2$,
including zero. Of the 26 nonzero triples eight therefore
have $3\mid D$. Sieve common divisors prime to three by
Möbius inversion, replacing $T$ by $T/d^2$ for divisor $d$.
The tail of the main sum past $\sqrt{T/3}$ is $O(\sqrt T)$
and the errors sum to $O(T\log(2T))$. The resulting primitive
density is $1/\zeta(3)$ with fractions $4/13,9/13$ for
divisibility and nondivisibility by three. The former
allows $D\le3T$, proving (1). Weighting primitive forms
by $1/w_q$ changes the summatory expression by $O(1)$.

Put $b=\pi^2/12$, $S(u)=\sum_{n\le u}\sigma_1(n)$,
$E(u)=S(u)-bu^2$. Summing $\sum_{k\le u}\sum_{j\le u/k}j$
gives $E(u)=O(u\log(2u))$ for $u\ge1$.
For weights $p_q=1$ or $1/w_q$ we obtain
$$
 \sum_q p_q S(X/t_q)=
 b X^2\sum_q p_q t_q^{-2}
 +a\zeta(3/2)\zeta(1/2) X^{3/2}
 +O(X^{4/3}\log(2X)).                                           \tag{2}
$$
The ideal corrections in the full orbit formula cost only
$O(X)$. This gives both [two-term expansions](torus.md#asymptotic-results).

Here are details of the error in (2). Subtract the first
term and consider $E(X/t)$ against the counting measure.
Replace that measure by $d(a t^{3/2})$. Up to $T=X^{2/3}$
both the sum and the comparison integral have magnitude
$O(X\sqrt T\log(2X))$ by dyadic summation, also integrating
the bound down to zero. Above $T$ use (1) on the counting
discrepancy. On $V<t\le2V$ the supremum and total variation
of $E(X/t)$ are $O((X/V)^2)$, by monotonicity of each of
the two terms separately. Thus the error there is
$O(X^2\log(2V)/V)$ by partial summation, including endpoints.
Summing gives the asserted order. The integral evaluates by
$$
 s\int_0^\infty E(u)u^{-s-1}\,du=\zeta(s)\zeta(s-1),
 \qquad 1<\operatorname{Re}s<2 .
$$
Indeed above one subtract the leading term from the ordinary
Dirichlet series integral, initially for real part greater
than two. Its correction $sb/(s-2)$ equals the integral
from zero to one on the indicated strip. Set $s=3/2$
after substituting $u=X/t$.

## 2. Counting points high in both domains

For $c\ge2$ write $F_c(X)$ for the reduced count with
$\operatorname{Im}U,\operatorname{Im}\tau\ge c$. On this
set $w_q=1$. We claim the uniform estimate
$$
 F_c(X)=C(c)X^2+O(X^{3/2}\log(2X)),\qquad
 C(c)=\frac{\pi}{4c}\sum_{\operatorname{Im}U\ge c}t_q^{-2}.       \tag{3}
$$

Fix $q$ in the sum and scale the complex row lattice $M_q$
to a lattice $\Lambda$ of area one. Write $h=\operatorname{Im}U$,
$Y=X/t_q$, and $\lambda$ for the shortest length in $\Lambda$.
The index of $M_q$ in $\mathbb Z U+\mathbb Z$ is at most
nine, and the latter lattice has shortest length one.
Thus $1/\lambda\le3\sqrt h$. The reduced imaginary part
of a sublattice $L$ of index $n$ is $n$ divided by its
squared shortest length. This follows by completing a
shortest vector to a basis and translating the real part
to the usual interval. A cut greater than one makes the
shortest vector unique up to sign.

For each nonzero vector $v=k v_0\in\Lambda$ with $v_0$
primitive and $k>0$, complete $v_0$ to an oriented basis
$(v_0,u)$. A sublattice having $v$ as primitive shortest
vector has a second generator $a v_0+d u$, with $d>0$
and $0\le a<k$. The two conditions are exactly
$$
 c|v|^2\le kd\le Y .
$$
Conversely they ensure all vectors independent of $v$
have greater length by perpendicular projection. Counting
$d$ with the $k$ choices of $a$ gives
$Y-c|v|^2+O(k)$ if $|v|^2\le Y/c$, zero otherwise.
We sum over both signs and divide by two.

For exact finite counts the [script](torus_counts.py) uses
this sum directly and cross-checks by enumerating triangular
bases and applying binary reduction. Indeed for $v$ coming
from $jU+s\in M_q$, write $I=[\mathbb Z^2:M_q]$ and
$R=A s^2-Bjs+Cj^2$. Its normalized squared length is
$2R/(I\sqrt D)$. To compute $k$ take $\gcd(j,s)$, dividing
this by three if the corresponding primitive integer row
fails the two congruences. The ellipse can be scanned using
$4AR=(2As-Bj)^2+D j^2$. At $X=1000$ the two methods give
$52389,3957,548$ at cuts $2,5,10$ respectively.

For $Y\ge1$ this yields
$$
 \frac{\pi}{4c}Y^2+O(Y^{3/2}\sqrt h).                            \tag{4}
$$
If $Y<h$, the trivial estimate $S(Y)=O(Y^2)$ suffices.
Otherwise the number of nonzero vectors of length at
most $r$ is $\pi r^2+O(1+r/\lambda)$. To prove this, slice
parallel to a shortest vector. The lines are separated by
$1/\lambda$. Rounding along them costs $O(1+r\lambda)$,
and integrating the chord lengths costs $O(r/\lambda)$
by monotonicity on each side. Here $\lambda$ is absolutely
bounded above by reduction. Up to $\sqrt{Y/c}$ there are
therefore $O(Y)$ vectors since $Y\ge h$.
Each $k\le\sqrt Y/\lambda$, so the rounding errors fit (4).
Integrating the disk count against the weight
$Y-cr^2$ gives the main term in (4) after division by two,
with error $O(Y+Y^{3/2}/(\lambda\sqrt c))$.

Finally, for $D$ in $[T,2T)$ we have
$\sum_q\sqrt h=O(T^{3/2})$. Indeed $A\ll\sqrt T$ and
$h\ll\sqrt T/A$. For each $A$ there are $O(A)$ choices of
$B$ and $O(T/A)$ of $C$. Sum the resulting bound over $A$.
Thus the errors in (4) cost $O(X^{3/2})$ per dyadic shell.
The omitted main terms with $t_q>X$ cost $O(X^{3/2})$ by
(1). This proves (3), including uniformity in the cut.

## 3. Computing the leading constants

The [integer enclosure script](torus_bounds.py) uses the
following formulas. Include imprimitive forms for this
calculation. Put $\chi_q=1$ for $3\mid D$, zero otherwise.
For these forms extend $w_q$ by the period, including on
multiples of the two elliptic forms. On either the whole
domain or the indicated height cut we have
$$
 \sum_{\rm primitive}\frac{1}{w_q t_q^2}
   =\frac{9}{10\zeta(4)}
        \sum_{\rm all}\frac{1+9\chi_q}{w_q D^2}.                 \tag{5}
$$
In fact summing the multiples of one primitive form gives
weight $10\zeta(4)$ when $3\mid D$ and
$(1+9/81)\zeta(4)$ otherwise, times its original $1/(w_qD^2)$.
This proves (5) since $\gcd(3,D)^2=1+8\chi_q$.
Consequently the right-hand sum without its prefactor is
to be multiplied by $27/(4\pi^2)$ for $C_F$ and by
$81/(4c\pi^3)$ for $C(c)$. Add $b(2/3+1/32)$ to $C_F$
to get $C_R$ from the two elliptic periods.

For the right-hand sum take $-A<B\le A$. When uncut, start
at $C=A$ and count that endpoint with weight $1/2$ except
when $B=A$, where its weight is $1/3$. Indeed opposite signs
at $C=A$ represent one class, $B=0$ has order two and $B=A$
has order three. For the height cut start instead at the
ceiling of $Ac^2+B^2/(4A)$, with no correction.

The inner series for fixed $A,B$ consists of a progression
with step $4A$ and the extra multiples of three with weight
nine. For a progression $d+je$, first sum up to $d/e\ge16$
by shifting the initial point. At the shifted point use
$$
 P(z)=z^{-1}+\tfrac12 z^{-2}+\tfrac16 z^{-3}-\tfrac1{30}z^{-5},
 \qquad P(z)<\sum_{j\ge0}(z+j)^{-2}<P(z)+\tfrac1{42}z^{-7}
$$
with $z=d/e$, and multiply by $e^{-2}$. The inequalities
follow by telescoping. After removing $z^{-2}$, the
differences of the two bounding functions at $z,z+1$ have
numerators $-(5z^2+5z+1)$ and
$63z^4+126z^3+98z^2+35z+5$ over positive denominators.
The script rounds terms outwards in units of $10^{-20}$.

## 4. The tail in the leading coefficient

Write $L=A$ in the full problem or $L=Ac^2+B^2/(4A)$
on the cut. For each $B$ compare the sum of
$f(C)=(4AC-B^2)^{-2}$ with its integral from $L$ to infinity.
With the weight $1+9\chi_q$, the comparison is to the
integral times four if $3\nmid A$, and times
$1+9[3\mid B]$ otherwise. The error is at most $10 f(L)$.
This follows from the upper and lower integral bounds for
decreasing functions on each progression, also allowing
partial weight on an endpoint at $L$.

On the cut the integral is $1/(16c^2 A^3)$. The average
multiplier over the $2A$ consecutive $B$'s is four in either
case. Hence the total at $A$ is
$$
 \frac1{2c^2 A^2}+E_A,\qquad
 |E_A|\le\frac5{4c^4 A^3}.
$$
The error past $H$ is at most $5/(8c^4 H^2)$.
Summing from the beginning gives the additional law
$$
 C(c)=\frac{27}{16\pi c^3}+O(c^{-5}).
$$

Without a cut the integral is $A^{-3}g(B/A)$ with
$g(r)=1/(4(4-r^2))$. The total variation of $g$ on
$[-1,1]$ is $1/24$. Replacing the sum of $4g$ by its
integral times $A$ costs at most $4/24$. For $3\mid A$
the extra weights relative to four have partial sums
bounded by six and sum to zero. This costs at most $6/24$.
The integral of $4g$ is $(\log 3)/2$. Including the
progression error $20/(9 A^3)$ gives a total at $A$ of
$$
 \frac{\log 3}{2 A^2}+E_A,\qquad |E_A|\le3 A^{-3}.
$$
Thus the error past $H$ is at most $3/(2H^2)$.
The script uses the positive series for
$\operatorname{arctanh}(1/2)=(\log 3)/2$ and Machin's
arctangent identity for $\pi$, with geometric and alternating
remainder bounds respectively.
