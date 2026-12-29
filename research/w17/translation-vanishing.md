# Translation orbits and twisted vanishing cycles in all vertical degrees

**29 December 2026.** Fix a very general Gross–Popescu threefold $X$ with the 64 exceptional sections, without taking a quotient. Let $M_m$ be the moduli scheme of pure stable sheaves of dimension one, Euler characteristic one and free degree $(m,0)$ for $m>0$. Include all torsion refinements. Choose an algebraic orientation and let $\mathcal P$ denote the associated perverse sheaf of vanishing cycles with complex coefficients. For a flat three-form difference $\chi$ let $\mathcal L_\chi$ be the swept-cycle local system defined below. Let $r$ be the order of its **background** Bockstein $\beta\chi\in\operatorname{Tor}H^4(X,\mathbb Z)$, so $r\mid8$.

**Vanishing criterion.** If $r\nmid 2m$, then
$$
           R\pi_{M*}(\mathcal P\otimes\mathcal L_\chi)=0,\qquad
           \mathbb H^*(M_m,\mathcal P\otimes\mathcal L_\chi)=0,       \tag{1}
$$
where $\pi_M$ records the supporting fiber over $\mathbb P^1$. In particular an order-eight Bockstein kills every vertical degree with $4\nmid m$. This holds **for every orientation**. With an orientation inducing no sign on translation orbits the sufficient condition improves to $r\nmid m$.

This extends [the chain calculation](ruling-chains.md) beyond the first three degrees, including arbitrary singularities of the sheaf moduli and arbitrary vertical supports. It is about the entire twisted cohomology in this model, not just the alternating sums. A physical identification of this model and exhaustion of the particles needed for W17 have not been established.

## 1. An action lemma

Work over $\mathbb C$. Let $\mathcal G\to B$ be a smooth algebraic group scheme of finite type over a smooth curve, with
$$
                         H^0(\mathcal G_b,\mathcal O)=\mathbb C       \tag{2}
$$
on each closed fiber. Such fibers are called anti-affine. Let $\mathcal G$ act over $B$ on a finite type scheme $M\to B$. Write $a,p:\mathcal G\times_B M\to M$ for action and projection. Both are smooth of the same relative dimension since $(g,x)\mapsto(g,gx)$ is an isomorphism over $\mathcal G$.

For **any** algebraic d-critical structure $s$ on $M$,
$$
                               a^\star s=p^\star s .                 \tag{3}
$$
Here the pullbacks are in Joyce's sheaf of critical functions, as in [Ben-Bassat, Brav, Bussi and Joyce, §3.1, (3.1)–(3.2)](https://arxiv.org/pdf/1312.0090v3). We give details because the schemes can have nilpotents and the acting fibers need not be complete.

Locally on $M$ take a closed embedding $V\hookrightarrow U$ into a smooth scheme with a map to $B$ extending $V\to B$, using a graph if necessary. Let $V^{(2)}$ be cut out by the square of its ideal. A section of the critical function sheaf on $V$ injects into the functions on $V^{(2)}$. Use also the closed embedding $\mathcal G\times_B V\hookrightarrow\mathcal G\times_B U$, again into a smooth scheme, whose corresponding thickening is $\mathcal G\times_B V^{(2)}$. Apply this over $p^{-1}V$ to the difference in (3). Its representing function on the thickening restricts to zero along the identity section by functoriality and $a(1,x)=p(1,x)$. In this step use the identity section also over $U$, so the restriction is taken on the full thickening.

For any finite type $T\to B$, a regular function on $\mathcal G\times_B T$ vanishing along the identity vanishes identically. To prove it first take $T$ local Artinian with residue field $\mathbb C$. Induct through small extensions by ideals $J$ annihilated by the maximal ideal. By flatness the kernel sheaf in a step is $\mathcal O_{\mathcal G_b}\otimes_\mathbb C J$. Its global sections are just $J$ by (2), detected at the identity. This proves the induction. For general $T$ apply it to every infinitesimal neighborhood of each closed point of $T$. At every closed point upstairs the germ then lies in all powers of the extended base maximal ideal, so vanishes by Krull intersection. This proves the assertion for $T=V^{(2)}$ and hence (3). The use of algebraic functions in this argument is essential.

