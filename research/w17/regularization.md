# One-ended handle audit and a bounded physical core

**Scope.** Use the notation of [the ideal handle](handle.md). One can smooth the conical **metric and stress** inside a cap of physical radius comparable to any fixed $b\ll a$ along the entire sheet, with exact integrated tension, unchanged bulk flux, and ADM change $O(\epsilon b^2/a)$ uniformly in the length. In this model the reflection sphere is smooth and strictly stable as a minimal surface. The construction does not smooth the relative RR bundle or furnish the charged source in the orbifold.

## 1. Checks and limitations

The transverse conformal formula gives $R(u^4 h)=8u^{-5}(-\Delta_h+K/4)u$ off the axis. The product with the flat spectator two-plane gives no additional curvature. On the cone the scalar curvature measure is twice the Gaussian deficit. Its contribution per induced physical sheet volume is indeed $4\pi\epsilon$, and the Hamiltonian normalization gives $\epsilon=4G_6\mu$. Axisymmetry permits a local ordinary angular cover at the pole for the scalar equation even when there is no globally finite smooth cover. The regular Green inverse is the relevant one after the singular curvature is matched to the tension. Including a second delta potential in that inverse would count the sheet twice.

The pole is away from the axis. The periodized Green estimates and nonlinear barriers are consistent. In the variation of the infinite-cylinder Robin coefficient, the derivative of the form at fixed Green function has boundary term $-G(s,N)^2/4$, while the bulk identity in §3 integrates to zero in $s$. I recover $A'_0=1/8$. Inversion of the puncture gives the standard three-dimensional ADM coefficient per spectator area. A useful distinction is that the bounded remainder is measured against the separation parameter $L$. Neither the length estimate nor the bare tension identifies that term as a bounded physical endpoint mass after renormalizing by measured proper length.

There is a physical limitation even once the geometry is smooth. The reflection sphere in the one-ended punctured $S^1\times S^2$ is **nonseparating**. Removing it leaves the end accessible from either side. It is not a surface enclosing a compact region homologous to spatial infinity. In six dimensions its full product with the spectator plane is noncompact. Time symmetry and strict stability alone establish no apparent horizon enclosing either individual mouth and no causal trapping. If one cuts the handle, the two copies can be treated as inner minimal boundaries of the exterior. Existence of an event horizon, an observable lifetime and an admissible topology in the quantum theory are separate inputs. For the flux, the smooth NS curvature and the relative meridian are compatible. A global smooth connection with periods $5E$ and curvature integrating to $m$ is impossible. A microscopic relative trivialization and its stress are still needed. In particular $F\wedge F=0$ controls the differential-form term, not every possible localized or flat tensor coupling.

## 2. Smooth a cap of fixed physical width

Keep the notation of handle.md and assume $a^2\gg\beta$, $L/a\gg1$, and $\epsilon$ small. Write $\alpha=1-\epsilon$, $r(s)=Le^{-2\nu|s|}$ in $[-\ell,\ell]$. Replace $r$ by a smooth periodic reflection-symmetric $\bar r\asymp r$ with bounded logarithmic derivatives, chosen constant on a fixed coordinate strip $|s-\ell|\le3$ modulo the period. This is achieved by smoothing the corners of $\log r$ on fixed strips. Let
$$
 \delta(s)=b/\bar r(s),\qquad
 D(s,\theta)=\alpha+\epsilon\,\zeta(\theta/\delta(s)).
$$
Here $\zeta$ is nondecreasing, zero for argument $\le1/3$ and one for argument $\ge1$. Use $b/a$ sufficiently small that all caps lie in the region $f=\alpha\sin\theta$. Keep $f$ unchanged and use
$$
               h_b=ds^2+D^2d\theta^2+f^2d\phi^2.
$$
This metric is smooth, with ordinary polar radius $\alpha\theta$ near $N$. It agrees exactly with the original reference metric outside the cap. The coefficients are uniformly comparable as quadratic forms to those of the round product metric independently of how small $\delta$ gets. It is important to change the radial metric coefficient. Prescribing a positive curvature bump while fixing both radius and circumference at the outer edge would impose an extra moment constraint.

The warped circle formula gives
$$
 \tfrac12R(h_b)=-D_{ss}/D-f''/(D^2f)+f'D_\theta/(D^3f)=K_b+\sigma,
 \qquad
 \sigma=\frac{\alpha D_\theta}{D^3 f}\ge0 .
