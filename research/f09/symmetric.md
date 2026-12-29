# Sharp bounds on the symmetric vanishing-superpotential locus

**F01 and F09 research theorem, pending independent review.**
We prove the numerical bounds in [Betzler and Plauschinn,
(4.13)–(4.14) and footnote 2](https://arxiv.org/pdf/1905.08823v1#page=37)
for the isotropic setting [(4.2)–(4.7)](https://arxiv.org/pdf/1905.08823v1#page=31).
All three maxima, including the refined residue dependence,
are attained at every admissible charge. The [simultaneous
threshold](threshold.md) explains the onsets in their Figure 10.
For [independently varying tori and arbitrary fluxes](zero.md)
there are additional charges.

Use $U$ in the upper half-plane in this note, so $U=-U_i$
in the convention of [the coupling calculation](coupling.md).
Take $\tau=S$. Divide **each** of the eight flux entries
of (4.2) by eight to pass to our unrestricted integer normalization.
Their $Q^0$ is $64N$ with $N$ the charge used here.
In particular this conversion uses the convention of the
specified equations of Betzler and Plauschinn. Other orbifold
normalizations must be treated separately.

Set $x=Q^0/192=N/3$. Then $x$ runs over all positive integers,
and with $\tau_2=\operatorname{Im}\tau$, $U_2=\operatorname{Im}U$
the exact separate maxima at fixed $x$ are
$$
 \boxed{\max\tau_2=\tfrac{\sqrt3}2 x,\qquad
        \max(\tau_2 U_2)=\tfrac34 x,\qquad
        \max U_2^2=C(x)x .}                                      \tag{1}
$$

| $x$ | $0,1\bmod4$ | $2\bmod8$ | $3,7\bmod8$ | $6\bmod8$ |
|---|---:|---:|---:|---:|
| $C(x)$ | $3/4$ | $3/8$ | $1/4$ | $1/8$ |

The [orbit count](../f02/torus.md) and [asymptotics](../f02/torus-asymptotic.md)
use the same parametrization, with particular care at the
two elliptic periods.

## 1. The primitive quadratic

We use the classical common-factor parametrization, as in
[DeWolfe, Giryavets, Kachru and Taylor, (4.41)–(4.46)](https://arxiv.org/pdf/hep-th/0411061v2#page=45)
and [Betzler and Plauschinn, Appendix A](https://arxiv.org/pdf/1905.08823v1#page=51).
Write $W=P(U)-\tau R(U)$ on the diagonal. After division by
eight as above, $P,R$ are integral of degree at most three,
with the linear and quadratic coefficients divisible by three.
For instance $P=-f_0-3 f_1 U-3 f^1 U^2+f^0 U^3$ in terms
of the divided integers. The same holds with $h$ for $R$.

The equations are $P=R=P'-\tau R'=0$. Positive charge
requires the two polynomials to be independent. Their
common nonreal root and its conjugate therefore give their
exact quadratic gcd over the rationals. Take its primitive
integral form $q(T)=A T^2+B T+C$, $A>0$, $D=4AC-B^2>0$.
By Gauss's lemma
$$
 \begin{aligned}
 P(T)&=(aT+b)q(T),\quad R(T)=(cT+d)q(T),\quad m=ad-bc,\\
 U&=\frac{-B+i\sqrt D}{2A},\quad
 \tau=\frac{aU+b}{cU+d},\qquad 3N=mD .
 \end{aligned}                                                     \tag{2}
$$
The last identity is the charge formula by expansion of
$3(P_3R_0-P_0R_3)+P_1R_2-P_2R_1$ in polynomial coefficients.
The middle-coefficient condition says both columns
$(a,b)^t,(c,d)^t$ are killed modulo three by
$$
 \begin{pmatrix} B&A\\ C&B\end{pmatrix}.                          \tag{3}
$$
Conversely these rules with $m>0$ suffice. The coefficients
recover symmetric integral fluxes, and permutation symmetry
makes each individual spatial derivative one third of the
diagonal derivative at the common point. Even in all four
variables the critical zero is isolated. Indeed all spatial
mixed second derivatives equal $(a-c\tau)q'(U)/3$, and
all mixed derivatives involving $\tau$ equal $-R'(U)/3$.
Both values are nonzero, so the zero-diagonal Hessian has
determinant minus three times their squared product.

Matrix (3) has rank at least one modulo three by primitivity.
Thus $3\mid m$. If $3\nmid D$, it has rank two, forcing
$9\mid m$. This proves $3\mid N$ in either case.

## 2. The product

The positive integer $M=A d^2-Bcd+C c^2=A|cU+d|^2$
is divisible by three. Indeed the two congruences on $(c,d)$
give $M\equiv-3Bcd\bmod3$. Therefore
$$
 U_2^2=\frac{D}{4A^2}=\frac{9x}{4m A^2},\qquad
 \tau_2 U_2=\frac{mD}{4 A M}=\frac{9x}{4 A M}\le\frac34 x.       \tag{4}
$$
One can reduce either period independently using the separate
modular groups on $\tau$ and on the three identical tori
simultaneously. The symmetric integral tensor and its charge
are preserved as a class of labels. Reduction never decreases
height. After reducing $U$ we have $U_2\ge\sqrt3/2$, giving
the first bound in (1). For every $x\ge1$ take
$$
 q=T^2+T+1,\qquad (a,b,c,d)=(0,-3x,1,-1).
$$
Here $M=3$ and $U_2=\sqrt3/2$. This attains the first
two maxima, allowing a real integral translation of $\tau$.

## 3. The residue-dependent maximum

Write $m=3e$ so $D=3x/e$ is an integer congruent to zero
or three modulo four. The least possible $e$ in the four
columns of (1) is respectively $1,2,3,6$. To see the lower
bounds, $e=1$ requires $x\equiv0,1\bmod4$. For $x$ odd,
$e=2$ is impossible. For $x\equiv6\bmod8$, $e=2,3$ give
forbidden residues of $D$, $e=4$ fails divisibility, and
$e=5$ would give $D\equiv2\bmod4$ if integral.

For attainability take $A=1$ and $B=0$ or $1$ according as
$D\equiv0$ or $3\bmod4$. Set $C=(D+B^2)/4$. At $e=1,2$
we have $3\mid D$, and $(a,b,c,d)=(0,-m,1,-B)$ satisfies
(3). At $e=3,6$ use $(a,b,c,d)=(m/3,0,0,3)$.
These choices give reduced $U$ and one may reduce $\tau$
separately. Substituting in (4) proves (1).
