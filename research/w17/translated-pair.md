# A torsion pair with fractional exterior flux

**29 December 2026.** A translation of an integral charge can differ from it by torsion. The difference fixes an ordinary fractional magnetic reading of a pair of oppositely oriented, symmetry-related membranes. It removes an ambiguity that would be present for a single torsion membrane. We give the integral identity, construct a smooth joined worldvolume and compute the exterior flux in the linear product theory. Applying the result to W17 in quantum gravity requires physical hypotheses stated below.

For motivation see [Berasaluce-González et al. on the M2–M5 linking phase](https://arxiv.org/pdf/1206.2383v2), [Mayrhofer et al. on a five-dimensional magnetic string joining torsion membranes, p. 8](https://arxiv.org/pdf/1410.7814v2) and the outside-flux convention in [Etheredge et al., footnote 9](https://arxiv.org/pdf/2502.14951v1). The pair used here has difference boundary $gP-P$.

## 1. A relative period determined by symmetry

Let $Y$ be an oriented closed Riemannian six-manifold with orientation-preserving isometry $g$ acting trivially on $H_2(Y,\mathbb Z)$ modulo torsion and on its torsion subgroup. For the [translation quotients](section-torsion.md) we can use the Ricci-flat Kähler metric in an invariant Kähler class by uniqueness. All homology in this calculation is integral.

Write $\eta_Q$ for the harmonic four-form Poincaré dual over the reals to $Q\in H_2(Y)$. It is invariant by the first hypothesis. The perfect torsion pairing
$$
   \lambda:\operatorname{Tor}H_2(Y)\times\operatorname{Tor}H_3(Y)
             \longrightarrow\mathbb Q/\mathbb Z,\qquad
   \lambda(a,t)=\frac{a\cdot Z}{h}\pmod 1,\qquad \partial Z=hP,\quad [P]=t
$$
uses a positive annihilator $h$ of $t$. We take transverse cycles in the intersection formula. Invariance and perfection imply $g_*t=t$. Choose any integral $W$ with $\partial W=gP-P$. Then
$$
             \boxed{\displaystyle
             \int_W\eta_Q=\lambda(g_*Q-Q,t)\pmod1 .}                \tag{1}
$$
Indeed $D=hW-(gZ-Z)$ is closed and $h\int_W\eta_Q=\int_D\eta_Q=Q\cdot D$ by invariance. Modulo $h$ this intersection is $-(g_*^{-1}Q-Q)\cdot Z$. Since $g$ fixes the torsion, $g_*^{-1}Q-Q=-(g_*Q-Q)$. This proves (1). Only invariance and the integral periods on closed cycles were needed. Moving $P$ while moving its mate by the same symmetry preserves the answer. Choosing a different cap changes it by an integer.

For a Gross–Popescu quotient the right side is
$$
                   n\,\lambda(\delta(g),t),\qquad n=F\cdot Q .
$$
It is independent of the torsion lift of the electric charge. Let $e=\exp(G/K)=8/c$ in the [notation of the table](section-torsion.md#3-the-remaining-cyclic-factor). There is a $g$ of order $e$ and a $t$ with $\lambda(\delta(g),t)=1/e$ in circle coefficients, by the direct summand computation and perfect duality. Thus the family of readings has **exact common kernel** $e\mid n$. In particular on the cover and its three order-two quotients the class $(1,2)$ gives $2/8=1/4$ for a suitable pair. Its [absence from the pure stable sheaf spaces](lines.md) alone is insufficient for a counterexample.

## 2. Smooth caps with bounded transverse size

The homological calculation can be realized by a smooth embedded worldvolume in the product with the external directions. No embeddedness assertion about an arbitrary integral chain in six dimensions is required.

Use time and a common spatial string direction as spectators. The other spatial directions form $\mathbb R_u\times\mathbb R^2$ with $u$ running along the membranes. Represent $t$ by a map $f:P^3\to Y$ from a closed oriented three-manifold. There is an oriented bordism of maps from $f$ to $g f$, since their homology classes coincide. For both assertions use $\Omega^{SO}_3(Y)\simeq H_3(Y,\mathbb Z)$. In the skeletal spectral sequence the positive coefficient groups in degrees one through three vanish. Circles and oriented surfaces bound, and surgery on a framed link in the three-sphere gives a bounding four-manifold for each closed oriented three-manifold by attaching handles to the ball. Thus only $H_3(Y,\mathbb Z)$ contributes, with no differential in or out. The identification sends a map to its fundamental cycle.

Perturb the representative within its class to embed $P$ in $\mathbb R^2\times Y$, using $2\cdot3<8$. Take its image by $g$ on the internal factor, translated also in the external two-plane to make the two embeddings disjoint. This external displacement has no effect on (1). Choose product collars on a compact bordism mapped into $[-1,0]\times\mathbb R^2\times Y$, with both boundary components at $u=0$ and interior at $u<0$. The additional coordinates extend, and relative general position gives an embedding since $2\cdot4<9$. Components can be joined by interior tubes if necessary. Its projection to $Y$ supplies $W$ with the required oriented boundary.

Attach straight cylinders over the two embedded three-manifolds up to $u=L$ and an oppositely oriented reflected cap there. The joined four-manifold $M_L$ is smooth, closed and embedded. It has bounded transverse size independent of $L$ and volume $2L\,\operatorname{Vol}(P)+O(1)$ in the product metric. The coefficient uses the induced metric of the chosen embedding. Crossing with the two spectator directions gives the dimension of an M5 worldvolume. The external displacement allows two disjoint arms ending on a single cap. Outside their bounded cross section the net torsion charge cancels.

## 3. Exterior magnetic charge in the linear product theory

Use units with one magnetic period equal to one. In the static product problem on $\mathbb R^3\times Y$ let
$$
           dG_4=J_5,\qquad d^*G_4=0,\qquad J_5=\operatorname{PD}(M_L)
$$
as a current, taking the decaying magnetic solution. Project by
$$
                    B_Q=\int_Y G_4\wedge\eta_Q .
$$
This is a two-form on the external three-space. Projection commutes with the exterior derivative and takes the co-closed equation to $d^* B_Q=0$, by harmonicity in the product. The distribution $dB_Q$ acts on a scalar test function $a$ by integrating $a\,\eta_Q$ over $M_L$. It vanishes on the straight arms because the internal projection there has rank at most three. Its integral on the left cap is $\int_W\eta_Q$, with the opposite integral on the right.

In particular the projected field is the ordinary Coulomb solution of this compactly supported signed source. One may obtain the full field using $d^*\Delta^{-1}J_5$ with the product Green operator. Closedness of the current gives the Bianchi equation, using the decaying scalar Green kernel on the massless modes and massive kernels on the positive internal eigenvalues. For a smooth regulator convolve in the three external directions with a fixed compactly supported approximate identity and apply internal heat smoothing. Both commute with $d$ and leave the integrated projected charge unchanged since $\eta_Q$ is harmonic.

On a sphere of radius $r$ about the left cap with $1\ll r\ll L$ the flux is $\int_W\eta_Q$. Omitting a fixed-width neighborhood of the arms from this sphere changes it by $O(r^{-2}+(L-r)^{-2})$. Indeed the projected source consists only of the fixed cap distributions and the Coulomb kernel gives this bound on field strength, while the omitted area stays bounded. The fractional part of the limiting **exterior** flux is therefore (1). This step distinguishes the magnetic end charge from a choice of extra massless flux prepared along the arms.

## 4. Scope in the interacting theory

There is also a way to obtain the same character without fixing the reading of one isolated membrane on the free lattice. Suppose a physical torsion membrane has a meridian character $\psi:H_2(Y)\to\mathbb R/\mathbb Z$ restricting to $\lambda(-,t)$ on torsion. Its translated copy and the opposite original have combined character
$$
             \psi(g_*^{-1}Q)-\psi(Q)=-\lambda(g_*Q-Q,t).
$$
This cancels any common ambiguity in extending the torsion character to the free charges. The sign is the one for flux inside the tube compensating the exterior charge. The argument uses symmetry and composition of the meridian readings.

For a conclusion about $C^\vee$ one needs the appropriate torsion sectors in the same vacuum, symmetry relating their preparations, and a physical end of the combined pair carrying that exterior charge. The embedded cap and the linear field calculation are evidence for a wrapped M5 description. They do not verify microscopic worldvolume consistency, dynamics of the two arms, or a solution including the backreaction of the branes. Under those physical assumptions the result would imply $C^\vee\subseteq\{(m,n):e\mid n\}$. Other magnetic objects could make the inclusion stricter. Nor does the calculation show that every particle at a required site must be described by a stable sheaf.

The [check](checks/translated_pair.py) includes a direct independent period test on an elementary circle bundle.

## 5. An independent test with explicit forms

Here is a six-manifold for testing just the period argument. Let $N$ be the circle bundle given by
$$
 (x,y,z)\sim (x+1,y,z+8y),\quad (x,y,z)\sim(x,y+1,z),\quad z\sim z+1 ,
$$
where the two displayed shifts of $x,y$ are independent generators applied to $(x,y,z)$. On $N\times\mathbb T^3_{a,b,c}$ take the coframe
$$
                 dx,\ dy,\ \theta=dz-8x\,dy,\ da,\ db,\ dc
$$
to be orthonormal. The map $g:(x,y,z)\mapsto(x+1/8,y,z+y)$ descends and has order eight. It preserves the coframe. The fiber loop $f$ has order eight in $H_1(N)$ by abelianizing the presentation with central fiber and commutator $f^8$. The $y$-loop gains one fiber winding under $g$, as is seen by sliding the translated loop back in $x$ with $z=y$. The $x$-loop is unchanged. On $H_2(N)$ the action is trivial by duality with $H^1(N)$. These facts give the hypotheses of §1 by Künneth.

Take $Q$ the product of the $y$-loop and the $a$-circle, and $P$ the product of $f$ with the $b,c$-torus. Up to orientation $\eta_Q=dx\wedge\theta\wedge db\wedge dc$. Indeed it is closed, with closed Hodge dual up to sign $dy\wedge da$. On $N$ the integral of $dx\wedge\theta$ over the torus above the $x$-circle is one and over the torus above the $y$-circle is zero, giving the asserted dual by the circle bundle sequence. Now take $W$ over an $x$-interval of length $1/8$ at fixed $y$, with the whole fiber circle and the $b,c$-torus. Its period is $1/8$, agreeing in order with the linking of the two fiber torsion classes. No compactification claim is made for this auxiliary metric.
