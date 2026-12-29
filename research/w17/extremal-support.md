# Regular black holes near a central-charge zero

**29 December 2026.** The [real conifold chamber](real-conifold.md#4-counterexample-test-and-its-obstruction) gives primitive test charges $q$ with arbitrarily small nonzero central mass $|Z(q)|$ at one fixed smooth vacuum. Consider any norm $H$ on the marked real charge space. Necessarily $H(q)\to\infty$ along a sequence with $|Z(q)|\to0$. We prove the following separation in two-derivative gravity.

* Every regular static spherical extremal flow of charge $nq$ in §1 has ADM mass per unit $n$ at least $cH(q)$, for a fixed $c>0$. Deep excursions of the scalars cannot remove this bound. The corresponding supersymmetric single-center flow reaches a regular zero very close to its starting point.
* Under the initial-data hypotheses in §§2–4 the same **linear support** holds for arbitrary spatial dependence, momentum, several horizons and mixed abelian gauge couplings. The proof only uses couplings near the asymptotic vacuum. There is a sharp local algebraic test on a two-component map of the gauge fields for the charged energy condition used in this argument.

Thus excluding BPS particles by a positive mass floor leaves open a growing interval of masses for a qualifying particle, whenever large regular holes in these directions supply the comparison. See [Etheredge et al., (1.1) and the paragraph before (1.2)](https://arxiv.org/pdf/2502.14951v1#page=3) and [Reece–Rudelius, (1)–(2)](https://arxiv.org/pdf/2603.04494v1#page=2). This result does not assume a charged spectrum, prove regular black holes exist in every direction, or specify a replacement extremality test in their absence.

## 1. A local bound for spherical flows

Work in units with Newton's constant one. In the normalization of [Denef, (3.10)–(3.19)](https://arxiv.org/pdf/hep-th/0005049v2#page=8) let $z$ denote the scalar position with line element $g_{a\bar b}dz^a d\bar z^b$, $U$ the logarithm of the lapse and $\tau=1/r$. The positive charge quadratic form is
$$
       V_z(q)=\tfrac12\|q\|_{\rm Hodge}^2
             = |Z|^2+|\nabla |Z||^2
$$
with the second equality where $Z\ne0$. The gradient uses the real line element above. Consider the extremal equations
$$
 \dot U^2+|\dot z|^2=e^{2U}V_z(q),\qquad
 \ddot U=e^{2U}V_z(q),\qquad
 U(0)=0,\quad z(0)=z_0,\quad -\dot U(0)=M .                         \tag{1}
$$
For a regular horizon $U\to-\infty$, so $\dot U\le0$ by convexity. Let the closed geodesic ball of radius $R\le\pi/2$ around $z_0$ lie in a smooth marked patch. Put $m_R(q)=\inf_{z\in\bar B_R}\sqrt{V_z(q)}$. Then
$$
       \boxed{ \quad m_R(q)\sin R\ \le\ M\ \le\ \sqrt{V_{z_0}(q)} .\quad }  \tag{2}
$$
Indeed the increase of $\dot U$ along a segment equals its length in the metric
$$
                    V_z(q)(d\rho^2+\rho^2 ds_z^2),\qquad \rho=e^U .
$$
The function $\rho\,m_R(q)\sin(R-d(z_0,z))$ is Lipschitz with differential norm at most one in this metric inside the ball, as also follows directly along every absolutely continuous path from $|d'|\le|\dot z|$. It vanishes at the first exit, or tends to zero as $\rho\to0$ if there is no exit. Integrate from the start and use $-\dot U\ge0$. The upper bound is the initial constraint. Compactness gives $m_R(q)\ge c_R H(q)$ uniformly on all real charges. Compare the spherical excursion bounds and angular variable of [Heidenreich–Lotito, §3.2, (3.35)–(3.40)](https://arxiv.org/pdf/2607.12020v1#page=21).

There is a quantitative obstruction on the BPS branch. Write $f=|Z|$, $b=f(0)/H(q)$ and suppose $b>0$ is small. The equations are $\dot U=-e^U f$, $\dot z=-e^U\nabla f$. While $f>0$ and the path is in the ball,
$$
         -\dot f=e^U(V_z(q)-f^2),\qquad
           |\nabla f|\ge H(q)\sqrt{c_R^2-b^2}.
$$
Hence the traveled scalar distance is $O(b)$, the lapse change $|U|$ is $O(b^2)$ by dividing the two scalar equations for $U,f$, and the initial smallness prevents exit. A zero is reached in $\tau=O(b/H(q))$. The scalar path converges by the length estimate. At a zero the special-geometry identity gives a nonzero covariant derivative of $Z$, hence a regular zero in the full complex-structure family. No forward continuation of this branch at an ordinary regular point can have $f$ increasing, and staying at zero violates the flow and constraint. See [Denef, §4.1.3](https://arxiv.org/pdf/hep-th/0005049v2#page=16). This is a statement about the single-center flow. The separate [spectral descent argument](support-descent.md) requires assumptions on particles and their splittings.

## 2. A mass bound from one gauge pair

Now abandon spherical symmetry and stationarity. Use a scalar target with Riemannian metric and a flat real charge bundle $V$ with symplectic form $\omega$ and smooth compatible positive metrics $\langle\ ,\ \rangle_z$ and complex structures $J_z$,
$$
                \omega(x,y)=\langle J_z x,y\rangle_z .
$$
The metric square of $q$ plays the role of $V_z(q)$ in (1), with the symplectic normalization chosen accordingly. For example in (1) use half the Hodge product and the matching half intersection form with consistent sign. Use a smooth marked ball near $z_0$. The bundle can have monodromy outside this ball.

Consider smooth complete three-dimensional initial data $(\Sigma,g,K)$ with an asymptotically flat end, and weakly outer trapped boundary if present. Use the regularity, decay and integrability hypotheses of [Chruściel–Reall–Tod, Theorem 2.1](https://arxiv.org/pdf/gr-qc/0512116v1#page=4) for the effective fields constructed below. In particular their two divergences must be integrable on the slice. In an oriented spatial orthonormal frame write $Y_i=\partial_i z$, $u$ for scalar velocity, $X_i$ for the full electric displacement and magnetic flux vectors in $V$, and put
$$
   P(X)_i=2\omega(X_j,X_k)\qquad ((i,j,k)\text{ cyclic}).
$$
Use the following Hamiltonian and momentum constraints, with the sign of $u$ set consistently,
$$
\begin{split}
 \tfrac12(R_g-|K|^2+(\operatorname{tr} K)^2)
  &= |u|^2+\textstyle\sum_i(|Y_i|^2+|X_i|_z^2)+e,\\
 \operatorname{div}(K-g\operatorname{tr} K)_i
  &= 2\langle u,Y_i\rangle+P(X)_i+j_i,\qquad e\ge|j|.
\end{split}                                                        \tag{3}
$$
For example one standard gauge pair has norm square $E^2+B^2$ and momentum $2E\times B$. For static spherical data in the metric $e^{-2U}\delta$ the field is radial with size vector $e^{2U}q/r^2$. The scalar curvature $e^{2U}(4\Delta U-2|\partial U|^2)$ then gives exactly the first constraint in (3) with (1), $u=K=e=0$. Suppose $X$ is divergence-free in the flat bundle over the preimage of the marked ball, and
$$
            z\to z_0,\qquad
             q=\frac1{4\pi}\lim_{r\to\infty}\int_{S_r} X_\nu\,dS .
$$
We can for instance take $z-z_0=O_1(1/r)$ and $X=O_1(1/r^2)$ there, with the required higher decay. Integrability of the projected divergences on the other ends follows, for instance, from integrability of $|dz|^2+|X|_z^2$ there wherever the projection derivative is supported. On a cylindrical end with nondecaying flux one can instead use integrable decay of $|dz||X|_z$.

Choose a smooth bundle map $A_z:V\to\mathbb R^2$ supported inside the marked ball with $AJ=J_2 A$, where $J_2(E,B)=(-B,E)$, and $\|A\|<1$. Define
$$
          (E_i,B_i)=A_z X_i,\qquad
          S=(I-A^*A)^{1/2},\qquad W_i=S X_i.
$$
Use the flat derivative of $A$ in the domain and the ordinary derivative in its range. For each real unit covector $\theta$ on $\mathbb R^2$ define $D_\theta:V\to T_z^*$ by
$$
              (D_\theta w)(y)=\theta\big((d_y A)S^{-1} w\big).
$$
Here and below adjoints use the positive metrics. Impose the Hermitian inequality on complexified scalar covectors
$$
                    D_\theta(I+iJ)D_\theta^*\ \preceq\ I
                    \quad\text{for every }\theta .                   \tag{4}
$$
Then the ADM energy $m$ and momentum $p$ at the chosen end satisfy
$$
                   m\ \ge\sqrt{|p|^2+|A_{z_0}q|^2} .                \tag{5}
$$
The derivative of $J$ enters automatically through $dA$. All the conditions on $A$ are local, and (4) is automatic where $A$ vanishes on an open neighborhood.

## 3. The local matrix calculation

Since $S$ commutes with $J$, the energy and momentum of $X$ split exactly into those of the projected pair and those of $W$. Moreover
$$
          d=(\operatorname{div} E,\operatorname{div} B)
                =\sum_i (d_{Y_i} A)X_i .
$$
In the normalization of [Theorem 2.1, (2.6)–(2.9)](https://arxiv.org/pdf/gr-qc/0512116v1#page=5), it suffices to verify
$$
 |u|^2+\sum_i(|Y_i|^2+|W_i|^2)
   \ \ge\
 \sqrt{|(2\langle u,Y_i\rangle)_i+P(W)|^2+4|d|^2}.                \tag{6}
$$
The remaining $(e,j)$ preserves this condition by the triangle inequality. Then the effective charges are $A_{z_0}q$, by the decay, giving (5).

We give the details of the null limit in (6). By duality test the right side against the unit vector $(r e_3,\sqrt{1-r^2}\theta)$ after an oriented spatial rotation, $0\le r<1$, and take the limit for $r=1$. Write $D=D_\theta$ and $s=\sqrt{1-r^2}$. Subtracting the pairing leaves a square $|u-rY_3|^2$ and the longitudinal terms
$$
               s^2|Y_3|^2+|W_3|^2-2s(D W_3)(Y_3),
$$
nonnegative since $\|D\|\le1$ by taking real parts of (4). Minimize the transverse part over $Y_1,Y_2$. It remains to check
$$
  |W_1|^2+|W_2|^2-2r\langle J W_1,W_2\rangle
    \ \ge\ (1-r^2)(|D W_1|^2+|D W_2|^2).
$$
On $w=W_1+iW_2$ the left side is $w^*(I-irJ)w$ in orthonormal coordinates. Since $(I-irJ)^{-1}=(I+irJ)/(1-r^2)$, the inequality for all $w$ is equivalent to
$$
                       D(I+irJ)D^*\preceq I .
$$
This follows by linear interpolation between (4) and its conjugate. Conversely, requiring (6) for arbitrary pointwise values with the given derivative and zero extra matter forces (4) by taking $r\uparrow1$ after the transverse minimization. This necessity concerns this particular energy test only.

A useful sufficient condition is $\|D_\theta\|\le1/\sqrt2$ since $\|I+iJ\|=2$. Merely checking $\|D_\theta\|\le1$ can fail. With one complex gauge pair and two real scalars take $A$ at the origin zero, given near it by complex multiplication by $\tfrac45(y_1-i y_2)$ in flat scalar coordinates. The derivative for the first real output is $\tfrac45 I$, and the other unit output choices give the same norm. The largest eigenvalue at $r=9/10$ is $\tfrac{16}{25}(1+9/10)>1$. The failure is possible even as the unprojected matter satisfies its usual energy condition.

## 4. Uniformity and exclusions

Fix a cutoff $\chi$ identically one near $z_0$ and supported in the marked ball. For any flat real covector $\ell$ of norm one at $z_0$, take
$$
               A_z x=\varepsilon\chi(z)(\ell x,-\ell J_z x).
$$
This is complex linear. Both $\|A\|$ and the operator norms of its derivatives are $O(\varepsilon)$ uniformly in $\ell$ by compactness. For one sufficiently small $\varepsilon>0$, $\|A\|\le1/2$ and $\|D_\theta\|\le1/\sqrt2$ everywhere for every choice of $\ell,\theta$. Choose $\ell$ dual to the unit direction of $q$ at infinity. We obtain
$$
                 m^2-|p|^2\ge\varepsilon^2 |q|_{z_0}^2 .             \tag{7}
$$
One cutoff suffices uniformly on a smaller closed ball where it is one. Only the asymptotic marking and the couplings on the supporting patch enter the constant. The proof permits arbitrary behavior farther away provided the data and energy hypotheses continue to hold. Bounds of the same form survive sums of rest masses for charges adding to $q$.

An explicit source for the abelian flux inside the patch would add $A_z\operatorname{div}X$ to the divergence. For example, one could allow it with the stronger residual condition $e\ge\sqrt{|j|^2+4|A_z\operatorname{div}X|^2}$ using the same triangle inequality. This requirement already controls the mass of charged matter there. Applying it to an unknown particle spectrum would beg the question. The inequalities above concern regular classical comparison objects with the specified exterior, without a condition on such a spectrum. They do not cover arbitrary singular cores or higher-derivative theories.

The [checks](checks/extremal_support.py) test the complex-linear projection, the transverse Schur complement, an explicit failure of the real norm criterion, and the local radial barrier. The analytic and physical hypotheses are separate.
