# W17 · Exact exterior matching and finite-energy return flux

26 December 2026 · [Decreasing gauge path](W17-WALL-SPREADING.md) · [Real Bianchi equation](W17-WALL-SOURCES.md) · [Earlier Cartan cap](W17-ENDPOINTS.md) · [Audit](W17-SPREADING-AUDIT.md)

There are two boundary issues for the ten-dimensional wall calculation. A flux profile on a plane need not be pure gauge at any finite radius. Even if it is, changing its size along a tube costs mixed curvature. Both issues admit explicit estimates.

**Results in the gauge and real three-form model.** The strictly decreasing gauge path can be taken exactly pure outside disks of radii $O(\sqrt{1+\rho^2})$. It can be joined to a smooth cap and widened along the tube slowly enough to have **finite total energy per endpoint worldvolume**, including the return flux all the way to infinity. The aperture seen from the cap tends to zero. Two opposite exteriors can be separated arbitrarily far with uniformly bounded energy and fixed core scales. These are trial fields with a return channel. Magnetic charge on closed spheres, an isolated dynamical state, a physical fivebrane endpoint and the lifetime of another tube are distinct questions.

## 1. Cut off inside the pure gauge

Use [the wall notation](W17-WALL-SPREADING.md). Fix a smooth function $\zeta$ equal to one up to 1 and zero from 2 on, valued in $[0,1]$. Put

$$
 D_\rho=K\sqrt{1+\rho^2},\qquad f=\zeta(r/D_\rho),\qquad
 g_f=\frac1{\sqrt{r^2+f^2|s|^2}}
       \begin{pmatrix}z&fs\\-f\bar s&\bar z\end{pmatrix}.
$$

For $K$ sufficiently large use the connection

$$
 A_\rho^c=-i\left(1-\frac{\rho^2 f}{r^2+|s|^2+\rho^2}\right)dg_f\,g_f^{-1}.
 \tag{1}
$$

Here $d$ is along the original four normal directions at fixed size. Inside $r\le D_\rho$ this is the original field. Outside $r\ge2D_\rho$ it is exactly $m\,d\theta$. In particular the limiting pure gauge itself is adjusted inside the formula. Multiplying the whole connection by a cutoff would in general spoil the small-size estimate.

On the annulus the Maurer–Cartan form and its log-size derivative are $O(D_\rho^{-1})$. The coefficient differs from one by $O(\rho^2 D_\rho^{-2})$. Its spatial derivative is $O(\rho^2 D_\rho^{-3})$ and the same orders hold under one log-size derivative because $0\le\dot D_\rho/D_\rho\le1$. By the pure gauge identity the curvature and its log derivative are $O(\rho^2 D_\rho^{-4})$. The original tail obeys the corresponding bounds with $r$ in place of $D_\rho$. Thus the change in the Yang–Mills energy and its log derivative is at most

$$
 C\rho^4 D_\rho^{-6}=C K^{-6}w_*(\rho).
$$

It follows that one fixed $K$ works all the way to the two-unit small-size limit, **even with bounded matching radius there**. The compactified winding and the current limits are unchanged.

For the real Bianchi test of [the source note](W17-WALL-SOURCES.md), the density change $b=q^c-q$ is still odd under internal edge reflections and supported at $r\ge D_\rho$. The $L^2$ norms of $b,\dot b$ are $O(\rho^4 D_\rho^{-7})$. For the cross term, on one triangle the original potential and its log derivative are bounded in absolute value by $C u_\rho$ on that tail. Indeed $|q|+|\dot q|$ there and everywhere on the triangle are bounded by $C q_\rho^{\rm free}$ in centred coordinates, by the uniform separation from zero in the collars. Use the positive Dirichlet Green operator. The $L^2$ norm of $u_\rho$ on the tail of this cylinder is $O(D_\rho^{-1})$. Thus

$$
 |B^c-B|+|\dot B^c-\dot B|
 \le C(\rho^4 D_\rho^{-8}+\rho^8 D_\rho^{-14}).
$$

This is $O(K^{-8} w_*)$, and for $\rho\ge1$ the dual norm estimate of the source note alone also gives $O(K^{-7}\rho^{-6})$ by Cauchy–Schwarz with $\|q\|_2+\|\dot q\|_2=O(\rho^{-3})$. In view of the lower bounds there, bare descent and the small-coupling comparison with two isolated self terms both persist by increasing $K$. We use the bare real kinetic energy below.

## 2. One cap and an unbounded tube of finite energy

Work in the three external spatial directions $(z,t)$ transverse to the would-be endpoint. Take the string along the positive $t$-axis. Let

$$
 u(t,r)=\tfrac12(1+t/\sqrt{t^2+r^2}),\qquad
 \chi(t)=0\ (t\le-1),\quad \chi(t)=1\ (t\ge1)
$$

with a smooth interpolation. Smooth $u$ to $u_c$ by interpolating with $\chi(t)$ inside a fixed ball, using a radial cutoff equal to one inside radius 2 and zero outside radius 3 on the $\chi$ term. Then $u_c(t,0)=\chi(t)$, and $(u_c-\chi)d\theta$ is smooth across the axis since the coefficient is smooth in $r^2$ and vanishes there. Choose a smooth size function $l(t)>0$ equal to a fixed $\rho_0>0$ in the cap and comparable to $t^\gamma$ at large positive $t$, with $|l'|\le C l/t$,

