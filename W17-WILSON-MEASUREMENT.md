# W17 · Reading a magnetic charge from the first wall without filling the orbifold

27 December 2026 · [Worldsheets](W17-WORLDSHEET.md) · [Lens bound](W17-LENS-BOUND.md) · [Second wall](W17-SECOND-WALL.md) · [Audit](W17-LENS-AUDIT.md)

**Result.** In the low-energy alternative on a smooth probe, a single RR holonomy measurement determines the fractional part of the Chern–Simons invariant. The measurement is the class of a centralizer bundle on an external two-sphere. In a pair with sublinear gauge cost and sublinear singular support, ordinary integral anomaly cancellation forces that measured class to be zero on almost all the sampled spheres. The conclusion requires no given extension of either gauge bundle across a fixed point, a brane support or an endpoint.

This is a way of formulating a charge test that is independent of the assumed cap. It still needs an actual magnetic measurement on a **closed** sphere. Exterior resemblance to a monopole around an omitted angular region is insufficient.

## 1. A Chern–Simons estimate around any fixed conjugacy class

Let $S=S^2_r$ be round, $r\ge1$, and take the circle length in a fixed compact subinterval of $(0,\infty)$. Work in fixed units. Let $A$ be a smooth $E_8$ connection on $S\times S^1$ with holonomy $U$ around the circle as a section of the group bundle on $S$. Fix
$$
 u_0=\exp(2\pi i v),\qquad \mathcal O=\operatorname{Ad}(E_8)u_0,
 \qquad K=C_{E_8}(u_0).
$$
Take $v$ in the real Cartan in Hermitian conventions. Set
$$
 \epsilon=\|F_A\|_{L^2(S\times S^1)},\qquad
 b=\|\operatorname{dist}(U,\mathcal O)\|_{L^2(S)} .
$$
We need the unnormalized $L^2$ norm in both terms. Use the basic Chern–Simons invariant in turns, with overall sign fixed by the circle and differential-character conventions.

**Lemma.** If $\epsilon+b$ is sufficiently small there is a reduction to $K$ on $S$ obtained by short auxiliary Yang–Mills heat flow and nearest projection of its holonomy to $\mathcal O$. Write $m_A\in\pi_1(K)$ for its clutching class, with any torus representative. Then for a common sign $\sigma=\pm1$,
$$
 \boxed{\quad
 d_{\mathbb R/\mathbb Z}
  \big(\mathrm{CS}(A),\sigma\, m_A\cdot v\big)
        \ \le\ C\epsilon(\epsilon+b) .\quad}                             \tag{1}
$$
The constants may depend on $\mathcal O$ but are uniform in $r$. If $U$ is already everywhere in a fixed sufficiently small tubular neighbourhood of $\mathcal O$, the same bound holds for the reduction from the **original** $U$, without flow.

For a charged RR column $i=\pm1$, $v=(S_0+iS_1)/3$, $K=SU(9)/\mu_3$ and
$$
 k(A)=3m_A\cdot v\bmod3\in\mathbb Z/3
$$
detects the entire clutching class by [the index-three root calculation](W17-DEFECT.md). In this case the class is unambiguous under the stated smallness conditions. Any two admissible measurements in (1) give the same answer since the three possible phases have separation $1/3$. A change in the common sign conjugates the phases and has no effect on neutrality.

### Proof

