# A sharp transverse size test for electric lifting

**Conditional result.** Work with the six-dimensional long-pole and soft coupling hypotheses of the [gravitational Ward calculation](quadrupole.md). Assume also rotational covariance and holomorphy along the indicated null transfer at the origin. Write $D=M^2-Z^2>0$ in Einstein units. In light-front spin frames the normalized graviton matrix reduces to the identity and just **one transverse quadrupole**, after averaging any extra superspin multiplicity. Its dimensionful coefficient is
$$
 h=\frac{\sqrt2 D'-D}{D^2}
   =-\left(1+\sqrt2\,\frac{d}{d\Phi}\right)\frac1D .                   \tag{1}
$$
With the positive transverse measure hypothesis in §4, its mean square radius in a specified four-vector block obeys the sharp inequalities
$$
                -\frac{R_V^2}{6}\ \le\ h\ \le\ \frac{R_V^2}{18} .        \tag{2}
$$
In particular a perturbative string state becoming long with a vanishing string-unit gap $\Delta$ at weak coupling requires $\limsup \Delta R_{V,\rm str}^2\ge12$. A gap smaller than every power requires this limsup to be infinite. Conversely **every real value** of $h$ is compatible with positivity of a transverse measure. We exhibit extremizers.

These statements concern a possible route to protecting the [zero-character levels](characters.md) in the order-five island. They give a test for the interacting dynamics. The hypotheses on the particle and its size have not been established there.

## 1. Choosing spin frames

Use $f=e_0+e_3$, $n=e_1+i e_2$, $k=\tau n$, $K=\Sigma_1+i\Sigma_2$ and $F=I+\Sigma_3$ in the [Clifford conventions](quadrupole.md#2-the-massless-matrix-element). The real transverse space $V$ has axes $1,2,4,5$. For transverse $a$, the null rotation fixing $f$ has infinitesimal action
$$
                 v\mapsto -(f\cdot v)a+(a\cdot v)f .
$$
Its exponential takes $M e_0$ to $M(e_0+a+a^2 f/2)$ and fixes $-p\cdot f=M$ on that orbit. Use this transformation to transport spin frames from rest to $a=\pm k/(2M)$. For null $a$, the boost using $e_0$ instead of $f$ commutes with the remaining spatial rotation because $a^2=0$. The latter has spinor generator $\pm\tau\Omega/(2M)$ with $\Omega=\Sigma_3 K/2$. In particular the massive supercharges in the new frames act on a parameter $\epsilon$ by
$$
 Q^\pm_{\rm LF}(\epsilon)=Q^{\rm rest}\left[
   (I\mp\tau\Omega/(2M))(I\pm\tau K/(4M))\epsilon\right]
 =Q^{\rm rest}\left[(I\pm\tau K F/(4M))\epsilon\right].                 \tag{3}
$$
Here $Q^{\rm rest}(\epsilon)=\gamma(c\epsilon)$, $\gamma(u)=\sum u_i\gamma_i$, and $c$ has entries $c_+=\sqrt{M+Z}$ on the first eight indices and $c_-=\sqrt{M-Z}$ on the last eight.

Take the normalized partial trace over any multiplicity of the irreducible massive Clifford module **in these frames**. This preserves the Ward equations and covariance, since the charges act on the Clifford factor and rotations act on both factors by conjugation. Fermion parity on the remaining module grades the traced equations as usual. It is sufficient to pass back to canonical frames on the Clifford factor alone. With
$$
 J=\tfrac14\sum_{ij}\Omega_{ij}\gamma_i\gamma_j,
 \qquad A_{\rm can}(v)=e^{\tau J/(2M)}A_{\rm LF}(v)e^{\tau J/(2M)},       \tag{4}
$$
the Ward actions are the [canonical ones](ward-vertex.md). Indeed $[J,\gamma(u)]=\gamma(\Omega u)$. The new canonical matrix has the same static spin average as the original one. We keep the left polarization $f$ fixed throughout.

For any right boson with no 1 or 2 component, the normalized trace in these canonical frames is a scalar under rotations in the 12 plane. These rotations multiply $\tau$ by a phase. Holomorphy therefore makes the trace constant, equal to the static value
$$
 \ell(v)=M v^0-Zv^9+\beta(-v^0+v^3),\qquad \beta=M/4+M'/\sqrt2 .
$$
Those bosons span the transverse quotient. The trace on fermions vanishes.

## 2. Twelve commuting directions

In the canonical Ward system every parameter in $\ker K$ gives a vanishing action on the massless module, as follows directly from the two massless maps. Its incoming and outgoing charges coincide. Thus the even graviton matrix commutes with $\gamma(c\ker K)$. In the [exterior description](ward-vertex.md#1-solving-by-exterior-degree) it belongs to the exterior algebra on $c^{-1}\operatorname{im} K=\operatorname{im} K$. This eight-dimensional space is totally isotropic, so Clifford products there are just wedge products. The generator $J$ belongs to its second exterior power. Products in (4) therefore preserve the constant coefficient.

For the right polarization $f$ in the light-front frames, all of $\ker F$ also has zero soft action and coincident charges by (3). The sum $\ker K+\ker F$ has dimension twelve. The even matrix now belongs to the exterior algebra on
$$
            c^{-1}(\operatorname{im} K\cap\operatorname{im} F),
$$
of dimension four. Only degrees zero, two and four are possible.

The canonical degree-two coefficient on $i<j$ from the Ward recursion is
$$
 \frac{\ell(Q_j(k)Q_i(k)f)-\tau c_j^2 K_{ji}\ell(f)/(2M)}
      {4c_i c_j}
 =\frac{\tau(\Sigma_3 K)_{ij}}4 .
$$
Indeed the soft product gives $\tau c_j^2(KF)_{ji}$ under $\ell$, since $f\cdot Q_j Q_i f=0$. After the subtraction only equal blocks of $c$ contribute. Thus the degree-two term is exactly $\tau J$. The degree zero is $M$. Passing to the light-front frames cancels the degree-two term.

Let $U$ be the last eight rows of the columns $0,2,4,6$ of $K$, with zero-based indexing. Its columns are the four vectors $(1,r_j)$ on disjoint consecutive pairs, with $r=(-i,-i,-i,i)$. Set
$$
 W=c_-c^{-1} F\binom{0}{U},\qquad W=(w_1,w_2,w_3,w_4),\qquad
 d=1+c_-^2/c_+^2=\frac{2M}{M+Z}.
$$
These columns span the allowed four-space, with $W^t W=0$ and $W^\dagger W=2dI$. Their rows $S=(8,10,12,14)$ form the identity. In the canonical matrix the degree-four coefficient on $S$ is $\tau^2\mathcal H/M$ by the [four-charge trace](quadrupole.md#3-pulling-four-charges-through-the-full-trace). The contribution from $M\exp(\tau J/M)$ on those indices is $\tau^2/(16M)$ since $\operatorname{Pf}(\Omega_{S,S})=1/4$. Consequently the entire answer is
$$
 \frac{A_{\rm LF}(f)}M=I+
     \frac{\tau^2}{M^2}\left(\mathcal H-\frac1{16}\right)
                  \gamma(w_1)\gamma(w_2)\gamma(w_3)\gamma(w_4).          \tag{5}
$$

## 3. The vector block and sign

The real isometry
$$
                 x\mapsto \frac{c_-}{\sqrt d}c^{-1}F\binom{0}{x}
$$
identifies an eight-dimensional Clifford factor with the last eight rest directions, equivariantly for $\operatorname{Spin}(V)$. The other eight commute with even products on this factor. On the eight real directions the transverse rotation group acts through two real four-spaces, one for each chiral doublet. For example the product of the four transverse spatial Clifford matrices splits them by chirality, each eigenspace having real dimension four. The corresponding complex 16-state Clifford module restricts as
$$
 [(\mathbf2,\mathbf1)+2(\mathbf1,\mathbf1)]
 \otimes[(\mathbf1,\mathbf2)+2(\mathbf1,\mathbf1)] .
$$
Indeed on each real four-space the acting $SU(2)$ is one factor in $\operatorname{Spin}(4)$, and its Dirac spinor is one doublet and two singlets. In particular there is a single copy of $V_{\mathbb C}=(\mathbf2,\mathbf2)$. Under rotations in the 12 plane only that vector has weights $+1,-1$, each once. All other weights are $0,\pm1/2$.

The product in (5) carries twice the weight of $n$ by covariance, so its action must be a scalar times $n n^t$ on this vector and zero on its complement. This also follows by viewing the four columns as the weight space in $\operatorname{im} K$ on the chosen factor. To fix the sign, use the rotation $P$ by $\pi$ in the 24 plane, so $n^t P n=2$. On the real eight directions use $B=(\Sigma_2\Sigma_4)_{8:16,8:16}$. It is skew, with four disjoint signed pairs. Its lift to the 16 states is the product over the nonzero pairs $i<j$ of
$$
                 (1+B_{ij}\gamma_i\gamma_j)/\sqrt2 .
$$
This is the exponential obtained by integrating the spin generator through $\pi$. In these expressions the gammas refer to the real eight-space. Multiplication by the four Clifford columns of $U$ and extraction of the scalar term gives $\operatorname{Pf}(U^t B U)/4=-1$. The ordinary trace is $-16$. Restoring the four factors $\sqrt d$ gives coefficient $-8d^2$ in front of $n n^t$. The [matrix check](checks/lightfront.py) computes the trace with the full 16-state spin matrices too.

On this vector block, separately for every state of the spectator Clifford module, (5) reads
$$
                    I+\tau^2 h\, n n^t,\qquad
 h=-\frac{8d^2}{M^2}\left(\mathcal H-\frac1{16}\right).
$$
Here $t$ means ordinary transpose, so $n^t n=0$. Substituting $8(M-Z)^2\mathcal H/M=3M/4-M'/\sqrt2-Z$ and $Z'=-Z/(2\sqrt2)$ proves (1). A useful check is that constant $D$ gives $h=-1/D$ whereas $D\propto e^{\Phi/\sqrt2}$ gives zero.

## 4. What positivity would imply

Assume that the vector block, averaged over the spectator space, is matched to a positive Hermitian matrix measure $\mu$ on the transverse $\mathbb R^4$, with $\int d\mu=I_4$, by the expansion of
$$
                          \int e^{i q\cdot b}\,d\mu(b) .
$$
Require finite second moments and agreement of the **traceless second Taylor coefficient** with (5) for all rotated null directions. Trace terms proportional to $q^2$ drop out. This is a matching assumption at real spacelike transfer. Only the quadratic polynomial needs evaluation on complex vectors. Assume rotation covariance or average over the simultaneous rotation of space and polarization, which preserves the stated matching and the trace radius.

For context on transverse momentum densities see [Abidin and Carlson](https://arxiv.org/abs/0808.3097v1) and for averaged null energy in flat-space quantum field theory see [Hartman, Kundu and Tajdini](https://arxiv.org/abs/1610.05308v1). We have **no derivation** of this positive measure or its matching in a string vacuum with dynamical gravity. In particular massless cuts, gravitational dressing and subtraction prescriptions matter.

Write $b=r\omega$ with normalized spherical measure $d\sigma$ on $S^3$. Away from zero the stabilizer of $\omega$ forces
$$
 d\mu=\left[\omega\omega^t\,d\alpha(r)
                   +(I-\omega\omega^t)\,d\beta_V(r)\right]d\sigma,
 \qquad d\alpha,d\beta_V\ge0 .
$$
This follows by disintegration against the trace measure and invariance of the two inequivalent stabilizer summands. A possible atom at zero is scalar. Define $x=\int r^2d\alpha$, $z=\int r^2d\beta_V$. The ordinary trace divided by four gives
$$
 R_V^2=\tfrac14\int |b|^2\operatorname{Tr}(d\mu)=(x+3z)/4 .
$$
On $S^3$ the second moment of $n\cdot\omega$ vanishes and
$\int (n\cdot\omega)^2\omega\omega^t\,d\sigma=n n^t/12$ by the isotropic fourth moment. The Fourier coefficient is therefore $h=(z-x)/24$, giving (2).

Both bounds are attained, including the matching of every on-shell higher Taylor term. For $h<0$ take the angular matrix $4\omega\omega^t$ at $r^2=-6h$. For $h>0$ take $4(I-\omega\omega^t)/3$ at $r^2=18h$. The identity at the origin works for zero. Angular integration of $(n\cdot\omega)^l$ against either matrix vanishes for $l>2$ because an odd moment vanishes and every remaining pairing includes $n^t n$. Extend by the identity at the origin on the other spin blocks. These are positive matrix measures, without a claim to realize a microscopic stress tensor.

## 5. Consequences in string units

Put $g=e^{-\Phi/\sqrt2}$, $\Delta=D/g$, $h_{\rm str}=g h$ and $R_{V,\rm str}^2=g R_V^2$, with fixed internal moduli. For $B=1/\Delta$,
$$
            g\,\frac{dB}{dg}-2B=h_{\rm str},\qquad
            \frac{d}{dg}(B/g^2)=h_{\rm str}/g^3 .                      \tag{6}
$$
Local integrability of $R_{V,\rm str}^2$ up to a nonzero finite endpoint rules out $\Delta\to0$ there. If $\Delta\to0$ as $g\downarrow0$ and $\Delta R_{V,\rm str}^2$ were eventually bounded above by a constant less than 12, then $g\,d\log B/dg$ would be strictly positive by (2). This contradicts $B\to\infty$. More generally any eventual finite bound gives at most power growth of $B$ by integration. A positive gap flat to all perturbative orders requires unbounded $\Delta R_{V,\rm str}^2$ along a sequence.

The conclusion needs genuine control of the radius or a direct bound on the signed traceless coefficient. Positivity alone allows even a nonperturbatively large quadrupole. A pole lost in the continuum would require an independent analysis.
