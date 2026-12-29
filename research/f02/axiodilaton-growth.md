# A secondary term for distinct axiodilaton values

Use [the first-charge theorem and (2)](axiodilaton.md), with
$\delta$ ranging over fundamental discriminant magnitudes,
$t_0=\delta/\gcd(3,\delta)$ and $\chi_\delta(p)=(-\delta/p)$.
Put
$$
 C_\tau=\sum_\delta\frac{h_\delta}{2w_1t_0^2}
              \prod_p(1-\chi_\delta(p)/p^2),\qquad
 \lambda_p=\begin{cases}3^{3/2}&p=3,\\1&p\ne3.\end{cases}
$$
Here $w_1$ is half the number of units in the maximal order
of the corresponding field. Define the positive product
$$
 A_\tau=\frac{\pi}{18}\prod_p
  \left(1-\frac1p+
    \frac{\lambda_p}{p}(1-p^{-1})(1-p^{-2})
      -\frac{p-1}{p^{7/2}}\right).
$$
Then for every $\epsilon>0$
$$
 T(X)=C_\tau X^2+A_\tau\zeta(1/2)X^{3/2}
                     +O_\epsilon(X^{19/13+\epsilon}).          \tag{1}
$$
The [certified calculation](period-mass.md) gives
$0.3649238228\le C_\tau\le0.3656884593$.
For a fixed field the leading coefficient is just its summand
in $C_\tau$, with error $O_\delta(X\log(2X))$ in the count by
[the fiber estimate](period-asymptotic.md#1-one-source-period).
The secondary term in (1) enters on summing over fields.

## 1. Separating the conductor

Let $S_1(y)=\sum_{1\le l\le y}l$. Expanding the product
in $\nu_1$ gives
$$
 T(X)=\sum_{\delta,r\ge1}\frac{h_\delta}{w_1}
          \mu(r)\chi_\delta(r) S_1(X/(rt_0))+O(1).
$$
Here $\delta$ is still restricted to fundamental magnitudes.
The correction from $w_g>1$ is bounded, since it involves only
$g=1$ for $\delta=3,4$. Put
$$
 V(U)=\sum_{rt_0\le U}\frac{h_\delta}{w_1}
                           \mu(r)\chi_\delta(r).
$$
We claim
$$
 V(U)=A_\tau U^{3/2}+O_\epsilon(U^{17/12+\epsilon})
                       \qquad(U\ge1).                          \tag{2}
$$
The total variation through $U$ is $O(U^{3/2})$ by
[the source bound](torus-asymptotic.md#1-the-secondary-term)
and $\sum r^{-3/2}<\infty$.

## 2. A discriminant sieve

Temporarily count all reduced forms of magnitude $D=4ac-h^2$,
including imprimitive forms. Write $H_D$ for this count.
For any function of $(a,h,c)$ periodic modulo $q$ and bounded
in absolute value by one, its sum over these forms through
$D\le Y$ for $Y\ge1$ is
$$
 \frac{\pi}{18}Y^{3/2}\cdot(\text{mean modulo }q)
                        +O(qY\log(2Y)).                        \tag{3}
$$
Use the [same volume calculation](torus-asymptotic.md#1-the-secondary-term).
At each $a,h$ average over $c$ at cost $O(q)$ by complete
blocks. The remaining length
$\max(0,(Y+h^2)/(4a)-a)$ is monotone on each half in $h$
and at most $O(Y/a)$ in the range of $a$. Averaging a bounded
periodic weight and replacing the sum by the integral therefore
cost $O(qY/a)$ by partial summation. The integrated length in
$h$ is decreasing in $a$ and $O(Y)$, giving the final cost
$O(qY)$. Endpoint conventions contribute $O(Y)$.

The indicator of a fundamental discriminant is
$$
 \sum_{\substack{d^2\mid D\\ D/d^2\equiv0,3\bmod4}}\mu(d).
$$
In fact for $D=\delta b^2$ the permitted $d$ are precisely
the divisors of $b$. Fundamental discriminants force primitivity
of the form. We can discard the terms $d>Z$ with total absolute
cost $O_\epsilon(Y^{3/2} Z^{-1+\epsilon})$ for $D\le Y$.
To see this, for any discriminant magnitude $D'$ use
$$
 H_{d^2 D'}\le H_{D'}\sum_{v\mid d}\sigma_1(v).
$$
Indeed $H_{\delta b^2}=\sum_{u\mid b}h_{\delta u^2}$ by
removing the content. Every divisor of $db$ factors as
$uv$ with $u\mid b,v\mid d$, and the extension fiber of
ratio $v$ is at most $\sigma_1(v)$. Sum the displayed
inequality through $D'\le Y/d^2$ using (3) and
$\sum_{v\mid d}\sigma_1(v)\ll_\epsilon d^{1+\epsilon}$.

In $V(U)$ replace $1/w_1$ by one at cost $O(U)$.
Truncate first at $r\le R$ and then $d\le Z$. The errors
are $O_\epsilon(U^{3/2}(R^{-1/2}+Z^{-1+\epsilon}))$ by the
source bound and this sieve. Apply (3) with period $24rd^2$
to the product of the divisibility condition, the character
$(-D/r)$ and the indicator of $3\mid D$ or its complement,
with $Y=3U/r$ or $U/r$ respectively. The total discrepancy
is $O(URZ^3\log(2U))$. The mean of the divisibility condition
alone is $O_\epsilon(d^{-2+\epsilon})$, by the same
$H_{d^2D'}$ estimate divided by the volume in (3), taking
$Y$ to infinity at fixed $d$. Thus the main series extends
absolutely to all $r,d$ with the same tail estimates.
Taking $R=U^{1/6}, Z=U^{1/12}$ gives (2) once we evaluate
the product of the means.

## 3. Local means and the final sum

By the Chinese remainder theorem the factor at $p$ is the mean
of the local fundamental-discriminant indicator times
$1-\chi_\delta(p)/p^{3/2}$, with an additional weight
$3^{3/2}$ if $p=3$ divides $D$. For odd $p$ there are
$p^2$ triples with $D=0\bmod p$. All except the zero triple
are nonsingular, so the density at valuation one is
$(1-p^{-2})(1-p^{-1})/p$. The density at valuation zero
is $1-1/p$. The mean of the character is $(p-1)/p^2$ since
the discriminant is uniform as $c$ varies for $a\ne0\bmod p$,
and otherwise the nonzero $h$ give character one.
At two an odd $h$ has probability $1/2$ and gives mean
character $1/2$ conditionally, by whether $ac$ is even.
For even $h=2z$ require $ac-z^2\equiv1,2\bmod4$. This occurs
with conditional probability $3/8$ by counting $a,c\bmod4$
for either parity of $z$. These give the stated factor
also at two. The [local checks](axiodilaton.py) exhaust these
three means at $p=2,3,5,7$. The product converges absolutely and is positive.

Finally subtract the quadratic term from $S_1$, putting
$E(y)=S_1(y)-y^2/2$. Its quadratic part sums to $C_\tau X^2$.
In the remaining integral against $dV(u)$, replace the measure
by $d(A_\tau u^{3/2})$. Up through $U=X^{12/13}$ use
$E(y)=O(y)$ and the total variation estimate, at cost
$O(X\sqrt U)$. On a dyadic interval $[W,2W]$ above $U$
the supremum and variation of $E(X/u)$ are $O((X/W)^2)$.
Using (2) and partial summation costs in total
$O_\epsilon(X^2 U^{-7/12+\epsilon})$. The integral itself
uses
$$
 s\int_0^\infty E(y)y^{-s-1}\,dy=\zeta(s-1)
 \qquad(1<\operatorname{Re}s<2)
$$
at $s=3/2$, by subtracting the quadratic part on $[1,\infty)$
and analytically continuing as in the row count.
This proves (1).
