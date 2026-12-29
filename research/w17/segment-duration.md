# A time and width bound with no symmetry along the tube

**Finite segments, 29 December 2026.** This extends the [time-dependent compact period estimate](split-duration.md) to a region in the middle of a finite tube. We impose no translation symmetry, periodicity, boundary condition at the tips or choice of maximal slicing. We also treat nonabelian gauge readings on disks. The field equations enter through a timelike Ricci inequality. The end and metric bounds are substantive assumptions.

## 1. Result

Use coordinates $(t,z,x)$ with $z\in\mathbb R^a$, $a\ge1$, along the tube and $x\in X$. Fix a reference metric on a connected transverse manifold $X$ with compact core and one end
$$
            h_X=dr^2+\alpha^2 r^2 d\phi^2+h_Y,\qquad r\ge r_0 .
$$
Here $Y$ is closed and connected, possibly a point, and the angle has period $2\pi$. Let $X_d$ include the core through radius $d$. Set $h_*=|dz|^2+h_X$, $m=dt^2+h_*$, $d\mu=d\mathrm{vol}_{h_*}$. Take a smooth spacetime on a neighborhood of
$$
         |t|\le T,\qquad |z|\le L,\qquad x\in X_R,\qquad
                       S=\min(T,L,R)
$$
for $S$ large. Use the metric and bounds
$$
    \mathbf g=-V^2(dt+\theta)^2+h,\qquad
    c\le V\le C,\quad c h_*\le h\le C h_*,\quad V|\theta|_h\le1-c ,
                                                                    \tag{1}
$$
where $h,\theta$ are spatial. Assume throughout the end
$$
\begin{split}
   |V-1|+|\theta|_{h_*}+|h-h_*|_{h_*}&\le b(r)\longrightarrow0,\\
   |\mathbf{Hess}\,t|_m+|\mathbf{Hess}\,r|_m+
                      \sum_i|\mathbf{Hess}\,z_i|_m&\le C/r .         \tag{2}
