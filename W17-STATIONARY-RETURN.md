# W17 · Source-free Yang–Mills fields cannot sustain a cheap narrowing return

27 December 2026 · [Sharp trial-field costs](W17-APERTURE.md) · [Charge measurement](W17-WILSON-MEASUREMENT.md) · [Audit](W17-LENS-AUDIT.md)

**Question.** Are the inexpensive widening gauge fields stationary? In the perturbative flat-bundle branch the answer is negative in a uniform sense. **A signal sustained on all sufficiently large bands at sublinear width forces at least linear growth of the full gauge cost**, even when the return can spread. Smooth source-free Yang–Mills fields supporting the measured exterior in a band of radii around $\sqrt L$ obey
$$
 E\ \ge\ c\,L^{1-\gamma}
$$
for width $w(r)\le C_w r^\gamma$, $0\le\gamma<1$. Here $L$ is the separation in fixed units and $E$ the full exterior gauge integral. The estimate covers arbitrary internal Fourier modes subject to the hypotheses below. No shape, rotational invariance or slow-variation assumption on the connection is made. A single isolated end of finite exterior energy cannot sustain this signal at any sublinear width out to infinity.

The proof first controls the nonparallel modes by the internal spectral gap. A covariant scalar estimate and a weighted identity then remove their contribution and the leading radial scalar energy from an external stress calculation. The remaining estimate is a decay bound on three-dimensional annuli. The theorem does not apply inside a singular throat, to external currents supplied by fixed-plane matter, or to a different vacuum branch.

## 1. Setting and statements

Use the product $\Omega_L\times Y$ with $Y=T_1\times T_2$ the fixed flat RR covering torus and $\Omega_L$ external three-space minus two fixed closed balls of radius $r_c$ about $0$ and $Le_3$. Take smooth equivariant gauge fields on the cover, including over the fixed sites with the RR trivial second-block isotropy, and use fixed invariant positive norms. Division by the group order only changes constants. Each gauge block solves the ordinary source-free Yang–Mills equation on this exterior. Put
$$
 E=\int_{\Omega_L\times Y}|F|^2 <\infty ,
$$
summing the two blocks. Use the form norm with unordered index pairs. All lengths are in fixed units with the internal geometry held fixed.

Here is the precise small-field hypothesis. In local external frames use the fixed flat internal connection $A_0$ and write
$$
 A=A_0+a+b+c_x,\qquad b=\phi+c_y .
$$
The form $a$ is external with internally parallel coefficients. The internal one-form $\phi$ is parallel in $Y$ and includes all permitted massless scalar modes. The pair $c=(c_x,c_y)$ is orthogonal to the parallel coefficients on each internal fibre, componentwise in the flat coframe. Take external frame changes in the group of parallel automorphisms of the vacuum bundle, so that $a$ is a connection and the other terms transform homogeneously. This permits a nontrivial external bundle. Write $D_0$ for the flat internal derivative. Assume
$$
 d_0^* b=0,\qquad
 \|b\|_\infty+\|c_x\|_\infty+\|F\|_\infty\le\delta,\qquad
 \|b(x,\cdot)\|_{L^2(Y)}\longrightarrow0\quad(|x|\to\infty),          \tag{1}
$$
for sufficiently small fixed $\delta>0$ depending on the compactification. The parallel projection commutes with the finite group action. We impose (1) as a uniform hypothesis on this branch, without inferring the existence of these gauges just from small integrated energy. The exterior may begin at a larger fixed cap radius. In particular a pair joined by a strongly coupled tube all the way between the caps is outside the theorem.

Let $\mathcal E(r)$ denote the gauge integral on $r<|x|<2r$, including the torus. There are constants independent of the fields and separation, with $r_0$ fixed sufficiently large and $L\ge16r_0$, such that

$$
 \boxed{\quad
 \mathcal E(r)\ \le\ C(\delta^2/r+Er/L),\qquad r_0\le r\le L/8 .
 \quad}                                                               \tag{2}
$$

One can take $r_0$ larger and $L$ sufficiently large throughout. For one ball and one end, the $Er/L$ term is absent. The same estimates hold from the other centre. They are analytic statements, independent of magnetic topology.

