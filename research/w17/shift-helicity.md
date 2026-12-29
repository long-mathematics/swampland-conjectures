# Exactly when the four-dimensional helicity trace cancels

**29 December 2026.** In the [geometric CHL spin calculation](shift-spin.md), use the two circles of the four-dimensional type IIA model with torus charges $-h,w/N,-a,b$ and $M=hw/N+ab>0$. Let $H=\gcd(h,N)$ and $W=\gcd(w,N)$. The result here concerns the signed **one-string** trace. In particular its zeros do not prove an absence of particles.

**Classification.** For $N=1$ the sixth helicity trace always vanishes on these states. For $2\le N\le8$ it vanishes exactly in the following cases.

| $N$ | Unordered $\{H,W\}$ | Level $M$ |
|---|---|---|
| 6 | $\{3,6\}$ | integer, $(v_2(M),v_3(M))=(0,0)$ or $(2,1)$ |
| 8 | $\{4,4\}$ | odd integer |

For nontrivial $N$ the sublattice with $h,w$ both divisible by $N$ always has a nonzero ordinary index at positive levels. More strongly [a parity insertion](#4-a-trace-that-separates-the-cancellations) gives an obstruction to complete long recombination at **every** zero in the table and in the parent, provided the symmetry acts in the vacuum. These are electric tests on four torus charges in a theory with additional gauge fields.

## 1. Reduction to a few local sums

Use $A,B$ from [equation (7)](shift-spin.md#3-a-positive-divisor-sum-and-the-nonvanishing-test). In our convention the trace, up to an overall normalization, is
$$
                         J=2 A\sigma_1(M)-2 B.                       \tag{1}
$$
For nonintegral $M$ we already know $B>0$ and the first term vanishes. Take $M$ integral from now on, so $N\mid hw$. Let $M_0$ denote its largest factor prime to $N$. For each $l\mid N$ with $l\mid w$, let $d=N/l$. The terms in $A\sigma_1(M)$ and $B$ each contain $X_l\sigma_1(M_0)$ times local products indexed by $p\mid N$. This is immediate for the first. For the second we describe how the unit average eliminates dependence on the prime-to-$N$ parts of the divisors.

Use
$$
 e=v_p(N),\ i=v_p(l),\ j=e-i,\quad
 \alpha=v_p(H),\quad\beta=v_p(W),\quad V=v_p(M).
$$
Then $\alpha+\beta\ge e$ and $i\le\beta$. Put $u_0=\min(\alpha,j)$ and $v_0=\min(\beta-i,j)$. With $s_p(t)=1+p+\cdots+p^t$ for $t\ge0$ and zero for $t<0$, the two local factors are
$$
 \begin{aligned}
       L_p&=\mathbf 1_{\alpha\ge j}\,s_p(V),\\
       R_p&=\frac{\displaystyle\sum_\rho p^\rho}
                    {\varphi(p^{j-\min(u_0,v_0)})},
 \quad
       \begin{cases}
           0\le \rho\le j+V,\\
           \min(\rho,j)=u_0,\\
           \min(j+V-\rho,j)=v_0 .
       \end{cases}
 \end{aligned}                                                       \tag{2}
$$
The summation constraints encode the valuations of $r,m$ with $rm=dM$ in the divisor sum. Indeed $\rho=v_p(r)$. After dividing out these valuations each of the two congruences for the averaging unit prescribes one residue modulo $p^{j-u_0}$ or $p^{j-v_0}$, with modulus one imposing no condition. If both are nontrivial they agree on the overlap. To see this, $u_0+v_0\ge j$, so the smaller modulus divides $p^{\lfloor j/2\rfloor}$. For the seven orders in question it is at most two, and all units agree there. Thus the proportion of possible units is exactly the reciprocal totient in (2). The Chinese remainder theorem now proves the product assertion, including independence from the unit parts. In total
$$
      \frac{J}{2\sigma_1(M_0)}=
         \sum_{l\mid\gcd(w,N)}X_l\left(\prod_{p\mid N}L_p-
                                                    \prod_{p\mid N} R_p\right).
                                                                        \tag{3}
$$
This small-modulus simplification is specific to the stated orders.

For instance, if $H=W=N$, the two terms for $l$ before taking out $\sigma_1(M_0)$ are $\sigma_1(M)$ and $d\sigma_1(M/d)$. Their difference sums the divisors of $M$ that are not divisible by $d$. It is positive for $d>1$. This gives the claimed sublattice immediately.

## 2. Prime and prime-power orders

For $N=p$ both orbit weights are $c=24/(p+1)$. Summing (2) over the allowed $i$ gives
$$
        \frac{J}{2c\sigma_1(M_0)}
        =\begin{cases}
           1 & H=W=p,\\
           -1/(p-1) & \{H,W\}=\{1,p\}.
          \end{cases}                                                 \tag{4}
$$
For verification, when both are full the local difference is $s_p(V)-p s_p(V-1)=1$ at $i=0$, and zero at $i=1$. When $\alpha=0,\beta=1$ the only difference is $-1/(p-1)$ at $i=0$. With $\alpha=1,\beta=0$ it is $s_p(V)-p^{V+1}/(p-1)$.

Here are the remaining prime powers, listing $J/\sigma_1(M_0)$ from (3). The rows are symmetric under interchanging $H,W$, as can also be checked by the finite substitutions in (2).

| $N$ | $\{H,W\}$ | $V=0$ | $V=1$ | $V\ge2$ |
|---|---|---:|---:|---:|
| 4 | 1, 4 | −8 | −8 | −8 |
| 4 | 2, 2 | −20 | −4 | −4 |
| 4 | 2, 4 | 4 | −12 | −12 |
| 4 | 4, 4 | 12 | 28 | 28 |
| 8 | 1, 8 | −4 | −4 | −4 |
| 8 | 2, 4 | −10 | −2 | −2 |
| 8 | 2, 8 | 2 | −6 | −6 |
| 8 | 4, 4 | 0 | −20 | −4 |
| 8 | 4, 8 | 4 | 8 | −8 |
| 8 | 8, 8 | 8 | 20 | 36 |

To obtain the unbounded column, for $V\ge2$ both truncated valuations strictly below $j$ are impossible in a term of $R_p$, since $j\le3$ and $j+V>2(j-1)$. For $u_0<j=v_0$ the only term has $\rho=u_0$. For $v_0<j=u_0$ one obtains $R_p=p^{V+1}/(p-1)$ and the difference with $L_p$ is constant. With $u_0=v_0=j$, $R_p=p^j s_p(V-j)$, so the difference is $s_p(j-1)$ already for $V\ge j-1$. These substitutions prove constancy throughout the column. The row with the zero uses $N=8$, $H=W=4$, $V=0$. For $l=1,2,4$ the respective differences $L_2-R_2$ are $0,1,-1$.

## 3. The mixed order

For $N=6$ all four $X_l=2$. Thus in (3) we can sum the local factors independently at 2 and 3. Put
$$
      T_p=(\mathbf 1_{p\mid h}+\mathbf 1_{p\mid w})s_p(v_p(M)),\qquad
      R'_p=\begin{cases}1 & p\mid h,\ p\mid w,\\-1/(p-1)&\text{otherwise}.\end{cases}
$$
Here $T_p$ is the local sum of $L_p$ and $R'_p$ is the local sum of the differences by (4). Then
$$
          J/(4\sigma_1(M_0))= R'_2 T_3 + R'_3 T_2-R'_2 R'_3 .         \tag{5}
$$
If both signs agree this is nonzero. If $R'_2=1$ and $R'_3=-1/2$, doubling the right side gives an odd number since $T_2$ is even. The last case requires exactly $\{H,W\}=\{3,6\}$ and gives zero precisely when
$$
                  3^{v_3(M)+1}-1=2^{v_2(M)+1}.
$$
For odd exponent on the left, reduction modulo four forces the right side to be two. For even exponent, the two factors $3^b-1,3^b+1$ for half exponent $b$ must be powers of two differing by two, hence two and four. These two solutions give exactly the pairs stated above.

With just the original circle excited this leaves only order 6 and the valuations
$$
             \{v_2(h),v_2(w)\}=\{0,3\},\qquad v_3(h)=v_3(w)=1 .
$$
Indeed $M=hw/6$ in this case and the order-eight entry would require $v_2(hw)=3$ while both valuations there are two. A minimal order-six example is $(h,w)=(3,24)$ at $M=12$. The four-dimensional index vanishes even though (8) of the spin calculation has coefficient 48 at $y^{12}$.

## 4. A trace that separates the cancellations

In the perturbative vacuum with vanishing Ramond–Ramond backgrounds use the left spacetime parity $L=(-1)^{F_L}$. It commutes with the right supersymmetries. The usual even number of left Ramond insertions is reviewed in [the parity test](parity.md). We require the geometric projection, including its lift, to commute with this symmetry. No extension of $L$ to a vacuum with a generic Ramond–Ramond expectation value is implied.

Insert $L$ in the signed helicity trace and take only two helicity derivatives. A long multiplet gives zero, because the eight real right generators then contribute four complex fermion creation operators and hence a zero of order four. With the right ground condition, four real right generators are broken and two derivatives suffice. This is an independent test at $M>0$, where the left generators are all broken. In the helicity partition function the insertion shifts the **left** helicity by a full rotation, equivalent to $x=y=-1$ on the excited side, with the right variables set to one after removing their zero. The internal right-ground trace remains an elliptic genus. The left zero-mode factor is now $D(-1)=-4$. Omitting a fixed nonzero normalization, (3) of the spin calculation gives the trace as
$$
  [q^M]\,G(q)\,U(q),\qquad
  G=\prod_{n\ge1}\left(\frac{1+q^n}{1-q^n}\right)^8,\qquad
  U=\frac1N\sum_s e^{-2\pi i hs/N} C(q,-1)F_{k,s}(q,-1).             \tag{6}
$$
In fact the switch of $x$ from one to minus one at $y=-1$ multiplies the oscillator factor by $G$. Equivalently one can insert the rotation in [Persson and Volpato, (5.7)](https://arxiv.org/pdf/1504.07260v3#page=32) before extracting the right zero. This latter calculation works directly for both circles.

For $N=1$ or a zero in the table we have $N\mid hw$. Thus $U$ has only integral powers. It has constant coefficient $U_0=A-8\mathbf 1_{N\mid h,\ N\mid w}$, using the two polar terms of the untwisted genus, trivial on the symplectic action. Twisted ground terms are independent of $y$ by (4) of the spin calculation. In particular $U_0$ is positive for the parent and all the listed zeros. For $m\ge1$ write $B(m)$ for (7) of the spin calculation at level $m$ with the same projection and twist. Then
$$
 \begin{aligned}
 U(q)
    &=U_0+8\sum_{m\ge1} B(m) q^m
       -8A\sum_{n,r\ge1}(-1)^r r q^{nr}\\
    &=U_0+8\sum_{m\ge1} B(m) q^m
       +8A\sum_{n\ge1}\frac{q^n}{(1+q^n)^2}.                        \tag{7}
 \end{aligned}
$$
All $B(m)$ are nonnegative. Every coefficient of $G$ is strictly positive, and $G/(1+q^n)^2$ has nonnegative coefficients for each $n$. Equations (6)–(7) prove strict positivity with this normalization. Thus even the zeros of the ordinary trace cannot undergo **complete finite recombination** preserving that parity and the supersymmetries.

Nothing in this comparison implies that an interacting threshold at fixed total charge is an isolated finite space of particles. In particular separated half-BPS constituents and a massless continuum are separate issues. The [arithmetic checks](checks/shift_helicity.py) verify the local factors, classification and parity traces. The [spin checks](checks/shift_spin.py) use the projected theta products directly.
