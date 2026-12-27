# W17 · The magnetic energy of a unit transfer at wall contact

27 December 2026 · [Screened slab](W17-SCREENED-SLAB.md) · [Wall spreading](W17-WALL-SPREADING.md) · [Nonlinear response](W17-NONLINEAR-RESPONSE.md) · [Audit](W17-TRANSFER-AUDIT.md)

**Scope.** A projective change of frame at one point is imposed. The only dynamical fields in this minimization are a seven-plane gauge connection and its wall trace. The bulk can be fully non-Abelian. We impose trivial tangential connection at the other end, the gauge condition of the split magnetic problem. For the full pole, scalar fields, defect work and the distinction between arrival and disappearance see §§5–6 below and [the slab calculation](W17-SCREENED-SLAB.md).

Three conclusions follow.

* The bare contact energy diverges. A prescribed smooth radial wall profile has a sharp, explicitly computable finite part after the universal magnetic subtraction.
* When the wall is free to adjust, a local positive power cost has a threshold at power two. Above two we solve the minimization by a scalar nonlinear boundary problem, even allowing arbitrary angular dependence and colour rotations. The finite part changes sign exactly once as the coupling increases. The quadratic cost alone gives infimum minus infinity after the same subtraction.
* A positive covariant wall kernel controlling one derivative of curvature gives a finite lower bound. In the split Cartan calculation the exact minimized spectral formula recovers the reflecting boundary condition and its finite self-energy.

These are results for specified magnetic functionals. The short-distance cost of changing the source type is an additional observable.

## 1. Holonomy gives a sharp scalar bound

Write $t=H-s$, with the Wilson wall at $t=0$, the other wall at $t=H$ and $(r,\theta)$ polar coordinates in the transverse plane. Divide by the common longitudinal volume. Use Hermitian generators with the fundamental trace norm. Put

$$
 P=\operatorname{diag}(2,-1,-1)/3,\quad z=e^{2\pi i P},
 \quad \mathcal D=2\pi\|P\|,\quad C=\frac{\pi\|P\|^2}{g_7^2},
 \qquad \|P\|^2=2/3 .
$$

All statements hold for the opposite orientation. The bi-invariant distance from $1$ to $z$ in $SU(3)$ is $\mathcal D$. Indeed a shortest logarithm has three entries in $-1/3+\mathbb Z$ in units of $2\pi$, of sum zero and least squared norm. They are precisely the permutations of $P$. Each initial segment of this geodesic is minimizing.

The regular bulk frame lifts to $SU(3)$ including the axis for $t>0$. The regular wall frame lifts on the whole plane. On the punctured top their transition has the projective winding of $e^{iP\theta}$, so the lifted circle holonomies differ by $z$ up to conjugation. Orient them by $W_{\mathrm{bulk}}=z^{-1}W_{\partial}$ up to conjugation. Require smooth fields away from the puncture, with finite energy outside each small hemisphere. The magnetic energy and test function are

$$
 E_\epsilon=\frac{1}{2g_7^2}\int_{r^2+t^2>\epsilon^2}
 \sum_{i<j}|F_{ij}|^2\,d^3x,\qquad
 u(r,t)=\mathcal D^{-1}d(1,W_{\mathrm{bulk}}(r,t)).
$$

Indices in the energy are orthonormal. In a frame parallel along the base point path, the derivative of a circle holonomy is a parallel-transported integral of curvature. Conjugation does not affect the distance. By the metric derivative and Cauchy–Schwarz, for $i=r,t$ in coordinate components,

$$
 \mathcal D|\partial_i u|\le\int_0^{2\pi}|F_{i\theta}|\,d\theta,\qquad
 E_\epsilon\ge C\int_{r^2+t^2>\epsilon^2}|\nabla u|^2\,\frac{dr\,dt}{r}.
 \tag{1}
$$

