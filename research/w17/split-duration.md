# How long can a regular cylinder carry a fixed compact period?

**A time-dependent obstruction, 29 December 2026.** The [stationary argument](split-stationary.md) uses the lapse of a Killing field. Here there need be no Killing field. We vary the time on the cylinder wall, construct a family of maximal graphs and estimate its lapse. Even a nearly null part of a graph is allowed. A change of variables in spacetime then bounds a *physical* four-form period on ordinary time sections.

## 1. Result

Fix a smooth connected ten-manifold with a reference Riemannian metric $h_*$ which outside a compact core is
$$
               dr^2+a^2 r^2d\phi^2+h_F,\quad F\ \text{closed and connected}.
$$
Use the core and this one end through $r=R$, denoted $X_R$. A typical $F$ is $T^2\times N^6$ as for [the stationary problem](split-stationary.md). Time and distance use fixed units. Consider a smooth Lorentzian cylinder
$$
   [-T,T]\times X_R,\quad
   \mathbf g=-V^2(dt+\theta)^2+h,\qquad
   c\le V\le C,\quad c h_*\le h\le C h_*,\quad V|\theta|_h\le1-c .    \tag{1}
$$
Here $h,\theta$ are spatial, all coefficients can depend on time, and $\partial_t$ is future timelike. Let $m=dt^2+h_*$, $d\mu=d\mathrm{vol}_{h_*}$. Assume uniformly on the end
$$
    |\mathbf{Hess}\,t|_m+|\mathbf{Hess}\,r|_m\le C/r,\qquad
    |\theta|_{h_*}^2+\left|d\mathrm{vol}_{h}/d\mu-1\right|
                       \le b(r),\qquad b(r)\longrightarrow0 .         \tag{2}
$$
The Hessians are ambient. For example uniform product conical falloff with first derivatives $O(1/r)$ in space and time suffices. There is no bound on second derivatives in (2).

