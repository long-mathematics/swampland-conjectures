# A magnetic handle threaded by a tube of arbitrary real flux

Attach two magnetic mouths to the [finite source-free tube](vacuum-cylinder.md). The initial manifold is $\mathbb R^3\#(S^1\times S^2)$ with **one** asymptotically flat end, zero electric field and zero second fundamental form. Prescribe any real tube flux $\Phi>0$ and choose any allowed integral period $m\ge2\Phi$ in the same units. Reversing the magnetic field reverses both signs. Use the one-vector classical theory of the preceding note. The period convention is $qm/(2\pi)\in\mathbb Z$ for each electric charge $q$.

* All the flux of the central tube runs through the throat. A complete sphere around a mouth carries $\pm m$. Its exterior after omitting the disk occupied by the tube gives $\pm(m-\Phi)$. A timelike comparison gives $\exp(iq\Phi)$ exactly for a test charge $q$.
* The common gluing sphere is totally geodesic. No compact minimal surface reaches the long middle. On cutting the handle there are two boundary mouths at exterior distance $2L+O(1)$. The exterior ADM mass differs from the [mass before inserting the mouths](vacuum-cylinder.md#5-a-finite-end-correction) by $o(1)$ as $L\to\infty$ with fixed profiles.
* The same integral period and topology separately admit data with bounded mass as the mouths are separated. The charged topology by itself does not require the additional tube.

These are classical constraint and local evolution results. A magnetic wormhole is an old idea, see [Ortín](https://arxiv.org/abs/hep-th/9501094v1). Compare the [earlier compact bridge with charged scalars](higgs-bridge.md). Here the joining uses a spherical inversion without added matter. The two mouths are the sides of a single nonseparating sphere. Their separation is measured through the exterior. Nothing here constructs topology change or identifies a quantum sector in which the nonintegral reading is compulsory.

## 1. Feeding the tube through the throat

Keep the coordinates, $L,H,X$, fields $F_0,\varphi$ and metric $h_0$ of the [tube construction](vacuum-cylinder.md). Use fixed profiles and $H>10X$ while sending $L$ to infinity. Put $f=\Phi/(2\pi)$ and $M=m/(2\pi)$. Choose the radial coefficient $A_0(x)$ strictly increasing with positive derivative for $0<x<X$ and constant $f$ thereafter. This includes the Melvin choice by using a monotone cutoff in $A_0=A_M+\chi_1(f-A_M)$ with $\chi_1$ rising to one. Let

$$
 D=D_L(x,z)\chi(x/L),\qquad
 F_0=d(A_0 D)\wedge d\theta .
$$

Let $R=\sqrt{x^2+z^2}$, $P=L+4H$ and $p_\pm$ be points on the axis at $z=\pm P$. Write $r_\pm=|(x,z\mp P)|$ and $u_\pm=(\pm z-P)/r_\pm$.

First ignore the balls $r_\pm<H$. For $|z|<P$ and also for $x\ge X$ use the angular potential coefficient

$$
 A=A_0+(M-A_0)\frac{A_0}{f}(1-D).
$$

For $x<X$ and $|z|\ge P$ outside the balls use $A=M$. The two prescriptions match smoothly. Indeed near that change $D=0$ for small $x$, and $A=M$ wherever $A_0=f$ and $D=0$. The field at large spatial distance is zero. The coefficient is zero on the axis between the mouths and $M$ on the outer axis components, to be subtracted there in regular gauges.

On the spheres $H/2\le r_i\le H$ use the same outer pattern at the given radius, namely

$$
 A_{\rm out}(r_i,u_i)=
 \begin{cases}
 A_0(x)+(M-A_0(x))A_0(x)/f & u_i<0,\\
 M & u_i\ge0 ,
 \end{cases}
 \qquad x=r_i\sqrt{1-u_i^2}.
$$

This is smooth across the equator, where it is constant. The step profile $D$ vanishes throughout these balls. Interpolate by a smooth radial convex combination from $A_{\rm out}$ near the outer radius to $M(1+u_i)/2$ by the inner radius, continuing the latter function inwards. With $F=dA\wedge d\theta$ away from the axis these formulas give a regular closed two-form on the punctured space. The upper sphere has flux $-m$ in its usual outward orientation, the lower one $m$. The reflection $z\mapsto-z$ preserves $F$.

**Pointwise energy comparison.** We have $|F|_b^2\ge |F_0|_b^2$ for the diagonal background of §2. At $x\ge X$ outside the balls this follows from $A=M-(M-f)D$ and $M-f\ge f$. At $x<X$ the step $D$ is independent of $x$ and, in the region of the first prescription,

$$
 A_x=A_0'\left(1+\frac{M-2A_0}{f}(1-D)\right)\ge A_0' D,\qquad
 |A_z|=\frac{M-A_0}{f}A_0|D_z|\ge A_0|D_z|.
$$

Elsewhere $F_0=0$ where the special prescriptions apply. In particular this construction needs no subtraction of a positive energy tail in the comparison equation.

**Field lines.** On every cross section in the central region the values $0<A<f$ label the full flux of the inner tube. Follow that inner branch toward a mouth, at fixed $\theta$. For $|z|\le P-H$ the equation $A(x,z)=v$ for any $0<v<f$ has a unique inner root in $0<x<X$ with positive radial derivative. The axial step has finished before the mouth ball. There the root continues along a cylinder to the ball. In the interpolating spherical region the angular potential increases with $u_i$ wherever $0<A<f$ on this branch. Indeed on the southern part $dx/du_i>0$, and the radial interpolation at fixed $r_i$ preserves monotonicity. When the weight of the round function is positive the derivative is strictly positive even on the former plateau. There is exactly one crossing of the level $v$ on each sphere. Thus this branch reaches the round inner collar at $u_i=2v/M-1$. Such level curves at fixed angle are the kernel lines of $F$. After the reflection gluing they pass through the throat and return by the other mouth. The labels exhaust the flux, apart from sets of zero flux at their endpoints.

On an upper sphere centered at $p_+$ with radius $20H\ll r\ll L$, take a southern hole of cylindrical radius $X<x_h<r/3$ in the direction of the tube. At the rim $A=f$ exactly. At the north axis $A=M$ and at the south axis $A=0$. Integrating from north to the rim gives $\Phi-m$, whereas integrating to the south pole gives $-m$. At the lower mouth all signs reverse. These computations concern the two-form itself and survive the metric changes below.

## 2. Preparing round collars

Fix a sufficiently small $\rho>0$, independent of $L$, and remove the coordinate balls $r_\pm<\rho$. In the following local estimates coordinates are in fixed units. Denote the outward normal of the remaining domain by $\eta$, pointing into either missing ball. Modify $h_0$ to a background $h_b$ exactly Euclidean for $r_\pm\le\sqrt{\rho}$ and unchanged for $r_\pm\ge2\sqrt{\rho}$. Use a reflected radial cutoff on the perturbation of the Euclidean metric. The change and any fixed finite number of derivatives are $O(\rho^j)$ for every fixed $j$, uniformly in $L$ for large $L$.

To see this, in fixed neighborhoods of $p_\pm$ the prescribed profiles vanish. For small cylindrical $x$, the radial heat comparison from [§4](vacuum-cylinder.md#4-asymptotic-flatness-and-the-mass-formula), starting at axial distance at least $H$ from the poles, bounds $N-1$ by $C\exp(-cH^2/x^2)$. Interior estimates in cylinders of axial radius proportional to $x$ give any finite number of derivatives at polynomial cost. These bounds also absorb the powers of $1/x$ in Cartesian components.

Define on this background

$$
 V=\tfrac14 e^{-2a\varphi}|F_0|_b^2,\qquad
 W=\tfrac14 e^{-2a\varphi}(|F|_b^2-|F_0|_b^2),\qquad
 E=\tfrac18(R_b-2|d\varphi|_b^2)-V .
$$

The nonnegative difference $W$ is bounded by $C(r_+^{-4}+r_-^{-4})$ at fixed profiles and $H$. Indeed inside $x<X$ away from the two tip neighborhoods the difference vanishes. In the step regions at large $x$ the distance to the corresponding tip is $O(x)$ and $|F|+|F_0|=O(x^{-2})$. On the outer taper $x$ is comparable to $L$. The remaining regions have bounded size or the round pole field.

Here $V$ denotes a potential, distinct from the earlier axial warp. The error $E$ is supported in the two interpolation annuli and obeys the same bounds by arbitrarily high powers of $\rho$. There $W\gtrsim_m\rho^{-2}$ since the full flux is the round area form. For the physical metric $\psi^4 h_b$ the Hamiltonian and gluing conditions are

$$
 -\Delta_b\psi+(V+E)\psi=(V+W)\psi^{-3},\qquad
 \partial_\eta\psi-\frac{\psi}{2\rho}=0,\qquad \psi\to1
 \ \text{at outer infinity}.
$$

The magnetic norm scales by $\psi^{-8}$ when squared, while the scalar gradient squared scales by $\psi^{-4}$. This explains the different positions of the scalar and the magnetic energy. The boundary condition makes each round-coordinate sphere totally geodesic in the physical metric even for angle-dependent boundary values.

## 3. Existence with uniform control

The background including the removed balls is uniformly comparable to the Euclidean metric. Its Green kernel for $-\Delta_b$ is bounded above and below by positive constants times inverse Euclidean distance, uniformly in $L$ and small $\rho$ at fixed profiles. For example apply the [two-sided Gaussian estimate](https://arxiv.org/pdf/1707.04620v1) to the divergence operator with Cartesian coefficient $\sqrt{\det h_b}\,h_b^{ij}$ and integrate in time. For the pure divergence equation parabolic rescaling to unit time preserves ellipticity. This yields the Green operator $\mathcal G$ with sources integrated against $d{\rm vol}_b$. Write $G_\pm$ for $4\pi$ times the kernels with poles at $p_\pm$.

The constant one is a lower solution, since $E\le W$ and its boundary expression is negative. An upper solution is

$$
 U=1+\frac{K}{\rho}(G_++G_-)+2\mathcal G(W\,{\bf1}_{r_\pm\ge\rho}).
$$

The indicator means outside both balls. First take $K$ sufficiently large, then $\rho$ sufficiently small. On the sphere $r_i=\rho$, $G_i=1/r_i+O(\rho^{-1/2})$ with remainder gradient $O(\rho^{-1})$. Indeed after subtracting the pole the remainder is harmonic in the flat ball of radius $\sqrt\rho$, with the stated size on its boundary. The other pole is bounded with gradient $O(\rho^{-1/2})$ there. Thus the sum of the two Greens has Robin expression at least $1/(4\rho^2)$. The last potential has value $O_m(\rho^{-2})$ near each sphere and gradient $O_m(\rho^{-3})$. The first bound follows by convolution with $r_i^{-4}$ outside radius $\rho$ and the second by the local Poisson gradient estimate at scale $\rho$ in the flat ball, valid also with a bounded discontinuous source. Hence $U$ has nonnegative boundary expression.

In the exterior $-\Delta_b U=2W$. On the error annuli $U=O_{K,m}(\rho^{-2})$, so $|E|U\le W$ there. These inequalities prove the upper solution property.

For details of comparison with this sign of Robin coefficient, $D=1+(G_++G_-)$ is positive, harmonic on the exterior and has strictly positive boundary expression. Divide linear comparison functions by $D$ to use the maximum principle for $-\Delta_b+c$ with constant $c>0$. At a negative boundary minimum of the quotient, its outward normal derivative would have to be positive, which is impossible. On bounded exhaustions with outer Dirichlet value one, the linear Robin problem is solvable by the usual elliptic Fredholm alternative and this uniqueness. On a region with bounded inner and outer boundaries standard Robin regularity supplies the smooth linear solutions. Take $c$ large enough that

$$
 u\longmapsto (c-V-E)u+(V+W)u^{-3}
$$

is increasing for $u\ge1$. Monotone iteration from one, bounded by $U$, and local elliptic estimates up to the two spheres give a smooth reflected solution after exhaustion. The operators and both barriers may be chosen reflection and rotation invariant. The Green estimates imply

$$
 0\le u=\psi-1\le C_\rho(r_+^{-1}+r_-^{-1}).
$$

Here and below constants may also depend on the fixed field profiles and period. For the last potential split the integral of each $r_i^{-4}$ at half the distance to its center, then use local integrability of inverse distance on the other part. The condition at infinity follows as well.

## 4. One end and a mass comparison

Identify the two boundary spheres by the reflection in $z=0$. In a collar use the logarithmic radius $\ell=\log(r_i/\rho)$ and $w=\sqrt{r_i}\psi$. The physical metric there is

$$
 w^4(d\ell^2+d\Omega_2^2).
$$

The boundary condition is $w_\ell=0$. In either collar the identical cylinder equation is

$$
 -w_{\ell\ell}-\Delta_{S^2} w+\tfrac14 w
 =\frac{m^2}{64\pi^2}w^{-3}.
$$

Indeed $|F|_b^2=m^2/(16\pi^2 r_i^4)$. Reflection identifies the boundary values and makes the continuation an even weak solution, hence smooth by elliptic regularity. The reflected two-forms agree, and the sphere map reverses boundary orientation. Matching integral sphere periods allows gluing the connections, since two connections of the same curvature on the collar differ up to gauge by an exact one-form. The resulting handle has one asymptotically flat exterior and complete smooth data. The fundamental two-cycle carries the ordinary period $m$ up to orientation.

At the outer infinity $u=c_L/R+o(R^{-1})$, with the differentiated expansion to first order and $c_L\ge0$. Indeed there $u$ is harmonic for $h_b$ and $O(1/R)$. Annular estimates give the corresponding derivative bounds, so the flat Laplacian is $O(R^{-4})$ and the ordinary Newton potential expansion gives the assertion. By the conformal ADM formula

$$
 M_{\rm new}-M_{\rm old}=2c_L .
$$

We show $c_L\to0$. Use $q_L$ on the complete background **before** removing the balls, solving

$$
 (-\Delta_b+V)q_L=0,\qquad q_L\to1\text{ at infinity}.
$$

For each finite $L$, $V$ is smooth and compactly supported. Solve on expanding balls with boundary value one and use $0\le q_L\le1$ and $1-q_L\le\mathcal G V$ to pass to the limit. Outside a compact set $q_L=1+O(1/R)$ with the derivative bounds.

### 4.1. Decay near either mouth

We claim $q_L\to0$ locally uniformly in coordinates centered at either $p_i$. The nonzero $\Phi$ ensures some fixed annulus of the middle profiles has $V\ge v_0>0$ throughout $|z|\le L-H$. For instance take a closed interval of positive $x$ on which $A_0'$ is bounded away from zero and use the uniform metric bounds.

Fix the upper pole. In a ball of radius $r$ about it, with $r$ sufficiently large and $r\le L$, take the part $T_r$ of this annular cylinder lying between axial distances $r/3$ and $2r/3$ toward the other pole. It has volume comparable to $r$. Let $f_r={\bf1}_{T_r}/\log r$ and $v=\mathcal G f_r$. Uniform Green estimates give

$$
 0\le v\le C,\qquad
 \inf_{B_r}v\ge c/\log r,\qquad
 \sup_{\partial B_{Kr}}v\le C'/((K-1)\log r).
$$

In the upper bound integrate the local singularity over a bounded cross section and sum the inverse axial distances over unit slices, giving at most $O(\log r)$ before division. Choose fixed $K$ large and let $v_D$ solve the same Poisson problem with zero boundary values on $B_{Kr}$. Subtracting the harmonic extension of $v$ from that boundary gives $0\le v_D\le C$ and $\inf_{B_r}v_D\ge c/(2\log r)$. For a sufficiently small fixed $\epsilon>0$,

$$
 (-\Delta_b+V)(1-\epsilon v_D)
 =-\epsilon f_r+V(1-\epsilon v_D)\ge0 .
$$

Hence

$$
 \sup_{B_r}q_L\le(1-c'/\log r)\sup_{B_{Kr}}q_L.
$$

Applying this on the geometric sequence $r,K r,K^2r,\ldots$ up to $L$ proves the claim, since the reciprocal logarithms have divergent sum. Reflection gives the other pole. Interior estimates give decay of the derivatives on fixed neighborhoods of the gluing spheres as well.

### 4.2. Testing the correction

The equation for $u$ implies

$$
 (-\Delta_b+V)u=W\psi^{-3}-E\psi+V(\psi^{-3}-1)
 \le W+|E|\psi .
$$

Apply Green's identity against $q_L$ in the exterior cut open at the two spheres. At infinity the boundary expression is $4\pi c_L$, so

$$
 4\pi c_L\le
 \int q_L(W+|E|\psi)\,d{\rm vol}_b
 +\sum_i\int_{r_i=\rho}(q_L\partial_\eta u-u\partial_\eta q_L)\,dA_b .
$$

The boundary terms vanish in the limit by §4.1, the uniform bounds and the Robin condition. The sources on the right are uniformly integrable near their translated centers, and their total mass outside both radius-$R_0$ balls is $O(1/R_0)$ by the inverse fourth power bound. The right hand side therefore tends to zero. This is a result on the *increment* in ADM mass for the prescribed family. The original mass itself diverges linearly in $L$.

## 5. Exterior separation and the minimal-surface test

The axial distance between the two boundary spheres through the exterior is at least $2P-2\rho$ because $\psi\ge1$ and $h_{b,zz}\ge1$. To bound it above follow the axis. Integrating the equation for $u$ without $q_L$ gives

$$
 \int V(\psi-\psi^{-3})\,d{\rm vol}_b
 \le \int (W+|E|\psi)\,d{\rm vol}_b
       +\sum_i\int_{r_i=\rho}\partial_\eta u\,dA_b=O(1)
$$

by $c_L\ge0$. This bounds $\int V u$. In the long central strip near the axis $W=E=0$ and $u$ solves $(-\Delta_b+c)u=0$ with $0\le c\le4V$. A bounded chain of fixed-size interior Harnack balls connects any central axis point to a subannulus where $V\ge v_0$, at bounded axial offset. Bounds are uniform in the length. Averaging on that subannulus and integrating along the axis, with bounded overlap, gives $\int_{\rm axis}u\,dz=O(1)$ outside the fixed tip regions. Those regions add a bounded amount by §3. Since $u$ is also bounded there and along the rest of the cut-open axis, the exterior path length is $2L+O(1)$.

Here is a direct barrier argument to exclude a compact minimal surface extending into the middle. All constants are at fixed profiles, $H,\rho,m$.

* For $x$ large, $|\partial_x u|\le C/x^2$ uniformly in $z,L$. On balls of radius a small fixed fraction of $x$, the background metric has bounded scaled derivatives by the radial parabolic equation on $x\ge X$ and the explicit cutoff profiles. The physical source coefficients $V,W$ are $O(x^{-4})$ there with scaled derivative bounds, and $E=0$. Use §3 and elliptic interior estimates. Consequently the mean curvature of an outward cylinder in the physical metric is
  $$
   \frac{\psi^{-2}}{N}\left(\frac1x+4\partial_x\log\psi\right)>0
  $$
  for $x\ge B$ with a fixed large $B$. At maximum $x$ this confines any compact minimal surface to $x<B$, including surfaces that pass through the handle.
* On $0<x\le B$ outside sufficiently large fixed axial neighborhoods of $\pm P$, the same expression is positive with a uniform lower bound of the form $c/x$. Indeed $u$ and its first derivatives go uniformly to zero there as the axial distance to the mouths grows, by the Green bound and fixed-scale interior estimates. The background is the original cylinder construction in this region.
* In that last region graphs $x=b(z)+s$ with $0<x\le B$ remain outward mean-convex when $|b'|+|b''|$ is sufficiently small. To check uniformity at the axis, write the metric as a two-dimensional meridian metric plus the square of an orbit radius $x e^{-V_{\rm ax}}\psi^2$, where $V_{\rm ax}$ is the original warp. The mean curvature is the signed meridian curvature plus the normal derivative of the logarithm of the orbit radius. After multiplication by $x$ this depends smoothly on the slope and second derivative with uniformly bounded derivatives there. The cylinder bound is strict.

Choose a smooth nonnegative $b$ equal to $2B$ in the excluded neighborhoods and zero beyond a larger fixed distance from them, with transitions long enough for the slope and second derivative bounds. If a compact minimal surface had a point with $b=0$ and $x>0$, the positive maximum of $x-b(z)$ on its cut-open part would occur off the gluing spheres in the controlled region. At that point the graph just described contradicts minimality. Continuity also excludes the open middle at the axis. Thus all initial compact minimal surfaces are confined to fixed neighborhoods of the mouths, allowing passage through the handle. This gives no future event-horizon statement.

## 6. The phase survives and the topology alone does not enforce it

At a central radius $r\to\infty$ with $r/L\to0$, in the [scaled annulus](vacuum-signal.md#1-an-exterior-vacuum-domain) one has $u=O(1/L)$, with smooth convergence to zero by the harmonic equation in scaled coordinates. The two-form vanishes there and the central coefficient is still $f$. The circle bounds a disk in the exterior with unchanged enclosed flux, so any flat choice of connection on the handle leaves the phase unchanged. The two timelike geodesics and exact holonomy comparison therefore persist. On fixed central compact sets including the axis the correction also converges smoothly to zero, by §3 and elliptic estimates. This permits the same diagonal approximation to Melvin regions. The constants in the mouth and mass estimates need not be uniform along that diagonal.

For a control, keep the same reflected sphere identification and take Euclidean background, zero scalar, $F_0=0$. Use a separate angular potential. Near each mouth take $b_i=(1+u_i)/2$ for $r_i\le H/2$, interpolating to a smooth step $g(u_i)$ for $r_i\ge H$, zero up to $u_i=0.85$ and one from $0.95$. Put
$$
 A=M[1+\chi_2(R/P)(b_++b_--1)],\qquad R=\sqrt{x^2+z^2},
$$
where $\chi_2$ equals one through $2$ and zero from $3$ on. The field is supported near the mouths, in two outward cones and on the distant return. Its norm is bounded by $C(r_+^{-2}+r_-^{-2})$, since where the derivative of the outer cutoff contributes we have $x\gtrsim P$. The lower and upper solutions of §3 still work, with $E=V=0$. They give $c_L=O(1)$, so the mass remains bounded. The exterior distance diverges at least as $2P-2\rho$. The period on the handle remains $m$ and the meridian phase is now trivial. This comparison fixes topology and period only. It does not fix a microscopic state or an extra boundary condition on the mouths.

In particular, the class of physical confined monopoles in W17 cannot be identified from the existence of integral magnetic mouths, macroscopic tension, a long-lived central field and an interference phase alone without deciding whether this continuous dressing is admitted. None of the present arguments establishes such an identification or a quantum preparation process.

[Checks of the collar, charge, potential and mass identities](checks/vacuum_mouths.py)