See [Chanillo and Van Schaftingen](https://arxiv.org/abs/1905.01869) for the curvature control of holonomy. The distance is Lipschitz even at its cut locus, so the inequalities hold almost everywhere. The bottom and axis values are zero. At the upper corner the top trace tends to one. Moreover,

$$
 f(r)=-u_r(r,0)/r,\qquad
 |f(r)|\le\frac{1}{2\pi}\int_0^{2\pi}\frac{|F_\partial(r,\theta)|}{\|P\|}\,d\theta .
 \tag{2}
$$

Here $F_\partial$ is the regular wall magnetic field. The angular connection $A=-P u\,d\theta$ in the bulk and $P(1-u(r,0))\,d\theta$ in the regular wall frame realizes equality in the **energy** comparisons with the scalar function used to construct it. This construction need not recompute the same distance if a trial scalar leaves $[0,1]$.

Two independent consequences check the topology. A small hemisphere and the top disk have holonomies differing by the centre. Integrating the curvature bound from their respective centres gives

$$
 \int_{\mathrm{hem}(b)}|F|\,dS
 \ge \left(\mathcal D-\int_{\mathrm{disk}(b)}|F_\partial|\,d^2x\right)_+ .
$$

Cauchy–Schwarz on area $2\pi b^2$ and integration in $b$ give $E_\epsilon\ge C/\epsilon-O(1)$ uniformly on bounded wall $L^p$ sets for $p>2$, since the disk loss is $O(b^{2-2/p})$. For a fixed smooth wall the same conclusion holds. Conversely the remote part of (1) bounds the energy below by

$$
 \frac C H\int_{r_0}^\infty
 \frac{d(1,z^{-1}W_\partial(r))^2}{\mathcal D^2}\frac{dr}{r},\qquad r_0>\epsilon .
$$

Thus a limiting lifted holonomy at infinity must equal $z$. An arbitrary return to the trivial lift at infinity is incompatible with this single puncture and the other plate fixed.

## 2. Fixed trace and the finite part

Prescribe the regular wall connection $P h(r)d\theta$ with $0\le h\le1$, $h(0)=0$, $h(\infty)=1$, $f=h'/r$. First take $f$ smooth radial of compact support. The formulas also hold for the rational profile in §3. The normalized top distance is exactly $1-h$. Define

$$
 U(k)=\int_0^\infty r f(r)J_0(kr)\,dr,\qquad m(k)=1-U(k).
$$

The infimum of $\liminf_{\epsilon\to0}(E_\epsilon-C/\epsilon)$ over all such bulk fields equals

$$
 \boxed{\quad E_{\mathrm{mag,fin}}[h]=C\int_0^\infty
       \big[m(k)^2\coth(kH)-1\big]\,dk .\quad}
 \tag{3}
$$

It is attained. The scalar minimizer and its conjugate potential are

$$
 \begin{aligned}
 u_0(r,t)&=r\int_0^\infty m(k)J_1(kr)
                \frac{\sinh(k(H-t))}{\sinh(kH)}\,dk,\\
 \Phi_0(r,t)&=\int_0^\infty m(k)J_0(kr)
                \frac{\cosh(k(H-t))}{\sinh(kH)}\,dk .
 \end{aligned}
 \tag{4}
$$

The scalar solves $u_{rr}-u_r/r+u_{tt}=0$ with the stated Dirichlet data by Hankel inversion. The singular part comes from $m=1$ in infinite depth. It is $u_D=1-t/b$, $\Phi_D=1/b$, $b=\sqrt{r^2+t^2}$. The equations $\Phi_r=u_t/r$, $\Phi_t=-u_r/r$ fix the signs. Consequently the top outward derivative of $\Phi_0$ is $2\pi\delta_0-f$ in planar coordinates. At the bottom it vanishes. The term $2\pi\delta_0$ comes from the puncture, with the opposite term from the smooth field. Near the corner $u_0-u_D=O(r^2)$ with radial derivative $O(r)$ and depth derivative $O(r^2)$, by (4) after subtracting the half-space kernel. The scalar potential has a continuous regular part there.

**Cutoff and minimality.** On $t>\eta$, Hankel Parseval of orders zero and one gives the magnetic energy divided by $C$ as

$$
 \int_0^\infty m^2
 \frac{\sinh(k(H-\eta))\cosh(k(H-\eta))}{\sinh^2(kH)}\,dk .
$$

Subtract the infinite half-space Dirac integral $\int e^{-2k\eta}dk=1/(2\eta)$. At high $k$ the difference is bounded by a constant times $|U|+U^2+e^{-kH}$ for $\eta<H/2$. At zero $m=O(k^2)$ for compact support and $O(k^2(1+|\log k|))$ for §3. Dominated convergence gives (3). For the spherical cutoff the Dirac integral is $1/\epsilon$, since the angular integral of $\sin\vartheta$ on the half meridian equals one. The difference of the two energy densities is locally integrable by the corner estimates. Thus the finite parts agree.

For any competitor subtract $u_0$ and expand the scalar energy. The cross term vanishes by integration by parts. At the small hemisphere the radial derivative of $u_D$ is zero, the remainder is $O(r)$ and the distance is bounded. At the axis a regular lifted connection has $u=O(r^2)$ on compact sets off the puncture. At infinity use the bottom condition, vertical Poincaré and a radial cutoff on $[L,2L]$ to make the error tend to zero. This leaves the nonnegative weighted Dirichlet integral of the difference. The Cartan field from (4) attains the result, with regular axis and the prescribed transition. No colour alignment was required of the competitors.

## 3. Example with a freely chosen size

Use the seven-plane analogue of the [instanton trace on the nine-block](W17-WALL-SPREADING.md). Matching the sizes is a trial choice. Let $h=r^2/(r^2+\rho^2)$, so $f=2\rho^2/(r^2+\rho^2)^2$, $U=xK_1(x)$ with $x=k\rho$. Then

$$
 \frac{E_{\mathrm{mag,fin}}}{C}
 =\frac{3\pi^2/32-\pi}{\rho}
  +\int_0^\infty(1-U)^2(\coth(kH)-1)\,dk .
 \tag{5}
$$

Indeed $\int xK_1(x)dx=\pi/2$ and $\int x^2K_1(x)^2 dx=3\pi^2/32$ over the positive axis. The second term is positive and $O(\rho^4 H^{-5}(1+\log^2(H/\rho)))$ for $\rho/H\to0$, by the small-$x$ expansion and exponential decay of $\coth(kH)-1$. The negative coefficient in the first term concerns the finite part after removing the same isolated magnetic divergence at each size.

For instance adding a wall cost $C\int k R(k)U^2\,dk$ with $R=r_0+\kappa k^2\log(k^2/\mu^2)$ gives the following additional term in units of $C$,

$$
 \frac{2r_0}{3\rho^2}
 +\frac{8\kappa}{5\rho^4}
 \left[2\log\frac1{\mu\rho}+2\frac{I'(6)}{I(6)}\right],
 \qquad
 I(s)=\int_0^\infty x^{s-1}K_1(x)^2dx
 =\frac{2^{s-3}\Gamma(s/2)^2\Gamma(s/2+1)\Gamma(s/2-1)}{\Gamma(s)} .
$$

Here $s>2$. The last identity follows by two Schwinger parameters and a beta integral. It also gives the squared Bessel integral in (5).

## 4. Minimizing over the wall and the bulk simultaneously

Consider a local wall law, with exponent $1<p<\infty$ and coupling $\lambda>0$,

$$
 E_{\partial,p}=\frac{2C\lambda}{p}
 \int_{\mathbb R^2}\left(\frac{|F_\partial|}{\|P\|}\right)^p
 \frac{d^2x}{2\pi}.
$$

Define $M_p(H,\lambda)$ as the infimum, in units of $C$, of the finite magnetic part plus this cost, with the wall free. Take the limit at fixed field before taking the infimum. Then

$$
 \begin{array}{ll}
 1<p\le2:& M_p=-\infty,\\[2pt]
 p>2:& -\infty<M_p<\infty,\quad
 M_p(H,\lambda)=H^{-1}M_p(1,\lambda/H^{2p-3}).
 \end{array}
 \tag{6}
$$

For $p>2$ the infimum is attained in the finite-energy completion after subtracting a reference field. The scalar minimizer is unique. Its wall field is positive almost everywhere and integrable. It is characterized by the nonlinear Neumann condition

$$
 \boxed{\quad
 \Delta\Phi=0,\quad
 \partial_n\Phi\big|_{t=H}=0,\quad
 \partial_n\Phi\big|_{t=0}=2\pi\delta_0-f,\quad
 \Phi(r,0)=\lambda |f|^{p-2} f .\quad}
 \tag{7}
$$

In particular $f\sim(\lambda r)^{-1/(p-1)}$ at zero. Smooth compact wall profiles approximate the infimum. The point singularity of the limiting wall field distinguishes this local law from a kinetic response controlling high derivatives.

**Proof for $p>2$.** The hemisphere estimate already gives a finite lower bound after absorption of a linear $L^p$ loss in the power cost. The fixed-trace trial gives an upper bound. To identify the infimum exactly, choose (4) for a smooth compact reference density $f_0\ge0$ with $\int f_0 r\,dr=1$. Write $u=u_0+v$ and $e=-v_r(r,0)/r$, so $f=f_0+e$. Denote $L^p(r\,dr)$ by $L^p_r$. By (1), (2) and Jensen the desired scalar functional is a lower bound. Its exact expression is

$$
 \mathcal J(v)=E_{\mathrm{mag,fin}}[h_0]/C
 +\int|\nabla v|^2\,\frac{dr\,dt}{r}
 -2\int\Phi_0(r,0)e(r)r\,dr
 +\frac{2\lambda}{p}\|f_0+e\|_{L^p_r}^p .
 \tag{8}
$$

Indeed the upper cross term uses $\partial_n u_0/r=-\partial_r\Phi_0$. Integration along the trace gives (8), including the minus sign. The integrated endpoint term vanishes since $v(r,0)=O(r^2)$ for smooth wall data. For $p>2$ the same holds for the product $v(r,0)\Phi_0(r,0)$ in the completion since $v(r,0)=O(r^{2-2/p})$. At infinity $\Phi_0$ decays rapidly. For example its top Fourier symbol up to $2\pi$ is $m(k)\coth(kH)/k$, smooth at the origin with integrable high derivatives. Thus $\Phi_0(r,0)\in L^{p/(p-1)}_r$. If the scalar difference energy is infinite, the bounded cross term cannot compensate it.

Use the closure of smooth $v$ supported in radial annuli, zero at the bottom $t=H$, for the norm $\|\nabla v\|_{L^2(dr\,dt/r)}+\|e\|_{L^p_r}$. This includes the distance differences above with finite norms. Here are details of the density assertion. Vertical Poincaré controls $v$ in the same weighted $L^2$ space. At the axis use the one-dimensional Hardy inequality $\int v^2/r^3\,dr\le\int v_r^2/r\,dr$ for zero axis value, obtained by integration by parts. It controls the derivative of a radial cutoff near zero. At infinity use the weighted $L^2$ bound. For the boundary derivative of either cutoff use
$|v(r,0)|\le (r^2/2)^{1-1/p}\|e\|_{L^p_r(0,r)}$.
At infinity the ratio to $r^{2-2/p}$ also tends to zero by first splitting off a fixed compact part of $e$. Hence the additional derivative on the transition annulus, of order $|v|/r^2$, tends to zero in $L^p_r$. On a compact annulus approximate the trace in $W^{1,p}$, extend it by a smooth depth cutoff, and approximate the zero-trace remainder in $H^1$. The bottom trace stays zero.

The resulting space is a closed subspace of a product of reflexive spaces. The functional (8) is coercive, weakly lower semicontinuous and strictly convex. It has a unique minimizer. Every smooth approximant gives a Cartan trial with exactly that scalar energy and wall cost. This supplies the reverse inequality for the infimum, including competitors with a noncommuting wall. The uniqueness statement concerns the scalar problem only.

Interior variation makes $u$ weighted harmonic. Define $\Phi$ up to a constant by $\Phi_r=u_t/r$, $\Phi_t=-u_r/r$. Compatibility follows from the equation, and $\nabla(\Phi-\Phi_0)$ is square integrable in the ordinary slab. Equivalently solve for the conjugate on $r>0$ and extend the regular difference through the axis. On compact depth intervals the finite cylindrical Dirichlet integral gives local $H^1$ after fixing a mean, by radial integration and Cauchy–Schwarz with the logarithmic weight. A logarithmic cutoff removes the axis in the weak equation. The normal data follow from the trace of $u$. For the difference there is no additional point distribution in the normal trace, since it is locally $H^{-1/2}$ and $e$ is locally $L^p$. The reference supplies the specified delta. Variation by arbitrary annular top traces gives $\partial_r(\Phi-\lambda |f|^{p-2}f)=0$ there. Fix the additive constant by (7).

For clarity, (7) determines a nonnegative potential. The regular part is continuous at the puncture by the local Neumann potential for $L^p$ data with $p>2$ (convolution with $1/(2\pi r)$ after localization, plus a smooth remainder). Thus $\Phi$ is positive near the puncture. Its negative part has square-integrable gradient and top trace in $L^{p/(p-1)}$. It is in $L^2$ in the slab as well. Tile by unit base squares times the interval and apply Poincaré with the trace mean on each top face, then use $\ell^{p/(p-1)}\subset\ell^2$ for those means. Testing with the negative part and passing to infinity gives zero negative part by the sign in (7). In particular $f\ge0$, and the corner expansion gives the asserted asymptotic. Away from zero regularity of the trace first gives Hölder continuity of $\Phi$, then of $f$. The boundary point lemma rules out a zero at a regular top point since both the value and outward derivative would vanish. Finally $u(r,0)=1-\int_0^r f(a)a\,da$ is decreasing and belongs to $L^2(dr/r)$ at infinity by vertical Poincaré. Its limit is zero. This proves the flux normalization. The scaling follows by changing all lengths by $H$.

One can evaluate the minimum from the regular part $A=\lim_{b\to0}(\Phi-1/b)$ alone and one wall integral,

$$
 M_p=A-\left(1-\frac2p\right)\lambda\int_0^\infty f^p r\,dr .
 \tag{9}
$$

To see the small-sphere term, write $\Phi=1/b+\psi$. In a small hemisphere the flux of the regular part through the inner surface in the excised orientation is $-\int_{\mathrm{disk}}f$. Its contribution multiplied by $1/b$ tends to zero. The remaining regular energy can be integrated by parts in the weak sense with radial cutoffs. More explicitly, on a sequence of radii with $b\int_{\mathrm{hem}(b)}|\nabla\psi|^2\to0$, the product of $\psi$ with its normal derivative integrates to zero by boundedness and Cauchy–Schwarz. The leading term gives $1/b+A$ in angular units. The limit is independent of the sequence by (8) and the cross term with the explicit singularity, whose radial integral converges by continuity of the spherical mean. The far cutoff is justified by the same trace-mean estimate away from the puncture. The top gives $-\int\Phi f r\,dr$. Adding the wall cost proves (9).

**Sign.** For fixed $H$ the finite function of $\lambda$ is concave as an infimum of affine functions, hence continuous on the positive axis. It is strictly increasing by using the minimizer at the larger coupling and its nonzero wall norm. It tends to $-\infty$ as $\lambda\downarrow0$ by taking small fixed sizes in (5) and then lowering $\lambda$. For the other limit suppose along a sequence $\lambda\to\infty$ it stayed bounded above. The hemisphere bound on radii below a fixed $b_0<H$ gives a loss bounded by a constant plus a constant times $\|f\|_{L^p_r}$ on the Cartan minimizers. It follows that $\|f\|_{L^p_r}\to0$. Hence $u(r,0)\to1$ uniformly on every bounded interval. Outside $r=b_0$, vertical Poincaré now costs at least $H^{-1}\int_{b_0}^L u(r,0)^2\,dr/r$ for each $L$. Letting $L$ increase contradicts the bound. Thus there is exactly one zero. Its location depends on the subtraction prescription.

**Failure at and below two.** For $p<2$ the leading power of the trial cost in (5) is $\rho^{2-2p}$, too small to balance $-1/\rho$. At $p=2$ choose
$U_\delta(k)=e^{-\delta k}/(1+\lambda k)$.
It is a positive mixture $\int_0^\infty e^{-a}e^{-(\delta+\lambda a)k}\,da$ of Poisson profiles with $f_b=b/(r^2+b^2)^{3/2}$. Each wall is smooth, with $0\le h\le1$. Formula (3) still applies since $m=O(k)$ at zero. Its finite-depth correction stays bounded as $\delta\downarrow0$. The remaining integral with the wall cost is exactly

$$
 \int_0^\infty\frac{-2e^{-\delta k}+e^{-2\delta k}}{1+\lambda k}\,dk
 =-\lambda^{-1}\log(\lambda/\delta)+O_\lambda(1).
$$

Every field here has the same leading subtraction. The loss comes from a lack of a uniform lower bound on the finite term, without changing the quantized charge.

### The moving-cutoff problem at power two

One can also optimize **before** taking the limit, keeping the whole wall cost but only the bulk exterior to the hemisphere. In exactly the same transition sector,

$$
 \boxed{\qquad
 \inf\frac{E_\epsilon+E_{\partial,2}}{C}
 =\frac{1}{\epsilon}-\frac{1}{\lambda}\log\frac{\lambda}{\epsilon}
       +O_{H,\lambda}(1).
 \qquad}
 \tag{10}
$$

Thus even choosing a different wall and different colour orientation at every cutoff cannot keep the bare energy finite. The logarithmic correction has a sharp coefficient. The full wall-disk cost inside the equator is important to this statement.

To prove the lower bound fix $B<H$ positive and put
$g(r)=\int|F_\partial|\,d\theta/(2\pi\|P\|)$,
$D(b)=\int_0^b g(r)r\,dr$. The angular estimate in §1 and Jensen give

$$
 \begin{aligned}
 \frac{E_\epsilon+E_{\partial,2}}{C}
 &\ge\int_\epsilon^B(1-D(b))_+^2\frac{db}{b^2}
             +\lambda\int_0^B g^2r\,dr\\
 &\ge\frac1\epsilon-\frac1B+
    \int_0^B(\lambda g^2-2 w_\epsilon g)r\,dr,\qquad
 w_\epsilon=\frac1{\max(r,\epsilon)}-\frac1B.
 \end{aligned}
$$

Complete the square using
$\int_0^B w_\epsilon^2 r\,dr=\log(B/\epsilon)-1+\epsilon/B$.
This gives the lower bound, including its coefficient.

For the upper bound choose the Poisson mixture above with $\delta=\epsilon$. Its full finite part plus wall cost was just computed. To pass to the cutoff energy uniformly it suffices to bound the integral of the difference from the pure Dirac density inside $b<\epsilon$. From (4), for $\epsilon<H/2$,

$$
 |\nabla(u_\delta-u_D)|
 \le C_1 r\left(H^{-2}+\int_0^\infty kU_\delta(k)\,dk\right)
 \le C_1 r\big(H^{-2}+1/(\lambda\delta)\big).
$$

Indeed the difference between the strip and half-space kernels before the factor $k$ in the derivative is bounded by a constant times $e^{-kH}/(1-e^{-2kH})$ at these depths, and $|J_0|,|J_1|\le1$. Since $|\nabla u_D|=r/b^2$, the cross term in the weighted integral is $O(\epsilon(H^{-2}+1/(\lambda\delta)))$ and the squared correction is $O(\epsilon^3(H^{-2}+1/(\lambda\delta))^2)$. They are bounded at $\delta=\epsilon$. This proves (10). For $p>2$ the same lower-bound argument uses the dual power $p/(p-1)<2$, for which the integral of the dual weight stays bounded. A fixed smooth trial then gives $1/\epsilon+O(1)$.

### Leading dependence on the wall coupling

Write $\Lambda=\lambda/H^{2p-3}$. For $p>2$ there is a constant $a_p>0$ depending only on $p$ in these units such that

$$
 H M_p(H,\lambda)=
 \begin{cases}
 -a_p\Lambda^{-1/(2p-3)}(1+o(1)),&\Lambda\downarrow0,\\[2pt]
 \dfrac{\log\Lambda}{2p-2}+O_p(1),&\Lambda\to\infty.
 \end{cases}
 \tag{11}
$$

For small coupling rescale all lengths by $\lambda^{1/(2p-3)}$. At coupling one the minimum decreases weakly with depth, since a zero bottom trace can be extended by zero in the scalar completion. It has a uniform lower bound for depths greater than one by the small-hemisphere bound. Its limit is strictly negative by first taking $\rho$ large enough that the cost $O(\rho^{2-2p})$ is smaller than the magnitude of the negative term in (5), and then taking the depth to infinity. Define $-a_p$ to be this limit.

For large coupling set $H=1$, $\lambda=\Lambda$, $L=\Lambda^{1/(2p-2)}$. Use (5) with $\rho=L$. The wall cost is bounded and the finite-depth term is at most $\log L+O(1)$. Indeed $0\le xK_1(x)\le1$ by its derivative, and one can split the integral at $1/L$ and $1$, using $\coth k-1\le1/k$ and the small-argument estimate in §2. For a matching lower bound combine the hemisphere proof of (10) below $B=1/2$ with the disjoint cylinder $B<r<L$. Since the top distance is at least $(1-D(r))_+$, the cylinder costs at least $\int_B^L (1-2D(r))\,dr/r$. The new linear weight after taking $\epsilon\to0$ is

$$
 W(r)=(1/r-1/B)_++\big(\log(L/\max(r,B))\big)_+ .
$$

For $q=p/(p-1)<2$ the integral $\int W^q r\,dr$ is $O_p(L^2)$ by scaling in the logarithmic term. Pointwise minimization in $g$ of the linear loss plus the power cost subtracts at most
$(2/q)\Lambda^{-1/(p-1)}\int W^q r\,dr=O_p(1)$.
Thus the minimum is $\log L+O_p(1)$.

For a concrete sign test take $p=3$ and $H=1$. At $\lambda=3$ the unit BPST trial gives at most
$3\pi^2/32-\pi+\zeta(3)/2+8/5<0$.
Indeed $1-U(k)\le k$ since $1-\cos v\le|v|$, the average of $|\cos\theta|$ is $2/\pi$, and the first radial moment of $f$ is $\pi/2$. For the other sign let $B\uparrow1$, $L=e^{3/2}$ in the lower bound. Then
$\int W^{3/2}r\,dr\le2(3/2)^{3/2}+e^3\Gamma(5/2)/2^{5/2}<8.5$,
using $W\le3/(2r)$ on $(0,1)$ and extending the outer log integral to zero. Hence $M_3(1,529)\ge1/2-(4/3)(8.5/23)>0$. These bounds bracket the zero in one explicit wall model.

## 5. Kinetic response and the supersymmetric subtraction

Consider instead a wall cost $C\int kR(k)U^2\,dk$ on radial Cartan fields. In the bulk take the harmonic Cartan extension, allowing signed profiles. The scalar spectral minimum follows from completing the square in (3),

$$
 U_*(k)=\frac1{1+kR(k)\tanh(kH)},\qquad
 \frac{E_{*,\mathrm{fin}}}{C}=
 \int_0^\infty\left[\frac{kR(k)}{1+kR(k)\tanh(kH)}-1\right]dk .
 \tag{12}
$$

The remainder is $\int(\coth(kH)+kR(k))(U-U_*)^2\,dk$. For the strictly positive kernels (1) with $r_0>0$ or (10) of the [responding slab](W17-SCREENED-SLAB.md) the integrals converge. For instance $R\ge c k^2$ at large $k$ makes the large-$k$ error integrable. The transform $U_*$ has sufficient decay for continuous $f$, the first derivatives of $U_*$ at zero give $1-U_*=O(k^2)$, and (4) gives the minimizing field. It is also a limit of smooth trials by cutting off its transform at large $k$. The strip proof still works since $\int k|U_*|\,dk$ is finite. Near the corner the regular potential is continuous, the radial correction to $u_r$ is $O(r)$ and the correction to $u_t$ is $O(r)$ by (4). These suffice for integrability of the difference. This is a signed Cartan minimum. We have not shown equality to an unrestricted colour minimum for a derivative-dependent wall action.

There is a finite lower bound even with all colours if the cost is the positive quadratic form of $R(\sqrt{-D_\partial^2})$ on curvature, normalized to this Cartan cost, with $R(k)\ge c_0+c_1 k^2$ for $c_0,c_1>0$. The form controls $\||F_\partial|\|_{H^1}^2$ by the covariant derivative inequality for the norm. The planar Sobolev inequality controls every finite $L^p$ norm with $p>2$. The hemisphere loss in §1 is only linear in such a norm, so the full infimum is finite by absorption and the trial (5) for the logarithmic kernels. A constant kinetic coefficient alone fails this estimate as §4 demonstrates.

Equation (12) recovers precisely the contact limit of [the split solution (3)](W17-SCREENED-SLAB.md). In particular $\widehat\Phi(k,0)/(2\pi)=R(k)U_*(k)$ with the $P$ factor removed. Evaluating (4) at $r=0$ after subtracting the Dirac potential gives
$A=\int[(1-U_*)\coth(kH)-1]\,dk=E_{*,\mathrm{fin}}/C$.
The scalar gradient energy equals the bulk magnetic energy, and the stationary auxiliary cost equals the magnetic wall cost. The full split answer is therefore $2C(1/\epsilon+A)+o(1)$ before the source work. The prescribed Bogomolny surface term subtracts this entire expression.

There is an analogous check for (7) if one **chooses** a convex dual completion. With $V(f)=\lambda|f|^p/p$, assign the scalar wall cost $2C\int V^*(\Phi)r\,dr$, where $V^*$ is the Legendre transform. Since $V+V^*=\Phi f$ on (7), adding the equal bulk gradient cost and the two wall costs again gives $2C(1/\epsilon+A)+o(1)$. This is a static variational identity. It gives no derivation of a six-dimensional supersymmetric interaction with an arbitrary power $p$.

## 6. Application and obstruction

The leading magnetic coefficient $C$ is half the coefficient of the full contact surface term in [§6 of the slab note](W17-SCREENED-SLAB.md). At six disjoint unit sites with common couplings the magnetic coefficients add to $6C$, regardless of the two signs. The sign change of the finite part in §4 concerns a fixed isolated-source subtraction. Neither its sign nor the cancellation after including the variational work fixes the cost of replacing the puncture by another microscopic state.

In this geometry a smooth transfer **retaining** the relative central twist at an isolated point cannot have finite bare Yang–Mills energy with a smooth wall, even with complete freedom to rotate the bulk fields. Dissolution can evade this statement by changing the bundle data, the ultraviolet action or the core degrees of freedom. The wall may also spread, subject to matching the distant holonomy. The new lower bound and finite parts apply while the point transition is present. They cannot be used to assign it zero rest energy, or to continue the source counterterm past its removal.

AI-generated research note. Internal checks only.