$$
Off the cap $K_b=K$. Inside,
$$
 K_b=D^{-2}-D_{ss}/D+(f'-\alpha)D_\theta/(D^3 f)=1+O(\epsilon).
$$
Indeed $D_s,D_{ss}=O(\epsilon)$, $\theta D_\theta=O(\epsilon)$ and $f'-\alpha=O(\theta^2)$. The regular potential is uniformly positive. Keep the *original* two-form $F=m f\,d\theta\wedge d\phi/\mathcal A_\epsilon$ independent of $s$. Replacing it by the area form of the new sections would generally violate closure. The norm squared now has the extra factor $D^{-2}$. Solve
$$
 P_b u_b=B_bu_b^{-3},\qquad
 P_b=-\Delta_{h_b}+K_b/4,\qquad B_b=\beta/(8D^2)
$$
with the same puncture coefficient $\sqrt L$. The remaining positive density required by the constraint is
$$
      \rho_b=\frac{\sigma}{8\pi G_6}u_b^{-4}.
$$
It is smooth and has zero initial momentum. The stress can initially be taken to have pressure $-\rho_b$ in the sheet tangent directions and zero normal pressures, satisfying the dominant energy condition. The constraints do not determine an evolution law for this matter. Its cross-sectional integral is exactly
$$
 \int\rho_b\, u_b^4 D f\,d\theta\,d\phi
   =\frac{\alpha}{4G_6}\int D_\theta/D^2\,d\theta
   =\frac{\epsilon}{4G_6}=\mu .
$$
Thus positive density alone suffices and no negative compensating ring is required. This regularization uses an annular profile. It is an effective matter model.

## 3. Uniform estimates and the ADM correction

Let $u$ be the ideal solution. On the caps, $u\asymp \sqrt{r(s)}$. In fixed smooth polar coordinates for the axisymmetric scalar equation its derivatives up to any fixed order are $O(\sqrt r)$ and $u_\theta=O(\theta\sqrt r)$. These follow from interior elliptic estimates on patches of fixed coordinate size, normalizing by $\sqrt r$ and using $\beta/r^2\lesssim\beta/a^2$. The patches can be kept away from the puncture.

Define the residual off $p$ by $E_b=P_bu-B_bu^{-3}$. It is supported on the cap. The possibly large coefficient $D_\theta$ in the Laplacian occurs multiplying $u_\theta$, so
$$
 |E_b|\lesssim\epsilon\sqrt r,\qquad
 \|E_b\|_2^2\lesssim\epsilon^2\int r\delta^2\,ds
       \lesssim\epsilon^2 b^2/a .
$$
The distributional equation on the compact cylinder has the additional term $4\pi\sqrt L\,\delta_p$. Let $Z=P_b^{-1}|E_b|$. Coercivity and the local boundedness estimate for uniformly elliptic divergence-form equations give
$$
 \|Z\|_{H^1}+\|Z\|_\infty\lesssim\epsilon b/\sqrt a.
$$
In detail, the energy bound follows by multiplying by $Z$. On radius-one product charts the local supremum is bounded by a constant times the local $L^2$ norm of $Z$ plus that of the source. This is the usual local iteration estimate since $2>3/2$. Uniform ellipticity and bounded regular potential suffice. No uniform bounds on derivatives of the shrinking metric coefficients enter. One can use the round product charts at the north pole.

For a direct local proof, write $\mathcal D=-\partial_i(a^{ij}\partial_j)$ in such a chart. A solution of $(\mathcal D+c)w=f$ with $c\ge0$ satisfies $\mathcal D Y\le VY$ for $Y=|w|+\kappa$, $V=|f|/\kappa$, $\kappa=\|f\|_2$ (or a positive regularization). This follows by smooth convex approximation of absolute value. Test with $\eta^2 Y^{p-1}$, $p\ge2$. For $v=\eta Y^{p/2}$ the Sobolev and energy inequalities give
$$
 \|v\|_6^2\lesssim p^2\left(\int|\nabla\eta|^2 Y^p+\|v\|_4^2\right).
$$
Use $\|v\|_4^2\le\|v\|_2^{1/2}\|v\|_6^{3/2}$ and absorb to obtain a bound by $C p^8(1+\|\nabla\eta\|_\infty^2)\int_{\mathrm{supp}\,\eta}Y^p$ for $0\le\eta\le1$. Taking $p=2\cdot3^j$ with nested cutoffs whose gradients grow as $2^j$ proves the local supremum bound, with no derivative of the coefficient matrix.

Since $\inf u\gtrsim\sqrt a$, $u-Z>0$. The functions $u-Z$ and $u+Z$ are sub- and supersolutions by monotonicity of the inverse cube. The compact fixed-point argument for the regular difference gives a unique reflected solution with $|u_b-u|\le Z$. Thus the physical cap radius is $\asymp r\delta\asymp b$ even at the throat. Its density is $O(\epsilon/(G_6 b^2))$. No hidden thickness tending to zero with $L$ is needed.

There is a better estimate at the puncture. Let $G_{b,p}$ be the positive Green function of $P_b$ on the periodic cylinder normalized by $P_bG_{b,p}=4\pi\delta_p$. Since $P_b(u+Z)\ge4\pi\sqrt L\,\delta_p$, positivity gives $\sqrt L\,G_{b,p}\le u+Z$. By reciprocity,
$$
 \sqrt L\, |(u_b-u)(p)|
 \le\sqrt L\, Z(p)
 \le\frac1{4\pi}\int (u+Z)|E_b|\,d{\rm vol}_{h_b}
 \lesssim \epsilon b^2/a .
$$
The difference at $p$ means the difference of regular parts. The reference metric near the puncture was unchanged, so this proves the claimed ADM estimate. The magnetic energy remains comparable to $|m|^2/a$. The flux loss outside a cap of angle $\delta$ is unchanged because the two-form is unchanged. The proper length change is at most a constant times $\epsilon b\sqrt{L/a}+\epsilon^2 b^2\ell/a$ by the crude uniform bound and $\int u(s,N)\,ds\lesssim\sqrt L$. This suffices for the same leading length slope. I do not claim a uniform bounded difference of proper lengths.

**Logarithmic refinement.** In fact the change of length is $O(\epsilon b(1+\ell))$ when $b\ll a$. To see this let $\varphi>0$ be the ideal lowest angular mode and let $\Psi=\varphi P_\nu^{-1}\sqrt{\bar r}$ where $P_\nu=-\partial_s^2+\nu^2$ is periodic. Then $L_\epsilon\Psi=\varphi\sqrt{\bar r}$ with the ideal operator. The periodic exponential kernel and the triangle inequality give, on the whole cylinder, a bound $C(1+\ell)\sqrt r$ for $\Psi$ and its first two derivatives, with another factor $\theta$ for its angular first derivative at the axis. It follows that $|(P_b-L_\epsilon)\Psi|\lesssim\epsilon(1+\ell)\sqrt r$ on the cap and zero elsewhere. Test $P_b Z=|E_b|$ against $\Psi$ in the smooth metric. As $\min\varphi>0$,
$$
 \int\sqrt r\, Z\,d{\rm vol}_{h_b}
 \lesssim\int\Psi |E_b|+\|Z\|_2\|(P_b-L_\epsilon)\Psi\|_2
 \lesssim\epsilon(1+\ell)b^2/a.
$$
All integrals here use the smooth volume element. Local boundedness on a smaller chart also holds with the solution's $L^1$ norm and the source's $L^2$ norm on the larger chart. This follows, for example, by interpolating the solution's $L^2$ norm between $L^\infty$ and $L^1$ and iterating over nested radii. Cover the axis by unit-length strips with bounded overlap. On each strip $\sqrt r\,\|E_b\|_{2,\rm loc}\lesssim\epsilon b$. Summing gives $\int\sqrt r Z(s,N)\,ds\lesssim\epsilon(1+\ell)(b+b^2/a)$. Since $u_b+u\lesssim\sqrt r$ there, this gives the refinement. The leading proper length and the logarithmic order of the error in the original construction are therefore both robust.

## 4. Strict stability of the smooth reflection sphere

Choose the constant-width coordinate strip $|s-\ell|\le3$ above. Here $D$, $K_b$, $B_b$ are independent of $s$, so differentiating in $s$ introduces no large metric derivatives. On $s=\ell-1$ the ideal solution has $u_s\le-c\sqrt a$ uniformly. Indeed the two nearest Green images give $-2\nu c_0\sqrt a\,\varphi\sinh\nu$ with $c_0>0$, the spectral remainders are $o(\sqrt a)$ for large $\ell$, and the derivative of the nonlinear part is $O(\beta a^{-3/2})$ by interior estimates. Take $a^2/\beta$ sufficiently large.

For $w=u_b-u$ the difference equation and coercivity give $\|w\|_{H^1}\lesssim\|E_b\|_2$, since the nonlinear difference brings a nonnegative potential to the left. On the strip,
$$
 (P_b+3B_bu_b^{-4})w_s
 =-\partial_s E_b+3B_b(u^{-4}-u_b^{-4})u_s .
$$
The derivative of the residual obeys the same cap estimate as the residual. The second term is $O((\beta/a^2)|w|)$ there. Local boundedness as above, now using the $L^2$ estimate on $w_s$, gives $\sup_{s=\ell-1}|w_s|\lesssim\epsilon b/\sqrt a$. Hence $(u_b)_s<0$ on that cross-section. It solves the homogeneous differentiated equation on $\ell-1<s<\ell$ and vanishes at $s=\ell$ by reflection. The strong maximum principle and boundary point lemma give $(u_b)_{ss}>0$ everywhere on $s=\ell$.

The mean curvature of the sections with increasing $s$ normal in the physical three-metric is $4 (u_b)_s/u_b^3$ in this strip. At the minimal section its derivative is strictly positive. The normal speed of the foliation is $u_b^2>0$, so the minimal-surface stability operator has a strictly positive supersolution with positive image. Pairing against its positive lowest eigenfunction proves strict stability. This is a local Riemannian result. It does not turn the nonseparating sphere into a global black-hole boundary.

The model smooths the stress in the gravitational constraint and leaves the relative vector sector imposed. A localized current for a genuine RR defect, its worldvolume equations and a finite-time solution of the coupled microscopic dynamics are still missing.
