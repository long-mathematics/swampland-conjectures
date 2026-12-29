# Exact charges and coupling at zero superpotential in the cubic model

**F01 research theorem, pending independent review.** Throughout
use [the one-modulus cubic approximation](../f02/cubic-periods.md)
of [Kobayashi et al., §4](https://arxiv.org/html/2612.36249v1#S4).
The height cut is $h=\operatorname{Im}U\ge1$. Write
$y=\operatorname{Im}\tau$ so that the string coupling is $1/y$.
All charges below are their $N=N_{\rm flux}$, without division.

* Exactly the positive even charges and the odd charges with a
  prime factor congruent to five or seven modulo eight occur.
* At an even charge the greatest possible $y$ is $\sqrt3 N/2$.
  At an allowed odd charge it is $N\max_{p\mid N} R(p)$,
  taking only primes $p\equiv5,7\bmod8$ and using the finite
  formula below. For all such primes above 1,728 the rule is
  simply $R(p)=1/(4\sqrt{3p})$ or $1/(4\sqrt p)$ respectively.
* For every integer $c\ge1$ the least charge with both heights
  at least $c$ is $2c^2$.

[Without the additional equation $W=0$](cubic-extrema.md),
every positive charge occurs and the coupling has a different
asymptotic order.

## 1. The spatial period

Use the primitive quadratic $[A,B,C]$, magnitude $D$, row
lattice $M=r\langle U,d\rangle$ and charge $N=tn$ of
[the integral parametrization](../f02/cubic-periods.md#1-integral-parametrization).
Here $t=Dr^2d/18$. The following table is exhaustive.

| Type of $t$ | Maximum $D$ | One choice of $[A,B,C]$ attaining it |
|---|---:|---|
| $0\bmod4$ | $6t$ | $[1,0,3t/2]$ |
| $2\bmod4$ | $6t$ | $[1,6,3t/2+9]$ |
| $5\bmod8$ | $3t$ | $[1,3,3(t+3)/4]$ |
| $7\bmod8$ | $t$ | $[1,1,(t+1)/4]$ |

Indeed, the index $r^2 d$ is at least three. If $C$ is odd
the index is divisible by four and $t$ is even. If $B,C$
are even then $4\mid D$ and again $t$ is even. Otherwise
for $t$ odd we must have $B$ odd, $C$ even, $D\equiv7\bmod8$.
Then either $(r,d)=(1,6)$ and $D=3t$, or $(r,d)=(3,2)$
and $D=t$. All four constructions satisfy the strip, the
height cut, and the required local conditions. This proves
the table. In particular $t\ge2$. Every multiple of a
listed $t$ occurs, and residues one and three form a subgroup
of the odd units modulo eight. This proves the support claim.
It also gives the exact maximum of $h^2$ at charge $N$ by
taking the largest displayed $D/4$ among listed divisors of $N$.

## 2. The axiodilaton

For any lattice of shape $z$ in the upper half-plane the
reduced height is the area divided by the squared shortest
length. A shortest vector extends to a basis. Retaining this
vector and multiplying the other by $n$ gives an index-$n$
sublattice with height $n$ times the original reduced height.
No index-$n$ sublattice can do better by inclusion. Thus the
maximum $y/N$ at $q$ is the reduced height of $M$ divided
by $t$. Since its discriminant magnitude is at most $D$,
$$
 \frac yN\le\frac{\sqrt D}{2t}\le\frac{\sqrt6}{2\sqrt t}
                                      \le\frac{\sqrt3}{2}.
$$
The second line of the table at $t=2$ gives
$U=-3+i\sqrt3$ and $M=\langle U,3\rangle$ of reduced height
$\sqrt3$. This proves the even case.

For any odd $t$ in the table take its $D,r,d$ as above.
For a given $q$ put
$$
 v(q,d)=\min_{(j,k)\ne(0,0)}
         (Cj^2-Bdjk+Ad^2 k^2)
         =\min_{(j,k)\ne(0,0)} A|jU+dk|^2 .
$$
Then the best ratio at source charge $t$ is
$$
 R(t)=\frac{9}{r^2\sqrt D\,v_t},\qquad
 v_t=\min_q v(q,d).                                             \tag{1}
$$
This follows from the area $r^2 d h$ and the factor $r^2/A$
in squared lengths. In (1) take $1\le A\le\sqrt D/2$,
$-6A<B\le6A$, $C=(D+B^2)/(4A)$ integral with
$\gcd(A,B,C)=1$ and the specified $r,d$.
The construction at $A=1$ gives $v_t\le d^2$. With $j\ne0$
we have $A|jU+dk|^2\ge D j^2/(4A)\ge\sqrt D/2$. With $j=0$
we have $A d^2 k^2\ge d^2$. Hence $v_t=d^2$ for
$D\ge4d^4$, in particular for $t>1728$. Substitution gives
the two simple ratios stated above.

It suffices to take primes in (1). For composite $t>1728$
choose a prime divisor $p\equiv5,7\bmod8$. Then $t\ge3p$
and $R(t)\le1/(4\sqrt t)\le 1/(4\sqrt{3p})\le R(p)$.
For the remaining odd $t$ the [finite check](cubic_zero.py)
evaluates (1) and proves $R(t)^2\le\max_{p\mid t} R(p)^2$
over the allowed primes by rational comparisons. For each
form it suffices to use $j=0$ or
$1\le j\le\sqrt{4A^2d^2/D}$ and the two nearest choices
on either side of $Bj/(2Ad)$. This proves the odd case.

## 3. Simultaneous threshold

For any denominator row in the period ratio,
$|jU+dk|^2\ge\min(h^2,d^2)$ when $(j,k)\ne(0,0)$.
Consequently
$$
 N\ge \frac29 A^2r^2 h y\min(h^2,d^2).
$$
Since $rd\ge3$, at $h,y\ge c\ge3$ the lower bound is
$2c^2$. For even $c$ take $U=ic$, for odd $c$ take
$U=-1+ic$. Either choice has $A=1$, $B,C$ even, $rd=3$.
The sublattice $rd\langle U,1\rangle$ has height $c$
and charge $2c^2$. This also works at one and two.
The bound $t\ge2$ suffices at one. For two the only source
charges below eight with $h\ge2$ come from $t=4$ at
$[1,0,6]$ or $t=6$ at $[1,6,18]$, by the strip and local
rules. Both force $n=1$ and give reduced heights $\sqrt6/2$
and one respectively.

Run the [arithmetic checks](cubic_zero.py) from the repository
root with standard Python.

~~~sh
python3 research/f09/cubic_zero.py
~~~

In addition to the prime comparison the script compares the
shortest-length calculation with binary reduction for all
sources through 2,000, checks the maximum at every charge up
to that bound, and enumerates triangular bases through 100.
