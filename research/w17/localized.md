# Localized fields at a fifth-turn cone

**28 December 2026.** The 120 [cone shifts](cones.md) with $5\mid 5y^2/2$ and $y\notin E^*$ have the same free localized field content up to charges and chirality. There are **16 four-dimensional Weyl fermions, 20 complex NS–NS scalars, four RR photons and eight real RR scalars**. The Weyl weights have the form of a chiral spinor of $\mathrm{Spin}(10)$ restricted to a torus. All continuous linear and cubic anomaly coefficients vanish. There is a separate [finite symmetry test](lens.md).

This is a calculation of the free worldsheet theory with the specified lift. It precedes any backreaction from the nonzero rational RR class required in the cap model. The result supplies constraints on possible core dynamics, without proving existence of a dynamical tube.

## 1. Charge table

Use the [electric conventions](electric.md). Put $M=2J$ for twice the normal spin on the cover, $H$ for tangent helicity and $l=\pm1,\pm2$ for the $h$ twist. The quantum symmetry of this orbifold acts with phase $\exp(2\pi i l/5)$. Write $y=sv+\lambda$ with $\lambda\in A^*$ and $s$ defined modulo five. Let $\chi$ be the quadratic character of $s$ for nonzero $s$. For $s=0$ we have $y\in A\setminus E^*$ and use the **negative** quadratic character of $\rho\cdot y$. In these conventions $\chi=1$ for $y=v-(1,-1,0,0,0)$. There are 60 choices of either sign.

Take the five charges $b_i$ of the fermions at $M=3$ with $H=\chi/2$. Arrange them cyclically so that
$$
 \sum_i b_i=0,\qquad 5 b_i\cdot b_j=L_{ij},
 \qquad L=2-\sigma-\sigma^{-1}
$$
where $\sigma$ is a five-cycle on these labels. Adjacency below refers to this cycle. Any four $b_i$ form a basis of $E$, since the Gram determinant $5/5^4$ is that of $E$. This also identifies $E$ with a scaled $A_4$ root lattice. The weights at $H=\chi/2$ are as follows.

| Multiplicity | Right charge | $M$ | $l$ |
|---:|---|---:|---:|
| 1 | $0$ | $-5$ | 1 |
| 5 | $b_i$ | 3 | $-1$ |
| 5 | $-b_i-b_j$, adjacent unordered pairs | $-1$ | $-2$ |
| 5 | $-b_i-b_j$, other unordered pairs | $-1$ | 1 |

The opposite helicity carries the negatives of all three labels. To see the spinor weights, set $x_i=(-b_i,2)$. Start at $-\sum_i x_i/2$ and add the $x_i$ in any even subset. This is a weight identity with no assertion of enhanced gauge symmetry. No two of these 16 weights sum to zero. Even on dropping $M$, the 15 electrically charged fermions have no opposite partners of the same helicity. They admit no bare invariant bilinear mass among themselves. The index of the localized free operator gives no protection against mixing with extra states at the core or in the bulk.

The NS–NS scalar weights, now **including** conjugates, are

* $(b_i,-2,l)$ at $l=1,-2$ and their negatives,
* $(b_i-b_j,0,l)$ for ordered nonadjacent pairs at $l=1,-1$.

In particular there is no neutral localized NS–NS scalar. No cubic made solely from these scalar modes conserves both $M$ and $l$ modulo the respective rotation and quantum symmetries. Indeed a triple of $M=0$ has three labels $\pm1$. With one each of $M=0,2,-2$ the twist sum is $\pm1$ plus $0$ or $\pm3$. This argument permits quartic terms, quadratic mass shifts and interactions involving other fields.

All RR polarizations have zero right charge, $M=0$ and $g$ twist $k=-ls$ modulo five. For each $l$ their tangent helicities are $0,0,\chi\,\mathrm{sgn}(l),\chi\,\mathrm{sgn}(l)$. A photon of one helicity is paired with its conjugate of opposite helicity. The quantum symmetry acts chirally on the electromagnetic field strengths. Counting propagating polarizations does not settle the existence or normalization of a nondynamical RR flux.

