# Enclosing the distinct-pair and multiplicity constants

Keep the notation of the [exact spectrum](period-pairs.md)
and [asymptotic formulas (4) and (9)](period-asymptotic.md).
The following bounds are outward rounded.

| Quantity | Lower | Upper |
|---|---:|---:|
| $C_1$ for distinct pairs | 0.5207334979 | 0.5209194954 |
| $C_1/C_F$ | 0.7247733873 | 0.7250362584 |
| $H_*$ for the upper multiplicity tail | 0.2796893753 | 0.2802739777 |
| $2H_*/C_1$ for variance divided by $\log X$ in the limit | 1.0738295564 | 1.0764584139 |

The [distinct axiodilaton constant](axiodilaton-growth.md)
$C_\tau$ lies in $[0.3649238228,0.3656884593]$.

## 1. A uniform ideal bound

For real $s>1$ let $R_e(s)$ be the sum of the inverse $s$-th
powers of the indices of primitive invertible integral ideals in
$O_e$. Primitive means contained in no $pO_e$. For the primitive
reduced forms of magnitude $E=\delta e^2$ we have
$$
 R_e(s)=\frac1{2w_e}\sum_Q\sum_{\gcd(x,y)=1}Q(x,y)^{-s}.
$$
Indeed for an ideal $I$ with norm form $Q$, a nonzero vector
$\alpha\in I$ gives the integral ideal $\alpha I^{-1}$,
primitive exactly when the vector is primitive. Its index is
$Q(\alpha)$, and precisely the $2w_e$ unit multiples give
the same ideal. All ideals in this inverse class arise this
way. This uses the [lattice correspondence](period-pairs.md#1-the-order-of-the-congruence-lattice).

There is a product over primes by local principality and the
Chinese remainder theorem. Specifying the local ideals at
finitely many primes, with full order elsewhere, amounts to
specifying submodules modulo suitable prime powers. The resulting
ideal is invertible since its product with its inverse is the
whole order locally at every prime. At $p$ write $T=p^{-s}$,
$i=v_p(e)$ and $R^{(i)}$ for the local factor. Then
$$
 R^{(0)}=\frac{1+T}{1-\chi(p)T},\qquad
 R^{(i)}=1-T^2+c_i T^2R^{(i-1)},\quad
 c_1=p-\chi(p),\quad c_i=p\quad(i\ge2).                         \tag{1}
$$
The first formula follows by counting ideals of the maximal
order at a split, inert or ramified prime and removing multiples
of $p$ by the factor $1-T^2$. To check the recurrence, first
allow such multiples. For $i\ge1$ the nonunits of the local
order are precisely $p$ times the order with exponent $i-1$.
Each regular generator there, up to units of that larger order,
gives $c_i$ classes up to units of the smaller one. This index
of unit groups follows from the same residue algebra count as
in the [class fiber calculation](period-pairs.md#3-counting-target-classes).
Multiplying the generator by $p$ multiplies the absolute norm
by $p^2$. Thus the unrestricted factor is one plus $c_i T^2$
times the preceding unrestricted factor. Multiplying by $1-T^2$
proves (1). Regular means that the generator is nonzero in
each field factor, as required for finite index.

Since $pT\le1$, (1) implies $R^{(i)}\le1+T$ for $i\ge1$,
first by substitution for $i=1$ and then by induction.
In particular $R_e(s)\le\zeta(s)^2/\zeta(2s)$. Keeping the
vectors $\pm(1,0)$ and using $w_e\le3$, $a\le\sqrt{E/3}$
gives
$$
 \sum_Q a^{-2}\ll1,\qquad\sum_Q a^{-1}\ll\log^2(2E).
$$
For the second bound take $s=1+1/\log(2E)$.

We need the combination
$$
 G_f(s)=\sum_{m\mid f}\frac{\varphi(m)}{m}m^{-s}R_{f/m}(s).
$$
At $i=v_p(f)$ its local factor is
$$
 S_i=R^{(i)}+(1-1/p)\sum_{j=1}^i T^j R^{(i-j)} .
$$
For $i\ge1$, majorize the term at $j=i$ by
$T^i(1+T)/(1-T)$ and the others by $T^j(1+T)$, including
$j=0$. Thus $G_f(s)\le\zeta(s)^2/\zeta(2s)$ as well.
At $s=2$ we get $S_1=1+T$ directly and
$S_i=1-T^2+T S_{i-1}$ for $i\ge2$, since $pT^2=T/p$.
The factors of $K_f$ cancel the denominator of $S_0$,
so exactly
$$
 \frac{K_f}2 G_f(2)=\frac{\zeta(2)}{2\zeta(4)}
                       =b_*=\frac{15}{2\pi^2}.                 \tag{2}
$$

## 2. Bounding the distant sources

The two terms $\pm(1,0)$ for each $Q$ in (2) give precisely
$c_{q,1}$. Every other primitive vector has $y\ne0$, whence
$Q(x,y)\ge\max(a,E/(4a))\ge\sqrt E/2$ by completing the
square. Thus $mQ(x,y)\ge\sqrt{D_M}/2$. Compare the remainder
at $s=2$ to the whole sum at $s=4/3$, using $K_f/2\le b_*$.
This gives
$$
 0\le b_*-c_{q,1}\le \Delta_q,\qquad
 \Delta_q=b_*\frac{\zeta(4/3)^2}{\zeta(8/3)}
                  \left(\frac4{D_M}\right)^{1/3}.              \tag{3}
$$
For $H_q/\pi^2$, use $w_b\ge1$ and replace $(ma)^{-2}$ in
the shortest-vector sum by $1/D_M$. Since $ma\le\sqrt{D_M/3}$,
comparison with $G_f(4/3)$ now gives
$$
 0\le H_q/\pi^2\le
 b_*\frac{\zeta(4/3)^2}{\zeta(8/3)}
       \frac{(D_M/3)^{2/3}}{D_M}
    =36^{-1/3}\Delta_q<\Delta_q/3.
$$

Use $T_0=10^6$. For $t>T_0$, substitute $T_0/3$ for $D_M$
in (3), giving a common upper bound below $0.18$.
The code sums the first 27 terms for both zeta factors with
rational cube root bounds and adds the integral from 27 to
infinity, equal to one, for the upper bound on $\zeta(4/3)$.
The remaining weight
$$
 W=\sum_{t>T_0} t^{-2}
   =12 C_R/\pi^2-\sum_{t\le T_0} t^{-2}
$$
lies in $[0.0009953446,0.0010001578]$. Here and below the
sums include every source class with that $t$. We use the
[earlier enclosure for $C_R$](torus-asymptotic.md#3-computing-the-leading-constants).

## 3. Finite computation

Run from the repository root with a C++17 compiler supporting
signed 128-bit integers, and standard Python with assertions.

~~~sh
g++ -O3 -std=c++17 -Wall -Wextra research/f02/period_mass.cpp -o /tmp/period_mass
python3 research/f02/period_mass.py /tmp/period_mass
~~~

The [finite sum](period_mass.cpp) enumerates primitive reduced
forms through $3T_0$ by $a,|h|,c$. A second sign counts exactly
when $0<|h|<a<c$. For each magnitude $E$ it collects the class
number $h_E$ and $\sum_Q a^{-2}$. There are 332,433,714 source
forms after the condition on $t$. Sieving square factors with
discriminant quotient recovers the conductors. The character
for $K_f$ is computed from $-D_M$, which gives zero at excluded
primes and agrees with $\chi$ at the others.

Include all 1,754 primes through $P=15000$. All products and
sums use integers with fixed scale $10^{15}$. Each truncated
reciprocal square loses less than one scaled unit, so adding
$h_E$ bounds the loss. Each prime update to the product has
error less than one scaled unit and propagation factor at most
$\prod_p(1+p^{-2})<2$. Thus adding and subtracting twice the
number of primes encloses the scaled product. All other divisions
for the bounds round outwards. The code checks positive
intermediate bounds, in particular $h_D<10^4$, inner scaled
sums below $10^{17}$ and product below $2\cdot10^{15}$. The
final numerators fit signed 128-bit integers. A second run with
undefined-behavior sanitization produced the same finite sums.

The finite run returns the following scaled lower and upper
endpoints, before bounding omitted primes.

| Sum | Lower integer | Upper integer |
|---|---:|---:|
| $\sum t^{-2}$ | 1570480609922459 | 1570480610755666 |
| $\sum c_{q,1}t^{-2}$ | 520156182250609 | 520156183087507 |
| $\sum H_q/(\pi^2 t^2)$ | 28338637445248 | 28338638278781 |
| $C_\tau$ restricted to $t_0\le T_0$ | 364926126480809 | 364926126939115 |

Both the missing product and its inverse are bounded above by
$$
 \frac{\pi^2}{6}\prod_{p\le P}(1-p^{-2})<1.0000064 .
$$
The [rational driver](period_mass.py) applies this bound to
the three sums involving Euler products. The additional sum for
$C_\tau$ keeps only the terms with $b=1$ and factor
$K_1/(2w_1)$. Its tail is between zero and $b_*W$ by positivity
and the upper bound for $K_1/2$. The driver includes the other
tails from §2 and propagates
the enclosures to the ratios in the first table. It also
compares the finite calculation at $T_0=1000$, $P=61$ with a
separate exact rational sum using the Python form enumeration.
These are reproducible computer-assisted enclosures. Independent
review of the proof and implementation is pending.