The [uniform smoothing estimates (8)–(9)](W17-SECOND-WALL.md) give an auxiliary connection $A'$ with curvature norm at most $\epsilon$, Chern–Simons change $O(\epsilon^2)$ and
$$
 \|\operatorname{dist}(U',\mathcal O)\|_2\le b+C\epsilon,\qquad
 \|\operatorname{dist}(U',\mathcal O)\|_\infty\le C(b+\epsilon).
$$
If the original holonomy is already in the tubular neighbourhood one may instead use $A'=A$ throughout. Projection to $\mathcal O$ is smooth and conjugation equivariant. It defines a reduction $P_K$ on the initial slice. A change of starting point of the circle transports the reduction isomorphically.

In local frames of $P_K$ write $U'=u_0\exp(-\phi)$. Here $\phi$ takes values in $\mathfrak k$ because the translated normal directions to the conjugacy orbit are the centralizer algebra for a bi-invariant metric. It is a global adjoint section in the reduction. In a period-one coordinate $t$, parallel transport followed by the correction $\exp(t\phi)$ gives a frame on the interval with end twist $u_0$ and connection
$$
 B(t)+\phi\,dt .
$$
Indeed $U'\exp(\phi)=u_0$, and the frame changes in the base remain the original $K$ transitions independent of $t$. All constants absorb the fixed bounds on circle length. Here and below use skew-Hermitian Lie algebra coordinates for connection forms.

At $t=0$ put $B_K=\operatorname{pr}_{\mathfrak k}B(0)$. This is a connection on the reduction. One has
$$
 \|B(0)-B_K\|_2+\|D_{B(0)}\phi\|_2\le C\epsilon,\qquad
 \|\phi\|_2\le C(b+\epsilon),\qquad \|\phi\|_\infty\le C_0 .              \tag{2}
$$
Indeed the covariant derivative of holonomy is bounded in $L^2$ by the mixed curvature norm, by varying the circle and applying Cauchy–Schwarz. Its nearest projection and the translated logarithm have bounded derivatives in the tube and are equivariant. In these frames differentiating the projection gives the infinitesimal adjoint action of $B(0)$ on $u_0$, with kernel precisely $\mathfrak k$ and a positive least singular value on its complement. This proves (2).

The mixed curvature equation
$$
 \partial_t B=F_t+D_{B(0)}\phi+[B-B(0),\phi]
$$
gives by integration and Grönwall
$$
 \|B-B_K\|_{L^2(S\times[0,1])}+
 \|\partial_t B\|_{L^2(S\times[0,1])}\le C\epsilon .
$$
To compare Chern–Simons values first remove $\phi\,dt$ by a straight path. The variation pairs $\phi$ only with the spatial curvature of $B(t)$, unchanged along the path, giving a cost at most $C(b+\epsilon)\epsilon$. Then interpolate the temporal connection $B(t)$ to the constant $B_K$ on the same twisted bundle. This is well-defined since $u_0$ is central in $K$. Its variation pairs the spatial difference only with the mixed curvature, which along the interpolation is a multiple of $\partial_t B$. Thus the cost is $O(\epsilon^2)$. These are global transgression identities. No bound on the spatial curvature of $B_K$ or global choice of a frame of $P_K$ is needed.

Finally the Chern–Simons class of the twisted constant connection is independent of the choice of $K$ connection, since changing it pairs only three spatial indices on a two-manifold. The centralizer is connected (equivalently one can restrict the lemma to connected $K$, as in both applications). Its torus surjects on $\pi_1(K)$, so the bundle over $S$ has a torus reduction with clutching representative $m_A$. Use a torus connection and fill the circle by a disk with flux $\pm v$ modulo the integral lattice. The half-norm polynomial on the product of the two surfaces integrates to $\pm m_A\cdot v$ from its cross term. Replacing the representative by a coroot of $K$ changes the result by an integer since the corresponding roots centralize $u_0$. This proves (1).

## 2. A measurement on the free annulus

Use the product exterior $M_L\times A$ and the family $(S,\gamma,D)$ of [the second-wall calculation](W17-SECOND-WALL.md), where $D$ is the projected hemisphere with $\partial D=3\gamma$. The spheres are centred at the left endpoint with $L/4<r<L/3$. The internal annulus has fixed radii independent of $L$. Use the uniform radius and Haar probability there. The deck generator and the direction of $\gamma$ are chosen consistently with $u_0$ in the charged first block. Take $\mathcal O_1=\mathcal O$ and $\mathcal O_2=\{1\}$.

Let $Z$ be any relatively closed subset of this exterior product. Use smooth $E_8$ gauge fields only off $Z$ and impose
$$
 a_1+a_2=0\quad\text{in integral degree four off }Z .                   \tag{3}
$$
Here the product tangent contribution restricts from the internal annulus and is zero in degree four. Any difference of gravitational connections on this same bundle leaves (3) unchanged. It also suffices that the sum restrict to zero on the product of the sphere with the parametrized disk having the three equatorial arcs identified. This last domain is $S^2\times (S^1\cup_3 D^2)$ and maps to the regular target whenever the full probe misses $Z$. Integral cancellation on an open neighbourhood of the image suffices as well. Require that on outward rays in the hemisphere away from the other end the internal holonomies tend to the respective vacuum conjugacy classes at infinity, almost everywhere for directions and fibres whose product with some outward tail avoids $Z$, even if an earlier segment met it.

In fixed units write
$$
 E=\int_{Z^c}(|F_1|^2+|F_2|^2),\qquad
 B(Z)=\inf\sum_j\min(\rho_j^3,\rho_j)
$$
using ambient product balls covering $Z$. One unit of length in this expression is fixed once and for all. This permits macroscopic holes and arbitrarily many components. For example $B(Z)$ is bounded above by a constant times $\mathcal H^3(Z)$ for a thin support. For a thick support it is bounded by a constant times the volume of a fixed-radius neighbourhood by packing.

**Charge test.** For each probe, record a failure if it intersects $Z$, or the measured fields do not meet the smallness and vacuum tests below. On good probes record the first-wall $k(A_1)$ by (1). There are fixed thresholds, constants $C,L_0$ such that
$$
 \boxed{\quad
 \Pr\{\text{failure or nonzero measured class}\}
       \le C(E+B(Z))/L\quad(L\ge L_0).
 \quad}                                                                \tag{4}
$$
Thus a prescribed nonzero charge or breakdown of the measurement on a fraction bounded below forces linear combined cost. One may use the ordinary holonomy reduction whenever it stays in the indicated tube. In particular any family with $E+B(Z)=o(L)$ has neutral measured class on a fraction tending to one. This does not assume a mixed class for either block on the entire annulus.

### Proof and exact good-probe conditions

Put $e_i=\int_{S\times\gamma}|F_i|^2+\int_{S\times D}|F_i|^2$ using ambient norms. For a good probe require that the full probe avoid $Z$, that $e_1+e_2$ be below a fixed small threshold, and that on at least a quarter of $S$ each holonomy be within a fixed small $\delta$ of its designated class (the two subsets may differ).

Here are the probability bounds. A ball of radius $\rho\le1$ has full-probe hit probability at most $C\rho^3/L$. It restricts the external and internal radii each to an interval of length at most $2\rho$, and a uniformly rotated projected disk on the three-dimensional lens meets the ball with probability at most $C\rho$. The latter follows by inverse rotation of the centre into a tubular neighbourhood of the disk. At $\rho>1$ use just the external radial bound $C\rho/L$. These estimates hold with constants depending on the fixed annulus. Both expectations of $e_i$ using zero integrands on $Z$ are at most $CE/L$ by spherical integration and internal averaging.

For the vacuum test choose a random direction $\theta$ in the opposite hemisphere. Consider the outward ray from $r\theta$ times $\gamma$. A hit of a ball of radius $\rho\le1$ has probability at most $C(\rho/L)^2\rho^3$. Indeed the angular cap has area fraction at most $C(\rho/L)^2$. The internal radius and the rotated circle supply factors $C\rho$ and $C\rho^2$, respectively. For $\rho>1$ use $C\min(1,(\rho/L)^2)\le C\rho/L$. Taking covers controls the expected fraction of interrupted rays by $CB(Z)/L$, including interruptions outside the sampled shell. On uninterrupted rays apply the curvature variation and radial Cauchy–Schwarz calculation of [§3 here](W17-SECOND-WALL.md), with $w_i=\operatorname{dist}(U_i,\mathcal O_i)$:
$$
 w_i(r\theta)^2\le C r^{-1}\int_r^\infty t^2
                     \int_{\gamma_{t\theta}}|F_i|^2\,dt.
$$
Setting the left side to zero on interrupted rays and the integrand to zero on $Z$ preserves the averaged bound $CE/L$. Markov's inequality for the exceptional fraction and energy proves the claimed bound on failed probes.

On a good probe let $z_i=d(1,U_i^3)$. Disk holonomy and variation along the sphere give
$\|z_i\|_2+\|dw_i\|_2\le C\sqrt{e_i}$.
In a sufficiently small tube around $\mathcal O_i$ one has $z_i=3w_i$, since the normal exponential commutes with the projected element of order dividing three. Take a Lipschitz cutoff zero below $\delta$ and one above $2\delta$. Its gradient has $L^1$ norm at most $C_\delta\|z_i\|_2\|dw_i\|_2$, since $z_i\ge3\delta$ on the transition. As the cutoff vanishes on a quarter of the sphere its $L^2$ norm is bounded by a constant times this gradient norm by scale-invariant Sobolev–Poincaré. Bounded diameter of $E_8$ now yields
$$
 b_i=\|w_i\|_2\le C\sqrt{e_i}.
$$

Consequently (1) applies on the two circle products. Write $h_i$ for their normalized Chern–Simons invariants. We have
$$
 h_1=\sigma\,k(A_1)/3+O(e_1),\qquad h_2=O(e_2)\pmod1 .
$$
But by (3) the sum of the two differential characters is topologically trivial on the regular complement, so is represented by a three-form. Stokes for that form on the avoiding probe gives
$$
 h_1+h_2=\tfrac13\int_{S\times D}(Q_1+Q_2)=O(e_1+e_2)\pmod1 .
$$
Here $Q_i$ are the two gauge curvature polynomials. Equivalently the cochain proof in [the worldsheet test](W17-WORLDSHEET.md) uses just the restriction to the indicated domain since $\partial(S\times D)=3(S\times\gamma)$. This procedure divides an actual real integral by three, not a residue. With sufficiently small fixed thresholds the nonzero residues are impossible. This proves (4).

If a full first class on the lens annulus is available, then $h_1=\pm1/3+O(e_1)$ on every good probe in the charged sector by the line-slant calculation of [the second-wall note](W17-SECOND-WALL.md). Thus these measurements recover the specified torsion sector even at weak curvature. The second-wall theorem gives a stronger estimate in that case since the first kinetic term can be omitted.

## 3. Interpretation

The centralizer bundle is the bundle of frames in which the internal holonomy is in its prescribed vacuum orientation, after taking the nearest point of the orbit. For a magnetic Dirac bundle with commuting internal vacuum connection this is exactly the ordinary reduction with cocharacter $m$. A change by an element of the local coroot lattice does not change $k(A_1)$. In particular the calculation reads the order-three part required for the chosen Wilson generator.

Equation (4) gives a necessary condition in a fixed product geometry with ordinary anomaly cancellation. It prices singular support through a covering quantity. A lower bound for total physical energy requires a positive lower comparison with the terms that occur, including support, after backreaction and any core subtraction. Nothing imposes a classical gauge equation on the original fields.

A tube with gauge flux returning inside an omitted disk can instead have zero absolute charge. The [punctured-sphere theorem](W17-APERTURE.md) gives the cost of an exterior magnetic measurement in that case, without specifying the reduction in the disk.

AI-generated research note. Internal checks only.
