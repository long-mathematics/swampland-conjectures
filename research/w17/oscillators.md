# String oscillator test of the graviton moment

**Two results.** For the free Green–Schwarz oscillator algebra, a direct calculation gives the signed light-front quadrupole coefficient
$$
                          h_{\rm str}=-\frac{\alpha'}{2N}
$$
at every positive right oscillator level $N$, after the multiplicity average in the [Ward calculation](lightfront.md). This agrees with the independent inverse-gap relation. For arbitrary superpositions of levels we give a sharp summability criterion controlling the corresponding intrinsic oscillator operator. In particular the logarithm of the mode cutoff in the unrenormalized transverse size cancels from the directional test.

The calculation concerns an explicit operator. Identifying it as the entire response of a nonperturbative string state, including interaction currents, would be an additional hypothesis.

## 1. The transverse operator

Use the standard free closed-string transverse oscillators, with the center removed. For the light-cone displacement and its normal-ordered exponential see [D'Appollonio, Di Vecchia, Russo and Veneziano, (3.22)–(3.23)](https://arxiv.org/pdf/1310.1254v2#page=15). The cited derivation isolates graviton exchange in a high-energy scattering calculation. A related harmonic gravitational shock acts through the integrated profile in [hep-th/0403197, (18)](https://arxiv.org/pdf/hep-th/0403197v2). Here we test the quadratic term of this transverse operator. In a direct worldsheet calculation the linear metric perturbation $g_{++}(X)$ multiplies $\partial X^+\bar\partial X^+$ in the bosonic action. With $X^+$ linear in light-cone time these derivatives are constant. For a transverse quadratic profile, the tracefree part is harmonic.

For canonical left and right bosonic annihilators $a_m,b_m$ at positive integer frequency $m$, set
$$
 X(\sigma)=i\sqrt{\frac{\alpha'}2}\sum_{m>0}\frac1{\sqrt m}
     \big(a_m e^{im\sigma}-a_m^\dagger e^{-im\sigma}
                 +b_m e^{-im\sigma}-b_m^\dagger e^{im\sigma}\big).
$$
The four directions here are noncompact and transverse. For a real traceless symmetric matrix $H$ on them, the signed moment of the displacement is
$$
 \begin{aligned}
 \mathcal Q(H)&=\int_0^{2\pi}:X(\sigma)^t H X(\sigma):\,\frac{d\sigma}{2\pi}\\
 &=\alpha'\sum_{m>0}\frac1m
       \left(a_m^\dagger H a_m+b_m^\dagger H b_m
                 -a_m^t H b_m-(a_m^t H b_m)^\dagger\right).             \tag{1}
 \end{aligned}
$$
Use vector indices for the oscillator components in this equation. For complex $H$ extend the real expression linearly. The ordering subtraction is proportional to $\operatorname{Tr}H\sum 1/m$ and vanishes at every cutoff. The directional quadratic Fourier coefficient is $-\mathcal Q(H)/2$. For example $H=e_1 e_1^t-e_2 e_2^t$ gives the difference of the coefficients in two real directions. The pair terms change $N$ and do not enter the fixed-level compression. The left number term commutes with the right dynamical charges.

## 2. A calculation at all positive levels

On the order-five island the unrotated supersymmetric side has the ordinary right oscillator algebra. Work in that algebra including the other transverse directions, extending $H$ by zero. We give the details of the free calculation, which only requires the stated oscillator realization on the subspace tested. For context see the free light-cone supercharges in [Johnson (2.3)–(2.4)](https://arxiv.org/pdf/hep-th/9806115v1#page=5) and the oscillator conventions in [the scattering calculation, §3](https://arxiv.org/pdf/1310.1254v2#page=12).

At frequency $m$ the one-quantum space is the direct sum of eight bosons and eight fermions. Use real symmetric odd Clifford matrices $G_j$, $1\le j\le8$, with $G_jG_l+G_lG_j=2\delta_{jl}$. In the check they are the first eight spatial $\Sigma_j$ of the [octonion realization](quadrupole.md#2-the-massless-matrix-element), with the upper block bosonic. This is a triality presentation in which the bosonic block is the transverse vector. Equivalently the odd maps are the vector-spinor intertwiners of the light-cone supercharges.

Write $d_m(B)$ for the graded sum of a one-quantum matrix $B$ over all quanta at frequency $m$. It acts on the graded symmetric algebra by derivation. Thus
$$
 [d_m(B),d_l(C)]_{\rm gr}=\delta_{ml}d_m([B,C]_{\rm gr}) .
$$
After separating the zero-mode Clifford factor, the right dynamical charges in level units and the right number term of (1) divided by $\alpha'$ are
$$
 D_j=\sum_{m>0}\sqrt m\,d_m(G_j),\qquad
 T=\sum_{m>0}m^{-1}d_m(T_1),\qquad
 T_1=\operatorname{diag}(H,0).
$$
In particular $\{D_i,D_j\}=2\delta_{ij}\sum m\,d_m(I)=2\delta_{ij}N$. The factor $\sqrt m$ follows from the bosonic oscillator of commutator $m$ in the charge bilinear with a unit fermion oscillator. At fixed level $N>0$ write $\gamma_i=D_i/\sqrt N$.

The one-quantum operator has **only Clifford degree four**,
$$
                T_1=\sum_{|S|=4} c_S G_S,\qquad
                  c_S=\tfrac1{16}\operatorname{Tr}(G_S T_1).
$$
Here products have increasing distinct indices. The even matrix is symmetric, excluding degrees two and six. Its trace on each block vanishes, excluding the identity and the volume element. Those exhaust the other possibilities.

Take four successive graded commutators of $T$ with $\gamma_i$ for the indices of $S$, in increasing order of application. The four actions on each frequency contribute $m^2/N^2$ before its $1/m$ weight. On the one-quantum Clifford algebra they give $16c_S I$ by contraction. Consequently
$$
              {\rm ad}_{\gamma_{s_4}}\cdots{\rm ad}_{\gamma_{s_1}} T
                =\frac{16 c_S}{N^2}\sum_m m\,d_m(I)
                =\frac{16c_S}{N} I .                                  \tag{2}
$$
The identity holds on the whole level and any compression commuting with the charges. Expand the operator in the Clifford factor and its graded commutant. The four contractions exclude any degree above four and give the degree-four coefficient $c_S/N$ times the identity on multiplicities. The left number term contributes nothing to (2).

For the normalized multiplicity average assume the selected level also respects transverse rotations. The remaining operator for $H=n n^t$, $n=e_1+i e_2$, must have 12 rotation weight twice that of $n$. No Clifford degree below four can carry that weight since each generator has weights $\pm1/2$. Identifying the dynamic Clifford module with the one-quantum realization, the result is exactly $T_1/N$. Thus the average in (1) gives the coefficient $-\alpha'/(2N)$ on the vector block. The same result follows for real directional differences by polarization.

With the free right mass formula $\Delta=M_{\rm str}^2-Z_{\rm str}^2=4N/\alpha'$, this is $-2/\Delta$. That is exactly [the inverse-gap equation](lightfront.md#5-consequences-in-string-units) for constant string-unit gap. This check uses no derivative of an interacting mass. At $N=0$ there is no normalized dynamic Clifford algebra and no division by $N$ is allowed.

## 3. A summability test that also handles changing levels

Take $\|H\|_{\rm op}\le1$. For normalized vectors let $L_m,R_m$ be the expected transverse bosonic occupation numbers on the two sides, summed over the four directions. For weights $w_m\ge1/m$ put
$$
      B=\sum_{m>0} w_m(L_m+R_m),\qquad C_w=\sum_{m>0}\frac1{m^2w_m}.
$$
If both are finite, (1) has an absolutely convergent expectation with
$$
               |\langle\mathcal Q(H)\rangle|
                         \le\alpha'(2B+4\sqrt{C_w B}).                 \tag{3}
$$
Indeed the number terms cost at most $(L_m+R_m)/m$. The pair annihilation expectation is bounded before weighting by $\sqrt{(4+L_m) R_m}$ by Cauchy–Schwarz on the column of creation operators and that of annihilation operators. Add the adjoint, use $2\sqrt{L_mR_m}\le L_m+R_m$ and sum the remaining $\sqrt{R_m}/m$ by weighted Cauchy–Schwarz. The same estimate holds on density matrices, and on multiple strings with individual weights equal to their positive longitudinal momentum fractions summing to one. For the latter, average $B$ with the same weights, using concavity of the square root. The mixed center and oscillator term vanishes because the average of $X(\sigma)$ over $\sigma$ is zero.

In particular bounded total oscillator level suffices, as does bounded total occupation. Even $w_m=(1+\log m)^{1+\epsilon}/m$ works for every $\epsilon>0$. For a family of states in which the free mass formula bounds each string's transverse level by $c_0+c_1 M_{\rm free}^2$ with nonnegative $M_{\rm free}^2$, the weighted level is bounded by $c_0+c_1\sum_i M_{{\rm free},i}^2/x_i$. Thus a uniform bound on the expectation of free light-front kinetic energy would give (3). Deriving such a bound in a nonperturbative state is a separate task.

The restriction on the weights is sharp for a bound in terms of $B$ alone. Suppose $C_w=\infty$ and let $C_J$ be its partial sum up to $J$. In one transverse direction take independent pairs of left and right modes in normalized states
$$
          \sqrt{1-z_m^2}\sum_{j\ge0} z_m^j |j,j\rangle,\qquad
          \frac{z_m^2}{1-z_m^2}=s_m=\frac1{C_J m^2 w_m^2},
                \quad 0<z_m<1,\quad 1\le m\le J .
$$
All other modes are in the vacuum. The left and right level increments agree in each term. Here $B=2$, yet the summed pair annihilation expectation is
$$
              \sum_{m\le J}\frac{\sqrt{s_m(1+s_m)}}m\ge\sqrt{C_J} .
$$
Take $H=e_1e_1^t-e_2e_2^t$ in the occupied and a vacant direction. The number terms are bounded by two and the pair term grows without bound in magnitude. The example is a superposition of free masses. It does not contradict the fixed-level result.

## 4. Checks and scope

The [operator check](checks/oscillators.py) constructs the complete 16-, 144- and 960-dimensional positive-frequency spaces at levels one through three. It implements the odd derivations on unnormalized creation monomials, verifies all anticommutators and checks (2) for all seventy subsets on the full matrices. The first level with quanta of two different frequencies is important for the grading signs.

A bound from (3) concerns the intrinsic displacement of free string coordinates, complementing the relative-motion test for [neutral radiation](soft-cloud.md). It gives no bound on a new interaction term proportional to the traceless tidal field. Such a term is consistent with the [linear Ward calculation](ward-vertex.md) if accompanied by the appropriate change of scalar coupling. The microscopic response and pole persistence at fixed nonzero discrete theta remain open.
