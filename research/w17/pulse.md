# A freely dispersing field can pass an end-flux measurement

**A control for W17.** On a trivial bundle in source-free Maxwell theory there are smooth finite-energy data with arbitrary apparent end charge, flux concentrated along a thin segment, energy linear in segment length up to a finite end correction, and a measurable loop phase in an ideal probe model. They have no magnetic sources anywhere. The field in the middle disperses on the transverse light-crossing scale. These facts distinguish an instantaneous or short-duration test from a criterion that would identify a new dynamical magnetic sector.

There is also a useful correction to the reach of the [order-five timing test](instability.md). Its lower bound for two paths between one common source and one common receiver survives. Two independent identical particles with two receivers have a different path geometry. Their joint signal can fit inside the estimated time window on an ideal cone.

## 1. Exact data and fluxes

Use three spatial coordinates $(x,z)$ with $x\in\mathbb R^2$, and Gaussian units with field energy $\int |B|^2/(8\pi)$ at vanishing electric field. Take a nonnegative radial smooth density $u$ of integral one supported in the ball of radius $a$. Write $u_H(x,z)=u(x,z-H)$ and $H>2a$. Let $K(y)=y/(4\pi|y|^3)$. For any real $\Phi$ take

$$
 B_{\rm line}=-\Phi\,\hat z\int_0^H u(x,z-s)\,ds,\qquad
 B_{\rm end}=\Phi K*(u-u_H),\qquad B=B_{\rm line}+B_{\rm end}.
$$

The two divergences cancel pointwise. Take $E=0$. The two-form $F=*_{\rm flat} B^\flat$ is exact on $\mathbb R^3$. Flux through **every** closed surface vanishes. Nevertheless outside the radius-$a$ neighborhood of the segment the field is exactly that of point sources $+\Phi$ and $-\Phi$ in flux units, by spherical symmetry. A punctured sphere about the first end, of radius $L$ with $a\ll L\ll H$, therefore reads $\Phi$ up to $O(|\Phi|a^2/L^2)$ if the removed cap has transverse radius $2a$. The missing flux is in the cap.

On a meridian of radius $R>a$ at height $a<z<H-a$ let $D_1=z$, $D_2=H-z$. The oriented disk flux is exactly

$$
 -\frac{\Phi}{2}\left(\frac{D_1}{\sqrt{D_1^2+R^2}}+
                        \frac{D_2}{\sqrt{D_2^2+R^2}}\right).
$$

Indeed the line contributes $-\Phi$ and the end fields contribute their solid angles. When $R\ll\min D_i$ the phase for charge $q$ is close to $e^{-iq\Phi}$ in conventions with $\hbar=1$. The arbitrary parameter $\Phi$ has no Dirac constraint in these data.

## 2. Linear energy and finite excess

Put $h(x)=\int u(x,z)\,dz$. Define the three positive constants