## 2. A loop suffices

Suppose now $(M,s)$ is oriented. By [the smooth pullback formula, Proposition 4.5 there](https://arxiv.org/pdf/1312.0090v3), the shifted pullbacks of its perverse sheaf by $a$ and $p$ are the vanishing-cycle sheaves of the same d-critical locus (3) with two induced orientations. The two square roots of the virtual canonical bundle, with their squaring maps, differ by a sign local system. Tensoring by it changes one vanishing-cycle sheaf to the other, directly from the torsors of local square-root identifications in Theorem 4.4 there. The shifts agree. Thus
$$
                         a^*\mathcal P\simeq p^*\mathcal P\otimes S  \tag{4}
$$
for a rank-one sign system $S$. This avoids any assumption of an equivariant orientation.

Let $\mathcal L$ be a rank-one local system. Fix $b$ and a continuous loop $\gamma:S^1\to\mathcal G_b$. Suppose its orbit at **every** $x\in M_b$ has $\mathcal L$-holonomy outside $\{1,-1\}$. Write $A(t,x)=\gamma(t)x$. On each $S^1\times\{x\}$ the complex $A^*(\mathcal P\otimes\mathcal L)$ is a constant complex tensored by a nontrivial character, by (4). Its cohomology on the circle is zero since the cellular differential of that line is multiplication by the multiplier minus one. By proper base change the derived pushforward under projection to $M_b$ is zero. But $(t,x)\mapsto(t,\gamma(t)x)$ is a homeomorphism of the product, so by Künneth the total cohomology is
$$
         H^*(S^1,\mathbb C)\otimes
               \mathbb H^*(M_b,(\mathcal P\otimes\mathcal L)|_{M_b}).
$$
Consequently the second factor is zero. It suffices that $\mathcal L$-holonomy differ from one if the sign in (4) is trivial on these orbits. We use ordinary derived restriction here, with no assumption about formation of vanishing cycles commuting with a singular fiber.

## 3. The group including the eight special fibers

Use $\pi:X\to B=\mathbb P^1$ and $\mathcal G=X\setminus\operatorname{Crit}(\pi)$, with an exceptional section for origin. By [Gross and Pavanelli, Theorem 1.1, Lemma 1.2 and Proposition 1.3](https://arxiv.org/pdf/math/0512182v1) this is a smooth group scheme. The regular fibers are abelian surfaces of polarization type $(1,8)$. At each of the eight scrolls $\mathcal G_b$ is the complement of the two sections of the [ruled normalization](scroll-index.md#1-the-possible-supports) over the elliptic curve $D$. Writing $L=\mathcal O_D(1)$ of degree eight, this complement is the nonzero part of a degree-zero line bundle $L\otimes(t_\rho^*L)^{-1}$ or its inverse, where $\rho$ is the secant step. For very general parameters $\rho$ has infinite order by [the secant argument](scroll-index.md#1-the-possible-supports) applied to each finite torsion subgroup. The line bundle then has infinite order. Regular functions on its nonzero part are given by global sections of the direct sum of all integral powers on $D$. Only the zeroth power contributes. Thus (2) holds even here.

We need the action on all of $X$. Here is a simultaneous extension argument. The smooth group is commutative since it is so over the dense smooth-fiber base. Over an open base chart a frame of its Lie algebra gives commuting invariant vertical vector fields on $\mathcal G$. They extend regularly to $X$ over the chart because $X$ is smooth and the missing eight curves have codimension two. They stay vertical and commuting by density. Analytically they integrate for arbitrary complex times on each compact fiber. Indeed over smaller disks there is a uniform short-time flow on the preimage of each compact subdisk by properness, with the base held fixed. Composition extends the flow. Over $\mathcal G$ this acts by the exponential translations. Each connected commutative complex Lie group fiber is covered by the exponential from its Lie algebra, since its image is an open subgroup. There are local holomorphic logarithms also in the relative coordinates by the inverse function theorem. Their actions agree on overlaps by density of the smooth locus in each fiber. This gives a holomorphic extension of the group action to $\mathcal G\times_B X$.

It is algebraic. The source is smooth by smooth base change over $X$. Close the graph of the algebraic action on the dense open smooth locus in the product over $B$ with $X$. Its projection to the source is proper by projectivity and has single-point fibers by the continuous extension, since the graph on the open is analytically dense in its reduced algebraic closure. It is finite birational, hence an isomorphism by normality. Group identities extend by density. In particular singular-fiber translations preserve the double curve and translate the rulings via the projection $\mathcal G_b\to D$ described in [the ruling calculation](ruling-phase.md#3-the-loop-of-rulings).

## 4. The moduli scheme over the base

Use [Maulik and Toda, Remark 3.2 and Theorem 3.3](https://arxiv.org/pdf/1610.07303v4) for stability independent of polarization, a universal sheaf $\mathcal E$ and the d-critical structure. The moduli are projective since there are no strictly semistable objects. The two degrees record the numerical class by [the divisor basis](scroll.md#1-degrees-and-the-test-charge). Fix an orientation on each component. The argument works for any such choice.

Every closed point is supported scheme-theoretically on one fiber. Indeed the fiber divisor is nef, different fibers are disjoint, and a stable sheaf is simple. Its support is thus in one fiber and multiplication by a local parameter at that base point is both scalar and nilpotent, hence zero.

This gives a map to $B$ even on the full moduli scheme. Work on an affine coordinate chart of $B$ containing the supporting point, shrinking the moduli chart so the support avoids the complementary fiber by properness. Multiplication by the coordinate on the universal sheaf is scalar in families. To see this, the relative derived Hom pushed to the moduli is perfect with derived fiber $\operatorname{RHom}(E,E)$, by flatness, relative perfection on the smooth projective threefold and proper base change. Locally it is represented by a vector bundle complex in nonnegative degrees, since negative fiber cohomology vanishes. The identity splits off a line in degree zero. On a complement the degree-zero differential is injective on fibers by simplicity, hence locally split injective. This proves the scalar assertion over nilpotents as well. The scalar functions transform by the base coordinate change and give $\pi_M:M_m\to B$. The sheaf is annihilated by the ideal of the corresponding graph of the fiber value.

The action of §3 therefore transports families of sheaves along the fibers as algebraic families. On points it preserves stability by the Euler characteristic criterion and the numerical classes by connectedness. It descends to an action on $M_m$ over $B$ since transport commutes with tensoring by lines from the parameter scheme. This is the setup of §§1–2. In particular no extension of a chosen translation to an automorphism of the entire compact threefold is being assumed.

## 5. A coefficient system over all supports

Define the class of the flat line $\mathcal L_\chi$ by
$$
  \ell_\chi=\operatorname{pr}_{M!}
        \big(-c_2(\mathcal E)\smile\operatorname{pr}_X^*\chi\big)
                       \in H^1(M_m,\mathbb R/\mathbb Z),             \tag{5}
$$
with integration along $X$ and the exponential in turns. The universal sheaf is perfect on the product by flatness and smoothness of $X$ (locally resolve successively by free modules and use the uniform fiber bound on projective dimensions). Thus its integral Chern classes are defined even for a singular parameter space. The rank is zero. Tensoring the universal sheaf by a line from the parameter space does not affect (5), as the change in $c_2$ contains at least two degrees from that space.

Along a translation orbit (5) evaluates $\chi$ on the swept three-cycle with its full multiplicities. Here are details to retain **integral** information. Pull back first to the smooth parameter $\mathcal G_b$ through the orbit of a point. There the sheaf, up to a parameter line, is the translated family of the fixed sheaf on the fiber. Its support in $\mathcal G_b\times X$ has codimension two. The leading Chern class $-c_2$ is the integral class of the associated codimension-two cycle. One way to see this is to use the resolution exact off the support to take the relative Chern class there. Degree-four cohomology with supports is the free group of the top components by duality with top Borel–Moore homology. On a smooth generic transverse two-disk the local class is the length, by a filtration of a finite-length module and the Koszul class of the origin in complex dimension two (rank and first Chern class vanish with these supports). Thus the statement includes the multiplicities without using a rational Chern character identity. The family of cycles is the image of the product with the fixed cycle under fiber translation. Restricting to a loop and integrating against $\chi$ gives exactly the sweep, equivalently by the projection formula on the products with the normalizations of the fixed curve components.

## 6. A single loop for the entire fiber

Let $g\in G=(\mathbb Z/8)^2$ be the section point corresponding to $\beta\chi$ by [the flat restriction calculation](ruling-phase.md). It has order $r$.

On a smooth surface $T$ choose a symplectic lattice basis $e_1,f_1,e_2,f_2$ with polarization elementary divisors $1,8$. The restriction of $\chi$ is Poincaré dual up to sign to $g$ in $H_1(T,\mathbb R/\mathbb Z)$. This lies in the polarization kernel, so has representative $(a e_2+b f_2)/8$. Choose an integral loop $\lambda$ in the second plane with $\det((a,b),\lambda)$ of order $r$ modulo eight, possible by Bézout. For a curve cycle of class $\sigma\in\bigwedge^2 H_1(T,\mathbb Z)$ the swept class is $\lambda\wedge\sigma$ by addition on the torus. If $d_i$ denote the two coefficients at $e_i\wedge f_i$, then
$$
 H\cdot\sigma=d_1+8d_2=m,\qquad
 \chi(\lambda\wedge\sigma)=\pm d_1\,\det((a,b),\lambda)/8\pmod1 .
$$
Thus the **same** loop gives a value of order $r/\gcd(r,m)$ for every sheaf in this fiber, regardless of additional algebraic classes there.

On a scroll, a curve cycle lifts as a cycle to the ruled normalization. Lift any component in the double curve by one of the sections, and take strict transforms for the others. In homology the lift has class $d[S]+k[R]$, where $S$ is a section over the double curve and $R$ a ruling, by the projective bundle formula. Then $m=8d+k$. For any loop in $\mathcal G_b$, sweeping a cycle in the scroll is a homomorphism on homology by taking the product with the loop and applying the action. The image of $S$ sweeps inside the double curve, giving zero. The image of $R$ sweeps the ruling family along the projected loop in $D$. By [the elliptic specialization calculation](ruling-phase.md#3-the-loop-of-rulings) the character of this sweep has order $r$ on $D$. The nonzero line bundle projection has connected fiber and induces a surjection on fundamental groups. Therefore choose one loop giving a ruling value of order $r$. Its value on the entire cycle has order $r/\gcd(r,k)=r/\gcd(r,m)$.

When $r\nmid 2m$ the common order is greater than two. Apply §2 to each fiber and proper base change for $\pi_M$ to get (1). When the sign in (4) is trivial on these loops, any order greater than one suffices.

## 7. Scope and a nonvanishing comparison

For every $m>0$ the [length-$m$ chains of rulings](ruling-chains.md#3-smoothness-of-these-components) still give eight disjoint smooth elliptic components. Their two unused endpoints are distinct because $\rho$ has infinite order. The stability and one-dimensional tangent arguments there apply to each such component even when other supports exist. For the ordinary orientation on them and $r\mid m$ the local systems are trivial, hence these components alone give total cohomology dimension 32. With $r=8$ the universally vanishing classes thus include $1,2,3,5,6,7$ modulo eight, and there is ordinary-orientation nonvanishing on multiples of eight. The present sign-independent proof does not settle the residue four.

In particular the potential conflict at $(2,0)$ between twisted electric cohomology and [the isometry-generated magnetic characters](isometry-kernel.md) extends to **all** $(4j+2,0)$ with $j\ge0$. This conclusion concerns the two specified tests. On one side the interacting single-particle spectrum is still required, and on the other [moving arms](moving-curves.md) already give an example of a probe mechanism beyond isometries.

The [checks](checks/translation_vanishing.py) enumerate the orders, changes by signs, independent mixed lattice terms and lifted scroll degrees. They supplement the geometric and sheaf arguments above.
