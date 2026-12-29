# A positive barrier to unwinding in the mapping torus

**29 December 2026.** In the [dual circle construction](dual-circle.md) a torsion four-cycle in a slice can bound a cap in the whole seven-manifold. Can it then disappear by sliding or splitting at no increase in volume? In the integral cycle model there is a positive barrier. We give a fixed-metric result for **every** positive circle length in the sufficiently collapsed family and a different bound at large circle length.

Use $Z=(Y\times\mathbb R)/((y,t)\sim(Ty,t+1))$ with metric $g_Y+\lambda^2dt^2$ for a deck-invariant metric on $Y$. Write $\tau=t\bmod1$ and use $S=(T^{-1})_*$ on four-dimensional homology. With $u=[T^{-1}D-D]$ of order $a$,
$$
  H_4(Y)=\mathbb Z D\oplus\mathbb Z F\oplus K^\vee,\qquad
  S(rD+sF+w)=rD+sF+w+r u .                                         \tag{1}
$$
Here $F$ is the fiber, $K^\vee$ the group of flat characters, and the formula uses trivial conjugation on $K$. In particular $S$ is the identity on **all** classes with $r=0$, including free multiples of $F$. Let $\mathbf M$ denote mass, and set
$$
 m=\min_{[P]=u}\mathbf M_Y(P),\quad
 b_0=\min_{r([P])\ne0}\mathbf M_Y(P),\quad
 b_1=\min_{r([P])\not\equiv0\bmod a}\mathbf M_Y(P).
$$
Take integral four-cycles, with the integral flat distance. In the [Ricci-flat collapse](dual-collapse.md)
$$
             m\asymp\epsilon^3,\qquad b_0\asymp b_1\asymp\epsilon^2 .
