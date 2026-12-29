# An exact local magnetic throat and a finite bridge

**29 December 2026.** Use any of the [two-boundary traces](magnetic-link.md) with its fixed $Y,h,\beta$ and multiplicity $p$. The magnetic boundary $K=Y\times S^2$ can be attached to an exact local $\mathrm{AdS}_3\times S^2\times Y$ region of classical eleven-dimensional supergravity. One can use an inner cylindrical end for each charge, or join opposite ends through a compact bridge. In the second case the full data have **one** asymptotic vacuum region. The measuring links are nonseparating. The compact bridge carries the quantized flux. On the entire long core $P$ the four-form field strength vanishes.

The construction includes a strictly future trapped section in the bridge after quotient of the spatial spectator, and a marginal section on each side. The [common-receiver measurement](bent-signal.md) and its escape survive. The detector does not depend on any causal shortcut through the added bridge.

The local model is the magnetic geometry associated with wrapped five-branes. See [Maldacena, Strominger and Witten](https://arxiv.org/abs/hep-th/9711053v1) and [Ó Colgáin and Samtleben, (1.1)](https://arxiv.org/pdf/1012.2145v2#page=2). We check the product solution and the transition to the trace directly. No microscopic brane state, global supersymmetry or stationary exterior is assumed.

## 1. Normalization and the local solution

Use a Ricci-flat Kähler metric $g_Y$ in the integral class $h$, with Kähler form $J$. Use the round unit sphere with area form $\Omega$ of integral $4\pi$. On the incoming $K$ take their product metric and the integral curvature $p J\wedge\Omega/(4\pi)$. Write $c_G>0$ for the fixed conversion from integral to physical flux units. We will multiply the reference spatial metric by $B^2$. Equivalently solve the equations in reference units with
$$
                G_*=r_0 J\wedge\Omega,\qquad
                      r_0=\frac{c_G p}{4\pi B^3}.
$$
The sign may be reversed together with the charge convention. All lengths and second fundamental form rates below are in reference units. Physical lengths have factor $B$ and rates factor $1/B$. Choose $B$ large for the exterior, the compact traces and $r_0<1/8$.

On a straight segment use spatial metric and principal rates
$$
 \begin{split}
     g&=d\rho^2+d\xi^2+r_0^2 d\Omega_2^2+g_Y,\\
   K_\rho&=1/(2r_0),\qquad K_\xi=-1/(2r_0),\qquad K_{S^2}=K_Y=0.
 \end{split}                                                         \tag{1}
$$
Here $d\Omega_2^2$ is the unit sphere metric, $\xi$ the common string direction and $\rho$ distance along the interior tube. Use $K=\tfrac12\mathcal L_n g$ with future unit normal $n$. An exact development in a neighborhood of the middle is
$$
     -dt^2+(\cos u+\sin u)^2d\rho^2+(\cos u-\sin u)^2d\xi^2
                      +r_0^2d\Omega_2^2+g_Y,\qquad u=t/(2r_0).
$$
The first three directions have constant curvature $-1/(4r_0^2)$, by the two second derivatives and product of logarithmic derivatives. In the [eleven-dimensional equations](https://arxiv.org/pdf/1207.3082v2#page=6) the squared form norm is $3/r_0^2$. The contractions on a unit vector in the first block, sphere, and internal space have squared norms $0,3/r_0^2,1/r_0^2$, respectively. Trace reversal gives Ricci multipliers $-1/(2r_0^2),1/r_0^2,0$. The field is closed and coclosed with square zero. Thus the product solves the full two-derivative bosonic equations. The initial section is regular. The time coordinates are only local, and a finite such segment uses only the corresponding domain of dependence.

## 2. A transition with one changing radius

Work toward either exterior, using increasing $\rho$ on that side. Replace $r_0$ in the spatial sphere metric by $r=r(\rho)$ increasing smoothly from $r_0$ to one, constant near both ends. Keep $G_*$ fixed. The scalar curvature and magnetic term in the Hamiltonian constraint are
$$
        R=\frac{2(1-r'^2)}{r^2}-\frac{4r''}r,\qquad
                       \mathcal E=\frac{3r_0^2}{2r^4} .
$$
Take a slow enough cutoff to give $2r'^2+4|r r''|\le 1/10$. It can be strictly increasing between the constant intervals. Set $y=r/r_0$ and choose a smooth nonincreasing step $a$ equal to one through $y=2$, zero from $y=4$ on and satisfying $|a'|\le1$. Define
$$
       P=-\frac{a(y)}{2r_0y^2},\qquad Q=\frac y2\frac{dP}{dy}.
$$
Use the following rates in orthonormal directions.
$$
       K_\rho=k+Q,\qquad K_\xi=-8k+P,\qquad K_{S^2}=K_Y=k .
$$
The tangential trace on a $\rho$ section is $P$. The only possible momentum constraint is $-P'+2(r'/r)Q=0$, true by definition with prime here denoting $\rho$ derivative. There is no matter momentum. The scalar constraint is
$$
          0=R-\mathcal E+2 P Q+18P k-72k^2 .
$$
The needed branch is
$$
       k=\frac P8+\sqrt{\frac{R-\mathcal E+2P Q+(9/8)P^2}{72}} .      \tag{2}
$$
In fact $r^2$ times the numerator under the root is
$$
    2-2r'^2-4rr''-\frac{3}{2y^2}-\frac{7a^2}{32y^2}
                                                     +\frac{a a'}{4y}.
$$
It is at least $2-1/10-3/2-7/32-1/8>0$, using $y\ge2$ on the derivative support. Thus the branch is smooth. At the small end $k=0$, $Q=-P=1/(2r_0)$, giving (1). At the large end $P=Q=0$, and (2) reduces to the [one-spectator formula](spin-pair.md#4-the-gravitational-constraints-with-one-spectator) on the product collar. The fields match there by [the interpolation on the magnetic boundary](magnetic-link.md#3-making-the-nine-manifold). Elsewhere on the compact trace take the same scalar root as in the original construction. Strict domination there follows by the common scaling since the curvature and field representatives before scaling are fixed. No cutoff of the quantized flux was required.

## 3. The two interiors

One choice continues the small end of (1) indefinitely, with infinite initial proper distance. This supplies separate cylindrical interiors in addition to the original vacuum end. Alternatively truncate both product regions and join them by any positive length of (1). The signs of the fluxes as seen from the two exterior links are opposite by orientation. The field itself, including its character, matches by identity on $K$, using opposite copies of the trace. The rates match because the $\rho$ component is diagonal. This is a smooth source-free bridge. All statements about compactness of sections or of the bridge are per external translation, or after taking any circle quotient of $\xi$.

Each section of the product part has both future null expansions equal to $P=-1/(2r_0)$ at the reference scale. On the transition the outward and inward future expansions are
$$
                          P+2r'/r,\qquad P-2r'/r .
$$
The first changes from negative to positive before or by $y=4$ in the strictly increasing region. At a zero there with $r'>0$ the second is negative. This gives a marginal surface facing each end. We make no outermost claim. The compact trapped section also warns against assuming that the entire spacetime stays regular. The exact product region only supplies a local solution.

In the finite bridge version, before removing the point at infinity times $X$, the transverse nine-manifold is a double of $E$ along its two boundary components $K,N$, with lengthened collars, as in [the cylindrical topology](spin-cylinder.md#3-an-exact-product-near-the-surgery). The $K$ collar carries the bridge and the $N$ collar includes the compactified exterior. Thus it is spin and the integral division of the spin class extends by restriction from $E$ times an interval. Its fundamental group is infinite cyclic. The two simply connected pieces are joined along two connected components and the vertex groups kill all groups coming from those components. The only surviving generator is the graph loop. Deleting the locus at infinity preserves this calculation by codimension three. A section $K$ is nonseparating and intersects such a loop once. It represents a primitive generator of $H_8$ in the compact double. The full exterior link $N$ is homologous to it, up to orientation.

One can also check the absolute degree-eight classes directly. On the compact double $H^8=\mathbb Z$ and evaluation on $K$ detects the whole group. The square of the field class vanishes there, as do both degree-eight Pontryagin numbers since the stable tangent Pontryagin classes restrict from $Y^6$. Thus the real gravitational eight-form combination has zero class. Any integral degree-eight lift with that zero real class is zero. Deletion of the infinity locus adds no new degree-eight class by the same top-degree Thom map as in [the single cap calculation](spin-pair.md#3-topology-and-field-data). This is not a computation of a relative quantum anomaly or of higher-derivative equations.

## 4. The exterior experiment and the scale

Use either the [cylindrical exterior](spin-cylinder.md) or the [bent exterior](bent-metric.md) with the changed trace and its flat outgoing core. Only the inside of the fixed replacement and the new throat have changed. All field bounds and curvature margins on the measured side use fixed representatives at each choice of the data. In the bent case the relative gauge comparison and the escaping ray of [the flight argument](bent-signal.md) use the same common Cauchy regions as before. A new path through the bridge cannot reach them inside those domains. The ADM mass for the finite bridge is determined by the unchanged asymptotic formula. If desired the bridge may have length comparable to the measured arm, to avoid creating a short initial path between the two ends.

At fixed $p$ increasing $B$ indefinitely shrinks the physical sphere radius $Br_0$. There is also a regime of large physical radii. Fix the topology and the denominator and multiply **all** magnetic coefficients by $p$, holding the flat difference fixed. The same representatives scaled by $p$ and the same reference metric choices on the trace and exterior work with $B=C p^{1/3}$ for sufficiently large fixed $C$. Indeed the ratio of magnetic energy to scalar curvature there scales by $p^2/B^6$. Then $r_0=c_G/(4\pi C^3)$ is fixed, $Br_0$ increases like $p^{1/3}$, and the transition of §2 can also be fixed in reference coordinates. One can keep a prescribed residue by taking $p$ in a suitable arithmetic progression. This last large-radius limit changes the vacuum scale. For a finite collection of tests one may choose a common large $p$ and $B$ first, fixing the vacuum before taking the lengths to infinity.

[Checks](checks/magnetic_throat.py) cover the product equations, scalar curvature, momentum, root and both collar limits. The bridge does not give a separate source-free compact cap for one end. It gives a flux-carrying interior shared between two ends, with trapped sections. The fractional invariant belongs to the full link. An exterior charge measured in the quantum theory and the lifetime of a physical confining arm require additional arguments.
