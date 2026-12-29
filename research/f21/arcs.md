# Real period arcs and isogeny graphs

On fixed simply connected Legendre sectors, let $P(z)$ be the
matrix taking de Rham coordinates to a flat Betti frame. Its
columns are the periods of $\omega=du/y$ and $\nabla_z\omega$.
Write

$$
 P(z)=\begin{pmatrix}U&U_z\\ V&V_z\end{pmatrix},\qquad
 \tau=V/U\in\mathbb H,\qquad \ell=[U:V].
$$

With the appropriate oriented bases, the classical
[Legendre uniformization](https://dlmf.nist.gov/23.15) identifies
$z$ with the modular lambda parameter. In particular $U$ never
vanishes and $\tau_z\ne0$ on the sector. The ratio coordinate
$V/U$ reverses the order used in some conventions for Möbius
matrices. We let matrices act on the displayed **column**.

## 1. Selecting the algebraic branches

The following tests are semialgebraic on the fixed charts, with
bounded format and polynomial degree in the height of a rational
invertible matrix $B$.

* For $\det B>0$, the relation $\ell(w)=B\ell(z)$.
* For $\det B<0$, the relation $\ell(w)=B\bar\ell(z)$.
* For a split traceless $B$ of negative determinant, the axis
  $\ell(z)=B\bar\ell(z)$.

Scale $B$ to a primitive integral matrix and set $n=|\det B|$.
The first relation implies $\Phi_n(j(z),j(w))=0$. The second
implies $\Phi_n(\overline{j(z)},j(w))=0$. This follows by Smith
normal form and the cyclic isogeny interpretation of the modular
polynomial. In the second case first reflect by
$\tau\mapsto-\bar\tau$. For the last relation take $w=z$.
See also [Tamiozzo, §3.5.1](https://arxiv.org/abs/2105.11047)
and the [earlier calculation](../../F21-SHARP-FLUX.md).
Here $j(z)=256(1-z+z^2)^3/(z^2(1-z)^2)$ and the degree in each
argument of $\Phi_n$ is $n\prod_{p\mid n}(1+1/p)\le n^2$.

For the first two tests use $z$ or $\bar z$ as an independent
complex coordinate. The cleared equation defines a plane curve.
Discard factors at the omitted punctures and take its reduced
equation. Each projection has finite fibres on $X\times X$.
Outside a finite set of points it is locally a graph over either
coordinate. Remove the singular and critical points, whose number
is polynomially bounded by Bézout. On the smooth graph locus the
requested equality is relatively closed by continuity. It is
also open there. At any solution the locally invertible period
ratio gives a local analytic graph satisfying the modular
equation. Uniqueness of the local branch gives the claim.
Thus one keeps connected components and selected exceptional
points. Determining **which** components is not needed for an
existence bound on sharp complexity.

For the last test the real equation obtained by substitution
$w=z$ is nonzero. Indeed the formal variables $z,\bar z$ are
independent after a complex linear change of coordinates from
$\Re z,\Im z$, and $j$ is nonconstant. Use the sum of squares
of the real and imaginary parts and take its squarefree part.
At a solution the locus of the axis itself is a smooth real
curve since the period ratio is a local coordinate. The same
open-and-closed argument applies on smooth real branches.
All component selections can be made with polynomial total
semialgebraic complexity by fixed-dimensional real algebraic
cell decomposition. For example take a compatible decomposition
of the smooth locus with the chart boundaries and removed points.
Each connected cell belongs to a single component.

## 2. A real Pfaffian description of the entire period frame on an axis

In the third test the selected one-dimensional part can be
partitioned into polynomially many open intervals on real
algebraic branches plus individual points. Rotate the real plane
if necessary and write $z=z(t)$ in real coordinates $(t,u(t))$.
On each interval a polynomial $p(t,u)$ of polynomial degree
vanishes there with $p_u\ne0$. One may remove the finitely many
exceptional values of the leading coefficient and resultant.
This costs polynomially many pieces since the reduced polynomial
has no vertical factor after a generic rotation. Use a fixed
choice per curve.

The real algebraic branch itself has a Pfaffian chain of bounded
length. Indeed Bézout in $\mathbb R(t)[u]$ gives

$$
 A p+B p_u=D(t),\qquad D(t)\ne0
$$

on the interval, after clearing denominators, with polynomial
degree bounds from the Sylvester matrix. Put $d=1/D$ first in
the chain. Then $d'=-D'd^2$ and
$u'=-p_t B d$ on the branch. Higher derivatives through any
fixed order are polynomials in the chain of polynomial degree.
No chain entry for an inverse depending on a later entry is
needed.

For the Legendre equation, differentiation gives

$$
 z(1-z)U_{zz}+(1-2z)U_z-\tfrac14 U=0
$$

and the same for $V$. Indeed the operator on the left applied to
$\omega$ gives the exact relative differential
$d_u\big(u(u-1)/(2(u-z)y)\big)$. Abel's identity and the equation
for the ratio give

$$
 \det P=U^2\tau_z=\frac{c}{z(1-z)},\qquad
 \{\tau,z\}=\frac{1-z+z^2}{2z^2(1-z)^2},\qquad c\ne0, \tag{2}
$$

where $\{a,t\}=a'''/a'-\frac32(a''/a')^2$ is the Schwarzian
derivative. The constant $c$ depends on the bases.

Choose a constant projective transformation carrying the
geodesic in $\mathbb H$ to the positive imaginary axis. Divide
its value by $i$ to obtain a real positive coordinate $r(t)$.
Its derivative is nowhere zero. Möbius invariance and the chain
rule yield the **real** coefficient

$$
 a(t)=\{r,t\}=\frac{1-z+z^2}{2z^2(1-z)^2}(z')^2+\{z,t\}. \tag{3}
$$

The right hand side belongs to the preceding chain after adjoining
reciprocals of nonzero real denominators. For complex denominators
use squared absolute values. For any nonvanishing polynomial $p$
in earlier entries, $(1/p)'=-p'(1/p)^2$ gives the required order.
In particular (3) introduces no unknown period function into $a$.
Now append, in this order,

$$
 b=r''/r',\qquad v=r',\qquad r,\qquad
 b'=a+\tfrac12 b^2,\quad v'=b v,\quad r'=v .
$$

All are real analytic on the open interval and satisfy triangular
polynomial differential equations after the indicated inversions.
The chain length is absolutely bounded. Its polynomial degrees
are bounded by a fixed power of the degree of the algebraic
curve. All actual functions are definable in
$\mathbb R_{\rm an,\exp}$ on the fixed sectors, using the local
period map and definability of derivatives. Thus
[the compact-limit lemma](limits.md) gives one sharp filtration
for these chains, uniformly including arcs ending at punctures.

Recover $\tau$ by a constant fractional linear expression in $r$.
The matrix $J$ is given by eigenvalues $i,-i$ in the basis
$(1,\tau)^t,(1,\bar\tau)^t$. It too has the required description.
For the entire period matrix use

$$
 U^2=\frac{c\,z'}{z(1-z)\tau'},\qquad
 \frac{U_z}{U}=\frac{1}{2z'}\frac{(U^2)'}{U^2},
 \qquad V=\tau U,\qquad V_z=\frac{\tau'}{z'}U+\tau U_z .
$$

Primes here denote $t$-derivatives. All quantities on the right
before taking the square root are rational in the chain entries.
The two square roots give two connected graphs over the interval
since the expression is nowhere zero. Select the correct graph
by sharp cell decomposition. Equivalently, separate the intervals
where the radicand meets a chosen branch cut by the sharp
one-dimensional bound and choose a continuous sign on each.
Removed points require only constants. This proves the period
frame estimate, without using a complex-open Pfaffian description
of modular lambda or its inverse.
