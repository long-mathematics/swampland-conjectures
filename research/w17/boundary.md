# A mass and multiplicity test for particle boundaries

**29 December 2026.** At the order-five island an internal Neveu–Schwarz (NS) annulus obeying the spin Cardy hypothesis below has vacuum coupling $g_B>1/6$. The bound is uniform over boundaries, including ones that break the extended internal symmetry. For a factorized particle boundary with no physical open tachyon the entire one-loop vacuum annulus per unit time has magnitude at most $C g_B^2$ under the spin assumptions of §3.

This tests the electric side of W17. A particle of [charge $Q$](electric.md) short at arbitrarily small string coupling $g_s$ would have mass of order one in string units. If it is described by these boundaries, a disk of mass $c_D g_B/g_s$ cannot be cancelled by a controlled annulus in the regime $g_s g_B\to0$. Escaping by increasing $g_B$ to order $1/g_s$ forces at least order $1/g_s^2$ light open modes in the stated projection. The test gives no classification of all nonperturbative particles.

## 1. The scalar gap before the spacetime projection

Use the [internal worldsheet theory](triangles.md) at the order-five point, including the orbifold projection, before the spacetime GSO projection. Both internal central charges are six. In the NS–NS sector any term of equal chiral weights $(h,h)$ other than the unique vacuum has
$$
                                h\ge 2/5.                            \tag{1}
$$
This includes descendants.

