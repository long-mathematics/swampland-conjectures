# Mixed shifted flux and the noninvariant character blocks

Let $G$ be a shifted primitive Hodge flux on the smooth sextic with
$Q(G,G)\le435/2$. The [invariant tests](periods.md) give only
a short list for $AG$ at the three non-Fermat candidates. The
argument below deletes row 11 entirely and reduces the list at
row 12. It is a necessary test, independent of the new Hodge
comparison hypotheses.

## 1. Integral character coordinates

Keep the notation of the [Pham calculation](periods.md).
Let $D=\mu_6^6/\mu_6$, $J=\ker(\prod:D\to\mu_6)$ and
$T=u_0$. The $J$-characters are represented by exponents $k_i$
modulo 6 with sum zero modulo 6, modulo simultaneous translation.
Choose a representative with $k_0=0$, and write
$\chi(u_i u_0^{-1})=\zeta^{k_i}$. Let

$$
 e_{\chi,j}=\frac1{1296}\sum_{g\in J}
     \overline{\chi(g)}\,gT^j e.
$$

The labels refer to the Fermat marking. The group $J$ acts on the
whole family, while $T$ is used to define flat labels at Fermat.
In each character, $T$ there has distinct eigenvalues
$\zeta^b$ with $b+k_i\ne0$ modulo 6 for every $i$, by the
residue description. If their number is $d$, the first $d$
vectors $e_{\chi,j}$ form a basis. Indeed the whole orbit spans
by Pham's theorem, and the monic polynomial in $T$ with these
roots reduces higher powers. Its coefficients are in
$\mathbb Z[\zeta]$, or in $\mathbb Z$ for a real character.

For $\chi\ne1$, the projection $G_\chi$ is the projection of an
element of $L$ since $G\in F+L$ and $F$ is invariant. It follows
that the coefficients $y_j$ of $G_\chi$ in the displayed basis
are Eisenstein integers, and ordinary integers for an order-two
character. This uses generation of $L$ by the full diagonal
orbit of $e$, and the fact that a projected translate is a root
of unity times one of the displayed vectors. No independent
integral splitting of the character spaces is assumed.

From the [Pham intersection polynomial](../f24/lattice.md),

$$
 1296 Q(e_{\chi,i},\bar e_{\chi,j})
   =[t^{j-i}]\prod_{h=0}^5(1-\zeta^{k_h}t)
             \quad\bmod(t^6-1).
$$

Indeed specialize the group ring by $u_h\mapsto\zeta^{k_h}t$,
which records the power of $T$ and weights the $J$ component.
One averaging factor cancels by invariance of the pairing.

## 2. Small-order characters

Only order three is needed for the congruence in §4. We include
order two to record additional restrictions on possible lifts.
The types up to coordinate permutation and translation are as
follows. The phase column is used in the period formula below.

| Order | $k$ | Residue exponents $\alpha$ | $d$ | Phase | Gram polynomial after changing phase |
|---:|---|---|---:|---:|---|
| 2 | $000033$ | $111144$ | 4 | 1 | $(1-t)^4(1+t)^2$ |
| 3 | $000222$ | $111333$ | 4 | 2 | $(1-t+t^2)^3$ |
| 3 | $000024$ | $111135$ | 3 | 1 | $(1-t)^4(1+t+t^2)$ |
| 3 | $002244$ | all grades middle | 3 | — | $(1-t^3)^2$ |

These follow by enumerating multiplicities of $0,3$ or
$0,2,4$ subject to the sum constraint. The last row has
only type $(2,2)$. All other rows have an exponent list of
sum 12 giving a form in $F^3$ by residues. Permuting coordinates
is allowed because the equation and the marking paths respect
the permutations. The assertions about coefficients refer to
the indicated representatives, with coordinates relabelled if
needed.

For the first three rows let

$$
 P_j=\zeta^{j\,\mathrm{phase}}P_\alpha(\zeta^j m).
$$

We now reduce the necessary conditions to real integer vectors $x$
such that $\sum P_j x_j=0$. For order two take $x=y$.
In the third row the conjugate character swaps the last two
entries of $\alpha$ and has the same period list because (1)
of [the period calculation](periods.md) is symmetric in the
gamma factors. Use $y=x+\zeta x'$ with $x,x'$ integral.
The equations on $y$ and $\bar y$ imply the real integer test
for both $x,x'$.

