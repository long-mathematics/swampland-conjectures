# Counting zero-superpotential vacua in the one-modulus cubic approximation

**F01 and F02 research theorem, pending independent review.**
We study the precise polynomial system in
[Kobayashi, Kori, Miyamoto, Nishida and Otsuka, §4](https://arxiv.org/html/2612.36249v1#S4).
Use their unit intersection normalization, integer fluxes and
positive charge $N=N_{\rm flux}$. Our $U,\tau$ are their $u,s$.
We identify $\tau$ by its modular group and $U$ by translations
by six. We impose $\operatorname{Im}U\ge1$, with no upper cut,
and use $-3\le\operatorname{Re}U<3$. This counts solutions in
the specified strip. We make no claim of a full geometric duality
group or of persistence under corrections to the cubic periods.

At $W=0$ the following four counts through $N\le Y$ are exact.

| $Y$ | Spatial periods | Flux orbits | Period pairs | Axiodilatons |
|---:|---:|---:|---:|---:|
| 10 | 31 | 129 | 81 | 38 |
| 100 | 899 | 17,592 | 9,880 | 3,646 |
| 500 | 10,602 | 472,876 | 269,306 | 93,232 |
| 2,000 | 86,505 | 7,875,976 | 4,503,774 | 1,507,859 |

The first count grows as $Y^{3/2}$ and the other three as
$Y^2$, with constants specified below. The first charge of
an axiodilaton need only be computed over sources whose allowed
row lattice has multiplier order of conductor at most 24.
The reduction is uniform in the quadratic field and the target.

See also [exact charge support and least coupling at $W=0$](../f09/cubic-zero.md)
and [least coupling without fixing $W$](../f09/cubic-extrema.md).

## 1. Integral parametrization

For a tuple $L=(a,b,c,d)$ write
$L(T)=a-3bT+3cT^2-dT^3$. Set
$$
 F=(6e_0,-2e,m,-m_0),\qquad H=(-6e'_0,2e',-m',m'_0).
$$
The flux lattice for either tuple is
$6\mathbb Z\oplus2\mathbb Z\oplus\mathbb Z\oplus\mathbb Z$.
In the notation of (4.2), (4.3) and (4.15) of the source,
$$
 6W=F(U)-\tau H(U),\qquad
 6N=F_0 H_3-F_3 H_0+3(F_2 H_1-F_1 H_2).
$$
Translations of $U$ by six act by integral substitution on
this lattice with inverse also integral. The axiodilaton
group changes the oriented basis $(F,H)$. Both operations
preserve the charge.

Positive charge implies linear independence. At a critical
zero $F,H$ share the nonreal root $U$ and its conjugate,
so their gcd has degree exactly two. Write the primitive
quadratic as $q=[A,B,C]$, $A>0$, $D=4AC-B^2>0$, with
$U=(-B+i\sqrt D)/(2A)$. By Gauss's lemma both cubics are
$(jT+k)q(T)$ with integral rows. For either row we require
$$
 Bj+Ak\equiv0\pmod3,\qquad
 Cj+Bk\equiv Ck\equiv0\pmod6 .
$$
In the complex realization $(j,k)\mapsto jU+k$, the lattice
of rows is $M=r\langle U,d\rangle$. The two local rules
determine $r,d$ by multiplication of their columns.

| Condition | Factor in $r$ | Factor in $d$ |
|---|---:|---:|
| $C$ odd | 2 | 1 |
| $C$ even and $B$ odd | 1 | 2 |
| $B,C$ even | 1 | 1 |
| $3\nmid\gcd(B,C)$ | 3 | 1 |
| $3\mid\gcd(B,C)$ | 1 | 3 |

Indeed modulo two only $Cj+Bk,Ck$ occur. Modulo three,
if $C$ is a unit then both entries vanish. If $C=0$ and
$B$ is a unit then again both vanish. Otherwise $A$ is a
unit and $k$ alone must vanish. The Chinese remainder theorem
gives the table.

For the two rows of $F,H$ in that order let $\Delta$ be
their determinant. Direct substitution gives
$$
 \tau=F'(U)/H'(U),\quad N=D\Delta/18,\quad
 I=r^2 d,\quad t=DI/18,\quad N=tn .
$$
Here $\tau$ is the ratio of the two row values at $U$ and
$n=\Delta/I$ is the index of their span in $M$. In particular
$t$ is integral by using a basis of $M$. Conversely every
oriented sublattice gives such a solution, and each is isolated
since the mixed derivative is $-H'(U)/6\ne0$ and the pure
$\tau$ derivative of order two vanishes. The Hessian is
invertible, also for the real linearization of the covariant
equations at this critical zero.

The strip gives $-6A<B\le6A$ and $D\ge4A^2$. We have
$3\le I\le36$ and $D\le6Y$, so the enumeration is finite.
At a fixed $q$ the number of flux orbits is exactly
$S(Y/t)=\sum_{n\le Y/t}\sigma_1(n)$. The translation subgroup
has trivial point stabilizers. The [period-pair formula](period-pairs.md#2-one-norm-form-gives-all-charges)
applies with this $M,t$, retaining the row multiplicity since
there is no further quotient.

Write $D=\delta b^2$ with $-\delta$ fundamental, and let
$O_j=\mathbb Z+jO_K$ in $K=\mathbb Q(\sqrt{-\delta})$.
The primitive equation of $U/d$ is obtained from $q(dT)$.
Its content has factor two exactly when $2\mid d$, since
then $B$ is odd and $C$ even. It has a factor three exactly
when $3\mid d$, to exponent two when $9\mid C$ and one
otherwise. In that case $3\nmid A$, $3\mid B$ and
$9\mid C$ is equivalent to $9\mid D$. Hence $M$ has
multiplier conductor
$$
 f=\begin{cases}b/3&3\mid d,\ 3\mid b,\\ b&\text{otherwise}.\end{cases}
$$

## 2. First charge of a given axiodilaton

Let $J$ have the target shape with conductor $g$. For a
source in its field put $e=\gcd(f,g)$ and let $a_q(J_e)$
be the first coefficient of the primitive reduced norm form
of $(O_e M)(O_e J)^{-1}$. Then the first charge is
$$
 N_0(J)=g\min_q\frac{tf}{e^2}a_q(J_e),\qquad
 \frac{\delta g}{6}\le N_0(J)\le4\delta g.                     \tag{1}
$$
Indeed the formula follows from the lattice index calculation.
Each candidate is at least $\delta g f/6$ since
$t\ge D/6\ge\delta f^2/6$ and $e\le f$.

For the upper bound scale $J$ so $O_KJ=\Lambda=\langle V,1\rangle$
for a reduced fundamental period $V$ of equation $[a,h,c]$.
Then $[\Lambda:J]=g$. Choose $U=2V$, in the strip and of
height at least $\sqrt3$. Its primitive quadratic comes from
$[a,2h,4c]$ by dividing by the content $l\in\{1,2,4\}$.
Thus $D=4\delta/l^2$, and $[\Lambda:\langle U,1\rangle]=2$.
When $l=1,2$ the constant coefficient is even, so
$6\Lambda=\langle3U,6\rangle\subset M$ by the two local
rules. When $l=4$, $12\Lambda\subset M$ always. Using the
sublattice $kJ\subset M$ for $k=6$ or 12 respectively gives
charge $D k^2g/36\le4\delta g$. This proves (1).

In particular every minimizing source has $f\le24$. Put
$L=\operatorname{lcm}(1,\ldots,24)$, $s=\gcd(g,L)$ and
$J_s=O_s J$. Then
$$
 N_0(J)=(g/s)N_0(J_s).                                         \tag{2}
$$
Both minima can be restricted to $f\le24$. There
$\gcd(f,g)=\gcd(f,s)$, so all terms of the minima after
division by the target conductor are identical. For each
$J_s$ one can use the finite bounds in §1 at $Y=4\delta s$.
In particular a finite table per field handles all target
conductors. The table need not be practical to store in full.

In the run through 2,000, the least $f$ among minimizing
sources for each target was one for 912,650 targets, two
for 595,005, four for 156 and five for 48. Restricting to
maximal orders alone would lose some first occurrences.

## 3. Asymptotic counts

The number of spatial periods is
$$
 a_0Y^{3/2}+O(Y\log(2Y)),\qquad
 a_0=\frac{18^{3/2}}{\zeta(3)}
  \frac{1+2/2^{3/2}+4/4^{3/2}}7
  \frac{1/3^{3/2}+12/9^{3/2}}{13}.
$$
For $D\le Z$ the real volume in the strip with height at
least one is
$\int_0^{\sqrt Z/2}12A(Z-4A^2)/(4A)\,dA=Z^{3/2}$.
Counting $C$ and then $B$ in fixed residue classes modulo
six costs $O(Z)$ for the full sum since the length of the
$C$ interval is independent of $B$. Summing the decreasing
length after integration in $B$ also costs $O(Z)$.
Exclude triples vanishing at two or three. Dividing out
common factors prime to six by Möbius inversion preserves
the conditions of the local table and gives total primitive
density $1/\zeta(3)$, with error $O(Z\log(2Z))$ sufficient
here. Conditional on primitivity the local indices at two
are $1,2,4$ with frequencies $1,2,4$ out of seven, and at
three are $3,9$ with frequencies one and twelve out of
thirteen. Using $Z=18Y/I$ gives $a_0$.

For flux orbits and period pairs the counts are respectively
$$
 \begin{aligned}
 &\frac{\pi^2}{12}\sum_q t^{-2}\,Y^2
   +B_0 Y^{3/2}+O(Y^{4/3}\log(2Y)),\\
 &\sum_q c_{q,1}t^{-2}\,Y^2
   +\frac{B_0}{\zeta(3)}Y^{3/2}
   +O(Y^{4/3}\log^3(2Y)),\\
 & B_0=a_0\zeta(3/2)\zeta(1/2).
 \end{aligned}                                                  \tag{3}
$$
Use [the row calculation](torus-asymptotic.md#1-the-secondary-term)
with the source estimate just proved, and
[the multiplicity proof](period-asymptotic.md) with these
$t,f$, and the source group order **set to one** in the
representation quotient and the rank threshold. Target units
are unchanged. For clarity, the two uniform estimates needed
in that proof still hold. First $\delta f^2\ge D/9\ge t/18$,
so beyond $t>(72Y^2)^{1/3}$ only rational dilations give
coincidences. Second, at most six strip representatives occur
per modular class of magnitude $D$, by reducing the real part
while keeping height at least one. The only circular edge in
this range is the point $i$. Thus the same class fiber bound
gives $\sum_{q:t\le Z}H(f)\ll Z^{3/2}$ for the divisor weight
of that proof.

For the number of distinct axiodilatons we get
$$
 T_{\rm cub}(Y)=C_{\rm cub}Y^2+O(Y^{3/2}),
 \qquad
 C_{\rm cub}=\sum_\delta\sum_{s\mid L}
  \frac{K_L\varphi(L/s)}{2(L/s)w_s}
       \sum_{[J_s]\in\operatorname{Pic}(O_s)}N_0(J_s)^{-2}.
                                                                    \tag{4}
$$
Here $K_L=\prod_{p\nmid L}(1-\chi_\delta(p)/p^2)$ and $w_s$
is half the number of units. By (2), for each listed class
sum the extension sizes $\nu_s(k)$ over $k\le Y/N_0(J_s)$
coprime to $L/s$. Applying [the fiber estimate](period-asymptotic.md#1-one-source-period)
gives the stated main term. To sum the errors, keep $L$
fixed and group $\delta$ dyadically around $Z$. There are
$O_L(Z^{3/2})$ classes by the source bound for all reduced
forms and the extension formula. Also $N_0(J_s)$ is between
$\delta/6$ and $4L\delta$. The error for $Z\le 6Y$ is
$O_L(Y\sqrt Z\log(2+Y/Z))$ per shell, using the same estimate
also for upper bounds below one. The omitted main term for
$Z>6Y$ is $O_L(Y^2/\sqrt Z)$ per shell. Both sum to
$O_L(Y^{3/2})$. The implicit constant from this proof can
be large.

## 4. Field percentages and checks

For the field $\mathbb Q(\sqrt{-m})$ at charge at most 2,000,
each percentage below agrees with the Calabi–Yau charge column
of [Table 5](https://arxiv.org/html/2612.36249v1#S4.T5) when
rounded as there. The upper limit on the vertical axis of
Figure 9(a) is not imposed on the table. With an additional
cut $\operatorname{Im}U\le3$ we instead get 1,383,224
distinct axiodilatons and a different distribution. The
[orientifold column](axiodilaton.md) uses another integral
lattice and charge conversion.

| $m$ | Distinct $\tau$ | Percent |
|---:|---:|---:|
| 1 | 273,150 | 18.1 |
| 2 | 117,735 | 7.8 |
| 3 | 533,915 | 35.4 |
| 5 | 22,323 | 1.5 |
| 6 | 148,024 | 9.8 |
| 7 | 35,500 | 2.4 |
| 11 | 12,520 | 0.8 |
| 15 | 92,741 | 6.2 |
| 21 | 14,854 | 1.0 |
| 23 | 6,710 | 0.4 |
| 30 | 12,672 | 0.8 |
| 39 | 30,360 | 2.0 |
| 51 | 6,983 | 0.5 |
| 87 | 9,688 | 0.6 |

Run the [Python checks](cubic_periods.py) with assertions.

~~~sh
python3 research/f02/cubic_periods.py --plot
~~~

The script checks the congruences on all residue classes,
enumerates every triangular basis, reduces the resulting
quadratic forms, tests (1) and (2) on every observed target,
and compares the counts per field to the extension-fiber sum.
To extend a target lattice of conductor $g$ to $g/p$, arrange
$p\nmid a$ for its primitive equation $[a,b,c]$ by inversion
if needed. This works since $p^2\mid4ac-b^2$ and the form is
primitive. Choose $k$ with $p\mid b+2ak$ and $p^2\mid q(k)$.
For odd $p$ the first congruence implies the second. At two
take $k=c\bmod2$, using $ac-(b/2)^2\equiv0,3\bmod4$.
The root $(\tau-k)/p$ gives the desired superlattice by
index and multiplier order. Iteration gives $J_s$. The
fourteen percentage checks use integer inequalities.
