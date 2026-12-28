# Can the Ward identities bound the quadrupole by themselves?

**Negative test.** At a fixed allowed complex momentum, the full linear on-shell supersymmetry equations allow the [gravitational moment](quadrupole.md) to vary with a scalar source independently of the static mass and vector charge. Here is a construction of every matrix element in a single long multiplet from its normalized trace. It also provides an algebraic check on the factor eight in the quadrupole identity.

Use the notation of [the four-charge calculation](quadrupole.md#3-pulling-four-charges-through-the-full-trace) and take one irreducible massive Clifford space of dimension 256. Its endomorphisms have a vector-space basis of ordered products of the sixteen Clifford matrices. Identify these products with increasing exterior monomials on a space with basis $e_j$, $j=0,\ldots,15$. Write $L_i$ for wedge by $e_i$, $I_i$ for contraction. On this space the graded commutator with $\gamma_i$ is $2 I_i$ and the graded anticommutator is $2L_i$. The degree-zero coefficient is the ordinary normalized matrix trace.

Let $c_j=\sqrt{M+Z}$ for $j<8$ and $\sqrt{M-Z}$ otherwise. Set $K=C(n)$ for the null direction in that calculation. The boosted Ward actions are
$$
 W_j=a_j I_j+B_j,\qquad a_j=2c_j,\qquad
 B_j=\frac{\tau}{2M}\sum_i c_i K_{ij} L_i .
$$
They have anticommutator $2\tau K_{ij}$ because $K$ couples only opposite blocks and $c_i^2+c_j^2=2M$ on those entries. Denote the soft action by $q_j=Q_j(k)$, with the same anticommutator. Fix a left transverse polarization.

## 1. Solving by exterior degree

Let $\ell$ be **any even functional** on the soft right module. Seek a matrix map $A(v)$ of the same parity as $v$, with $W_j A(v)=A(q_jv)$ and trace $\ell(v)$. Set $A_{-1}=0$, $A_0=\ell$, using subscripts for exterior degrees. At degree $r$, define
$$
 D_j(v)=\frac{A_r(q_j v)-B_j A_{r-1}(v)}{a_j},\qquad
 A_{r+1}(v)=\frac1{r+1}\sum_j L_j D_j(v).                             \tag{1}
$$
Then $I_j A_{r+1}=D_j$. Indeed, by induction $I_iD_j+I_jD_i=0$. To verify, multiply by $a_i a_j$ and use the equations in degrees below $r$. The soft terms give $A_{r-1}(\{q_i,q_j\}v)$, the contraction-wedge terms subtract $\{W_i,W_j\}A_{r-1}(v)$, the terms with exactly one soft action cancel and the wedge-wedge terms vanish. Finally $\sum L_j I_j$ acts by $r$ on the $D_i$. This proves the contraction claim also at the top, where $A_{17}=0$. Positive degrees have no joint contraction kernel, so the solution is unique.

This constructs the linear on-shell intertwiner at fixed momentum. Extension to an interacting, local, unitary theory is a separate requirement. No such extension or arbitrary scalar coupling in a UV completion is asserted.

## 2. Two sources

Take the left polarization $f=e_0+e_3$ in **spacetime** coordinates and write the static sources of the earlier calculation as
$$
 \ell(v)= M v^0-Zv^9+\beta(-v^0+v^3),\qquad
 \beta=\frac M4+\frac{M'}{\sqrt2} .
$$
Here the $e_j$ of the exterior algebra are unrelated to spacetime coordinates. The last term is a scalar trace. Both source terms descend to the soft quotient because the momentum is in directions 1 and 2. A pure graviton uses $v=f$, where the static trace is $M$. The term with coefficient $\beta$ also vanishes in the degree-two graviton projection, since $f\cdot Q_i(n)Q_j(n) f=0$ and $\ell_{\rm scalar}(f)=0$. At degree four the component $8,10,12,14$ is
$$
 \frac{\tau^2(M-Z-\beta)}{8(M-Z)^2}.
$$
For those four directions there are no wedge contributions among them, so (1) directly gives the product of the four soft charges divided by $(2\sqrt{M-Z})^4$. Equation (2) of [the earlier note](quadrupole.md#2-the-massless-matrix-element) gives the numerator. This reproduces the ordinary trace calculation in the opposite direction. The two sources therefore have different effects even with the same static and first-order graviton couplings.

The [exact check](checks/ward_vertex.py) uses $M=5$, $Z=4$, $\tau=1$, comparing independent rows $(5v^0-4v^9)$ and $(-v^0+v^3)$. To check the full map economically, for the chosen $n$ each odd-indexed column of $K$ is $\pm i$ times the preceding column and the same holds for the soft charges. The wedge terms use only the corresponding eight complex linear combinations of exterior generators. They span a totally isotropic subspace. Building (1) on it and checking **all sixteen** equations on its 256 monomials gives the two respective degree-four coefficients $1/8$ and $-1/8$. The test retains the higher exterior degrees as well. Dropping those degrees would fail the remaining Ward equations.

A bound on $\mathcal H$ has to use further information. A finite gravitational dipole and consistency of all the linear supersymmetry equations are insufficient.
