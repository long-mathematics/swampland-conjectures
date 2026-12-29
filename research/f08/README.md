# A charge-36 check for the massless Minkowski question

**F08, conditional counterexample to the broad extension.** We checked
one of [De Luca and Rajaguru's solutions](https://arxiv.org/abs/2612.19035v1)
using exact arithmetic. In their effective theory it has a nonsingular
mass matrix, including the twisted mode if retained. The flux alone
saturates the stated tadpole. Our direct determinant formula and
integer coordinates below give a small certificate for this example.
Independent specialist review of the physical assumptions is pending.

## Which question?

[Andriot, Horer and Marconnet, v3, (3.17)–(3.19)](https://arxiv.org/pdf/2204.05327v3#page=25)
concern compactifications of ten-dimensional supergravity and a
corollary in a classical, perturbative regime. Their massless field
need not be an exactly flat modulus. [Rajaguru, Sengupta and Wrase,
v2, §4.2](https://arxiv.org/pdf/2407.16756v2#page=28) also discuss
extending the masslessness claim to all Minkowski vacua. F08 addresses
that **extension**. The example below sits at a non-geometric Fermat
point with $g_s=2/\sqrt3$. It leaves the original claim open.

This is the $1^3\times4^3\times0$ model with cubic and sextic factors.
The [cutoff of 20 in the quartic model](../f06/budgets.md) is a separate
issue. We make no claim about the number of distinct solutions in the
December catalogue or the optimal flux cost in the cubic-sextic model.

## Reproduction and input

From the repository root run

~~~sh
python3 research/f08/witness.py
python3 research/f08/expand.py
~~~

These checks use standard Python 3.10+ and require no downloads.
[Regular coordinates](regular.txt) are the two successive blocks of
168 integers $N,M$. [The first checker](witness.py) computes their
Hodge decomposition, the intersection matrices, the charge and two
nonzero determinants modulo primes. [The second checker](expand.py)
computes the entire complex determinant by a signed expansion with
integer coefficients. Both use the same ten Fourier coefficients.

Use [De Luca and Rajaguru, v1, §II, (7)–(18)](https://arxiv.org/pdf/2612.19035v1#page=3).
Put $d=(3,3,3,6,6,6)$, $a_i=6/d_i$, $\omega=\tau_0=e^{\pi i/3}$,
$S_{\ell,i}=a_i\ell_i$ and $D=\prod_i d_i$. Regular labels have
$1\le\ell_i<d_i$ and $\sum S_{\ell,i}\equiv3\bmod 6$.
There are 168 labels, including 83 with sum 15, the $(2,1)$ labels.
The associated marginal monomials have exponent $\ell-\mathbf1$.

Write $C_\ell=A_\ell/\sqrt6=x+y\omega$. The nonzero rows below are
the first solution displayed in the [authors' notebook at a fixed revision](https://github.com/gbdl/isolated-minkowski/blob/af54fb25448a067a911f65d375041ae79605b038/Solutions.nb),
read from the output cell for solution 1. For example the coefficient
$54(\sqrt6+i\sqrt2)$ gives $36+36\omega$ after division by $\sqrt6$.

| Label | $x$ | $y$ |
|---|---:|---:|
|111144|12|12|
|111315|−9|18|
|111324|3|−6|
|111342|−15|12|
|111351|−9|18|
|111522|12|−24|
|112313|18|−9|
|121133|−9|18|
|211331|18|−9|
|222111|36|36|

## Integer charges and the vacuum equations

Take regular wedge labels $n$ in lexicographic order with
$0\le n_i\le d_i-2$ for $i\le5$ and $n_6=0$. From the 200 labels
delete the zero-based intervals $[142,149]$, $[163,174]$ and
$[188,199]$. Using cyclic deltas of period $d_i$, compute

$$
 I_{mn}=\sum_{r=0}^5(-1)^r\prod_i
  (\delta_{n_i,m_i+r}-\delta_{n_i,m_i+r+1}).
$$

This is skew with determinant four. For $b=0,1$ form the parent sum
$U_b$ of wedges $(0,0,b,i,j,k)$ over $0\le i,j,k\le2$.
Let $B$ be the matrix of pairings of our wedges with the parents.
All its entries are even, the parent pairing is $2J$, and

$$
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 \det\begin{pmatrix} I&B/2\\-B^t/2&J\end{pmatrix}=1 .
$$

These are checks of (13)–(14) under the paper's resolved-brane
prescription. The given integral coordinates have zero coefficients
on the two additional generators. In particular quantization follows
directly from the integer expansion in branes. Merely checking integer
pairings against the regular wedges could miss a denominator.

For each regular label the computed identity is

$$
 \sum_n (N^n-\omega M^n)\omega^{-n\cdot S_\ell}=C_\ell .
$$

Indeed the signed phase orbits give $D/6$ representatives. In the
Fourier transform of $\Omega_\ell$ in §II the factor $\sqrt6/D$
therefore becomes $1/\sqrt6$ by orthogonality. The 168 Fourier
identities give precisely the ten entries above, all of type $(2,1)$.
In (17) the constant, axiodilaton derivative and all first marginal
derivatives vanish by total degree. The linear twisted derivative
vanishes by the quantum symmetry. Direct multiplication gives
$N^t I M=36$.

## Exact Hessian

Let $q=\Gamma(1/3)/\sqrt\pi$, $u=\sqrt[3]2$, $s=\sqrt3$. Reflection
and duplication give, for $1\le j\le5$,

$$
 \Gamma(j/6)=\sqrt\pi\,q^{3-j}g_j,\qquad
 (g_1,\ldots,g_5)=(s/u,1,1,2/s,u^4/s).
$$

Put $R(L)=\prod_i (1-\omega^{a_iL_i})g_{a_iL_i}$ for an allowed
label $L$. Take any two marginal labels $\alpha,\beta$. For the
corresponding second derivative put $L=\alpha+\beta-\mathbf1$.
The selection rule requires $L+\ell$ to be componentwise divisible
by $d$. The weighted sum of these positive entries is 36. Thus each
entry equals $d_i$. The mixed derivative uses the conjugate term
with $\ell=\alpha$. The factors of $q$ from the six Gamma functions
are $q^{-3}$ in the first block and $q^3$ in the mixed entries.

Consequently, after a common nonzero factor and a nonzero rescaling
of the axiodilaton row and column, the Hessian on the 84 fields is

$$
 H_{\alpha\beta}=C_{d-L}R(L),\qquad
 H_{\alpha,\tau}=\overline{C_\alpha}R(\alpha),\qquad H_{\tau,\tau}=0 ,
$$

where the first entry is zero unless $d-L$ belongs to the displayed
support. In the notation of (17), the common factor removed is
$\sqrt6\,\pi^3 q^{-3}/D$ and the mixed entries before rescaling have
an additional factor $q^6/(\tau_0-\bar\tau_0)$.

For this normalization the result is

$$
 \boxed{\det H=2^{477}3^{201}(6125\omega-407)\ne0.}
$$

There are 279 nonzero entries. Expanding each minor along a shortest
row or column and caching by sets of surviving indices counts 210,096
nonzero permutation products. The sign uses the indices **within**
the surviving minor. The second checker collects terms of the form
$(x+y\omega)u^b s^e$ with signed integer exponents, using only
$\omega^2=\omega-1$ during the expansion. Reduction by $u^3=2,s^2=3$
at the end gives the displayed formula. As another check the first
script uses elimination in the following residue fields.

| Prime | $\omega$ | $s$ | $u$ | Determinant |
|---:|---:|---:|---:|---:|
|109|64|49|103|21|
|157|13|72|116|28|

In each field the first checker also computes the entries directly from
the integral-period sum (4), (16), using the phase with positive sign
and coefficients $N-\omega M$ or $(2\omega-1)M$ after the mixed-row
rescaling. For unreduced Gamma arguments it applies the recurrence
before removing common powers of $q$. This checks the signs, conjugation,
zero entries and entire matrix independently of the support shortcut.

The reductions are legitimate. Adjoining $\omega$ and $s$ gives a
biquadratic field, which cannot contain a root of $X^3-2$ by the
degree formula. The indicated three polynomial relations suffice,
and all denominators are invertible at both primes.

## Twisted mode, orientifold and remaining assumptions

The [December calculation, §II and Appendix B](https://arxiv.org/pdf/2612.19035v1#page=5)
keeps the twisted marginal state $T$ in the $g^3$ sector. In (B3)–(B5)
the three sextics contribute $\omega(-i)$ each and the quadratic factor
contributes $-i$. Their product is $-1$, the same parity as the
marginals. [Morros, Walcher and You, §4.1 and Table 5](https://arxiv.org/pdf/2606.28511v1#page=21)
make a different choice for the middle twisted states. The
[authors' clarification](https://github.com/gbdl/isolated-minkowski/blob/af54fb25448a067a911f65d375041ae79605b038/README.md)
gives another parity check. Either choice of retaining or projecting
out this field gives a nonsingular closed Hessian, provided the
untwisted spectrum, charge and flux rules used above are retained.

For an untwisted flux the quantum symmetry negates $T$. There is no
mixing at $T=0$. The charge carried by each $T$ is $1/3$ in each
sextic and zero in each cubic, so the only marginal that can couple
to $T^2$ is $x_1x_2x_3$. In the usual twisted chiral ring the fixed
variables are precisely the three cubics. Their Jacobian ring is
$\mathbb C[x_1,x_2,x_3]/(x_1^2,x_2^2,x_3^2)$, and multiplication by
$x_1x_2x_3$ takes the unit to its nonzero socle. The residue pairing
of this socle with the unit is nonzero. With the sector multiplication,
nondegenerate topological pairing and Yukawa rule of §II, the twisted
mass entry is therefore proportional by a nonzero factor to
$A_{222111}=\sqrt6(36+36\omega)$. This last argument uses physical
input beyond the determinant computation.

For the one-quadratic interpretation take
$[\mathrm{pt}]=([\Lambda_1]+[\Lambda_2])/3$ from (4.7) of Morros,
Walcher and You. The first row of [Table 5](https://arxiv.org/pdf/2606.28511v1#page=24)
gives $-3([\Lambda_1]+[\Lambda_2])$ before multiplication by four
for spacetime directions. This gives $-36[\mathrm{pt}]$.
Thus the stated D3 tadpole requires **zero additional D3-branes**.

At a supersymmetric Minkowski point with positive nonsingular Kähler
metric the quadratic F-term potential is the squared norm of the
linearized gradient times a positive factor. The nonsingular Hessian
makes every listed chiral field massive and gives an isolated critical
point by the inverse function theorem. Drawing a conclusion about a
full vacuum assumes these are all the relevant light fields, the
protected superpotential applies at finite coupling, and the stated
orientifold and tadpole rules suffice with no additional sector forced.
The arithmetic does not prove these assumptions, derive the underlying
worldsheet theory, check torsion constraints or rule out extra light
degrees of freedom. Verifying those inputs is the remaining audit for
the broad F08 interpretation.