Use the two-derivative eleven-dimensional Einstein equation with smooth four-form $G$ as in [the normalization](split-stationary.md#1-setting-and-conclusions), and $dG=0$. For a fixed compact region $D$ in the interior put
$$
       \mathcal E_D=\frac1T\int_{-T/2}^{T/2}\int_D |G|_m^2\,d\mu\,dt .
$$
By (1) this is comparable to the time-averaged integrated energy seen by the unit normals to the coordinate slices in $D$. Let $Z$ be a compact oriented four-cycle with smooth closed dual six-form $\rho$ supported in $D$, and $q=\int_Z G$ on any time section. The inserted four-sphere with its Thom dual in [the smooth replacement](split-surgery.md) gives this test.

**Claim.** As $\min(R,T)\to\infty$, uniformly under (1)–(2),
$$
                      |q|^4\le o(1)\,\mathcal E_D .                  \tag{3}
$$
If $b(r)=O(r^{-\sigma})$ for any $\sigma>0$ then, for sufficiently large $\min(R,T)$,
$$
                   |q|^4\log\min(R,T)\le C_D\,\mathcal E_D .          \tag{4}
$$
Constants may depend on the reference geometry, end bounds and fixed dual. Thus with a fixed nonzero period even the **mean** energy in the core must diverge, unless one of the geometric hypotheses fails. Bounded first metric derivatives on a slightly larger fixed core suffice for bounded energy. There is also a local spacetime estimate without any topological hypothesis in §6.

In particular the result tests arbitrarily long evolution of the proposed smooth unit-flux cylinder under uniform control. It does not require an eternal solution, convergence, periodicity, a preferred gauge for the four-form or an imposed maximal foliation. It requires (1) in *one* set of coordinates on the whole comparison cylinder. A bound on curvature alone does not supply this.

## 2. Spanning graphs and the height estimate

Use $\ell=\min(R,c_0T)$ with $c_0>0$ small, and work over $X_\ell$ with constant boundary time $s$, $|s|\le 3T/4$. For a spacelike graph $t=u(x)$ with this boundary write
$$
        p=du+\theta,\qquad W=\sqrt{1-V^2|p|_h^2},\qquad
        g=h-V^2p\otimes p,\qquad d\mathrm{vol}_g=W\,d\mathrm{vol}_h .
$$
Coefficients are evaluated at $t=u$. Every such graph has $|du|_{h_*}\le C_0$ by (1), hence $|u-s|\le C_1\ell$ by paths to the wall. We choose $c_0$ so this is at most $T/8$ for large $\ell$.

For the existence argument let $H$ be the trace of the derivative of the future unit normal $n$, and $H_s(x)$ this trace on $t=s$. Continue from $u=s$ at $\lambda=1$ to $\lambda=0$ in
$$
   H=F_\lambda(t,x)=\lambda\left(H_s(x)+L(t-s)\right),\qquad
                   0\le\lambda\le1 .                               \tag{5}
$$
Here $L$ can be arbitrarily large for the fixed cylinder. Take it common to all $s$ so $dF_\lambda$ is nonnegative on future causal vectors and $\sup_s\|H_s\|_\infty^2/L\le\ell^{-2}$. This is possible by smoothness on the fixed compact set and a uniform speed bound $|dx|_{h_*}\le C\,dt$ on future causal vectors by (1).

We first prove for **every** smooth solution of (5) that
$$
              \mathrm{vol}(t=s)\le e^{C/\ell^2}\mathrm{vol}(g).      \tag{6}
$$
Both volumes are through the same wall. Use proper-time maximizing normals from the graph to the time section, going to the future or the past as necessary. Here are details since the graph has a boundary.

* Every interior point of the time section off the graph is timelike related to the graph along its coordinate line. Maximize proper time from the graph in that direction to the point. The time range is compact, causal curves have uniformly bounded coordinate speed, and the length is upper semicontinuous under causal curve compactness. Equivalently use Arzelà–Ascoli in the time parameter and upper semicontinuity from the concave proper-time integrand in the velocity. A future causal curve from the graph stays strictly above it since $d(t-u)$ is strictly positive on future causal vectors at any crossing. The past case reverses the sign. A curve ending on $t=s$ in the interior therefore cannot touch the wall, where $u=s$. The initial point of a nonzero length maximizer is interior as well.
* The maximizer is a timelike normal geodesic with no earlier focal point by the first and second variations. Along these normals the transverse volume Jacobian $J$ satisfies $(\log J)'=H_{\rm dir}$ and $H_{\rm dir}'=-|A|^2-\mathbf{Ric}(n,n)\le0$ up to a focal point. Here $A$ is the evolving second fundamental form and the direction is toward the section. These are the local normal comparison arguments of [Treude and Grant, Theorems 2.5 and 2.8](https://arxiv.org/pdf/1201.4249v1). Timelike convergence follows from the [electric and magnetic signs](split-stationary.md#1-setting-and-conclusions).
* At the initial point, with $d=|u-s|$, the directed trace is at most $\lambda(\|H_s\|_\infty-Ld)$. Proper time is at most $C d$ by (1). Thus $\log J\le C\|H_s\|_\infty^2/(4L)$, using the positive part when necessary. Letting the travel time depend on the starting point to reach $t=s$ only decreases the Jacobian. In the induced metric it subtracts the square of the differential of travel time from the fixed-time normal variation metric, by the Gauss lemma.
* The normal hitting map is smooth locally wherever it reaches the section in the interior, since $dt$ is timelike. One uses signed normal time, including zero at intersections. Each starting point yields at most one hit. The hits with the above Jacobian bound cover the time section up to its boundary. A focal point precisely at the hit gives zero Jacobian, and at zero travel time the same comparison gives a bound of one. The area formula, allowing repeated coverage, proves (6).

Use $b$ from (2), bounded by a fixed constant on the core after enlarging it there, and define
$$
    a_\ell=\ell^{-2}\left(1+\int_{X_\ell} b\,d\mu\right)=o(1).
$$
Since $1-W\ge V^2|p|_h^2/2$, comparing the two volumes in (6) to the reference volume gives
$$
    \int_{X_\ell}|du|_{h_*}^2\,d\mu\le C a_\ell\ell^2,\qquad
             \|u-s\|_\infty\le M_\ell=C\ell a_\ell^{1/4}=o(\ell).     \tag{7}
$$
For the second estimate, integrating radially to the boundary and using Cauchy–Schwarz with weight $r$ gives $\int_{\rm end}|u-s|^2\,d\mu\le C\ell^2\int_{\rm end}|du|^2\,d\mu$, since $\int_0^\ell r\log(\ell/r)\,dr=\ell^2/4$. If the supremum is $M$ larger than a fixed constant, the Lipschitz bound gives $|u-s|\ge M/2$ on end volume at least $c M^2$. Indeed a ball of radius proportional to $M$ fits before the wall, and can be moved out of the fixed core at cost a bounded distance plus a small multiple of $M$. On the cone such a ball contains a sector of area at least $c M^2$ times the compact factor. This proves (7), absorbing bounded $M$ by the definition of $a_\ell$.

## 3. Existence, including the wall estimate

Take a small constant $k>0$ so all graphs with $|du|_{h_*}\le k$ are uniformly spacelike by (1). In $0\le y=\ell-r\le k\ell/(4B_0)$ use
$$
                 s\pm w,\qquad w=k y-B_0 y^2/\ell .
$$
Choose $B_0$ a sufficiently large fixed constant. The upper graph, even translated in time within the slab, has $H\le(-c'B_0+C')/\ell$. Indeed the mean curvature is minus the tangential trace of the ambient Hessian of $t-w$, divided by the timelike length of its gradient. The term from $w''=-2B_0/\ell$ has the claimed sign and size since the squared tangential gradient of $r$ is bounded below by metric comparison on this graph. All other terms cost $O(1/\ell)$ by (2). The lower graph has the reverse bound. Also $|H_s|\le C/\ell$ on this collar by (2). Take $B_0$ large enough to dominate it. On the inner boundary $w=3k^2\ell/(16B_0)>M_\ell$ for large $\ell$. At an interior positive maximum of $u-s-w$ the mean curvature of $u$ is at most that of the translated upper barrier, whereas the right hand side of (5) is at least $-|H_s|$. This is impossible. The lower test is identical with inequalities reversed. Thus $|du|_{h_*}\le k$ at the wall.

For clarity we supply the remaining estimates for the continuation. Constants until the end of this section may depend on the individual smooth cylinder and $L$. Put $U=\partial_t/V$, $\nu=-\mathbf g(n,U)=1/W$ and let $A$ now denote the second fundamental form of the graph. With the sign $\Delta=\mathrm{div}\nabla$ on $g$ we have
$$
\begin{split}
       |\nabla\log\nu| &\le |A|+C\nu ,\\
       \Delta \nu/\nu &\ge |A|^2-C\nu|A|-C\nu^2 ,\\
       |\Delta u|&\le C\nu^2,\qquad
       c'\nu^2-C\le |\nabla u|^2\le C\nu^2 .                        \tag{8}
\end{split}
$$
Here are the tensor estimates behind the second line. In a graph orthonormal basis $e_i$, the ambient traced second covariant derivative of the normal along the graph is
$$
               |A|^2 n + \mathrm{div}_g A
$$
with the divergence raised tangentially. By Codazzi its tangential part consists of the gradient of $H$ and a mixed Ricci term up to sign. Their components are $O(\nu^2)$, since $H=F_\lambda$ has bounded ambient first derivatives and $n,e_i$ have $m$-norm $O(\nu)$. Pairing with $U$ costs at most another $O(\nu)$. Differentiating $U$ twice contributes the tangential trace of its ambient second derivative and $H\mathbf\nabla_n U$, paired with $n$, together $O(\nu^3)$. The cross term pairs $A_i{}^j e_j$ with $\mathbf\nabla_{e_i}U$, costing $O(|A|\nu^2)$. This gives the stated estimate. For the first line use $|U^\top|\le\nu$ in the first derivative and $|\mathbf g(n,\mathbf\nabla_{e_i}U)|\le C\nu^2$. For the last line trace the ambient Hessian of $t$, adding $H\,dt(n)$, and use $|\nabla u|^2=dt(n)^2+\mathbf g^{-1}(dt,dt)$ with $dt(n)$ comparable to $\nu$.

At an interior maximum of $\log\nu+f(u)$ put $z=|\nabla\log\nu|=|f'||\nabla u|$. By $|A|\ge z-C\nu$,
$$
            |A|^2-C\nu |A|-z^2\ge -C'(\nu z+\nu^2).
$$
This follows by minimizing the quadratic over $|A|\ge\max(0,z-C\nu)$. For $\nu$ large the Laplacian of the test is therefore at least $(c'' f''-C''(1+|f'|))\nu^2$ for convex $f$. Take $f(v)=\exp(B_1(v+T))$ with $B_1$ sufficiently large. The maximum principle and the wall bound give a finite upper bound on $\nu$ uniform in $\lambda,s$ for this fixed cylinder.

The linearization of $H-F_\lambda$ at a solution for normal speed $N$ is
$$
          \Delta N-\left(|A|^2+\mathbf{Ric}(n,n)+dF_\lambda(n)\right)N.
$$
A vertical graph change $v$ gives $N=V\nu v$. Tangential terms differentiate the zero residual. See also [Bartnik, (5.1) and Proposition 5.1](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6422-11511_2006_Article_BF02392297.pdf#page=26). The parenthesis is nonnegative, so the linearized Dirichlet problem is invertible. The preceding gradient bound gives compactness for fixed parameters varying in the compact ranges above, by the same uniformly elliptic estimates as in [the stationary continuation](split-stationary.md#3-closing-the-continuity-argument). In this case the area density is $\sqrt{\det h(u,x)}\,W$ and the extra zeroth-order terms from varying $u$ and prescribing $F_\lambda$ are smooth on the attained compact gradient range. Local uniqueness and continuation along $\lambda$ give solutions down to zero, smoothly depending on $s$. In detail, a limiting solution obtained on a convergent subsequence has a unique implicit branch in a neighborhood, which the continuing branch must follow to that parameter. Smooth dependence on nearby $s$ follows by finitely many such neighborhoods along the compact continuation from $u=s$. We do not need uniqueness among all solutions.

## 4. A lapse and a bound on the tilt in annuli

Use the maximal graphs $u_s$ just obtained at $\lambda=0$. Put
$$
     P=\partial_s u_s,\qquad N=VP/W,\qquad
     Q=|A|^2+\mathbf{Ric}(n,n).
$$
The lapse equation is
$$
                 \Delta N=Q N,\qquad 0<N\le C,\qquad 0<P\le C W.     \tag{9}
$$
Indeed $P=1$ on the boundary, where the wall estimate controls $1/W$. The maximum principles give the lapse bounds with a constant independent of the cylinder. Thus at each point of $X_\ell$ the $s$-interval maps monotonically onto a time interval containing $[-T/2,T/2]$ by §2. No uniform lower bound on $N$ or $P$ is apparent.

The other difficulty is that the energy of a cutoff on the graph can be large at small $W$. We prove, for a sufficiently large fixed $B_2$,
$$
         \int_{d\le r\le 2d}\frac{d\mu}{W}\le C d^2,\qquad
                  B_2 M_\ell\le d,\quad 4d\le\ell .                 \tag{10}
$$
On $d/2<r<4d$ maximality and (2) imply
$$
              |\Delta u_s|\le C\nu^2/d,\qquad
     c'\nu^2-C\le|\nabla u_s|^2\le C\nu^2,\qquad
              |\nabla r|\le C\nu .
$$
These constants are now uniform. Choose a smooth function $\psi(r/d)$ between $-1$ and $1$, equal to one on $[d,2d]$ and minus one near the outer and inner edges, with radial derivative bounded by $C/d$. Use the compact test
$$
                      z=(u_s-s+\delta d\,\psi)_+
$$
on this annulus, with small fixed $\delta>0$ and $B_2>2/\delta$. On $[d,2d]$ it is positive, and throughout it is at most $2\delta d$. Integrating by parts gives
$$
 \int_{z>0}|\nabla u_s|^2\,d\mathrm{vol}_g
       =-\int z\Delta u_s\,d\mathrm{vol}_g
          -\delta d\int_{z>0}\langle\nabla\psi,\nabla u_s\rangle\,d\mathrm{vol}_g
       \le C\delta\int_{z>0}\nu^2\,d\mathrm{vol}_g .
$$
Take $\delta$ small and absorb. The remaining volume is $O(d^2)$ and $\nu^2d\mathrm{vol}_g$ is comparable to $d\mu/W$. This proves (10). The positive part is important since the large-tilt errors are integrated on exactly the same set as the favorable term.

## 5. Capacity on the changing graphs

Let $d_0=B_2 M_\ell$, and take $j$ maximal with $2^j d_0\le\ell/2$. Then $j\to\infty$. Let $\chi$ be one through $d_0$, zero beyond $2^j d_0$, linear in $\log r$ between them. Testing (9) against $\chi^2 N$ gives the identity
$$
    \int \left(\chi^2N^2 Q+|\nabla(\chi N)|^2\right)\,d\mathrm{vol}_g
                     =\int N^2|\nabla\chi|^2\,d\mathrm{vol}_g
                     \le C/j .                                     \tag{11}
$$
Indeed on each of the $j$ annuli, $|\nabla\chi|\le C\nu/(jd)$, and (10) bounds the integral there by $C/j^2$. For $b(r)=O(r^{-\sigma})$, $a_\ell$ decays at least as a positive power of $\ell$ by radial integration. Hence $j\ge c_\sigma\log\ell$ for large $\ell$. No lower bound on the graph metric in the interior was used.

## 6. Return to ordinary time

Write $X=|G|_m$ here. At each point choose the orthonormal frame of the graph normal. In this frame the positive sum of squared four-form components is bounded by $6\mathbf{Ric}(n,n)$. Changing to the frame of $U$ costs at most $2\nu$ in form norm. Indeed one Lorentz boost has singular values $e^b,e^{-b},1,\ldots,1$ with $\cosh b=\nu$, and its fourth exterior power can use the expanding direction only once. The $U$ frame is uniformly comparable to $m$ by (1). Thus
$$
                             W^2 X^2\le C Q .
$$
For fixed $D$ and sufficiently large $\ell$, (11) now gives $\int_D N^2 W^3 X^2\,d\mu\le C/j$ on each graph. Integrate in $s$ and use $dt=P\,ds$ at fixed spatial coordinate. By $N^2W^3/P=V^3 P^2/N\ge c'P^2$,
$$
             \int X^2 P^2\,d\omega\le C/j,\qquad
             \int P^{-1}\,d\omega\le C_D,\qquad
       d\omega=T^{-1}d\mu\,dt\quad\text{on }D\times[-T/2,T/2].      \tag{12}
$$
Here $P$ is read at the corresponding $s$, and the second bound is just the available length in $s$. Hölder gives
$$
  \int X^{2/3}d\omega
       \le\left(\int X^2P^2\,d\omega\right)^{1/3}
           \left(\int P^{-1}\,d\omega\right)^{2/3}\le C_D j^{-1/3}.
                                                                         \tag{13}
$$
This is the local conclusion irrespective of periods. Using the dual test on ordinary slices and $dG=0$ gives
$$
     |q|\le C_D\int X\,d\omega
          \le C_D\left(\int X^{2/3}\,d\omega\right)^{3/4}
                  \left(\int X^2\,d\omega\right)^{1/4}.
$$
Together these prove (3) and (4). In particular (13) also excludes persistence of a field with a fixed positive lower bound on regions of fixed positive spacetime fraction in a bounded core. The $L^2$ input in (3) controls concentration when only a period is known.

## 7. Core energy and scope

For a slightly larger fixed compact neighborhood $D'$ of $D$,
$$
       \mathcal E_D\le C_{D'}\left(1+
               \frac1T\int_{-T/2}^{T/2}\int_{D'}
                    |\nabla^m\mathbf g|_m^2\,d\mu\,dt\right).        \tag{14}
$$
Indeed on a coordinate slice with metric $\gamma$ and second fundamental form $K$, the scalar constraint is
$$
      R_\gamma+(\mathrm{tr}K)^2-|K|^2
             =\tfrac12\left(|E|^2+|B|^2\right)
$$
in its unit-normal frame, by the Einstein equation. The slice metric is uniformly comparable to $h_*$ and $K$ is bounded in norm by $C|\nabla^m\mathbf g|_m$. Multiply by a nonnegative compact cutoff in $D'$ equal to one on $D$. Express the scalar curvature with the background connection of $h_*$ as the contraction of its curvature plus a derivative of the connection difference and terms quadratic in that difference. Integrating the derivative by parts puts at most first derivatives on the cutoff, inverse metric and volume ratio. All terms are bounded in integral by the right hand side of (14) after time averaging. This proves the assertion.

The hypotheses and conclusion concern smooth cylinders. In particular no lower bound is proved on the lifetime of the data in [the pair construction](split-pair.md). Under (1)–(2), an evolution keeping that compact period and bounded mean energy cannot contain cylinders of both unbounded radius and unbounded duration. A loss of the coordinate bounds, a different end, a singular source, a change in the field equations, or a magnetic reading with no such compact period can avoid this argument. The result does not decide which tubes count in W17.

The [finite checks](checks/split_duration.py) test the normal Jacobian, trace and boost factors, wall and capacity scalings, and exponents in the spacetime estimate. They do not certify the analytic arguments.
