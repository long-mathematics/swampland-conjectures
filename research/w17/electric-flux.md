# Slowing the open instability with opposite string charges

**Conditional construction for the order-five sheet.** Use two parallel regular orbits of the [same wrapped brane](rr-link.md), with opposite longitudinal electric displacements. In the brane and flat open-string models below one can slow the known tachyons for a time exceeding the length of the segment, suppress production of strings between the two sheets and retain a positive axial tension larger than the magnetic Coulomb stress in the middle. There is no net added fundamental-string charge. A [separate initial-data construction](paired-handle.md) closes both currents through a handle.

The displacement does not itself produce the desired fractional charge. The proposed relative RR sector would still have to supply that reading. The lifetime estimates below apply to specified mechanisms, with no claim that other channels are absent.

## 1. Charge and force

Take string units, $g=g_s\downarrow0$, $\kappa_6^2\asymp g^2$ at the asymptotic scalar origin. Let the sheet extend along two spectator directions and the direction $z$ joining the mouths. Write $\tau\asymp g^{-1}$ for the zero-field tension. Give each image in a regular orbit the same external electric field $e$ in the $tz$ plane, normalized to critical magnitude one, and set
$$
 \gamma=(1-e^2)^{-1/2},\qquad
 j=\tau e\gamma,\qquad \rho=\tau\gamma,\qquad t=\tau/\gamma .
$$
The Born–Infeld Lagrangian density $-\tau\sqrt{1-e^2}$ gives displacement $j$ in string tension units and Hamiltonian density $\rho=\sqrt{\tau^2+j^2}$. In the order time, axis, two spectators the stress with both indices down is $\operatorname{diag}(\rho,-\rho,-t,-t)$. For example at fixed number of longitudinal strings per spectator area the energy of a segment of length $L$ is $\rho L$ per area. Its length derivative is $\rho$. If instead the electric field runs in a spectator direction, with total charge held fixed as the segment is extended, the derivative of $\sqrt{(\tau L)^2+J^2}$ is only $t$ at $J=jL$. This is why the direction matters.