## 2. Two calculations of the table

In sector $(l,k)$ the right momentum is $r=P+kv+ly$, $P\in A^*$. For $k=0$ the left momentum belongs to $P+A$. For nonzero $k$ it is zero with one internal twisted vacuum before the fermion count. Here the determinant of $1-g^k$ on the rotating real four-space is five, equal to the invariant discriminant. Use the [cone phases](cones.md#1-which-phases-pass-the-string-test) with the order-five lift and no extra discrete torsion. In particular the $h$ projection is
$$
 6J/5-y\cdot r+l y^2/2\in\mathbb Z .
$$
For nonzero $k$, level matching and this projection give the $g$ projection. For $k=0$ level matching gives $h$. At zero left momentum the extra $g$ phase in turns is $(2w_1+4w_2)/5-v\cdot P$ where $w_1,w_2$ are left internal rotation weights. All left internal boson oscillators here cost at least one. For nonzero left momentum the only allowed nonempty orbit has five members, one after projection per such orbit. This uses the order-five action, including the shift phase.

The [enumerator](checks/localized.py) uses both of the following descriptions. The momentum and projection conventions are common inputs.

1. In the Ramond–Neveu–Schwarz description the chiral twists in the order normal, internal, internal, tangent are $t_L=(6l,2k,4k,0)/5$, $t_R=(-6l,0,0,0)/5$. Take $w=a+t$ in NS and $w=a+t+(1,1,1,1)/2$ in R. For integral $a$ retain odd sum in NS and even left or odd right sum in R. At a chiral momentum $p$ the massless condition is
$$
 \frac{p^2}2+\frac12\sum_i\{t_i\}(1-\{t_i\})+\frac{w^2}2+N-\frac12=0 .
$$
Here $N$ is the boson oscillator energy. For oscillator sign $u=\pm1$ only positive $\{ut_i\}\le1/2$ need be examined. The fermion charge lattice already counts all contributions below one from bosonized fermions. In particular $|w_i|\le1$. The normal spin includes the oscillator signs on the external plane.
2. In light-cone Green–Schwarz variables, use spinor weights $d=(1,a,b,\mp ab)/2$, $a,b=\pm1$ with the upper sign on the left. Each complex fermion contributes $d(\{d\cdot t\}-1/2)$ to the vacuum charge. Its creation modes of weights $\pm d$ have costs $\{d\cdot t\}$ and $1-\{d\cdot t\}$, including one zero mode at integral twist. Use the zero-point energies of [the cone test](cones.md) and the boson modes above. Half-integral tangent spin distinguishes the chiral Ramond sector. The glued left momenta are enumerated explicitly, keeping the unique member with first coordinate bigger than the second in each nonzero orbit.

All possible momentum numerators $5p$ have squared length at most 20 by the chiral ground energies. It suffices to enumerate four entries in $[-4,4]$ and impose vanishing sum with the fifth. The two enumerations agree as multisets with both twists, both chiral sectors, momentum, normal spin and tangent helicity retained. The finite calculation checks every allowed residue of $y$ in $E/5E$, the cycle Gram matrix, the table, conjugation and the selection rule. It does not test higher-genus dynamics.

## 3. Continuous anomalies

For an arbitrary linear functional on the five weights $x_i$, a Weyl weight has value $\frac12\sum_i e_i x_i$ in scalar notation, with signs $e_i=\pm1$ of fixed product. Any proper subset of the five signs is uniformly distributed. Every monomial of degree one or three contains an odd power of at least one sign and has zero average. Polarizing proves the vanishing of **all** continuous linear and cubic moments, including mixed ones with $M$. This argument concerns the abelian connection and the normal rotation. It does not apply to multiplication by the independent twist label $l$.

See [the finite symmetry calculation](lens.md) for the residual mixed test and the difference between a split normal rotation and a combined lift.