\end{split}
$$
The Hessians use the spacetime connection. The bounds are uniform, and there is no decay requirement in the core. First covariant derivatives of the error from the Lorentzian product bounded by $C/r$ on the end suffice for the second line. This estimate uses stronger metric matching on the end than [the compact case](split-duration.md#1-result).

Let $F$ be a form, possibly vector valued with a positive fiber norm, with $X_F=|F|_m$. Write $|F|_n$ for its positive component norm in a Lorentz orthonormal frame with first member $n$. Assume
$$
             \mathbf{Ric}(n,n)\ge c_1 |F|_n^2
                           \quad\text{for every unit timelike } n    \tag{3}
$$
with $c_1>0$. The same estimates apply to a finite sum of squared form norms. We give applications to the eleven-dimensional and gauge equations in §6.

**Estimate.** For some constants $\gamma,\delta>0$, set $\ell=\gamma S$ and
$$
   d\omega=\ell^{-a-1}dt\,d\mu
       \quad\text{on}\quad |t|\le\delta\ell,\quad |z|\le\delta\ell,\quad x\in X_d .
$$
There exist $D_\ell\to\infty$ and $j_\ell\to\infty$ depending on the reference and bounds such that for all $r_0\le d\le D_\ell$,
$$
   \int X_F^{2/3}\,d\omega\le C d^{4/3}j_\ell^{-1/3},\qquad
   \left(\int X_F\,d\omega\right)^4
                    \le \frac{C d^4}{j_\ell}\int X_F^2\,d\omega .    \tag{4}
$$
For $b(r)=O(r^{-\sigma})$ with $\sigma>0$, $D_\ell$ can be taken at least $\ell^{1/2}$ for large $\ell$, and $j_\ell\ge c_\sigma\log\ell$. Constants allow for fixed choices of length units. Thus if the field has a fixed lower bound on its integrated absolute value per unit longitudinal volume for a positive fraction of the central time interval, bounded mean energy per unit longitudinal volume requires $d\gtrsim(\log S)^{1/4}$ under power falloff. A fixed positive lower bound on an averaged holonomy distance gives this test.

The issue in passing to a finite segment is that the wall now runs through the core at the two ends when $a=1$, or through its longitudinal boundary for $a>1$. The end estimates give no control there. We vary the boundary time only on a belt in the conical region. To control the resulting nonconstant heights we construct a comparison graph that is itself maximal in the model.

## 2. A model graph for the moving belt

Choose a smooth positive function $\rho$ on $X$ equal to $r$ throughout the end, and set
$$
                \Omega_\ell=\{|z|^2+\rho^2<\ell^2\}.
$$
This has smooth boundary for large $\ell$. The small constant $\gamma$ makes room in the given spatial cylinder and time interval for all graphs below. Choose a smooth nonnegative nonzero function $\psi$ on the unit sphere in $\mathbb R^a\times\mathbb R^2$ invariant under rotation of the last two variables and supported where their length is $>3/4$. Extend it as boundary data only.

For small $|v|\le v_0$ solve on the Euclidean unit ball of dimension $a+2$
$$
      \mathrm{div}\!\left(\frac{Df_v}{\sqrt{1-|Df_v|^2}}\right)=0,\qquad
                            f_v|_{\partial}=v\psi .                 \tag{5}
$$
The zero solution has the Dirichlet Laplacian as linearization. The implicit function theorem and elliptic regularity give the smooth small branch with arbitrarily small $C^2$ norm by choosing $v_0$ small. It is rotation invariant by uniqueness on the branch, odd in the parameter, and $f_{v_0}$ is strictly positive in the interior by the maximum principle. Write the last two variables by their radius. For $|s|\le v_0\ell$ put
$$
             w_s(z,x)=\ell f_{s/\ell}(z/\ell,\rho(x)/\ell).
$$
Use these heights on the boundary of $\Omega_\ell$. They are zero near its intersection with the core and equal to $s\psi$ on the belt in scaled coordinates. The gradient is uniformly small, also over the core since $\rho$ has bounded gradient. In particular $\tau=t-w_s$ is uniformly temporal by (1), increasing toward the future. On the end $w_s$ solves the maximal equation (5) for $h_*$ since the radial divergence in the two-plane is unchanged by the cone angle. Also
$$
            |\partial_r w_s|\le C r/\ell,\qquad
            |\mathbf{Hess}\,\tau|_m\le C/r
                           \quad (r_0\le r\le\ell).                 \tag{6}
$$
The first uses smooth radial symmetry at zero. The second follows from the second derivatives in the model variables, of order $1/\ell$, and (2).

## 3. Maximal graphs and uniform height comparison

Seek $t=u_s$ with this boundary and zero mean curvature. For each $s$ use the prescribed curvature continuation of [the cylinder argument §§2–3](split-duration.md#2-spanning-graphs-and-the-height-estimate) with $t-s$ replaced by $\tau$ and $H_s$ by the trace on $t=w_s$. Namely solve
$$
                H=\lambda\big(H_{w_s}(z,x)+B(t-w_s)\big)
$$
from $\lambda=1$ to zero. For the fixed smooth cylinder $B$ can be chosen large enough to make the right hand differential nonnegative on future causal vectors, with $\sup_s\|H_{w_s}\|_\infty^2/B\le\ell^{-2}$. Every spacelike graph with the prescribed boundary has gradient bounded by (1), and height $O(\ell)$ by paths to the boundary of length $O(\ell)$, for instance in the longitudinal variables. Thus all graphs stay strictly inside the given time range for small $\gamma$.

For clarity, the fixed-domain gradient bound including the axial boundary follows from [Bartnik, Theorem 3.1(iii), pp. 161–163](https://doi.org/10.1007/BF01209300) with time function $\tau$. The compact graph has boundary on $\tau=0$. Its boundary mean curvature **vector in spacetime** is bounded since this is the prescribed smooth boundary, and the ambient coefficient and time-function bounds there and throughout the relevant compact cylinder are finite. The prescribed curvature is a smooth ambient scalar with uniform first derivative bounds for fixed $\ell$ as $\lambda,s$ vary, so Bartnik's structure conditions (3.1)–(3.3) apply. The tilt relative to the normal of $\tau$ controls that relative to $\partial_t/V$ since the two observers have bounded relative boost. This estimate need not be uniform as $\ell\to\infty$. Uniform ellipticity at fixed $\ell$ closes the continuation, with invertible Dirichlet linearization as in [the compact argument](split-duration.md#3-existence-including-the-wall-estimate) by (3). The resulting maximal graphs depend smoothly on $s$.

Put $p=du_s+\theta$, $W=(1-V^2|p|_h^2)^{1/2}$ and $g=h-V^2p\otimes p$ on each such graph. We have
$$
                    \mathrm{vol}(g)\ge\mathrm{vol}(t=w_s).
$$
Indeed repeat the normal hitting argument of [the volume comparison](split-duration.md#2-spanning-graphs-and-the-height-estimate) with the target $\tau=0$. There is strict time ordering at a crossing of the initial graph, and $\tau$ is strictly increasing along future causal curves, so no maximizing curve to the interior of the target can meet the common wall. The normal Jacobian is bounded by one by maximality and (3).

Extend $b$ to a bounded positive constant on the core and take it nonnegative and bounded on the end. Define
$$
             A_\ell=\ell^{-2}\left(1+\int_{X_\ell} b\,d\mathrm{vol}_{h_X}\right)=o(1).
$$
With $h_s=u_s-w_s$, the key bounds are
$$
       \int_{\Omega_\ell}|dh_s|_{h_*}^2\,d\mu\le C\ell^{a+2} A_\ell,\qquad
               \sup|h_s|\le M_\ell=C\ell A_\ell^{1/(a+4)}=o(\ell).    \tag{7}
$$
To prove the first, let $W_0=\sqrt{1-|dw_s|_{h_*}^2}$. On the end, concavity of the square root at $W_0^2$, (1)–(2) and bounded coordinate gradients give
$$
  W\,\frac{d\mathrm{vol}_{h}}{d\mu}\le W_0
           -\frac{\langle dw_s,dh_s\rangle_{h_*}}{W_0}
           -\frac{|dh_s|_{h_*}^2}{2W_0}+C b(r).
$$
This one-sided bound still holds near zero $W$. The reference graph volume density is $W_0+O(b)$ there since $W_0$ is bounded away from zero. The linear term integrates to a boundary integral by (5). The actual outer boundary gives zero and the fixed inner cut at $r_0$ contributes $O(\ell^a)$ by (6), $|h_s|\le C\ell$ and the cut area. All core contributions are $O(\ell^a)$ by (1) and bounded gradients. Volume comparison proves the energy bound.

Extend $h_s$ by zero outside. On each end ray at fixed $z$, integrate radially to $\ell$, using the weighted Cauchy–Schwarz estimate of [the cylinder argument](split-duration.md#2-spanning-graphs-and-the-height-estimate), to obtain $\int_{\rm end}|h_s|^2\,d\mu\le C\ell^{a+4} A_\ell$. A large value of magnitude $M$ gives comparable magnitude on end volume at least $c M^{a+2}$ by the uniform Lipschitz bound on the extension. This uses a longitudinal ball of radius proportional to $M$ as well as the cone sector and compact factor. This proves (7).

## 4. Lapse on the belt and tilt throughout a shell

Write $\nu=1/W$, $P=\partial_s u_s$, $N=V P/W$ on the maximal graphs. The variation satisfies
$$
       \Delta_g N=Q N,\qquad Q=|A|_g^2+\mathbf{Ric}(n,n)\ge0,
                 \qquad P|_{\partial\Omega_\ell}=\psi ,
$$
with $A$ the second fundamental form and $n$ the future normal. The boundary lapse vanishes off the moving belt. We need a uniform tilt bound on the support of $\psi$.

On $r\ge\ell/2$ write $y=\ell-(|z|^2+r^2)^{1/2}$. There $|dy|_{h_*}=1$ and $|\mathbf{Hess}\,y|_m\le C/\ell$ by (2). Use upper and lower barriers
$$
     w_s\pm\left(k y-B_0 y^2/\ell\right)
                    \quad\text{for }0\le y\le k\ell/(4B_0)
$$
with $k$ small fixed, $B_0$ large fixed. On $r=\ell/2$ these need not dominate. To make the comparison on this side add to the upper barrier, and subtract from the lower, $\epsilon_0\ell\,\zeta(r/\ell)$, where $\zeta$ is smooth, nonnegative, one at $1/2$, zero for arguments at least $2/3$, and $\epsilon_0$ is small fixed. The gradients remain uniformly spacelike. The barriers dominate on the inner and side cuts by (7), and on the wall by the boundary data. The upper graph has strictly negative mean curvature even translated vertically within the slab. Indeed the $-2 B_0/\ell$ second derivative in $y$ contributes a negative term of size at least $c B_0/\ell$ since the squared tangential gradient of $y$ is bounded below. All other terms are $O(1/\ell)$ by (2) and (6). The lower barrier has positive mean curvature. Comparison as in [the wall calculation](split-duration.md#3-existence-including-the-wall-estimate) bounds the normal slope on the support of $\psi$, where the extra side term vanishes. Thus $\nu$ is uniformly bounded there. The maximum principles give
$$
          0<N\le C,\qquad 0<P\le C W\qquad\text{in the interior}.    \tag{8}
$$
The central time interval is covered for $|z|\le\delta\ell$, $\rho\le\ell/4$ by (7), strict positivity of the model $f_{v_0}$ near the center and oddness of the two endpoint model graphs. Here $\delta$ is chosen sufficiently small.

For $q\ge B_2 M_\ell$ and $4q\le\ell/2$ we claim
$$
             \int_{\Omega_\ell\cap\{q\le r\le2q\}}\nu\,d\mu
                                 \le C\ell^a q^2 .                   \tag{9}
$$
On the graph $h_s$ is the restriction of the time function $\tau$. On $q/2<r<4q$, (6), maximality and uniform temporality give
$$
       |\Delta_g h_s|\le C\nu^2/q,\qquad
               c\nu^2-C\le|\nabla_g h_s|^2\le C\nu^2 .
$$
We now have a true boundary through the shell. Use a smooth $0\le\eta(r/q)\le1$ equal to one on the desired shell and zero near the edges of the larger one. Put
$$
       D=1-(|z|^2+r^2)/\ell^2,\qquad
       \varphi=D\eta-(1-\eta),\qquad
                         Z_\pm=(\pm h_s+\epsilon_1 q\varphi)_+ .
$$
Both tests vanish on the actual boundary by $h_s=0$ and $D=0$ there. They vanish near the radial edges for $B_2>2/\epsilon_1$ by (7). At every interior point of the desired shell at least one is strictly positive since $D>0$ there. Also $|\nabla_g\varphi|\le C\nu/q$. Integrate each test against the Laplacian of $\pm h_s$ as in [the positive-part estimate](split-duration.md#4-a-lapse-and-a-bound-on-the-tilt-in-annuli). On each positive set this bounds the integral of $|\nabla_g h_s|^2$ by $C\epsilon_1$ times that of $\nu^2$, in graph volume. Absorb for small fixed $\epsilon_1$ and use $d\mathrm{vol}_g\asymp d\mu/\nu$. The reference volume of the larger shell is $O(\ell^a q^2)$, proving (9).

## 5. Integration and scale

Set $D_\ell=B_2 M_\ell$ and choose the largest integer $j=j_\ell$ with $2^jD_\ell\le\ell/4$. Take $\chi$ equal to one through $D_\ell$, linear in $\log r$ across the $j$ shells and zero beyond. Then $\chi N$ vanishes on the entire boundary. In particular no estimate on the size of $\nu$ at the axial tips enters the integration. By (8)–(9),
$$
      \int \chi^2N^2Q\,d\mathrm{vol}_g
          \le\int N^2|\nabla_g\chi|^2\,d\mathrm{vol}_g
          \le C\ell^a/j .                                          \tag{10}
$$
Indeed each shell costs $C\ell^a/j^2$, since $|\nabla_g\chi|\le C\nu/(jq)$ there. By (7), $j\to\infty$ and $D_\ell\ge c\ell^{1-2/(a+4)}$. Power decay of $b$ gives power decay of $A_\ell$, so $j\gtrsim\log\ell$ in that case.

A boost between $n$ and $\partial_t/V$ has largest singular value at most $2\nu$ in every exterior degree. Thus $W^2 X_F^2\le C Q$ by (1) and (3). Integrate (10) in $s$, changing variables by $dt=P\,ds$ inside the covered central region. Exactly as in [the spacetime estimate](split-duration.md#6-return-to-ordinary-time), $N^2W^3/P=V^3 P^2/N\ge cP^2$. This gives
$$
              \int X_F^2 P^2\,d\omega\le C/j,\qquad
              \int P^{-1}\,d\omega\le C d^2 .
$$
The second bound uses the available $s$-length and the reference transverse volume of $X_d$. Hölder gives the first part of (4), and interpolation with the integrated square gives the second. All comparisons used a finite region of the original spacetime.

## 6. Compact flux and gauge holonomy

For the [eleven-dimensional field](split-stationary.md#1-setting-and-conclusions) take $a=2$ for an unwrapped membrane with a straight segment, $F=G$, and a transverse compact four-cycle with a fixed smooth dual supported in the core. Its period $q_0$ on every transverse section is the same by closedness. Applying (4) to the fixed support gives
$$
             |q_0|^4 j_\ell\le C\int X_G^2\,d\omega .
$$
Averaging is now over a central time interval and a central longitudinal region. This proof does not identify any two points on opposite ends of the segment.

For the gauge application take the [Einstein-frame field model](quarter-gravity.md#1-field-equations-used-and-gauge-data), in particular omitting the curvature-squared terms there. In spacetime dimension $D$ the term $-c_p|F_p|^2/2$ alongside $R$ in the action contributes
$$
      \frac{c_p}{2(D-2)}
          \left((D-p-1)|\iota_n F_p|^2+(p-1)|F_p|_{n^\perp}^2\right)
$$
to $\mathbf{Ric}(n,n)$, where the second norm denotes the purely spatial restriction. This follows by trace reversal since the matter energy density is $c_p|F_p|_n^2/2$ and the trace is $c_p(p-D/2)$ times the signed squared form norm. For degrees two and three in ten dimensions both coefficients are positive. The scalar kinetic term has a nonnegative contribution. Thus (3) holds for the gauge curvature if $c_F$ has a positive lower bound. More generally the estimate applies to $\sqrt{c_F}\,F$, with a separate weight needed in the holonomy bound if the coupling degenerates. In these models bounded mean square first metric derivatives on a slightly larger core give bounded integrated squared field per longitudinal spacetime volume on a fixed core by the scalar constraint and cutoff proof of [the core energy estimate](split-duration.md#7-core-energy-and-scope), using also a longitudinal cutoff.

Take $X$ to be a disk plane times the compact internal space $Y$, with a smooth reference rotational metric on the plane extended to the cone outside, and a compact gauge group with the chosen invariant norm. At each fixed $(t,z,y)$ let $U_r$ be parallel transport around the circle of radius $r$ in this disk. A smooth connection on the whole disk gives
$$
    \sup_{0<r\le d}\mathrm{dist}(U_r,1)
                    \le\int_{\mathrm{disk}(d)} |F|_m\,dA_* .         \tag{11}
$$
Use radial gauge from its center. The angular coefficient is the radial integral of the curvature coefficient, and the length in the group of the angular transport path is bounded by the integral of its norm. This proves (11) with the bi-invariant distance, independent of conjugations and without commutativity.

Average the left side over the central $t,z$ box and $Y$, using normalized reference measure, and call the result $H_d$. By (4),
$$
             H_d^4 j_\ell\le C d^4\int X_F^2\,d\omega .              \tag{12}
$$
In particular with power falloff and uniformly bounded mean integrated energy through the test radius, $H_d\ge h_0>0$ requires $d\ge c(h_0)(\log S)^{1/4}$. For a bound only on the mean energy **density**, the integral on the right is $O(d^2)$, giving the weaker exponent $1/6$. If $d>D_\ell$ the stated lower bounds already hold by (7).

For [the individual half rotations](quarter-flux.md) or [a fixed irrational turn](continuous-tubes.md) in the centerless vacuum the distance of the limiting gauge meridian from the identity is strictly positive. A turn acting nontrivially on a root already certifies this. Retaining such a turn within a fixed disk on a positive fraction of the central spacetime and internal parameters would contradict (12) for arbitrarily large regular segments with bounded mean energy. This conclusion treats the two-derivative field model under (1)–(3). It is compatible with an exterior phase measurement at a growing radius near one instant, with a spreading tube or a change of geometry. It does not exclude a twist for which the loop fails to bound an ordinary smooth gauge disk, a source at a singularity, a different end metric or higher-derivative and quantum effects. In particular it does not prove that W17 lacks a charged end.

The [finite checks](checks/segment_duration.py) test the support inequality, scaling, trace reversal and shell test signs. The domain and graph estimates require analytic review.
