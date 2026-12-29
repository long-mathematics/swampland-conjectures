# Finite source-free magnetic tubes with a controlled mass per unit length

**Classical result.** In four-dimensional Einstein–Maxwell theory, also with a massless dilaton, prescribe an arbitrary nonzero real flux $\Phi$. There are smooth time-symmetric Cauchy data with one asymptotically flat end, trivial bundle, compactly supported field strength and no closed minimal surface. A central tube carries $\Phi$ and a punctured sphere around either tip measures $\pm\Phi$. The field outside the tube near each end spreads along rays with magnitude of order at most the inverse square of distance. The total flux of every closed sphere is zero.

With a fixed transverse profile, fixed tip scale and intrinsic tip distance $2L\to\infty$ the mass is

$$
 M_{\rm ADM}=\mathcal T\,2L+M_{\rm ends}+o(1),
 \qquad 0<\mathcal T<1/4
$$

in units $G=1$. In a special case the limiting electromagnetic tension across the middle is exactly $\mathcal T$. The construction also gives [a timelike measurement by geodesics and a family with a Melvin core](vacuum-signal.md).

These are tests of a proposed reading of confined magnetic charge. No current or magnetic source is present. There is no inference of quantized end states, a stabilizing defect sector or access from null infinity. Compare the [weak-field pulse](pulse.md) and the [gravitating solenoid with charged dust](dust-reading.md).

## 1. A cylinder as a parabolic initial value problem

