# Growth and multiplicities of distinct period pairs

Use the [symmetric model and exact spectrum](period-pairs.md).
For each pair occurring up to $X$ let $L_X$ be the number of
full flux orbits over it, across all charges through $X$.
Thus $\sum L_X=F(X)$. Let $P_j(X)$ count pairs with $L_X\ge j$,
so $P=P_1$. We obtain for every fixed integer $j\ge1$
$$
 P_j(X)=C_jX^2+\frac{B}{j^3\zeta(3)}X^{3/2}
                    +O_j(X^{4/3}\log^3(2X)),                   \tag{1}
$$
where $B=\pi(9+12\sqrt3)\zeta(3/2)\zeta(1/2)/(234\zeta(3))$
is the secondary coefficient of the [row-lattice count](torus-asymptotic.md).
The constants satisfy
$$
 \sum_{j\ge1} C_j=C_F,\qquad j^2 C_j\longrightarrow H_*>0,
 \qquad \sum L_X^2=2H_*X^2\log X+O(X^2).                       \tag{2}
$$
In particular the limiting distribution has finite mean
$C_F/C_1$ and infinite second moment. For a pair chosen uniformly
at cutoff $X$ the variance is $(2H_*/C_1)\log X+O(1)$.
See the [rigorous numerical bounds](period-mass.md).

## 1. One source period