Use $+j$ and $-j$ on two sheets of the **same** wrapped orientation. The ordinary two-form charges cancel. A purely electric field carries no additional spatial worldvolume Chern class, and changing its sign does not reverse the wrapped charge. With the unscreened meridian prescription of [the RR test](rr-link.md#4-the-physical-sphere) the two phases would therefore add to $2m$. This has the same kernel $E$ as $m$ since the character has order five. No statement about a compensating translation is implicit in this step.

## 2. Open modes and their time scale

The equal fields at the two ends of an open string inside one orbit have trivial relative electric gluing. Its internal relative angles are unchanged. Its external open metric is
$$
           \gamma^{-2}(-dt_{\rm lab}^2+dz^2)+dy_1^2+dy_2^2 .
$$
See [Mukhopadhyay and Sen (2.1)–(2.4)](https://arxiv.org/pdf/hep-th/0208142v1#page=7). Their rolling solution concerns a different brane. We use the constant-field open metric and the quadratic approximation. The growing branch with original squared mass $-\mu^2$ now has
$$
          \lambda^2=\gamma^{-2}(\mu^2-|k_y|^2)-k_z^2 .
$$
Thus the field leaves the tachyonic sign unchanged. In open coordinates $(t_{\rm lab}/\gamma,z/\gamma,y_1,y_2)$ the disk determinant and coordinate Jacobian give a kinetic prefactor proportional to $\gamma/g$. For the [Gaussian preparation](instability.md) with fixed cutoff in open coordinates the variance at large open time $s=t_{\rm lab}/\gamma$ is of order $(g/\gamma)e^{2\mu s}s^{-3/2}$. The threshold for order-one fluctuations now has leading lab time $\gamma\log(\gamma/g)/(2\mu)$. At earlier times one can use the cruder uniform bound $C(g/\gamma)(1+s)^2e^{2\mu s}$ from the mode equations. This latter bound also works with discrete axial momenta in a long periodic box with a bounded number of modes per unit length at the cutoff.

These estimates presume no order-one forcing. There is a useful symmetry test at disk order. The relative open sectors of the two-angle tachyon have nonzero label difference $l$ modulo five. On a regular orbit the quantum character acts on the five image labels by $\operatorname{diag}(1,\zeta,\ldots,\zeta^4)$ with $\zeta^5=1$ primitive. Conjugating an open matrix of fixed difference $l$ multiplies it by $\zeta^l$ up to orientation. A single insertion has zero trace with any diagonal boundary insertions and untwisted bulk sources. The uniform external field is diagonal. This excludes that particular source of a linear tadpole. It does not check the fixed-theta endpoint sector.

## 3. Strings between the two sheets

Let $D$ be the separation in string units. Start with parallel infinite planes. Opposite fields give charged strings with rapidity parameter
$$
             \epsilon=\frac{2}{\pi}\operatorname{arctanh}|e|
                        =\frac2\pi\operatorname{arcosh}\gamma .
$$
Use the flat constant-field annulus prescription of [Bachas and Porrati (8), (46)](https://arxiv.org/pdf/hep-th/9209032v1#page=13), assuming the same residue rule for the factorized compact angular sectors. The zero-field stretched mass squared is bounded below by $c(D^2+j')-C$ at oscillator index $j'\ge0$, in any fixed convention for the string scale. One may clear the finite denominators of the fractional frequencies. The multiplicities are at most $C\exp(C\sqrt{j'+1})$. Indeed bounding the oscillator product at fugacity $\exp(-u)$ gives log bounded by $C/u$ for small $u$, from $\sum_{l\ge1}1/(l(e^{ul}-1))$, and compact lattice sums cost only powers. Optimize in $u$. A finite projection cannot increase the bound beyond constant factors.

In the absolute sum over windings $k\ge1$ the relevant exponential is bounded by
$$
 \exp\left(C\sqrt{j'+1}-c k(D^2+j')/\epsilon+C k/\epsilon\right).
$$
Using $C\sqrt{j'}\le c k j'/(2\epsilon)+C'\epsilon/k$ leaves a geometric oscillator sum. For $D^2/\epsilon\gg1$ and $\epsilon\ge1$, the winding sum with the polynomial prefactors of (46) gives an upper bound
$$
               C(1+\epsilon)^b
                    \exp\left(-c' D^2/\epsilon+C'\epsilon\right)       \tag{1}
$$
for fixed constants. The positive exponential in $\epsilon$ matters. Counting just the lowest stretched string would miss it.

As a size check, the classical symmetric Euclidean surface has radius $r(x)=r_0\cosh(x/r_0)$ across the gap $-D/2\le x\le D/2$. The action divided by the fundamental tension is $2\pi\int r\sqrt{1+r'^2}\,dx-|e|\pi(r_+^2+r_-^2)$. Free variation at the boundaries gives $\tanh(D/(2r_0))=|e|$, hence the outer radius is $\gamma D/(2\operatorname{arcosh}\gamma)$ and the reduced action is $\pi D^2/(2\operatorname{arcosh}\gamma)$. This checks the exponential scale in (1). For the worldsheet construction see also [Schubert and Torrielli (3.12)–(3.16)](https://arxiv.org/pdf/1008.2068v1). An instanton fitting in the local geometry is a necessary scale check for using the flat approximation. It gives no error estimate for a nearly critical electric field on an evolving segment.

## 4. Relative attraction

A check on the separation force uses the two-derivative theory with the three-form in [the ungauged action](https://arxiv.org/pdf/hep-th/9906221v1#page=3) dualized to the NS string convention. Use a constant scalar origin and the string metric $g_{\rm str}=e^{-\Phi/\sqrt2}g_{\rm E}$. With fixed internal volume, both the wrapped D-brane tension and the fundamental string tension in Einstein units scale as $e^{-\Phi/\sqrt2}$. For the former the four external volume directions contribute $e^{-\sqrt2\Phi}$ and the inverse string coupling contributes $e^{\Phi/\sqrt2}$. Thus at fixed string number $\rho'=-\rho/\sqrt2$.

In a model retaining the graviton, scalar and NS two-form monopoles, the pair attraction coefficient divided by $\kappa_6^2$ is
$$
 \left[T_{\mu\nu}T^{\mu\nu}-\tfrac14(\operatorname{Tr}T)^2\right]
       +2(\rho')^2-2j_1j_2
 =(\rho-t)^2+\rho^2-2j_1j_2 .
$$
The first bracket is the six-dimensional graviton contraction, the scalar fluctuation is $\sqrt2\kappa_6$ times a canonical field and the electric two-form coupling has the same normalization with opposite static sign. Since $j^2=\rho(\rho-t)$, the result is $t^2$ for equal signs and $(2\rho-t)^2$ for opposite signs. In particular this pair is attracted. The two-dimensional transverse Green function gives acceleration of order at most $\kappa_6^2\rho/D$. This is a leading exchange estimate, with no inclusion of additional induced charges or short-distance forces.

## 5. A simultaneous hierarchy

Put $H=\log(1/g)$ and take the following example, suppressing constant factors:
$$
 \begin{gathered}
  \gamma=g^{-1/3}H^{-5/12},\qquad D_{\min}=H^{21/20},\\
  a=\gamma H^{2/3},\qquad R=\gamma H^{3/4},\qquad
  L=\gamma H^{5/6},\qquad T=\gamma H^{7/8}.
 \end{gathered}
$$
Here $a$ is a mouth scale, $R$ an intermediate radius, $L$ the axial length scale, and $T$ a lab observation time. Use $D\asymp D_{\min} r/a$ where the local geometric scale $r$ ranges from order $a$ to order $L$. These are the [paired initial data](paired-handle.md). Write $\lambda=\kappa_6^2\rho\asymp g\gamma$. Then

* $1\ll D_{\min}\le O(D)\ll a\ll R\ll L\ll T$ and $T/\gamma=H^{7/8}=o(H)$. The flat Gaussian variance goes to zero faster than any inverse power of $H$. The same conclusion holds for a union bound on a number of Gaussian samples polynomial in $g^{-1}$ at a fixed nonzero amplitude threshold, by the Gaussian tail estimate.
* In (1) the negative exponent has order at least $H^{11/10}$ and the positive one at most order $H$. The rate beats any polynomial spacetime volume in $g^{-1}$. The outer tunneling radius divided by $r$ is $O(H^{-37/60})$. The minimum separation exceeds the size of the regularized source core. This tests the local annulus model.
* $\lambda\gamma^2 H\asymp H^{-1/4}$. Thus even a weak field of order $\lambda H$ is smaller than the electric detuning $\gamma^{-2}$. This estimate concerns the sheet's own weak backreaction. The mouth geometry is not a small perturbation at the throat.
* The leading pair acceleration integrated twice at fixed separation costs a fraction $O(\lambda T^2/D_{\min}^2)=O(H^{-8/5})$ of the separation. The ratio of $T$ to the Newtonian relative fall time $L\sqrt{L/a}$ is $H^{-1/24}$. Neither comparison bounds the full dynamical evolution.
* $\lambda L^2\asymp H^{5/12}\to\infty$. The fixed magnetic flux gives Maxwell traction of order $1/(\kappa_6^2 L^2)$ at the central cut, smaller than the tension $2\rho$. This is a comparison with magnetic stress. Gravitational attraction of the massive mouths can be larger. The nominal acceleration of a mouth of geometrized mass of order $a$ from the sheet is $O(\lambda/a)$, giving a fractional displacement $O(\lambda T^2/(a L))=o(1)$.

The [algebraic check](checks/electric_flux.py) tests the two force laws, open kinetic normalization, catenoid and scale exponents. The hierarchy changes the string charge density as $g$ varies. It is not a proof of confinement at arbitrarily large length with fixed end species. A physical use also requires a dynamical relative sheet, control of other instabilities and charge transfer, and measurements that do not confuse a freely spreading pulse with a confined sector.