$$
 \tfrac12<\gamma<1 .
$$

In the original parallel frames take

$$
 A=m(u_c-\chi)d\theta+\chi A^c_{l(t)},\qquad A_t=0 . \tag{2}
$$

The second term uses the spatial components of (1) on each slice. This is a smooth equivariant addition to the flat connection, including at $r=0$. Outside the cap and the return region it is the Dirac potential $m u\,d\theta$ up to the choice of orientation. Its external curvature has magnitude $O((t^2+r^2)^{-1})$. The aperture occupied by the return region at large $t$ is $O(t^{\gamma-1})$. The total configuration has no singular monopole source.

Here is the cost of varying the profile. For $l\ge1$ and $r\le2D_l$,

$$
 |A_l^c|+|\partial_{\log l} A_l^c|\le C_K/l,\qquad
 |F_l^c|\le C_K/l^2 .
$$

For the interior use the smooth numerator of (1) in the wall note and the bounded internal derivative of $s$, and for the annulus use §1. At large positive $t$ the additional Cartan potential obeys $|(u-1)d\theta|\le C r/t^2$ and its curvature is $O(t^{-2})$ on this region. Its commutator with the trial field is also $O_K(t^{-2})$. Including the $t$ derivatives gives

$$
 \int_{r\le 2D_l,\ Y}|F|^2
 \ \le\ C_K\left[l^{-2}+(l'/l)^2+l^2/t^4\right]. \tag{3}
$$

The right side is integrable. The ordinary exterior has finite energy outside a ball. In a bounded $t$ interval only a compact region differs from that exterior and all fields there are smooth. Thus $F$ is in $L^2\cap L^\infty$. For example $\gamma=3/4$ works. The narrow angular support alone would not have established (3).

## 3. Real Bianchi field including longitudinal derivatives

On $\mathbb R^3\times B$ the smooth four-form $Q=\operatorname{tr}(F\wedge F)/(8\pi^2)$ is closed and square integrable, including terms containing $dt$. Every component has zero internal harmonic projection. Indeed there is no purely external four-form. The average with one internal leg vanishes by the rotation of $B$, since the gauge-invariant form is invariant and the rotation has no invariant one-form. For the two-leg average, reflection $w\mapsto\bar w$ preserves the form by the symmetry of $s$ in the parallel-frame expression and reverses the orientation of $B$. This argument concerns the trace and needs no reflection symmetry of the full vacuum spectrum.

Let $\Delta_{\rm H}=dd^*+d^*d$ on the product and $\nu_1>0$ be the first positive scalar eigenvalue on the flat torus $B$. The form

$$
 H=d^*\Delta_{\rm H}^{-1} Q,\qquad
 dH=Q,\qquad \|H\|_2^2\le\nu_1^{-1}\|Q\|_2^2
$$

exists by the internal gap and commutation with $d$. It descends equivariantly and is extended with the second torus as spectator. This proves finite **absolute** gauge and real three-form energy. No constant tube energy was subtracted. The global bundle on $\mathbb R^3\times Y$ is the pullback of the vacuum bundle, so the relative integral gauge class on this open geometry is unchanged. The cap avoids a compactified mixed-class test precisely through the return flux. The displayed real primitive does not specify an integral differential refinement at a singularity.

## 4. Opposite exteriors with fixed end scales

Place the caps at $t=0$ and $t=L$ for large $L$. In (2) replace $u_c$ and $\chi$ by their differences at $t$ and $t-L$. The exterior is the difference of the two Dirac potentials with their strings cancelling beyond the second cap. Keep $l=\rho_0$ near both caps. On the interior use the single-cap growing profile from the nearer end, smoothing near the middle so $l\asymp d^\gamma$, $|l'|/l\le C/d$ when $d=\min(t,L-t)$ is large. For instance compose the original profile with a smooth approximation to $d$ equal to $d$ outside a unit neighbourhood of the midpoint and with derivative bounded by one in absolute value.

The estimate (3) holds with $d$ in place of $t$, since the two Cartan remainders each satisfy the required bounds. Its integral is bounded independently of $L$ by twice the half-line estimate. The core regions have fixed scales and the ordinary exterior is bounded by the sum of twice each exterior energy away from its corresponding core. Thus $\|F\|_2+\|F\|_\infty$ is uniformly bounded. Section 3 now gives a uniform three-form bound as well. For the variational problem allowing these return regions, the infimum energy divided by separation tends to zero. The width in the middle is sublinear in $L$ and no endpoint rescaling was used.

**Scope.** These open trials keep no prescribed relative M5 or six Dirac sources along the tube. They are a test of the gauge and real Bianchi sector. A diffuse return region is allowed in this energy comparison. A fixed-radius tube, a fixed nontrivial total bundle on each linking sphere, a prescribed fivebrane sheet, or a requirement of a stationary state is a different constraint. The method cannot decide whether a metastable confined sector coexists with the inexpensive configurations.

AI-generated research note. Internal audit only.