To apply (2) impose also the ordinary integral Bianchi condition in [the aperture theorem](W17-APERTURE.md) on the fixed free annulus. Suppose on radii in $[r,2r]$ the mean fraction of probes with the stated exterior signal is at least $p_0>0$ and their widths are at most $W_r$, in the range of that theorem. The second holonomies are uniformly close to the identity by (1), using trivial second isotropy and the curvature bound. Close a lifted arc to the fixed origin by two radial segments. Their transports correspond by equivariance, so the quotient holonomy up to conjugacy is the holonomy of this wedge. Its area is uniformly bounded. No probe hits a hole outside the caps. The single-probe inequality there and averaging over the fixed internal annulus give
$$
 c p_0 r/W_r^2\le\mathcal E(r),\qquad
 E\ \ge\ L\left(\frac{c' p_0}{W_r^2}-\frac{C'\delta^2}{r^2}\right).                       \tag{3}
$$
Taking $r=\sqrt L$ proves the opening assertion. In fact any $W_r=o(r)$ at these scales forces divergence of the pair cost. For a single end even a sequence of such dyadic bands with a positive mean signal contradicts finite energy. For a persistent signal suppose $p_0$ is uniform on all sufficiently large dyadic bands up to $L/8$ and $W_r/r\to0$ uniformly. Choose a single **fixed** band so large that $C'\delta^2 W_r^2/r^2<c'p_0/2$. Then $E\ge c'p_0 L/(2W_r^2)$ for all sufficiently large $L$. This is a linear lower bound with no fixed width assumption at growing radii. It also suffices to have just that one band with the stated inequality and uniform width bound.

The bound gives a necessary cost. We have not shown stationarity can attain it.

## 2. Decay of the nonparallel modes

Use $L^2(Y)$ inner products and norms at each $x$. Denote the curvature expansion by
$$
 A_*=A_0+a+\phi,\qquad F=F_*+M+N,\quad M=d_{A_*}c,\quad N=c\wedge c ,
$$
using the matrix convention $F=dA+A\wedge A$. The coefficients of $F_*$ are parallel in $Y$ and those of $M$ are orthogonal to parallel sections. Indeed covariant differentiation in $x$ by $a$ preserves this splitting, as does bracket with a parallel section. The internal Hodge estimate and the gap on the orthogonal complement give
$$
 \|c\|_Y+\|D_0 c\|_Y\le C\|M\|_Y .                                   \tag{4}
$$
To see this, first omit $\phi$ in $M$. The mixed component is $D_i^a c_y-D_0 c_i$ at external index $i$, where $c_i$ denotes a component of $c_x$. Its two summands are orthogonal by $d_0^*c_y=0$ and commutation of the two derivatives. The internal component $d_0 c_y$ controls $D_0c_y$ by flatness and the same Coulomb condition. Poincaré on the nonparallel subspace gives the rest. The perturbation by $\phi$ has norm at most $C\delta\|c\|_Y$ and is absorbed.

Bounds (1) imply $\|N\|_Y\le C\delta\|M\|_Y$ and $\|F_*\|_\infty\le C(\delta+\delta^2)$ by projecting $F-N$ onto parallel coefficients. That projection is bounded on the fibre supremum norm by finite dimensionality. In particular $\int\|M\|_Y^2 dx\le C E$ using the nonparallel part of $F$. Pointwise in the base we have
$$
 \langle F,d_A c\rangle_Y=\langle F_*+M+N,M+2N\rangle_Y
 \ge \tfrac{1}{2}\|M\|_Y^2 .
$$
Here $|\langle F_*,N\rangle_Y|\le C\delta\|c\|_Y^2$, and the other cross terms are absorbed by (4). Test the Yang–Mills equation against $\chi(x)^2 c$ for a compactly supported real cutoff. The cutoff derivative term pairs with $F-F_*$ by orthogonality, so Cauchy–Schwarz gives
$$
 \int\chi^2\|M\|_Y^2 dx\le C\int |d\chi|^2\|c\|_Y^2 dx .
$$

Let $d(x)$ be distance to the nearer cap. Put $T(s)=\int_{d(x)>s}\|M\|_Y^2dx$. A cutoff rising from zero to one for $s<d<s+1$ gives $T(s+1)\le C[T(s)-T(s+1)]$. The cutoff at infinity can be removed by (4) and finite energy. Lipschitz cutoffs follow by approximation. To initialize the estimate independently of the total energy, the layer $0<d<1$ has bounded volume independent of separation. There $\|M\|_Y\le C\|F\|_Y\le C'\delta$ by the nonparallel projection and (1). Taking a cutoff rising over $1/2<d<1$ bounds $T(1)$ by $C\delta^2$. Including the initial layer also bounds $T(0)$ this way. Iteration yields, for every fixed $k\ge0$,
$$
 T(s)\le C \delta^2 e^{-c_0s},\qquad
 \int (1+d)^k\|D_0 c\|_Y^2 dx\le C_k \delta^2 .                               \tag{5}