$$
Indeed the first estimate was proved there. The smooth representative of the dual vertical unit supported over regular values in [§4 of that proof](dual-collapse.md#4-the-cap-has-a-matching-lower-bound), pulled back by $f$, pairs to $r$ and has comass $O(\epsilon^{-2})$. A fixed ample divisor with $r\equiv1\bmod a$ gives the upper bound.

Suppose $m<2b_0$. For any fixed $\lambda>0$ there is a $\delta>0$ such that every flat-continuous path in the space of integral four-cycles of $Z$ from a slice minimizer of $u$ to zero has
$$
                        \sup_s\mathbf M(C_s)\ge m+\delta .            \tag{2}
$$
The same holds if the endpoint cap reading on the vertical unit changes by at least a prescribed positive distance modulo one, allowing $\delta$ to depend on that distance. At fixed $Y$ the lower limit of the infimal maximum along paths to zero as $\lambda\to\infty$ is at least $2b_1$.

The argument is about the volume functional on cross sections. It imposes no ansatz for the path. In particular a traveling component may cross the cut of the mapping torus arbitrarily many times.

## 1. The set of minimizers that can slide

We use integral current compactness at bounded mass for cycles on compact manifolds, lower semicontinuity, slicing and the small-cycle isoperimetric inequality. See [Simon, Chapter 6, Theorems 3.15, 6.1 and 7.2 and §4](https://math.stanford.edu/~lms/ntu-gmt-text.pdf). For example, in a fixed closed manifold every sufficiently small integral three-cycle bounds with mass $\le A$ times its mass to the $4/3$ power. This follows by the scaled deformation theorem in a fixed Euclidean embedding, with mesh a sufficiently large constant times the cube root of the mass. The polyhedral cycle is zero and the filling stays in the tubular neighborhood for retraction. The analogous assertion for four-cycles implies that integral homology is locally constant in the flat distance. In a flat decomposition of the difference into a small cycle and a boundary, fill the small cycle. These facts justify the minima above and give a positive lower bound for the mass of every homologically nonzero cycle at the fixed metric.

Let $\mathcal L$ consist of finite sums of cycles in distinct slices with the following properties.

1. Their classes in $Y$ have $r=0$ and sum to $u$.
2. Their total mass is $m$.

The first condition is independent of which lifts of the slice coordinates we use. The set is nonempty and compact. Indeed each nonzero summand must have nonzero homology since projection of all the other summands to a common copy of $Y$ would otherwise give a cheaper representative of $u$. This bounds the number of summands. For a converging sequence of slice positions pass to subsequences in local product charts and use compactness on the $Y$ cycles. When positions merge, the classes still sum to $u$. Mass cannot drop below $m$ by projection to $Y$ in the chosen lifts. This proves compactness and also permits cancellations at a collision only if no mass is lost.

Each element bounds in $Z$. Move the summands into one slice, then use the [sweep filling](dual-circle.md#4-the-magnetic-cap). Each move has zero period on the vertical unit since the swept class has $r=0$. Thus all elements of $\mathcal L$ have reading $1/a$ modulo one. This reading, the integral of the harmonic five-form over a filling modulo one, is continuous on null-homologous cycles in flat distance. For two close cycles the flat decomposition and small-cycle filling give a small-mass filling of their difference.

## 2. Cutting in one unoccupied interval

We prove that near $\mathcal L$ every cycle of mass at most $m$ already lies in $\mathcal L$. Otherwise take $C_j\notin\mathcal L$ of mass at most $m$ converging flatly to $C_\infty\in\mathcal L$. Choose a closed interval $I$ in the circle disjoint from all its slice positions. The mass of $C_j$ over $I$ tends to zero by lower semicontinuity on the open complement. This argument uses the full limiting mass $m$.

Inside $I$ take concentric intervals $I_z$ of radius $z$ varying between two fixed positive radii $z_0<z_1$ in the interior. Put
$$
                         V(z)=\|C_j\|(\tau^{-1}I_z).
$$
For almost every $z$ the sum of the masses of the two boundary slices is at most $V'(z)/\lambda$ by coarea. We can choose a regular slicing radius for which the two slices bound in their respective fibers with total filling mass at most $V(z)/2$.

Here are details of that choice. We can take $A$ common to all fibers. If $V$ vanishes on an interval of available radii the choice is immediate. Otherwise, if
$$
                A(V'(z)/\lambda)^{4/3}>V(z)/2
$$
almost everywhere where $V>0$, then $(V^{1/4})'>\lambda/(4(2A)^{3/4})$ almost everywhere on the interval. Integration gives a positive lower bound on $V(z_1)$ independent of $j$, a contradiction. Any singular part of the monotone function only helps this bound. On the complementary good set the slices are small since $V(z_1)\to0$, so the filling estimate applies to each. Sum the two bounds using superadditivity of the power.

Remove the portion over $I_z$ and close the remainder by those two fillings. The resulting cycle $C'_j$ has mass at most $\mathbf M(C_j)-V(z)/2$ and lies in a single product band. Its projection to $Y$ has class $u$ for large $j$. To see this last assertion, $C'_j-C_\infty$ goes to zero flatly in $Z$ and misses the fixed open interval of radius $z_0$. Take small integral fillings of the difference in $Z$, then cut them on both sides of the center inside that interval, say between radii $z_0/3$ and $2z_0/3$. Coarea makes the two new four-cycles small. Fill them inside the cut fibers. This gives a homology in a product band, proving the claim.

Projection in that band is one-Lipschitz. Hence
$$
 m\le \mathbf M_Y(\operatorname{pr}_\# C'_j)
    \le \mathbf M(C'_j)\le\mathbf M(C_j)-V(z)/2\le m .
$$
Thus $V(z)=0$, no fillings were needed and projection preserves the full mass of $C_j$. Equality forces the tangential derivative of $t$ to vanish almost everywhere on $C_j$.

## 3. The equality case and the barrier

Coarea now gives zero slices for almost every level in the product band. Cutting at any finite collection of such levels splits $C_j$ into cycles with additive masses. Each nonzero piece must have homologically nonzero projection to $Y$, since otherwise discarding it contradicts minimality of $m$. Hence the number of nonzero pieces in any such partition is bounded by $m$ divided by the fixed positive homological mass bound. This forces the pushforward of the mass measure under $\tau$ to have finite support. Indeed any larger finite selection of distinct support points could be separated by good cuts.

No one slice can have $r\ne0$. The sum of the remaining slices would then have the opposite nonzero coefficient and their combined mass with that slice would be at least $2b_0$. Thus $C_j\in\mathcal L$, a contradiction. This proves the local statement.

Choose a sufficiently small positive flat distance from $\mathcal L$ within the neighborhood just obtained. On the locus at this distance, the infimum of mass is strictly greater than $m$ by compactness of bounded-mass cycles and lower semicontinuity. Zero lies farther away. Every path to zero must cross this locus, proving (2). The argument for changing the reading uses its continuity and compactness of $\mathcal L$ to choose the neighborhood even smaller. In particular each minimizer is stationary under smooth ambient variations in the full $Z$, with neutral motions allowed.

## 4. A stronger bound for long circles

Fix the metric on $Y$ and a mass budget $m<L<2b_1$. On every null-homologous cycle $C$ with mass at most $L$, for all sufficiently large $\lambda$, we construct a locally constant class $q(C)\in H_4(Y)$ equal to $u$ on $\mathcal L$ and zero at zero. This gives the claimed lower limit. In this argument the budget and the metric are fixed first.

A good cut $t$ has three-slice mass at most $4L/\lambda$. There is a set of such regular cuts of measure at least $3/4$ in the unit coordinate by coarea. Close the slice in $Y$ with a filling of mass at most $e=A(4L/\lambda)^{4/3}$. Cut $C$ at $t$ and view it in $Y\times[t,t+1]$. Close the two faces by opposite copies of that filling related by the deck transformation. Project to $Y$ and take the homology class $q_t$. It lies in $\ker(i_*:H_4(Y)\to H_4(Z))$ for the slice inclusion $i$, since the two faces cancel in $Z$ and the closed cycle in the product band can be pushed to one end. The Wang sequence gives $\ker i_*=(S-1)H_4(Y)=\langle u\rangle$. In particular $r(q_t)=0$ and the choice of lift of $t$ does not matter.

Take another good cut $s$ with $t<s<t+1$ and the indicated small fillings. The two slabs $[t,s]$ and $[s,t+1]$ give two closed projected classes $A_1,A_2$ by adding the face fillings. Then
$$
                 q_t=A_1+A_2,\qquad q_s=A_2+T_*A_1 .
$$
If these differ, both slabs have coefficients nonzero modulo $a$ by (1) and $r(q_t)=0$. The sum of their projected masses is at least $2b_1$, whereas it is at most $L+4e$. For large $\lambda$ this is impossible. Choices of fillings are immaterial by the small-cycle homology bound, or by comparison with a third cut.

Finally two flat-close cycles of the stated budget have a common good cut where a small filling of their difference also has small slice mass. Indeed common good cuts have measure at least $1/2$ and the integral of the slice mass of that filling is at most its mass divided by $\lambda$. Cutting and projecting the filling exhibits the difference of the two closed projected cycles, up to a boundary, as a cycle of mass at most $4e$ plus twice this small slice mass. Choose $\lambda$ large enough that $4e$ is strictly below the positive homological mass bound in $Y$. Thus the projected classes agree for sufficiently close cycles. This proves local constancy. Along a flat-continuous path starting at $\mathcal L$ all cycles are null-homologous by local constancy of ordinary homology. The two endpoint values of $q$ then prohibit the budget $L$.

## 5. Limits of the result

This is local minimality in a space of integral currents and a cross-sectional volume barrier. A minimizer can have singularities. The smooth small representatives and smooth caps of [the volume construction](dual-collapse.md) need not be minimizers. Neither result estimates the rate of nucleating ends along an extended arm, or includes dynamical fields on the brane and in the bulk. The constants used in the compactness and slicing argument may deteriorate in a collapsing family. In particular the long-circle result does not give a lower bound of order $\epsilon^2$ for escape when $\lambda\asymp\epsilon$.

[The check](checks/dual_stability.py) tests the action on torsion and decompositions into three pieces, the sharp power in the cutoff argument and the two-slab margins. It does not simulate the variational problem.