For the second row the conjugate swaps triples. Its raw
periods have leading factors $\zeta^{3j}$ in place of
$\zeta^j$. Set $y_j=\zeta^j(x_j+\zeta x'_j)$.
The two tests again have the same period list, now with phase 2,
and force the real integer test separately on $x,x'$.
In the Gram matrix the change replaces $t$ by $\zeta^{-1}t$,
giving the real polynomial shown. Let $D_\chi$ denote the
$d\times d$ matrix from the resulting polynomial, with coefficients
read cyclically as above, **without** division by 1296.

In a real character $1296Q(G_\chi,G_\chi)=x^tD_\chi x$.
In a complex pair the Hermitian norm of one component times
1296 equals

$$
 x^tD_\chi x+(x')^tD_\chi x'+x^tD_\chi x'.
$$

The real period kernel is positive definite for $D_\chi$,
as verified in §3. Completing the square bounds each real
quadratic form separately by $4/3$ times this expression.
Different real characters and real sums of conjugate pairs are
orthogonal; they are primitive Hodge classes. Positivity and the
budget therefore give $x^tD_\chi x<10^6$ for every tested
vector, including $x'$.

## 3. Integer tests with verified inequalities

[blocks.py](blocks.py) uses the [Taylor recurrence](periods.md)
at 896 bits with truncation at 260. Write $H$ for the two-row
real period matrix (real and imaginary parts). All leading
principal minors of $D_\chi+10^9 H^tH$ are certified positive.
The inverse diagonal, multiplied by $10^6$, has entries below
$10^{12}$. The quadratic Cauchy inequality then bounds every
coordinate by $10^6$ in absolute value for a vector with $Hx=0$
in the budget range. This proves the positivity just used.

For each entry choose an integer within one of $10^{30}H_{ij}$,
checking the inequality with balls, and call the resulting
matrix $R$. Use the integer row lattice with basis
$A=[I\mid R^t]$. The squared length of $x^t A$ is below
$(d+2d^2)10^{12}$. Use LLL only to propose a unimodular
change $B=UA$ and check $\det U=\pm1$ and the matrix equality
exactly. If $x^t A=z^t B$ then

$$
 z_i^2\le \|x^t A\|^2 [(BB^t)^{-1}]_{ii}.
$$

Every coefficient whose upper bound is below one vanishes.
The following are the only remaining possible directions for
each real integer vector. Each displayed vector denotes its
integer multiples, including zero.

| Row | Order 2 | Order 3, rank 4 | Order 3, rank 3 with level two |
|---|---|---|---|
| 11 | 0 | 0 | 0 |
| 12 | $(5,4,1,2)$ | 0 | 0 |
| 13 | 0 | $(2,4,3,1)$ | $(21,19,21)$ |

The squared norms in the integer matrices are 42, 14 and 344,
respectively. The real period kernel is larger than the set
of integral directions surviving these tests. No assertion of
exact vanishing for a listed vector is made.

## 4. A divisibility obstruction

Average $G$ over the order-16 subgroup $J[2]$. This retains
exactly the invariant part and the order-three characters.
In rows 11 and 12 only the last, pure middle type of §2 can occur
among the latter. Its Fermat eigenvalues for $T$ satisfy $T^3=-1$,
since the shifts avoiding $0,2,4$ are odd. The same is true for
every translate or permutation representing this type, using an
even simultaneous shift to keep $k_0=0$.

Therefore the order-three part pairs to zero with
$T^j e+T^{j+3}e$. On the other hand $G$ pairs integrally with
every primitive integral cycle, by the quantization shift along
the hyperplane square. The average pairs in
$\frac1{16}\mathbb Z$, hence

$$
 1296 Q(AG,T^j e+T^{j+3}e)\in81\mathbb Z .
$$

For $AG=k b(p)/2$ the six pairings $1296Q(AG,T^j e)$ are
$k$ times

* row 11 — $(432,-1440,2592,-2592,1440,-432)$,
* row 12 — $(63,-270,567,-630,378,-108)$.

The first sum at $j=0$ in row 11 is $-2160k$ and the sum at
$j=1$ in row 12 is $108k$. Each forces $3\mid k$. The budget
allows only $|k|=1$ in row 11, eliminating it. Row 12 is
restricted to $|k|=3,9,15$. Row 13 has other possible character
components and this last argument does not apply there.

**Boundary.** A congruence on averaged pairings need not be
sufficient for an integral lift. The full [paired cosets](../f24/lattice.md)
and the noninvariant charge still matter. This computation alone
neither supplies the possible new Hodge classes nor constructs
a mixed flux.