$$
This controls derivatives of all the massive modes used below. It does not require a mass gap for the parallel scalars.

## 3. The internal scalar and the critical radial weight

Write $B=A_0+b$ for the internal connection and $F_B$ for its curvature. For each external index put $X_i=D_i^a b+[c_i,b]$. The mixed field is $F_{iY}=X_i-D_0 c_i$. Set
$$
 u(x)=\tfrac{1}{2}\|b\|_Y^2,\qquad m(x)=\|D_0c\|_Y^2 .
$$
We use the scalar Laplacian $\Delta=\sum_i\partial_i^2$. Coulomb gauge and invariance of the inner product give $\partial_i u=\langle b,X_i\rangle_Y=\langle b,F_{iY}\rangle_Y$. Taking a further derivative and using the internal Yang–Mills equation gives
$$
 \Delta u=\sum_i\langle X_i,F_{iY}\rangle_Y+\langle d_B b,F_B\rangle_Y
 \ \ge\ \|X\|_Y^2+\tfrac{1}{2}\|F_B\|_Y^2-Cm(x).                            \tag{6}
$$
Indeed $\langle D_i^a b,D_0c_i\rangle_Y=0$, leaving only the bracket against $D_0 c_i$, bounded by $C\delta m$ by the gap. For the internal term, $d_B b=F_B+b\wedge b$. The error in replacing $b\wedge b$ by $\phi\wedge\phi$ is at most $C\delta\|c_y\|_Y$ in norm. Also
$\langle\phi\wedge\phi,F_B\rangle_Y\ge \|\phi\wedge\phi\|_Y^2-C\delta^2\|c_y\|_Y^2$
by projection to parallel coefficients. The derivative and terms linear in $c_y$ each project to zero. Young's inequality gives (6). In particular the coefficient of $\|X\|_Y^2$ remains exactly one.

Put $A_e=\delta^2$ and let $v=\sqrt{A_e}(|x|^{-1}+|x-Le_3|^{-1})$ with just one term for the one-end problem. The function $v$ is positive harmonic in the exterior. For $f=\sqrt{2u+v^2}$, Cauchy–Schwarz applied to $(b,v)$ and $(X_i,\partial_i v)$ gives $|\nabla f|^2\le\|X\|_Y^2+|\nabla v|^2$. Thus (6) implies
$$
 \Delta f\ge -Cm/v .
$$
The right-hand density $g=Cm/v$ has $L^1$ norm at most $C\sqrt{A_e}$ by (5), since $1/v\le (r_c+d)/\sqrt{A_e}$. On the cap boundaries $f\le C v$ by (1), and $f$ tends to zero at infinity. The maximum principle gives
$$
 f(x)\le C v(x)+\frac1{4\pi}\int_{\Omega_L}\frac{g(y)}{|x-y|}\,dy .
$$
One may use slightly enlarged fixed caps and apply the comparison first in finite balls with the supremum of $f$ on the outer boundary added. The Newton potential is nonnegative and locally finite by smoothness and integrability, and only its positivity is needed at infinity. The $L^2$ norm of $|x-y|^{-1}$ in a three-dimensional annulus of radii $r,2r$ is at most $C\sqrt r$ uniformly in $y$, by integrating the decreasing kernel square on a ball of the same volume. Minkowski gives
$$
 \int_{r<|x|<2r} u(x)\,dx\le C A_e r .                                  \tag{7}
$$

Let $q_m(s),q_b(s)$ be the integrals of $\|F_{iY}\|_Y^2$ summed in $i$ and of $\|F_B\|_Y^2$, respectively, on $|x|=s$. Set $q=q_m+q_b$ and write $q_{m,T}$ for the mixed term using only external directions tangent to the sphere. Testing (6) with a cutoff one on the annulus and supported on its factor-two enlargement, with Laplacian $O(r^{-2})$, gives by (5) and (7)
$$
 \int_r^{2r} q(s)\,ds\le C A_e/r .                                     \tag{8}
$$
Here $r$ is large compared with $r_c$ and we stay away from the other ball, for example $r\le L/5$.

Summing (8) with weight $s$ by itself would lose a logarithm. The following bound keeps the critical weight on the terms needed in the stress identity:
$$
 \int_{a}^{b_0}s(q_{m,T}(s)+q_b(s))\,ds\le C A_e                         \tag{9}
