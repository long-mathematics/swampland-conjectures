# W17 · Stress transfer at singular fixed planes

27 December 2026 · [Annulus estimate](W17-EMPTY-ANNULUS.md) · [Exterior signal](W17-APERTURE.md) · [Audit](W17-LENS-AUDIT.md)

**Results.** A genuinely nonremovable gauge singularity extending between the caps costs at least linearly in separation under the stress bounds below. Even without such a strand, the exclusion of bounded stationary gauge returns survives a class of fixed-plane stresses. A locally $L^p$ force density, $p>3$, on the planes cannot be the nonzero divergence of the bare gauge stress in this model. A force concentrated on a two-dimensional interface is possible locally. We compute its range on charge-one cones.

## 1. Hypotheses

Use the seven-dimensional flat product and cap balls of the [stationary theorem](W17-STATIONARY-RETURN.md), with the nine three-dimensional fixed planes $\Sigma_j=\Omega_L\times\{y_j\}$ on the cover. Take an equivariant pair of gauge connections, smooth and solving ordinary Yang–Mills off these planes, with finite gauge integral $E$. There are no other excisions outside the cap balls. No extension of the gauge bundle or prescribed action on the fixed fibres is assumed.

In the form norm set $e=|F|^2$, $T_{ik}=\delta_{ik}e-2\langle\iota_iF,\iota_kF\rangle$ summed over blocks. Let $\Pi_j$ be the orthogonal projection onto the three tangent directions of $\Sigma_j$. Allow a nonnegative finite measure $\nu_j$ there giving isotropic tangential stress. Assume the following distributional balance on the cover, with $\mu$ a vector Radon measure supported on the planes,
$$
 \operatorname{div}\left(T\,dV+\sum_j \Pi_j\,d\nu_j\right)=\mu .
 \tag{1}
$$
Zero choices for any or all measures are included. The stress normalization fixes the units of $\nu_j$. We charge its mass. Additional localized stresses can enter through their divergence on the right. For balls below a fixed radius smaller than the injectivity radius assume
$$
 \sup_{z:\, B_h(z)\ \text{in the exterior}}
 \int_0^h \frac{|\mu|(B_s(z))}{s^3}\,ds\ \le\ \omega(h)
      \longrightarrow0 \quad (h\downarrow0) .                          \tag{2}
$$
Take a uniform modulus for a family. For example $|\mu|(B_s)\le C s^{2+\beta}$, $\beta>0$, suffices. For invariant data equivariant variations suffice to test (1) since averaging an arbitrary test gives the same pairing. At a fixed point the normal component of the averaged test vanishes. Its tangent component must still be allowed.

## 2. Small-energy removal and the linear bound

Write $\lambda=e\,dV+\sum_jd\nu_j$ and $\mathcal T$ for the tensor measure in (1). In seven dimensions
$$
 \operatorname{tr}\mathcal T=3\lambda,\qquad
 \mathcal T(n,n)\le\lambda
$$
for every unit vector $n$. Put $r=|x-z|$, $n=\partial_r$, $M(s)=\lambda(B_s(z))$. Test (1) with $X=(x-z)\int_r^\infty\psi(s)\,ds$ for nonnegative smooth $\psi$ compactly supported in the range of radii. Fubini gives
$$
 \int r\psi(r)\,dM(r)\ge \int r\psi(r)\,d\mathcal T(n,n)
 =\int \psi(s)\left(3M(s)+\int_{B_s(z)}(x-z)\cdot d\mu\right)\,ds .
$$
The middle integral is spatial, with radial integrand set to zero at the centre. Thus in distributions $d(s^{-3}M(s))\ge -s^{-3}|\mu|(B_s(z))\,ds$, and for open balls by limits from below,
$$
 \frac{M(r)}{r^3}\le\frac{M(h)}{h^3}
          +\int_r^h \frac{|\mu|(B_s(z))}{s^3}\,ds,\qquad 0<r<h.           \tag{3}
$$

Choose $h$ fixed so that (2) is sufficiently small. If $\lambda(B_{2h}(p))<\varepsilon h^3$ for small fixed $\varepsilon$, (3) bounds the curvature Morrey norm
$\sup_{z,r}(r^{-3}\int_{B_r(z)} |F|^2)^{1/2}$
by $(\varepsilon+\omega(h))^{1/2}$ for centres in $B_h(p)$ and radii at most $h$. This gives smooth removability in a neighbourhood of $p$.