Use the normalization $R-2(\nabla\varphi)^2-e^{-2a\varphi}F^2$ of [Kastor and Traschen, (1)](https://arxiv.org/pdf/1312.4923v2), allowing $a=0$. In cylindrical coordinates $x,z,\theta$ with period $2\pi$ for $\theta$, prescribe

$$
 h=N^2dx^2+e^{2V}dz^2+x^2 e^{-2V}d\theta^2,\qquad
 F=d(A\,d\theta),\qquad \varphi=\varphi(x,z).
$$

Set the electric field, the normal scalar velocity and the extrinsic curvature of the initial slice to zero. Require $V,\varphi,A$ smooth in $t=x^2/2,z$, vanishing at $t=0$. These hypotheses in particular make the potential smooth at the axis. Use $N(0,z)=1$. The only remaining constraint is

$$
 \tfrac12 R(h)=|d\varphi|^2+e^{-2a\varphi}|F|^2,
 \qquad |F|^2=F_{ij}F^{ij}/2 .
$$

The radial leaves have area element $x\,dz\,d\theta$. Their Gauss curvature is $K=e^{-2V}(V_{zz}-2 V_z^2)$ and their unit-radial-lapse principal curvatures are $V_x,1/x-V_x$. In particular their mean curvature for the actual lapse is $1/(xN)$. The scalar curvature equation, obtained as in [Shi and Tam (1.10)](https://arxiv.org/pdf/math/0301047v1), is

$$
 N_t=N^2\partial_z(e^{-2V}N_z)
   +N(-V_t+S)+N^3(P-K),
$$

$$
 S=V_x^2+\varphi_x^2+ e^{2V-2a\varphi}\frac{A_x^2}{x^2},
 \qquad P=e^{-2V}\varphi_z^2+e^{-2a\varphi}\frac{A_z^2}{x^2}.
$$

In fact half the scalar curvature equals
$K+(V_x/x-V_x^2)/N^2+N_x/(xN^3)-\partial_z(e^{-2V}N_z)/N$.
The coefficients are smooth in $t$ down to zero. Here $t$ is a radial variable, never the physical time.

This is a cylindrical version of the prescribed curvature method of [Bartnik](https://doi.org/10.4310/jdg/1214453422). The leaves are noncompact. Their positive mean curvature uses the product of axial and azimuthal metric factors. Neither factor needs to be increasing on its own.

## 2. The fields and the end shape

Fix smooth profiles $V_0,\varphi_0,A_0$ as above, with $V_0\ge0$. At $x\ge X$ let $V_0=\varphi_0=0$ and $A_0=\Phi/(2\pi)$. The axis values vanish. Take $H>2X$ fixed and sufficiently large, then $L>20H$. Let $b(x)$ be $H$ for $x\le H$, equal to $x$ for $x\ge2H$ and smoothly joined with $b\asymp H+x$ and $|b'|\le C$. Take a smooth nondecreasing step $s$ from zero to one on $[-1,1]$, constant outside, with $s(-u)=1-s(u)$. Put

$$
 D_L(x,z)=s\left(\frac{z+L}{b(x)}\right)-
            s\left(\frac{z-L}{b(x)}\right).
$$

With a smooth radial cutoff $0\le\chi\le1$ equal to one up to $1/4$ and zero from $1/2$ onwards, prescribe

$$
 V=V_0 D_L,\qquad \varphi=\varphi_0 D_L,\qquad
 A=A_0 D_L\chi(x/L).
$$

One may take $b=H b_1(x/H)$ with a fixed shape $b_1$ lying between $1$ and $2$ on $[1,2]$. All fields are even in $z$. In $|z|\le L/2$ the central profiles are unaltered up to $x=L/4$. Beyond the radial cutoff the potential vanishes. This produces the return of the field without a nontrivial bundle.

Take the Euclidean coordinate sphere of radius $r$ centered at $z=L$, with $10H<r<L/8$. Remove the cap $x<x_h$ on the side toward the other tip, where $X<x_h<r/3$. At its rim $A=\Phi/(2\pi)$ exactly, so the complementary surface has flux of magnitude $|\Phi|$ by Stokes. The signs at the ends are opposite. In the exterior part with nonzero field, $x\asymp r$, and the potential is a function of $(z-L)/x$ only. Explicitly there

$$
 F=\frac{\Phi}{2\pi}s'((z-L)/x)
       \frac{(z-L)dx-x\,dz}{x^2}\wedge d\theta .
$$

Its kernel contains the radial ray from the tip. The metric bounds below give $|F|\le C/r^2$ and radii comparable to distances at these fixed profiles. The flux is not asserted to have a uniform angular density. The sphere can have $r\to\infty$, $r/L\to0$, $x_h\to\infty$, $x_h/r\to0$.

## 3. Existence and uniform bounds in the length

For fixed profiles there are positive constants $c,C$, independent of $L$, with $c<N<C$ on the whole half-plane. Here are the estimates.

Write $u(t)=\sup_z(|V_t|+S)$, $v(t)=\sup_z(P+|K|)$. On $x\le X$, the integral of $u$ is bounded independently of $H,L$, since $D_L$ is independent of $x$ there. The $v$ integral is $O_X(H^{-2})$, using $A_0=O(x^2)$ at the axis. On $X\le x\le H$ the only nonzero term is from $A_z$, and the integral of $v$ is $O_X(H^{-2}\log(H/X))$. For $x\ge H$ both potential derivatives are $O(1/x)$ on their support. Thus $u+v=O(x^{-4})$ there and $dt=x\,dx$. Consequently

$$
 \int_0^\infty u\,dt\le C_0,\qquad \int_0^\infty v\,dt=o_{H\to\infty}(1)
$$

uniformly in the admissible $L$. Compare at extrema with $Y'=uY+vY^3$, $Y(0)=1$, and $Z'=-uZ-vZ^3$, $Z(0)=1$. The upper solution satisfies

$$
 Y^{-2}=e^{-2\int_0^t u}\left(1-2\int_0^t v(s)e^{2\int_0^s u}\,ds\right)
 \ge \tfrac12 e^{-2C_0}
$$

by taking $H$ large. The lower solution stays bounded away from zero.

For clarity, the bounded smooth solution follows by local uniformly parabolic theory and continuation. One can first use periodic intervals beyond the supports, extending the coefficients by zero perturbation there. The bounds give uniform parabolicity on every finite time interval. In nondivergence form the bounded drift and source and positive bounded leading coefficient give interior Hölder bounds, then the ordinary parabolic Schauder estimates give bounds of every order. Use the smooth initial value one for estimates up to $t=0$. Period-independent local estimates give a solution on the line by exhaustion. Uniqueness in the bounded smooth class with these derivative bounds follows by linearizing the difference and the maximum principle on finite intervals of time. The same estimates apply uniformly in $L$ on a fixed interval of $t$. Smoothness at the axis follows since $N^2-e^{-2V}=O(x^2)$ smoothly in $x^2,z$.

The spatial metric is complete and uniformly comparable to the Euclidean metric for these profiles. The positive mean curvature of $x=\mathrm{constant}$ rules out compact minimal surfaces by the maximum principle at maximum $x$. The intrinsic distance from the axis point at $-L$ to that at $L$ is exactly $2L$, since $e^V\ge1$ and axial length is unwarped on the axis.

## 4. Asymptotic flatness and the mass formula

For each fixed $L$, at large $|z|$ on bounded radial intervals the perturbation $N-1$ and its derivatives have Gaussian tails. In the region where all prescribed fields vanish it obeys $(N-1)_t=N^2(N-1)_{zz}$. Starting at an axial support edge $z_*$ on a finite time interval, both signs are bounded by $C\exp[-\ell(z-z_*)+C_1\ell^2 t]$ for any $\ell>0$ on the right, with $C_1\ge\sup N^2$. Optimize in $\ell$ and reflect for the left. Local parabolic estimates, up to the zero initial value for the perturbation, give the derivative bounds away from the edge.

For $x\ge X$ set $m=1-1/N$. The exact equation is

$$
 m_t=N_{zz}+D,\qquad D=\frac{A_x^2}{x^2 N}+\frac{N A_z^2}{x^2}.
$$

For $x\ge L/2$ the source $D$ vanishes. Starting at this last cylinder, $m$ solves $\partial_t m=\partial_z(N^2\partial_z m)$, with a smooth coefficient bounded between positive constants. The [Gaussian bound of Aronson for (3)](https://arxiv.org/pdf/1707.04620v1) applies with this coefficient held fixed. The constants for the pure divergence equation can be taken uniform by rescaling each time interval to unit duration. Convolving with the initial Gaussian tails yields, for $t$ sufficiently large at fixed $L$,

$$
 |\partial_t^i\partial_z^j m(t,z)|
 \le C_{ij}\,t^{-(1+2i+j)/2}e^{-c z^2/t}.
$$

For derivatives first rescale cylinders of spatial radius a fixed small multiple of $\sqrt t$. On unit subcylinders $N$ has uniform smooth bounds by the same Hölder and Schauder argument as above. Apply linear interior estimates to $N-1$ with those coefficients and its local sup norm, then transfer to $m$. Constants in this paragraph may depend on $L$.

In Cartesian coordinates the metric perturbation for $x\ge L/2$ is $(N^2-1)dx^2$ with $x$ the cylindrical radius. Derivatives of its radial direction cost powers of $1/x$, absorbed by the displayed bounds even for $|z|\gg x$. For bounded $x$ use the axial tail estimates and axis smoothness. Thus the perturbation and its derivatives of order $j$ are $O((x^2+z^2)^{-(1+j)/2})$ at infinity.

The ADM integrand before the factor $1/(16\pi)$ is $(N^2-1)e_x/x-\partial_z(N^2-1)e_z$ in the exterior, with $e_x$ the radial unit vector of the Euclidean cylinder. One can integrate on a large cylinder closed at $z=\pm Z$ and then let $Z\to\infty$. The cap flux vanishes, and the difference from the large-sphere limit tends to zero as the cylinder radius tends to infinity. Indeed the divergence of the ADM integrand is the scalar curvature up to $O((x^2+z^2)^{-2})$ there and the scalar curvature vanishes off compact support. Since $N^2-1=2m+O(m^2)$ and $\int m^2 dz\to0$, the conserved integral of $m$ after the sources stop gives

$$
\boxed{\quad
4 M_{\rm ADM}=\int_\mathbb R m(X,z)\,dz+
\int_X^\infty\int_\mathbb R
 \left(\frac{A_x^2}{N}+N A_z^2\right)\,dz\,\frac{dx}{x}.\quad}
$$

The argument used only the uniform ellipticity of the one-dimensional diffusion and finite extent of the prescribed fields for each individual $L$.

## 5. A finite end correction

Define

$$
 S_0(x)=V_0'^2+\varphi_0'^2+
       e^{2V_0-2a\varphi_0}A_0'^2/x^2,\quad
 \Gamma(x)=\int_0^x S_0(y)y\,dy,\quad n=e^{\Gamma(X)} .
$$

The central translation-invariant lapse for the profiles is $N_0=e^{\Gamma-V_0}$, so $N_0=n>1$ outside $X$. On $0\le x\le X$, $|z|\le L-H$, the difference $N-N_0$ solves a linear equation with bounded potential and uniformly elliptic coefficient $N^2 e^{-2V_0}$, since the scalar profiles there depend only on $x$. The same exponential barrier as in §4, multiplied by a bounded factor for the potential, controls that difference by Gaussian tails in the distance to the two edges. Beyond $|z|=L+H$ apply the exterior barrier to $N-1$. Therefore

$$
 \int m(X,z)\,dz=2L(1-1/n)+C_1+o(1).
$$

To see existence of $C_1$, translate the right end to the origin. On every fixed compact region in $x,z-L$ the prescribed coefficients converge smoothly to those for a single step. The estimates and uniqueness from §3 give local smooth convergence of $N$ to the corresponding solution. Subtract $(1-1/n){\bf1}_{|z|<L}$ and integrate on $z\ge0$ in these translated coordinates. The bounds just proved give an integrable majorant independent of $L$. The left end is its reflection.

The remaining mass integral also has a limit. For fixed $x\ge X$, the derivatives of $A$ are eventually supported in the two translated step regions and the same local convergence applies. From $X$ to $2H$ use a constant integrable majorant on that fixed interval. Above $2H$, the support in $z$ of the derivatives has length $O(x)$ even where the radial cutoff changes, since that requires $x\asymp L$. Both derivatives are $O(1/x)$ and the resulting radial integrand is $O(1/x^2)$. Dominated convergence proves the assertion, with the outer return contributing only $O(1/L)$ on $x\asymp L$.

This proves the mass expansion with $\mathcal T=(1-1/n)/4$. The finite constant is for the family at fixed profiles and fixed $H$. Its value includes the choice of where to mark the two tips. No uniform estimate on this constant is claimed as profiles vary.

## 6. A tension check without a scalar or an axial warp

Take $V_0=\varphi_0=0$. On the plane $z=0$ the magnetic field is normal to the plane, by reflection. With the Maxwell normalization above, the integrated tensile stress is

$$
 -\int_{z=0} T^{\rm Maxwell}_{\nu\nu}\,dA_h
 =\frac14\int_0^\infty \frac{A_x(x,0)^2}{xN(x,0)}\,dx,
$$

where $\nu$ is a unit axial vector. The outer taper contributes $O(L^{-2})$. On the central profile the integral tends to

$$
 \frac14\int_0^X e^{-\Gamma(x)}\Gamma'(x)\,dx
 =\frac{1-e^{-\Gamma(X)}}4=\mathcal T .
$$

No electric carriers were used to obtain this equality. There is also a lowering direction. Dilate $A_0$ radially by a factor $b>1$, keeping its terminal value fixed. Then $\Gamma(X)$ at the new outer radius is divided by $b^2$. This decreases the limiting mass coefficient without changing the flux. There is no proof here that a fixed state of either end forces the core to keep its width.

[Checks of the geometry, diffusion, mass and stress](checks/vacuum_cylinder.py)