$$
for $a$ a sufficiently large fixed radius and $2a\le b_0\le L/4$. To prove it take a nonnegative radial cutoff $\chi$ one on this range and supported in $[a/2,2b_0]$, with the usual first and second derivative bounds at the two scales. Test (6) with $s\chi(s)$, where $s=|x|$. On the left of the resulting upper estimate for $\int s\chi\|X\|^2$ replace $X_s$ by $X_s+b/s$ in the squared norm. The added terms are $2\chi\partial_s u+2\chi u/s$. After integration by parts we get
$$
 \begin{aligned}
 &\int s\chi\left(\|X_s+b/s\|_Y^2+\|X_T\|_Y^2+
                         \tfrac{1}{2}\|F_B\|_Y^2\right)dx\\
 &\qquad \le \int u(2\chi'+s\chi'')\,dx+C\int s\chi\,m\,dx .
 \end{aligned}
$$
Indeed $\Delta(s\chi)=2\chi/s+4\chi'+s\chi''$, and the added terms cancel $2\chi/s$ exactly. The cutoff derivatives are controlled by (7). In this range $s\le d+r_c$, so the error is bounded by (5). Discard the radial square and replace $X_T$ by $F_{TY}$ using (5) once more. This proves (9).

## 4. External stress and the two ends

Let $e(s)$ be the integral of the full energy density on $S_s^2\times Y$, and let $j(s)$ be the same integral for $|\iota_{\partial_s}F|^2$. Define
$$
 P(s)=s(e(s)-2j(s)),\qquad |P(s)|\le s e(s).
$$
With the form norm, the stress $T_{ij}=\delta_{ij}|F|^2-2\langle \iota_i F,\iota_j F\rangle$ is divergence-free in the full product by Yang–Mills and Bianchi. Integrate over $Y$ to remove internal divergences and test in the external annulus by the position vector. Its boundary flux is $P$. Taking the trace in the three external directions gives
$$
 P'=-e+2q_m+4q_b .
$$
In detail the external, mixed and internal curvature squares have trace coefficients $-1,1,3$. Consequently
$$
 (sP)'\le s(2q_{m,T}+4q_b),\qquad
 (P/s)'\le 4q/s .                                                       \tag{10}
$$
For the first inequality delete the negative radial external contraction and use the radial mixed part of $j$ to cancel the radial part of $q_m$. For the second use $j\le e$.

At the fixed starting radius $a$ one has $|aP(a)|\le C_a\delta^2$ directly by (1). Integrating the first inequality with (9) gives $P(r)\le C A_e/r$ for $r\ge 2a$, $r\le L/4$. Similarly choose an outer radius $s_1\in[L/4,L/3]$ with $e(s_1)\le 12E/L$. Integrating the second inequality backwards gives
$$
 P(2r)\ge -C E r/L-C A_e/r,\qquad 2a\le r\le L/8 .
$$
Indeed sum (8) on dyadic intervals from $2r$ to $s_1$ with the extra weight $1/s$. For the last partial interval one may use $[s_1/2,s_1]$, staying within the range of (8). In the one-end case choose $s_1$ tending to infinity by the same averaging and omit the first term. Finally
$$
 \int_r^{2r} e(s)\,ds=P(r)-P(2r)+
              \int_r^{2r}(2q_m+4q_b)\,ds .
$$
This proves (2) by (8), with $r_0=2a$.

## 5. Interpretation and limits

In the internally constant pure three-dimensional gauge sector all scalar and nonparallel estimates can be dropped. Then $P'=-e$, and the two inequalities in (10) have zero right side. The annular estimate holds in that sector with $CE$ replacing the coefficient of $1/r$ by averaging the initial radius over $[a,2a]$, without a small-field bound or an Abelian restriction. For a smooth field on all of three-space of finite energy with no caps, the same identity applied from zero to infinity forces zero curvature. This is consistent with the smooth widening trial being off shell.

[A local argument](W17-EMPTY-ANNULUS.md) also rules out bounded cost for power-law widths without a global small-field hypothesis under smooth exterior equations and vacuum holonomy at infinity.

The theorem includes the massless scalar directions in the small flat-bundle branch. Replacing the transverse energy of the trial by a stationary energy is a real further restriction. A bounded sequence with the indicated signal would have to leave the hypotheses, for instance through a localized source outside the balls, a large change of internal connection, or a different stress equation. The result is silent on the energy of doing so. In particular it does not control the full systems with torsionful gravity, dilaton, three-form coupling or gauge currents on the seven-planes. Nor does it prove existence or a positive asymptotic tension when only a shrinking angular aperture is required.

AI-generated research note. Internal checks only.
