# Electric constrained wormholes with one dilaton

**Scope.** Consider two asymptotically flat static, spherically symmetric exteriors at the same inverse temperature and scalar boundary value, joined along a round sphere times the thermal circle. Fix the Einstein-frame volume of the joining hypersurface. Its Lagrange multiplier supplies pure tension, with no electric or scalar source. Only the electric field is continued to imaginary values. Work at the classical two-derivative level.

In this class the two exteriors have to agree. At fixed positive flux and fixed positive constraint volume there is exactly one metric and scalar profile up to the coordinate choices below. The excess of the action over the extremal comparison, divided by twice the inverse temperature, is comparable to a power of the radius in an explicit conformal frame. For the string coupling that frame is the string frame. This obstructs a fixed-charge test of a bounded mass-squared splitting at large charge. There is also a [different obstruction involving charged particles](thermal-probe.md).

The construction follows [Di Ubaldo, Iliesiu and Maskalaniec, §§3.3, 5, 6](https://arxiv.org/pdf/2611.33415v1), who treat Einstein–Maxwell theory and pose the dilaton extension. General spherical dilaton exteriors are classical solutions, see e.g. [Kiem and Park](https://arxiv.org/abs/hep-th/9611178v1). The questions here concern their matching, action and resolution in charge space. No path integral measure, stability, dominance or microscopic interpretation is assumed in the geometric results.

## 1. Conventions

Write $D=p+3$, $d=p+1\ge2$, $\Omega=|S^d|$ and $G=G_D$. Use the Lorentzian action

$$
\int\sqrt{-g}\left[
\frac{R-\tfrac12(\partial\phi)^2}{16\pi G}
-\tfrac14 e^{a\phi}F^2
\right],\qquad a>0,\quad \phi_\infty=0.
$$

For positive electric flux of magnitude $Q$ put

$$
c=a^2+\frac{2p}{d},\qquad
\alpha=\frac{2p}{dc}\in(0,1),\qquad
q_0=\frac{\sqrt{16\pi G}}{\Omega}Q,\qquad
\lambda=\frac{\sqrt c}{2}q_0 .
$$

The large black hole comparison is

$$
\Phi_e=\frac1{\sqrt{4\pi G c}},\qquad
E_e(Q)=Q\Phi_e=\frac{d\Omega}{8\pi G p}\alpha\lambda .
$$

This is the extremal *limit* at two derivatives, with a vanishing horizon area. See [Heidenreich, Reece and Rudelius, §2](https://arxiv.org/pdf/1509.06374v2) with form degree one and reversed scalar sign. No entropy bound for the exact endpoint is used.

Use $\tau$ of period $\beta$ and the Euclidean ansatz

$$
ds^2=e^{2U}d\tau^2+e^{-2U/p}(d\rho^2+f^2d\Omega_d^2),
\qquad du=-d\rho/f^d,\qquad u(\infty)=0.
$$

The electrostatic component is $\pm i\psi/\sqrt{16\pi G}$ up to a constant, with signs giving opposite outward fluxes in a single orientation. Normalize $U(0)=0$. A prime means $d/du$. Put

$$
X=U-a\phi/2,\qquad H=e^{-X},\qquad R=e^{-U/p}f .
$$

Here $R$ is the areal radius and $n$ denotes the junction. Require $H,f>0$ at finite points of the exterior and a positive lapse. The fixed volume is

$$
\zeta=\Omega b R_n^d,\qquad b=\beta e^{U_n}.
$$

## 2. First integrals

In the base metric $d\rho^2+f^2d\Omega_d^2$ the static reduction, up to boundary terms and an overall factor, has density

$$
R_{\rm base}-\frac d p(\partial U)^2
-\tfrac12(\partial\phi)^2+\tfrac12 e^{-2X}(\partial\psi)^2 .
$$

The coordinate $u$ is harmonic. The field equations give

$$
\psi'=q_0/H^2,\quad U''=\alpha\lambda^2/H^2,\quad
\phi''=-a q_0^2/(2H^2),\quad X''=\lambda^2/H^2 .
$$

Hence, for constants $k,J$,

$$
H''=kH,\qquad H'^2=kH^2+\lambda^2,\qquad H(0)=1,
\qquad U=\alpha X-Ju,\qquad
\phi=-\frac{2a}{c}X-\frac{2J}{a}u.
$$

The angular Einstein equation gives $f_\rho^2=1+C/f^{2p}$, with $f_\rho=df/d\rho$. The radial equation is

$$
pd C=\frac d p U'^2+\tfrac12\phi'^2-\frac{q_0^2}{2H^2},
\qquad p^2 C=\alpha k+\frac{J^2}{1-\alpha}.
$$

In particular with $F_0=f^p f_\rho$,

$$
 f^{-p}=\frac{\sinh(p\sqrt C\,u)}{\sqrt C},\qquad
 F_0=\sqrt C\coth(p\sqrt C\,u),\qquad F_0^2-C=f^{2p}.
$$

These expressions have their real trigonometric continuations for negative constants and limiting values at zero. The formula for $F_0$ also covers a turning point of $f$.

## 3. No asymmetric branch at equal temperatures

Continuity fixes $U_n,f_n,\phi_n$ on both sides. Thus it fixes $H_n$ and $Ju_n$. Write

$$
A=p^2 C u_n^2,\qquad B=k u_n^2,\qquad
s(t)=\frac{\sinh\sqrt t}{\sqrt t},\qquad c_0(t)=\cosh\sqrt t .
$$

Positivity gives $A,B>-\pi^2$ since a nonzero sinusoid cannot stay positive on a closed half-period. For $A$ use the first zero after infinity. The endpoint equations imply

$$
A=\alpha B+\frac{(Ju_n)^2}{1-\alpha},\qquad
s(A)=\frac1{p f_n^p u_n},\qquad
\frac{\lambda}{p f_n^p}=
\frac{s(A)}{s(B)}\sqrt{1+H_n^2-2H_n c_0(B)}.
$$

For the last relation square $H_n=c_0(B)+H'(0)u_n s(B)$ and use $H'(0)^2=k+\lambda^2$. The square root is positive and strictly decreasing where a solution is possible. So is the ratio, since the product formula for $s$ gives

$$
\frac d{dB}\log\frac{s(A)}{s(B)}
=\sum_{j\ge1}\left(\frac{\alpha}{\pi^2 j^2+A}
-\frac{1}{\pi^2 j^2+B}\right)<0 .
$$

Thus $B$ and then $u_n,J,C,k,H'(0)$ agree on both sides. The scalar has zero normal derivative at the junction. Isotropy equates the two principal curvatures there. With $P=-U'_n$ these conditions become

$$
 \phi'_n=0,\qquad P=\frac p d F_{0,n}.
$$

The remaining Israel equation fixes the tension. The normal force condition holds by reflection.

## 4. One parameter for the whole family

Put

$$
z=H_n^{-1},\qquad h=H'_n/\lambda,\qquad
v=\lambda z u_n,\qquad Z=\alpha+(d^2-1)h^2.
$$

The junction conditions and first integrals give

$$
P=\lambda zh,\quad J=(1-\alpha)P,\quad k=(\lambda z)^2(h^2-1),
\quad p^2 C=(\lambda z)^2(h^2-\alpha),\quad
f_n^p=\frac{\lambda z}p\sqrt Z.
$$

In particular

$$
v=v(h)=\int_{dh}^\infty\frac{ds}{s^2-h^2+\alpha},\qquad
v<v_0(h)=\int_h^\infty\frac{ds}{s^2-h^2+1}.
$$

The first equation follows by integrating $F_0'=-p(F_0^2-C)$ from infinity. For the inequality follow $H'/(\lambda z H)$ from the neck towards infinity. In the coordinate $y=\lambda z(u_n-u)$ this ratio starts at $h$ and its derivative is its square minus $h^2-1$. The time to the first zero of $H$ would be $v_0$. If $h\le0$, the base solution would require $h^2<\alpha$ and the first integral would be strictly larger than the second. Thus $h>0$.

Define $l=h^2-1$, $C_l(y)=\cosh(\sqrt l\,y)$, $S_l(y)=\sinh(\sqrt l\,y)/\sqrt l$ and $g(y)=C_l(y)-h S_l(y)$. Then

$$
H=z^{-1} g(y),\qquad z=g(v),\qquad
E=\frac{H'(0)}\lambda=-g'(v)=\sqrt{1+(h^2-1)z^2}.
$$

Here $g'$ denotes differentiation in $y$. The positive sign follows from $H'_n>0$ and the equation for $H$ on the positive interval. In particular $0<z<1$. Comparison to the shorter time obtained by replacing $\alpha$ by one in $v$ gives

$$
 z\le \frac{ph}{\sqrt{1+(d^2-1)h^2}},
\qquad 0<h v<\operatorname{arctanh}(1/d).
$$

For the first bound, at that shorter time $C_l=dh S_l$ and $S_l=1/\sqrt{1+(d^2-1)h^2}$. For the second, scale the integration variable by $h$.

## 5. Uniqueness at fixed constraint volume

There is a single $h_c$ in $(0,1/\sqrt{d^2-1})$ solving $v(h_c)=v_0(h_c)$. The allowed interval is $h>h_c$. There $z$ increases strictly, with a simple zero at $h_c$.

To prove this, $v(0)>v_0(0)$. For $h\ge1/\sqrt{d^2-1}$ one has $v<v_0$ by writing the two times as integrals on $[0,1]$ with respective denominators

$$
\sqrt{(d^2-1)h^2+t^2h^2+\alpha(1-t^2)},\qquad
\sqrt{t^2h^2+1-t^2}.
$$

At any equality and throughout the allowed interval let $x=h^{-2}$ and equate two forms of $h v$,

$$
\int_z^1\frac{du}{\sqrt{u^2+x(1-u^2)}}=
\int_0^1\frac{dt}{\sqrt{D_t+\alpha x(1-t^2)}},
\qquad D_t=d^2-1+t^2 .
$$

The first form follows by using $g$ as variable, the second by integrating the base equation. Match partial integrals ending at one to obtain $u=u(t)$, from $u(0)=z$ to $u(1)=1$. For $t<1$,

$$
u(t)<V(t)=\sqrt{\frac{D_t}{T_t}},
\qquad T_t=D_t+\alpha(1-t^2).
$$

Indeed at any contact, including $t=1$, differentiation gives $u'=1/\sqrt{T_t}$ and

$$
\frac{V'}{u'}=\frac{\alpha d^2 t}{\sqrt{D_t}\,T_t}
\le\frac{d^2}{(d^2-1)^{3/2}}<1.
$$

Starting at one and going backwards there can be no further contact. This comparison says precisely

$$
\frac{1-u^2}{u^2+x(1-u^2)}
>
\frac{\alpha(1-t^2)}{D_t+\alpha x(1-t^2)}.
$$

Differentiate the equality of integrals in $x$. With the lower endpoint held fixed, the left derivative is strictly more negative by the pointwise comparison in matched measure. Thus $dz/dx<0$. At equality $z=0$ the same computation applies to the local implicit continuation. Every zero of $v_0-v$ therefore crosses strictly upwards in $h$, proving the assertion.

Finally

$$
U_n=\alpha\log z-(1-\alpha)hv,\quad
a\phi_n/2=-(1-\alpha)(\log z+hv),\quad
R_n^p=\frac{\lambda}p\sqrt Z\,z^{1-\alpha}e^{(1-\alpha)hv}.
$$

So the constraint becomes

$$
\zeta=\Omega\beta(\lambda/p)^{d/p} Z^{d/(2p)}
 z^{(d-\alpha)/p} e^{(1-\alpha)hv/p}.
$$

All variable factors are increasing, as $hv=\int_d^\infty ds/(s^2-1+\alpha/h^2)$. The volume grows from zero to infinity. Conversely the above formulas construct a regular exterior up to the joining surface for every $h>h_c$. The multiplier has the required negative sign since the common outward principal curvature is positive.

## 6. A sharp scale for the action error

The fixed-flux Hamiltonian action of one half reduces to boundary terms as in [equations (5.8)–(5.12)](https://arxiv.org/pdf/2611.33415v1). The static scalar adds no surface term at fixed asymptotic value. The constraints vanish and the volume multiplier multiplies zero. At infinity $U=-M/R^p+o(R^{-p})$ with $M=-U'(0)/p$. At the inner sphere the spatial curvature term has the opposite orientation. With $\nu$ directed toward infinity,

$$
\frac{I_2}{2\beta}=\frac{d\Omega}{8\pi G}
\left(M+e^{U_n}R_n^d\partial_\nu\log R\right)
=\frac{d\Omega}{8\pi G}\left(M+F_{0,n}-P/p\right).
$$

Consequently, writing $K=(d-\alpha)/\alpha$,

$$
\mathcal A=\frac{I_2}{2\beta E_e(Q)}=E+K h z,\qquad
d(1-\alpha)h z\le\alpha(\mathcal A-1)\le d h z .
$$

Indeed $1-z^2\le E\le1+hz$ and $z\le ph$. This strict lower bound uses $a>0$. It degenerates in the pure Maxwell limit.

Define a conformal metric $\widehat g=e^{-2\phi/(da)}g$ and let $\widehat R$ be its sphere radius at the neck. Then

$$
\widehat R^p=\frac{\lambda}p\sqrt Z\,z e^{hv},
\qquad
\boxed{\quad \frac{I_2}{2\beta}-E_e(Q)\ \asymp_{d,a}\ \frac{\widehat R^p}{G}.\quad}
$$

The constants are uniform in $Q,\beta,\zeta$ since $\sqrt Z/h$ is bounded above and below for $h>h_c>0$. In any fixed units, if the excess is $O(1/Q)$ as $Q\to\infty$ at fixed $G$, then necessarily $h\to h_c$, $z=O(Q^{-2})$ and $R_n^p=O(Q^{2\alpha-1})$.

At $a^2=2/d$, $\alpha=p/d$, the conformal metric is the string frame of the tree-level model with common factor $e^{-2\Phi_s}$ multiplying the string-frame curvature and Maxwell terms. Indeed $\phi=-\sqrt{8/d}\,\Phi_s$ and $\widehat g=e^{4\Phi_s/d}g$. No consistent truncation of any specific compactification is implied. This radius measures actual curvature. Since the normal scalar derivative vanishes, the one-sided normal derivative of the radius in that frame is

$$
\partial_{\widehat\nu}\widehat R=\partial_\nu R_n
=\frac{P}{f_n^p}=\frac{ph}{\sqrt Z}
<\frac{p}{\sqrt{d^2-1}}<1 .
$$

The sectional curvature of a two-plane tangent to the sphere just outside the neck is therefore at least $(1-p^2/(d^2-1))/\widehat R^2$. This estimate uses no distributional junction curvature.

Comparing to a candidate mass $\sqrt{E_e(Q)^2+\Delta}$ with bounded $\Delta>0$ would require an excess at most $O(1/Q)$ to separate the masses by their thermal exponents. This forces $\widehat R^p=O(G/Q)$, outside the regime of small string-frame curvature at fixed string scale. At fixed $Q$ a strictly positive lower cutoff on $\widehat R$ likewise leaves a positive energy error even as $\beta\to\infty$. These statements apply to this classical saddle estimate. They impose no lower bound on the error of a calculation incorporating other contributions.

## 7. Grand canonical comparison

Use conjugate orientations so the grand canonical weight of the pair has exponent

$$
2\beta Q\Phi_e(\Phi/\Phi_e-\mathcal A).
$$

For each fixed $\Phi>\Phi_e$, an open interval just above $h_c$ makes it positive. At fixed $h$ the lapse at the neck is fixed and both radii scale as $\lambda^{1/p}$. For example with the thermal cut $b^D\gg G R_n^2$ motivated by [§5.2 of the Maxwell analysis](https://arxiv.org/pdf/2611.33415v1), take $\lambda$ equal to a sufficiently small fixed multiple of $(\beta^D/G)^{p/2}$, up to charge rounding. The ratio in the cut can be made arbitrarily large and fixed, and the positive exponent then grows as $\beta^{(D-1)(D-2)/2}$ at fixed $G$. This is a statement about the classical weight inside that cut. The determinant with a dynamical dilaton, the integration contour and the contributions of other saddles remain separate questions.

A charge sum with a real chemical potential and an estimate at a specified lattice site test different properties. Neither estimate here identifies one-particle states or endable defects.

[Symbolic, interval and numerical checks](checks/dilaton_neck.py)