Here are details on the removal input. Use cubes of a small fixed fraction of $h$ meeting at most one plane. A punctured local product around a plane retracts to $S^3$, on which the bundle is trivial by $\pi_2(E_8)=0$. Work on the cover. Apply [Smith and Uhlenbeck, §6, Theorem 10 and Corollary 3](https://arxiv.org/pdf/1811.03135) in the pure Yang–Mills case, taking zero Higgs field and constant positive potential (its derivatives vanish). The singular set in each cube can be taken to be the whole smooth plane section, of finite three-dimensional measure. Their small $X^2$ norm of the curvature is the rescaled bound above. This version needs the equation on the complement and the Morrey estimate. The bare stress alone need not be stationary.

For comparison see also [Tao and Tian, §4, Proposition 4.1, the following paragraph and Lemma 4.7](https://arxiv.org/pdf/math/0209352). Their Theorem 1.1 directly treats stationary gauge stress. The bounds (27)–(28) used in their gauge construction follow here from (3) and smooth interior estimates on balls of half the distance to the plane. The local $L^2$ connection requirement can be checked in transverse radial gauge from radius $R$. In coordinates $(x,r,\theta)$ tangential, radial and angular, put $K^2(x,\theta)=\int_0^R s^3 |F|^2 ds$. Starting in a smooth frame at $R$ on a compact subcylinder, integration of the radial curvature equations and Cauchy–Schwarz give
$$
 |A_x|\le C+C K/r,\qquad
 |A_\theta|_{S^3}/r\le C(1+\sqrt{\log(R/r)}K)/r .
$$
Here the angular norm uses the unit sphere. Both are square integrable against $r^3 dr\,dx\,d\theta$. Cutoffs across radius $\epsilon$ have gradient norm $O(\epsilon)$ in $L^2$, so the curvature has no additional distributional term on the plane.

Smooth extensions agree up to smooth gauge. On overlaps the gauge change satisfies $dg=gA_1-A_2g$ in matrix frames. Its derivative is locally bounded off the plane and punctured small balls admit paths of length bounded by a constant times separation. Thus it extends continuously and the equation extends weakly by cutoff, then smoothly by differentiation. Cocycle identities hold by continuity. This argument does not identify the action on a fixed fibre with a preassigned lift.

**Linear bound.** Every point of genuine nonremovability on the cover at distance greater than $2h$ from the cap balls therefore costs at least $\varepsilon h^3$ in its $2h$-ball. If the projection of these points to external radius about the first cap has length $\ell$, a maximal $4h$-separated set of radii gives disjoint such balls and covers that projection by intervals of length $8h$. Consequently
$$
 E+\sum_j\nu_j(\Sigma_j)\ \ge\ \varepsilon h^2\ell/8 .
 \tag{4}
$$
A connected singular set reaching both fixed cap collars has $\ell\ge L-O(1)$, by retaining the middle range of radii. This conclusion needs no magnetic detector, vacuum limit or bound on the cross section. A smooth connection on the cover with nontrivial isotropy is not counted as a nonremovable singularity.

## 3. A lower bound without a singular strand

Assume also the integral Bianchi condition on the free collar, the persistent signal and the vacuum torus tuple at infinity of the [annulus theorem](W17-EMPTY-ANNULUS.md). Require the second-block holonomy on free Hopf probes to tend to the identity on almost every outward ray for almost every probe. A flat bundle on the punctured quotient could have nontrivial order-three holonomy even when all covering torus holonomies are trivial.

Then a signal of uniformly sublinear width forces $E+\sum_j\nu_j(\Sigma_j)\to\infty$. For $W_t\le C_w t^\gamma$, $0\le\gamma<1$, one has
$$
 E+\sum_j\nu_j(\Sigma_j)\ge c_\gamma\log\log L-C_\gamma .
 \tag{5}
$$
The direct bounds of the [aperture calculation](W17-APERTURE.md) still apply for $\gamma\le1/2$. This also precludes a finite-cost single end with a persistent signal.

**Proof.** On $a<s=|x|<b$ in external coordinates take $D$ of the annulus estimate and set
$$
 D_* = D +\sum_j\nu_j(\{a<s<b\})+
 \int_{a<s<b} s^{-2}\,\mathbb E_{\gamma_0}
     d(1,\operatorname{Hol}_{2,x}(\gamma_0))^2\,dx .
$$
The last term summed over disjoint annuli is at most $C(1+E)$ by curvature variation, averaging and the radial Hardy inequality as in [§3 of the aperture proof](W17-APERTURE.md), cutting off the two balls. The torus holonomy estimate defining $D$ persists since almost all translated generator loops miss the fixed points independently of $x$. Thus the sum of $D_*$ is at most $C(1+E+\sum_j\nu_j(\Sigma_j))$.

If $D_*$ is small, removal applies on a neighbourhood of $2a<s<b/2$. There the smoothly extended fields solve ordinary Yang–Mills and have unchanged gauge integrals. The proof of (6) in the annulus estimate uses only these fields and the torus tuple. The second-block quarter-sphere test can now be made without a wedge at a fixed point. On $[t,2t]$ the mean fraction of probes failing that test is at most $C D_*/t$ by Markov's inequality, since failure puts the holonomy a fixed distance from the identity on at least three quarters of the sphere. Hence at least half the required signal fraction survives for all sufficiently large tested $t$. This gives (7) of that proof with $D_*$ and $p_0/2$. The same disjoint annuli each cost a fixed positive amount, proving the claims.

## 4. A diffuse force vanishes

Suppose now that $\nu_j=0$ and that the divergence of the gauge stress is a density $f$ against three-volume on the planes, locally in $L^p$ for $p>3$. Then **$f=0$**. This is local and requires no uniform modulus between configurations.

Indeed Hölder gives $|\mu|(B_s)\le C s^{3-3/p}$ locally, sufficient for (2). On almost every plane point $p'$,
$$
 \lim_{h\downarrow0} h^{-3}\int_{B_{2h}(p')} e\,dV =0
$$
by differentiation of Radon measures, since the bulk measure is singular with respect to three-volume on the planes. Equivalently the covering lemma bounds the three-measure of points with limsup above any fixed positive number on a compact patch by a constant times the bulk mass of every neighbourhood of the patch. This tends to zero. At each point with zero limit, §2 gives a neighbourhood with smooth connection in some gauge. There the ordinary stress is conserved so the force vanishes. These neighbourhoods cover the planes up to a three-volume null set. Absolute continuity gives the assertion. More generally local (2) and absolute continuity suffice.

Thus (4)–(5) for this case can use the constants for **zero** force, even without a uniform bound on the individual $L^p$ norms. This conclusion concerns a force supported exactly on the fixed planes. A bulk matter current on an open collar changes the Yang–Mills equation there.

## 5. A force on a two-dimensional interface

There is a local check at the critical growth $|\mu|(B_s)\asymp s^2$. Split the cover as $\mathbb R^2\times\mathbb R^5$, with the fixed plane $\mathbb R^2\times\mathbb R_x$ and four remaining normal coordinates. On the five-dimensional factor pull back the charge-one $SU(2)$ instanton on $S^4$ by radial projection, and extend constantly in the other two directions. A root embedding gives an $E_8$ example. In stereographic quaternion coordinate $q$, take scale $b>0$ and axial coordinate $n_x=(1-|q|^2)/(1+|q|^2)$ on the unit sphere. The [BPST connection](https://doi.org/10.1016/0370-2693(75)90163-X) in one chart and its energy measure are
$$
 A_b=\frac{\operatorname{Im}(\bar q\,dq)}{b^2+|q|^2},
 \qquad dE_b=C\,\frac{b^4}{(b^2+|q|^2)^4}\,d^4q .
$$
Indeed $dA_b+A_b\wedge A_b=b^2 d\bar q\wedge dq/(b^2+|q|^2)^2$ has definite duality. The leading pure gauge at infinity is removed by the unit quaternion frame change, giving a smooth connection on the second chart. The action $(z_1,z_2)\mapsto(\omega z_1,\omega^{-1}z_2)$ is left multiplication on $q=z_1+jz_2$ and preserves the displayed form. This gives a lift, without prescribing the same fibre action at the two poles.

The cone is Yang–Mills off its vertex since its curvature is tangential and the sphere connection is Yang–Mills. In the five-dimensional polar metric the Hodge star on tangential two-forms introduces just the radial differential and the sphere star. The energy density scales as radius to the power $-4$, hence is locally integrable. On the boundary of a small normal five-ball the radial stress is $e n$. Integration by parts on its exterior gives
$$
 \operatorname{div}(T\,dV)=I\,c(b)\,\mathbf e_x\,
       \mathcal H^2\big|_{\mathbb R^2\times\{0\}},
 \qquad I=\int_{S^4}dE_b,\qquad
 c(b)=\frac{\int_{\mathbb R^4}
     \frac{1-b^2|u|^2}{1+b^2|u|^2}(1+|u|^2)^{-4}\,d^4u}
     {\int_{\mathbb R^4}(1+|u|^2)^{-4}\,d^4u}.
 \tag{6}
$$
The other four components average to zero. Substitution $q=b u$ shows $I$ independent of $b$. Dominated convergence and strict pointwise monotonicity give the entire open interval $-1<c(b)<1$, traversed once from $+1$ to $-1$. Inversion of the stereographic radius gives $c(1)=0$ and $c(1/b)=-c(b)$.

An isotropic plane stress of densities $\tau_\pm$ on the two sides $x\gtrless0$ balances this force precisely when $\tau_+-\tau_-=-I c(b)$. Thus a prescribed jump of magnitude strictly below the one-instanton action has a unique balancing scale in this family. Equality requires a concentrating limit. In fact for any smooth nonflat sphere connection the first moment of its energy has norm strictly less than its total energy, since equality requires support at a single point. In particular a smooth self-dual cone of fixed nonzero charge cannot balance a jump saturating its topological action with no other stress. For non-self-dual cones the action can exceed that topological value.

The cost of approaching saturation can be read directly from the response. Under the probability law in (6), $v=|u|^2/(1+|u|^2)$ has density $6v(1-v)$ on $[0,1]$. Differentiation gives $c'(1)=-4\mathbb E[v(1-v)]=-4/5$. Also
$$
 1-c(b)=2b^2\mathbb E\left[\frac{|u|^2}{1+b^2 |u|^2}\right]
       \sim 4 b^2\qquad(b\downarrow0),
$$
since $\mathbb E|u|^2=2$. In this limit the angular energy converges to a point mass at the positive pole. The curvature supremum on the unit sphere diverges like $b^{-2}$ by the explicit formula.

### Charge and force matching

For this interface there is also a separate charge equation. Choose orientations such that the normalized gauge form $Q$ has flux $k$ on the linking four-sphere and $\delta_\Sigma$ is the transverse four-form current on the plane, with $dx$ first in the positive normal five-volume. Suppose locally, in distributions,
$$
 dH=Q-j(x)\delta_\Sigma+Q_{\mathrm{reg}},\qquad
 j(x)=j_\pm\quad(x\gtrless0),\qquad dQ_{\mathrm{reg}}=0 .
$$
The conical form is locally integrable and has $dQ=k\,\delta_{\{x=0\}\cap\Sigma}$ by Stokes on shrinking normal spheres. Thus $j_+-j_-=k$. If the stress difference is exactly $I$ per unit of this signed charge in magnitude, no smooth charge-one self-dual sphere link can meet both equations. For a smaller stress jump the BPST scale solves just the mechanical equation and the period has to match independently.

Moreover, when $Q_{\mathrm{reg}}$ is smooth and $j_\pm\ne0$ on one side, finite bare three-form energy there is impossible. Integrate on transverse four-balls of radius $r$ along any compact patch on that side away from the interface. The flux on the three-sphere is $-j_\pm+O(r^4)$ for almost every slice and radius, by testing the distributional equation with tangential test functions and radial cutoffs. The smooth gauge term is bounded on that patch. Cauchy–Schwarz gives at least $c|j_\pm|^2 r^{-3}$ in the surface square integral, hence an inverse-square cutoff divergence. This last conclusion assumes the stated thin source and a nondegenerate metric.

This is a local mechanical comparison in covering units. A quotient must use a common normalization of both terms. With nonzero charge on $S^4$ the ordinary Bianchi law also requires compensation. No value of the microscopic jump, intrinsic tensor anomaly, global lift, gravitational energy or endpoint mass follows from (6). It would be unjustified to identify this family with the physical magnetic junction without those data.

AI-generated research note. Internal checks only.