$$
 A=\int h^2\,d^2x,\quad
 C=\int |s-t|u(x,s)u(x,t)\,ds\,dt\,d^2x,\quad
 D=\iint\frac{u(y)u(y')}{4\pi|y-y'|}\,d^3y\,d^3y'.
$$

The squared norm of the line is $\Phi^2(AH-C)$, because two translated intervals overlap for length $H-|s-t|$ on the support of the density. The end field is a gradient, orthogonal to the full divergence-free field in $L^2$. Its squared norm is $\Phi^2(2D-1/(2\pi H))$ by integration by parts and spherical symmetry of both disjoint end densities. Thus

$$
 \mathcal E=\frac{\Phi^2}{8\pi}
 \left(AH-C-2D+\frac1{2\pi H}\right).
$$

The coefficient of length is positive for nonzero flux. The excess after subtracting it has a finite limit, even with the Coulomb tail included. For the unit uniform ball, evaluated as a nonsmooth control, $(A,C,D)=(9/8,3/5,3/10)/\pi$.

Two independent tests show why this energy is insufficient for confinement.

* Under a dilation by $s$ in the transverse directions push the flux two-form forward. The parallel component becomes $s^{-2}B_z(x/s,z)$, and the transverse ones become $s^{-1}B_\perp(x/s,z)$. All corresponding loop fluxes agree, yet the energy becomes $\mathcal E_\perp+s^{-2}\mathcal E_z$. There is a lowering direction at every finite width.
* Evolve by source-free Maxwell equations. At the center of a long segment the end field stays locally static before signals from the end balls arrive. In the same domain the line part of the initial $B_z$ is $-\Phi h$ with zero time derivative. For $a<t<H/2-a$ at $x=0,z=H/2$ its wave evolution is
  $$
  B_{z,\rm line}(t,0,H/2)=\frac{\Phi}{2\pi}
       \int \frac{t h(y)}{(t^2-|y|^2)^{3/2}}\,d^2 y .
  $$
  To see this, average initial data on the sphere of radius $t$, multiply by $t$ and differentiate. Projecting the two hemispheres onto the transverse disk gives the kernel $1/(2\pi\sqrt{t^2-|y|^2})$ before differentiation and the initial sign is negative. For any fixed transverse radius replace $|y|$ by $|x-y|$ once $t>|x|+a$. In particular for $a\ll t\ll H$ the flux in a disk of radius $a$ is $O(|\Phi|a^2/t^2+|\Phi|a^2/H^2)$. No source sustains the tube.

At any intermediate point with transverse radius $r>a+|t|$ and outside the causal cones of the two end balls, the full field remains the static end field with $E=0$. This follows by local uniqueness, since that static field solves the source-free equations in the entire dependence region. Hence the outer phase can still be read after the center has dispersed.

## 3. Reading a loop before any signal arrives from the core

This section assumes ideal coherent test particles, prescribed beam splitting and indistinguishable alternatives at a detector. The exchange principle is the one in [Samuelsson, Sukhorukov and Büttiker](https://arxiv.org/abs/cond-mat/0307473v2). No pre-existing phase between sources is needed. It is the product of propagation amplitudes, compared with the exchanged product, that has a gauge-invariant phase.

At time $-T$ put identical particles at $P_\pm=(\pm R,0)$ in the middle plane, and at time $T$ use receivers $Q_\pm=(0,\pm R)$. Allow each source to reach either receiver by a straight chord at speed $v$, with $1/\sqrt2<v<1$. Then

$$
 T=R/(\sqrt2 v),\qquad r(t)^2=R^2/2+v^2t^2,\qquad
 \min_{|t|\le T}(r(t)-|t|)=R-T .
$$

Choose $R-T>a$ and $H/2>a+T$. Throughout every chord, the field is the distant, static end field. The two alternatives with one particle in each receiver have amplitudes proportional to

$$
 U_{++}U_{--}\quad\text{and}\quad \pm U_{+-}U_{-+},
$$

where the sign is fixed by statistics. Local source and detector phases cancel from the relative propagation phase. In an ideal experiment with both alternatives coherent and all four moduli nonzero the coincidence probability contains their interference. A tunable arm phase resolves the sign of an angle. Comparison of the records can occur later.

The closed spacetime path follows two chords forward and the exchanged chords backward. Sliding each to time zero does not change the curvature integral since along each vertical ribbon $E=0$. In this argument the ribbons have a common edge at each spacetime vertex and their extra vertical boundaries cancel. The spatial projection is the oriented square inscribed in the meridian. It contains the full transverse support if $R/\sqrt2>a$. Its flux differs from $-\Phi$ up to orientation by at most

$$
 \frac{|\Phi|\,2R^2}{4\pi}\left(D_1^{-2}+D_2^{-2}\right),
$$

by bounding the normal field over its area. Thus even the joint phase read by timelike probes, with a hierarchy $a\ll R\ll H$, is insufficient evidence for a confined monopole. This is an ideal propagation calculation. Deflection by the distant end fields tends to zero at fixed momentum in this hierarchy. Detector dynamics, radiation and gravitational or electromagnetic dressing of the probes are separate issues.

## 4. Einstein–Maxwell constraints and weak-field time evolution

The example allows gravitational backreaction in four dimensions on finite intervals. Normalize the Einstein constraint at time symmetry to $\mathcal R(g)=2|B|_g^2$ and set $G=1$. Leave $F$ fixed as a two-form, take $g=\psi^4\delta$, set the extrinsic curvature and electric field to zero, and impose $\psi\to1$. The momentum and Maxwell constraints hold. The remaining equation is

$$
 \Delta\psi=-\frac{|B|^2}{4\psi^3},
 \qquad
 \psi(X)=1+\frac1{16\pi}\int
 \frac{|B(Y)|^2}{\psi(Y)^3 |X-Y|}\,d^3Y ,
$$

where the norm on the right is Euclidean. This is the magnetic dual of the conformal equation in [Alcubierre, Degollado and Salgado, (3.8)–(3.11)](https://arxiv.org/abs/0907.1151v2). Let $W$ be the supremum of the integral term with $\psi=1$. The field is smooth and falls as distance to the power $-3$, so $W$ is finite. If $3W<1$, the map contracts the closed sup-norm interval $1\leq\psi\leq1+W$. Elliptic regularity gives smooth data with one asymptotically flat end. The $1/|X|$ coefficient gives

$$
 (1+W)^{-3}\mathcal E\leq m_{\rm ADM}
 =\frac1{8\pi}\int |B|^2 \psi^{-3}d^3X\leq\mathcal E .
$$

For any fixed values of $H/a$ and $R/a$ dilate the whole construction, keeping $\Phi$ fixed. Then $W$ scales as $\Phi^2/a^2$ times a shape constant. This proves the claim for arbitrarily large prescribed hierarchies by choosing the overall scale last. It makes no assertion of uniform control as $H\to\infty$ with $a$ fixed.

Here is the corresponding finite-time argument. Rescale coordinates by $a$, pull back the spacetime metric and field and divide them by $a^2$ and $a$, respectively. This is the Einstein–Maxwell scaling symmetry. In rescaled units the field data are $\varepsilon$ times unit data, $\varepsilon=\Phi/a$, and the metric tends smoothly to flat space on compact sets. The latter follows from the contraction estimate and iterated interior elliptic estimates. In wave gauge one may evolve the rescaled Maxwell field divided by $\varepsilon$, so its stress in Einstein's equation comes with $\varepsilon^2$. At zero parameter the reference solution is Minkowski with the unit test Maxwell pulse. Local hyperbolic existence and continuous dependence on bounded domains then give convergence to this reference on any fixed compact time slab of interest. One starts on a larger initial ball covering its domain of dependence with a margin, and iterates the local estimates over finitely many subintervals of the smooth limiting solution. The time development for the full manifold need only contain this domain. The argument uses no charged black holes or point sources.

Returning to physical units, integrals of $F$ over the corresponding surfaces converge to the stated flat values at fixed $\Phi$. Strictly timelike paths retain a timelike margin, and the line still disperses on the scaled central time interval. An absolute phase of a very heavy quantum probe includes other action terms. The curvature calculation concerns its electromagnetic contribution.

## 5. Consequence for the order-five timing test

On the ideal cone in the [brane calculation](instability.md), use four equally spaced angular positions, taking opposite sources and opposite receivers. Each chord subtends $\pi b/2$ where $b=1-O(g_s)$. The closest radius is $R\cos(\pi b/4)$ and the half-duration is $R\sin(\pi b/4)/v$. The same margin estimate holds. The four chords form one winding, as seen by following them successively in the angular development. This needs no angular deflection from the small deficit. With $L=\log(1/g_s)$ and the earlier proposed radius $R=L^{5/8}$, the full duration is $o(L)$. It fits inside a fixed positive fraction of the Gaussian growth interval. If a probe charged under the proposed phase exists with coherent propagation in that exterior, this removes the single-source travel-time obstruction for the two-source observable.

The two-particle test provides no preparation of the order-five defect or of such charged probes. The freely spreading pulse is a concrete warning against deriving physical endability from just a measurable flux. In particular a criterion admitting every such pulse would give the entire continuous character torus even on a topologically trivial Maxwell slice. In one $U(1)$ its common electric annihilator is zero. It would give no information about the finite index of a superextremal lattice.

## Reproduction

Run `python3 research/w17/checks/pulse.py` with SymPy. It checks the constants of two radial profiles, an independent cross-term integral, chord margins and the solid angle of the projected square. The PDE and probe assumptions are outside the script.