In the untwisted sector a nonzero torus weight costs at least $2/5$ since the momentum lies in $A_4^*$. An oscillator costs at least $1/2$. Equality in (1) occurs by taking a shortest weight on each side with compatible gluing and projecting on the five-element left orbit. In a nontrivial twist the two unsigned left twist angles in $[0,1/2]$ are $1/5,2/5$. For angle $a$ the complex boson contributes $a(1-a)/2$ and the NS fermion contributes $a^2/2$ to the ground weight. The left weight is therefore at least $3/10$. On the right the momentum is $P+k\rho/5$ and its weight lies in $\tfrac15\mathbb Z$ by $P\in A_4^*$, $\rho\in A_4$, $\rho^2=40$ and $5P^2/2\in\mathbb Z$. The right oscillators cost at least $1/2$. Thus the smallest possible common weight in this sector is at least $2/5$. This uses the free background of [Baykara, Parra De Freitas and Tarazi, §2](https://arxiv.org/pdf/2502.19468v2) and the same theta assumption as the electric test.

## 2. One derivative controls a whole annulus

We apply the linear-functional method of [Friedan, Konechny and Schmidt-Colinet](https://arxiv.org/abs/1206.5395v1) and [Collier, Mazáč and Wang](https://arxiv.org/abs/2112.00750v2). For a different general lower bound via bulk mutual information see [Kusuki](https://arxiv.org/abs/2612.21074v1). The elementary estimates here use the unreduced spin traces and the specific gap (1).

**Spin Cardy hypothesis.** In a same-boundary, same-gluing-sign annulus take a positive open NS trace with at least one identity, related to a positive closed NS–NS overlap as follows,
$$
 \begin{aligned}
 Z(t)&=\sum_i n_i e^{-2\pi t(h_i-1/4)}
       = g_B^2 e^{\pi/(2t)}
        +\sum_j b_j^2 e^{-2\pi(h_j-1/4)/t},\qquad t>0 .              \tag{2}
 \end{aligned}
$$
All sums are convergent, $n_i$ are nonnegative, $h_i\ge0$ and $h_j$ are the nonvacuum common closed weights of (1). Take $g_B$ nonnegative. This is a compact internal factor. External volume and ghost factors have been removed. In particular (2) is an ordinary NS trace with the identity still present. Applying this argument to the physical signed partition function would be invalid.

Set $t_0=3/5$ and $\delta=2/5-1/4=3/20$. Apply $1-t^2\partial_t/(2\pi\delta)$ to the two expansions at $t_0$. Convergence at neighboring temperatures justifies differentiation. The multiplier on the open side is $1+t_0^2(h_i-1/4)/\delta\ge2/5$. In the closed channel it is $1-(h_j-1/4)/\delta\le0$, except for the vacuum with multiplier $8/3$. Hence
$$
 \frac25 e^{\pi t_0/2}\le\frac25 Z(t_0)\le\frac83 g_B^2 e^{\pi/(2t_0)} .
$$
In particular
$$
 g_B^2\ge\frac3{20} e^{-8\pi/15}>\frac1{36},\qquad
 Z(t_0)\le K g_B^2,\quad K=\frac{20}3 e^{5\pi/6}<92,\qquad
 Z(1)<172 g_B^2 .                                                    \tag{3}
$$
The last estimate uses $Z(t)\le e^{\pi(t-t_0)/2} Z(t_0)$ for $t\ge t_0$.

Let $N_B$ count **all** open NS states with $h_i<1/2$ including the identity, with multiplicity. At $T=18/5$ the closed vacuum and the open tail bound give
$$
 g_B^2 e^{\pi/(2T)} \le Z(T)
   \le N_B e^{\pi T/2}+ K g_B^2 e^{-\pi(T-t_0)/2}.
$$
It follows that
$$
                           N_B>g_B^2/400.                            \tag{4}
$$
The [checks](checks/boundary.py) verify the strict numerical inequalities by rational intervals. Conversely $N_B\le e^{\pi t_0/2} Z(t_0)$, so the count and $g_B^2$ bound one another up to universal constants in (2).

## 3. A uniform one-loop bound

Use a static particle with the usual factorized external conditions, one Neumann time and five Dirichlet space directions. In particular we exclude mixing of the external oscillators with the internal theory. Work in $\alpha'=1$ units. Assume the following spin and factorization properties, with all numerical normalizations independent of the boundary in the family.

* Both NS gluing signs satisfy (2) with the same $g_B$. Use the standard external oscillator and ghost factors, or equivalently four transverse free superfields after cancellation.
* The spin transformations are those of the ordinary oriented annulus. Equal signs in NS–NS give the open NS trace. Opposite signs in NS–NS give the open Ramond (R) trace. Equal signs in RR give the open NS trace with fermion parity, up to sign. Opposite RR signs have the vanishing external zero-mode trace. The diagonal closed overlaps have positive spectral weights after removing any overall sector sign. The full projections have uniformly bounded numerical coefficients, with any Chan–Paton multiplicities inside the traces.
* Projected open and closed spectra have no negative mass squared. We use absolute bounds on each **projected** sector in its own long-cylinder channel.

See [Gaberdiel, (2.17)–(2.19) and (2.30)–(2.36)](https://arxiv.org/pdf/hep-th/0005029v2) for the flat-space spin dictionary. We impose its analogue in the compact model. Neither Bose–Fermi cancellation of the full answer nor massless RR fields are required.

At $t=1$ the fixed transverse NS oscillator factor is finite. Equation (3) bounds the unprojected open NS trace and both diagonal NS–NS overlaps by $C_0 g_B^2$. Thus it bounds the absolute value of the NS trace with parity as well, controlling the diagonal RR overlaps. The opposite-sign NS–NS overlap is bounded by Cauchy–Schwarz between the two positive diagonal amplitudes. This bounds the open R trace. Hence the positive counts weighted by the cylinder exponential at the matching point in every projected sector in either channel are at most $C_1 g_B^2$. One may use the sum of diagonal norms to bound a projected closed state formed as a linear combination of gluing signs. Crucially we only use the unprojected tachyonic trace at a **fixed** modulus here.

For $t\ge1$ the open oscillator sum in each physical unsigned sector can only decrease. Integration of the time momentum gives the measure proportional to $t^{-3/2}dt$ per unit time, including $dt/t$. For $s=1/t\ge1$ the closed sum can only decrease, with measure proportional to $s^{-5/2}ds$ from the five transverse momenta. Equivalently four transverse bosonic oscillator factors contribute $t^2$ under inversion while the fermion spin factors permute. The two integrals from one to infinity are $2$ and $2/3$. This proves
$$
             |\mathcal A_{\rm annulus}|/\text{time}\ \le C g_B^2 . \tag{5}
$$
This argument allows open modes arbitrarily close to zero mass. It does not apply to an unremoved tachyon or a change in the number of noncompact directions. It estimates the vacuum annulus, with no claim about a collective-coordinate measure or a higher-topology amplitude.

There is a useful extra conclusion **if** the open NS projection is precisely a parity projection on the internal trace tensored with the external Fock space, retaining one parity at each label, and the external single-fermion excitations survive with the opposite choice. Every state counted by $N_B$ paired with the external vacuum would be tachyonic, so this option must be projected out. Combining it with an external fermion of frequency $1/2$ instead gives a retained state of mass squared $h_i<1/2$. This counts tree-level open degrees of freedom. It does not count asymptotic charged particles of the six-dimensional theory.

## 4. Consequence for the missing charge

Take the disk mass to be $c_D g_B/g_s$ with $c_D>0$ fixed. This normalization uses the coupling of the internal vacuum to the external metric state with the usual Dirichlet gluing. Compare the boundary normalization for geometric bosonic branes in [Collier, Mazáč and Wang §2.6](https://arxiv.org/pdf/2112.00750v2). Consider a sequence of candidate states with this mass term, the correction (5) in fixed units and a remainder that is $o(g_B/g_s)$ along the sequence. If the masses remain bounded as $g_s\downarrow0$, (3) and (5) require
$$
              \liminf g_s g_B \ge c_D/C,\qquad
              \liminf g_s^2 N_B\ge c_D^2/(400C^2) .                 \tag{6}
$$
Indeed divide the mass equation by $g_B/g_s$ and use the triangle inequality. For the first inequality it suffices that the negative part of the remainder be $o(g_B/g_s)$. A uniform $O(g_B^2)$ term can also be absorbed by increasing $C$.

The calculation rules out a light disk with vanishing internal normalization within (2), and rules out cancelling the disk in a controlled small-$g_s g_B$ expansion as specified above. A large collection of modes, nonuniform corrections, a nonfactorizing boundary, or an object without this description is outside this exclusion. The charge coupling induced by the discrete RR background by itself supplies no theorem that the lightest object at $Q$ has a boundary description. Even an electric exclusion would have to be combined with magnetic invisibility at the same charge for a counterexample.