As in [the exact formula](period-pairs.md#2-one-norm-form-gives-all-charges)
write $D=\delta b^2$, $f=b/\gcd(b,3)$, $D_M=\delta f^2$,
$t=D/\gcd(D,3)$ and $Y=X/t$. Throughout, $m=f/e$ and $Q$
runs through primitive reduced forms of magnitude $E=\delta e^2$.
Put
$$
 K_f=\prod_{p\nmid f}(1-\chi(p)/p^2),\qquad
 H(f)=\sum_{m\mid f}d(m)/m ,
$$
where $d$ counts positive divisors. For $T\ge1$ the class
fiber sizes of (3) in the exact formula satisfy
$$
 \sum_{\substack{k\le T\\(k,m)=1}}\nu_e(k)
     =\frac{K_f\varphi(m)}{2mw_e}T^2
                  +O(d(m)T\log(2T)).                           \tag{3}
$$
Indeed $w_{ek}=1$ except possibly at $e=k=1$, changing the
sum by $O(1)$. With this replacement the sum times $w_e$ is
$$
 \sum_{\substack{r\le T\\(r,em)=1}}\mu(r)\chi(r)
          \sum_{\substack{l\le T/r\\(l,m)=1}}l .
$$
Inclusion and exclusion give the inner sum as
$\varphi(m)(T/r)^2/(2m)+O(d(m)T/r)$. Extending the main
series to infinity costs $O(T)$. If $0<T<1$ the error
from using the same main term is $O(T)$.

Write $A_s(Q)$ for the $s$-th positive value of $Q$ on
vectors modulo simultaneous sign, with repetitions. Include
nonprimitive vectors. For the target over $Q,k$ the condition
$L_X\ge j$ is
$$
 k\le Y/(m A_{j w_b}(Q))
$$
except possibly for $w_{ek}>1$, by (2) of the exact formula.
That exception concerns at most one target per source, since
there is just one class of magnitude three or four.
Define
$$
 c_{q,j}=\frac{K_f}{2}\sum_{e\mid f}\frac{\varphi(m)}{m^3 w_e}
                   \sum_Q A_{j w_b}(Q)^{-2},\qquad
 C_j=\sum_q c_{q,j}/t^2.                                       \tag{4}
$$
For $j=1$, $A_{w_b}=a$ for $Q=[a,h,c]$. This also holds
when $w_b>1$, since in that case $b=f=e=1$ and the shortest
vectors include a full unit orbit.

The [ideal sum bound](period-mass.md#1-a-uniform-ideal-bound)
gives $\sum_Q a^{-2}\ll1$ and $\sum_Q a^{-1}\ll\log^2(2E)$.
Also $A_s\gg sa$, since $Q(x,y)\ge a(x^2+y^2)/2$.
Hence the sum over $q$ in (4) converges by
$\#\{q:t\le T\}\ll T^{3/2}$ from
[the source count](torus-asymptotic.md#1-the-secondary-term).
Summing (3) yields the number over $q$ for $Y\ge1$,
$$
 P_{q,j}(Y)=c_{q,j}Y^2+O(Y\log(2Y)\log^2(2D)H(f)).             \tag{5}
$$
We will also use $\sum_{q:t\le T}H(f)\ll T^{3/2}$. For
$m\mid f$ we have $D=m^2 D'$ with $D'\le3T/m^2$ another
discriminant magnitude. The class fiber formula bounds the
number of classes of magnitude $D$ by $\sigma_1(m)$ times
the number of magnitude $D'$. Apply the source bound to $D'$
and use convergence of $\sum_m d(m)\sigma_1(m)/m^4$.

## 2. Recovering the secondary term

Let $\Psi(Y)$ count sublattices of index at most $Y$ in
$\mathbb Z^2$ that lie in no $p\mathbb Z^2$. Removing
common scalar factors gives
$$
 \Psi(Y)=\sum_{l\ge1}\mu(l)S(Y/l^2)
       =b_*Y^2+O(Y\log(2Y)),\qquad
 b_*=\frac{\pi^2}{12\zeta(4)}=\frac{15}{2\pi^2},                 \tag{6}
$$
for $Y\ge1$, using $S(V)=\sum_{n\le V}\sigma_1(n)$ and its
elementary estimate from the row count.

Suppose $Y\ge1$ and $D_M>4Y^2$. Then
$$
 P_{q,j}(Y)=\Psi(Y/j^2).
$$
Indeed let $zL_1=L_2$ for two sublattices of $M$ of indices
$n_i\le Y$. Since $n_1M\subset L_1$, we have
$n_1 z\in O_f$, of norm $n_1n_2\le Y^2$. Every nonreal
element of this order has norm at least $D_M/4$. Thus $z$
is rational. Each shape therefore has a unique primitive
sublattice, by dividing out the gcd of the coordinates of
a basis. Its multiples of positive integral scale $l$ have
index $l^2$ times the primitive index, and all give distinct
flux orbits. The source has no extra stabilizer in this range.

Compare (5) and (6) at $Y=\sqrt{D_M}/3$. Since $D_M$ is
comparable to $t$, this gives
$$
 |c_{q,j}-b_*/j^4|\ll_j t^{-1/2}\log^3(2D)H(f).               \tag{7}
$$
The finitely many small $D$ are included by enlarging the
constant. Set $T=(12X^2)^{1/3}$. For $t>T$ the two counts
agree exactly, by $D_M\ge t/3$, also when $Y<1$ since then
both vanish. For $t\le T$ subtract (6) at $Y/j^2$ from (5),
with the usual $O_j(Y\log(2Y))$ bound still valid if $Y/j^2<1$
and $Y\ge1$. The summed errors are
$O_j(X\sqrt T\log^3(2X))$ by the averaged bound on $H(f)$.
Extending the sum of the main differences to all $q$ costs
$O_j(X^2T^{-1}\log^3(2T))$ by (7) and dyadic summation.
Finally
$$
 \sum_q\Psi(X/(tj^2))=\sum_{l\ge1}\mu(l)R(X/(lj)^2).
$$
Insert the two-term expansion of $R$. Extending the main
series past $\sqrt X/j$ costs $O_j(X^{1/2})$, and the errors
sum absolutely to $O_j(X^{4/3}\log(2X))$. Its quadratic term
is $b_* X^2\sum_q t^{-2}/j^4$, which cancels the corresponding
subtraction. This proves (1).

## 3. The tail of the distribution

Since $\nu_e(k)\le\sigma_1(k)$ and the actual rank threshold
in the list of values is at least $j$, we have the uniform bound
$$
 P_{q,j}(Y)\ll\sum_{e\mid f}\sum_Q
                 \big(Y/(mja)\big)^2\ll Y^2/j^2 .
$$
Thus summing $P_j$ and taking limits proves $\sum_j C_j=C_F$.
For $V\ge a$ put
$$
 N_Q(V)=\tfrac12\#\{(x,y)\in\mathbb Z^2:0<Q(x,y)\le V\}
       =\frac{\pi V}{\sqrt E}+O(\sqrt{V/a}).                    \tag{8}
$$
In fact the ellipse has horizontal slice length
$\sqrt{4aV-Ey^2}/a$ at height $y$. The number of nonempty
integer rows is $O(1+\sqrt{aV/E})=O(\sqrt{V/a})$.
Rounding the endpoints and integrating the monotone lengths
on both halves, of maximum $2\sqrt{V/a}$, prove (8).

For fixed $Q$, (8) gives $A_s(Q)/s\to\sqrt E/\pi$. Domination
by a constant times $(ma)^{-2}$ in the inner sums of (4)
therefore yields
$$
 H_*=\sum_q\frac{H_q}{t^2},\qquad
 H_q=\frac{K_f}{2}\sum_{e\mid f}
          \frac{\varphi(m)}{m^3 w_e}\sum_Q\frac{\pi^2}{w_b^2 E},
 \qquad j^2 C_j\longrightarrow H_* .                           \tag{9}
$$
In fact $P_j(X)\sim H_*X^2/j^2$ whenever $j\to\infty$ and
$X/j\to\infty$. For fixed $q,e,Q$ the upper bound on $k$
then tends to infinity, so apply (3) to that term, with the
single possible exceptional target negligible. The same
uniform bound above permits summation.

## 4. A second moment at finite cutoff

We prove the error claimed in (2) directly, since pointwise
convergence in $j$ alone does not suffice. Fix $q$ and $Y\ge1$.
For each $e,Q$ put $Z=Y/(ma)$. Sum for $k\le Z$ prime to $m$,
with weight $\nu_e(k)$. The square to sum is
$N_Q(Y/(mk))^2/w_b^2$ except for at most one target whose
correction costs $O(Y^2)$ over the source. By (8) the cost
of replacing the square by $\pi^2 Y^2/(m^2 k^2 w_b^2 E)$ is
$O((Z/k)^{3/2})$ per target, since $E\ge3a^2$.
Its sum is $O(Z^2)$ using $\sum_{k\le Z}\nu_e(k)k^{-3/2}
\ll\sqrt Z$ for $Z\ge1$. This costs $O(Y^2)$ over $e,Q$.

Partial summation of (3) now gives
$$
 \sum_{\substack{k\le Z\\(k,m)=1}}\nu_e(k)/k^2
    =\frac{K_f\varphi(m)}{m w_e}\max(0,\log Z)+O(d(m)).
$$
We can use $\log Y$ in place of $\max(0,\log Z)$ at cost
at most $\log(ma)\ll\log(2D)$ in that factor, since
$ma\le\sqrt{D_M/3}$. Using $\sum_Q E^{-1}\ll1$ and
$\sum_m d(m)/m^2<\infty$, the second moment sum over $q$'s
targets is
$$
 2 H_q Y^2\log Y+O(Y^2\log(2D)).
$$
The $H_q$ are uniformly bounded and
$\sum_q t^{-2}\log(2D)<\infty$. Thus replacing $\log Y$ by
$\log X$, including the omitted sources $t>X$ in the leading
coefficient, and summing the errors together cost $O(X^2)$.
This proves (2).
