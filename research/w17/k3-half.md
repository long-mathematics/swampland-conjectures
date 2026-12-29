# A half rotation and a growing mode at a K3 enhancement

**A test of the centerless case, 29 December 2026.** In the [smooth K3 construction](k3-pairs.md) every pair of rigid projective instanton classes admits a metric at which both factors reduce to circles. Near that locus the rigid model has a way to produce the [individual half rotations](centerless.md#6-minimal-magnetic-tests) in the diagonal $\operatorname{PSO}(8)$. It also has a way to destabilize them.

For a smooth pair at separation $L$ we obtain the following two results in the same model.

* An exact stationary exterior persists for a time proportional to $L$ during source-free evolution. A single timelike circuit with both scalar magnitudes close to the vacuum measures a half rotation. The two ends can be filled smoothly through the enhanced group. The energy per longitudinal area grows as $L/\log L$.
* An exterior perturbation in a scalar omitted in the Abelian reduction has negative second variation. A solution of the **full linearized equations** has electric and covariant velocity norm growing by more than any fixed power of $L$ within the same stationary interval, relative to a unit initial displacement. Neither the negative test nor the growth estimate uses axial symmetry.

The instability is related to the special equal-coupling case of the embedded electroweak string in [Barriola, Vachaspati and Bucher, §4](https://arxiv.org/pdf/hep-th/9306120v1#page=16). Here the vacuum is on a flat branch, the two ends have finite separation, and the fluctuation is a section of a nontrivial magnetic line bundle. We give an estimate uniform as the separation grows.

## 1. Two walls for every pair

Let $a,b$ be distinct odd classes in the mod-two K3 lattice as in [the classification](k3-pairs.md#1-a-minimal-projective-connection). Write $p=(a,b)\in\{0,1\}$ for their mod-two pairing. They admit lifts $x,y$ with
$$
                    x^2=y^2=-6,\qquad x\cdot y=p
$$
spanning a primitive negative definite rank-two lattice without a root of square $-2$.

To prove this start in two hyperbolic planes with $x=e_1-3f_1$, $y=e_2-3f_2+p f_1$ in the usual null bases. The $e_1,e_2$ minor is one and every squared norm is at most $-5$ times the sum of the squares of the coefficients. It suffices to move this ordered residue pair to the desired one. For any odd class $c$ the symmetry $z\mapsto z+(z,c)c$ lifts to an integral isometry by reflection in a [square-two lift](k3-pairs.md#1-a-minimal-projective-connection). If necessary compose with minus the identity to preserve the positive orientation.

Two odd classes pairing to one are exchanged by the symmetry in their sum. Two distinct ones pairing to zero can be matched through an odd class pairing to one with both. After matching the first entry we can do the same for the second while fixing the first. In the intermediate-class step prescribe also pairing $p$ with the common first entry. These linear conditions are consistent. A dependence of three distinct nonzero classes would make the first the sum of the two second entries, which in the intermediate case has even type. Each of the affine systems has dimension at least 19. The quadratic form cannot be constant there since the direction subspace would be totally isotropic for the nondegenerate alternating pairing in dimension 22. This proves the assertion.

Choose a generic oriented positive three-plane perpendicular to both lifts. The integral perpendicular lattice is exactly their span. By the [smooth metric period test](k3-pairs.md#1-a-minimal-projective-connection) this gives a smooth hyperkähler K3 with both projective connections reducible. In any induced complex structure the two plane lines of Chern classes $x,y$ are holomorphic of degree zero. For a nonzero class $z$ in their span the line $L_z$ has no holomorphic sections in either sign, by the degree-zero Bochner identity. Thus
$$
            h^1(L_z)=-2-z^2/2,\qquad
       h^1(L_x)=h^1(L_y)=1,\quad h^1(L_{x\pm y})=4\mp p .            \tag{2}
$$

## 2. The enhancement and a common branch

Use the real 32-space of [the pair construction](k3-pairs.md#2-holonomy-and-instanton-number). The two positive complex column weights give blocks of eight with local Chern entries
$$
                      X=(x+y)/2,\qquad Y=(x-y)/2 .
$$
These are formal entries, with no separate global half-line assumed. The two column generators in the semispin lattice have sixteen half entries with zero or eight sign reversals. The trace instanton number is $-4(X^2+Y^2)=24$. Since the two flux directions are independent the centralizer algebra is $\mathfrak u(8)\oplus\mathfrak u(8)$. The two traces have independent axion gaugings. We use the massless rigid model after their removal, with the flat leading scalar metric and the nonabelian moment maps. For the flux rank mechanism and displacement of triplets of metric moduli see [Louis, Schasny and Valandro, (4.39)–(4.46)](https://arxiv.org/pdf/1112.5106v2#page=20). This choice of rigid model is an assumption about the approximation.

The semisimple subgroup is $(SU(8)\times SU(8))/\langle(-I,-I)\rangle$. Indeed the simultaneous sign is killed by the semispin quotient, and no other nonscalar action on the real vector space can be trivial in the adjoint of the ambient group. The charged content from (2) is

| Representation | Internal class | Full hypers |
|---|---|---:|
| $(\mathbf 8,\mathbf 8)$ | $X+Y=x$ | 1 |
| $(\mathbf 8,\overline{\mathbf 8})$ | $X-Y=y$ | 1 |
| $(\bigwedge^2\mathbf 8,\mathbf 1)$ | $2X$ | $4-p$ |
| $(\mathbf 1,\bigwedge^2\mathbf 8)$ | $2Y$ | $4+p$ |

This follows by taking the exterior square of the complexified real vector space, pairing each line with its opposite. With 18 neutral hypers, $H-V=2\cdot64+8\cdot28+18-126=244$.

Take one complex scalar matrix in each bifundamental, denoted $S,T$, transforming by
$$
                 S\mapsto g S h^t,\qquad T\mapsto g T h^\dagger .
$$
The other complex members of the hypers and all exterior-square fields are set to zero. In this subspace the complex moment maps vanish. The real ones, in Hermitian conventions, are
$$
               (SS^\dagger+TT^\dagger)_0,\qquad
               (S^t\bar S-T^\dagger T)_0,                           \tag{3}
$$
where the subscript removes the trace. Thus $S=T=v I_8$, $v>0$, is a vacuum, with $g=h$ real, leaving the diagonal $\operatorname{PSO}(8)$. Its level is four. The vanishing fields have no linear source, since the remaining real moment maps are quadratic separately in them and the complex moment maps vanish.

**Internal realization of the direction.** At the reducible pair the harmonic off-axis modes of the two $SO(3)$ connections each form one quaternionic coordinate by (2). They are precisely the identity-matrix directions in the two bifundamentals. The column generators for the two roots act by the identity on the eightfold real multiplicity space and carry classes $x$ and $y$, respectively. Phases of the root bases may be fixed independently. Use equal real first components of the two coordinates. This direction is attainable with a simultaneous metric change. Here are details since the reducible connections at fixed metric are rigid modulo their nonlinear obstructions.

In Coulomb slices at the reducible pair use the ASD operator with the metric as a parameter. Its self-dual cokernel at fixed metric is the parallel axial line in each factor times the three parallel self-dual forms, by the [K3 Weitzenböck argument](split-photon.md#2-construction-of-the-bundle-and-deformations). The gauge-fixing equation is taken orthogonally to parallel zero-forms. The metric derivative on this six-dimensional cokernel is, up to nonzero normalizations, the derivative of the two self-dual projections of $x,y$. This follows by pairing the Abelian curvatures with the moving harmonic self-dual triple. Changes of the representing connection are exact in the axial pairing. Infinitesimal motions of a positive plane $P$ are all maps $P\to P^\perp$, so the resulting pair of triples is arbitrary by the nonsingular Gram matrix of $x,y$. Use a smooth local marked metric family in these period coordinates. Restrict to six such metric directions giving an isomorphism. Together with the connection variables perpendicular to the harmonic kernels the derivative is then invertible. The implicit function theorem gives actual ASD connections with the prescribed leading harmonic modes of size $t$ and metric correction $O(t^2)$.

Both factors are irreducible at small nonzero $t$. Otherwise along a sequence a unit parallel section would converge to an axial parallel generator, by smooth convergence and parallel transport. Dividing its parallel equation by $t$ and pairing with the initial harmonic space would force the bracket of that generator with the chosen first variation to project to zero. This bracket is itself harmonic and nonzero. Distinct residues now force full product holonomy as in [the pair classification](k3-pairs.md). This verifies a branch of internal gauge backgrounds. It does not assert that the two-derivative rigid spacetime equations are an exact compactification.

## 3. The charged plane and its partner

Write
$$
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 Y_0=\mathrm i\operatorname{diag}(1,-1),\qquad
 R(z)=\operatorname{Re}z\, I_2+\operatorname{Im}z\,J.
$$
Choose a real plane in each eight-space. Keep the gauge potentials $J a_1,J a_2$ there and set
$$
                 S=T=M=\operatorname{diag}(R(\zeta),s I_6),
                        \qquad s\in\mathbb R,\quad\zeta\in\mathbb C .
$$
Use equal Yang–Mills coefficients for the two factors and canonical scalar kinetic terms. Put $a_-=a_1-a_2$, $a_+=a_1+a_2$ and $F_i=da_i$. After constant rescaling the energy in this subspace is
$$
 E=\int\left[
   \kappa(|F_1|^2+|F_2|^2)+|(d+\mathrm i a_-)\zeta|^2+3|ds|^2+
                                 \lambda(|\zeta|^2-s^2)^2\right]    \tag{4}
$$
with fixed positive coefficients. This is an exact restriction of the equations. The real skew currents have entries only in the indicated plane, hence are multiples of $J$. Both left covariant operators coincide because the right potentials are real. The second moment map in (3) is zero. The first is scalar on each block and acts equally on $S,T$, preserving the ansatz. These arguments include the electric equations.

There is a crucial variation in the full field space. Replace $R(\zeta)$ by
$$
                      B=R(\zeta)+R(\eta)Y_0 .
$$
Since $Y_0 J=-JY_0$ and $Y_0^2=-I$, this obeys $B^\dagger B=BB^\dagger=(|\zeta|^2+|\eta|^2)I$. The new kinetic term is $|(d+\mathrm i a_+)\eta|^2$ without cross terms. The potential replaces $|\zeta|^2$ in (4) by $|\zeta|^2+|\eta|^2$. Indeed the squared trace norm of the first moment map is six times the squared difference of the two block norms squared, and the second is still zero. We use this replacement for a variation only, without assuming that its currents stay in the two plane circles.

## 4. Smooth data and the measured rotation

Start on the complement of two unit balls at distance $L$ in the three transverse dimensions. Prescribe periods $(1,0),(-1,0)$ for $(F_1,F_2)/(2\pi)$, zero scalar traces on the balls, and $|\zeta|,s\to v$ in the weak $L^6$ sense. Set $f=|\zeta|$. The broken field $a_-$ has unit period about the first ball. Minimize its energy together with the two scalars. For the free field choose $F_+=F_1+F_2$ equal to the difference of radial Coulomb fields each of strength $2\pi$. This has bounded energy and is stationary in the interior. The individual curvatures $(F_+\pm F_-)/2$ have precisely the prescribed integral periods. Here $F_-=F_1-F_2$. The metric split is orthogonal.

**Energy and regularity.** A weak minimizer of the broken and scalar terms exists by [the direct method](higgs-flux.md#3-attainment-with-fixed-cores), with an extra real scalar. Taking $|s|$ and then capping both magnitudes at $v$ can only decrease the terms, including the potential, since truncating two nonnegative squares to the same ceiling contracts their difference. In interior Coulomb gauges the [elliptic bootstrap](split-evolution.md#2-a-stationary-exterior) applies with bounded polynomial sources. Thus the fields are smooth there. The scalar equation and strict interior positivity are
$$
              \Delta s=\tfrac{2\lambda}3(s^2-f^2)s,\qquad s>0 .      \tag{5}
$$
Positivity follows from Harnack for a nonnegative solution with bounded zeroth order coefficient and the nonzero vacuum.

For clarity we detail the application of [the capacity law](higgs-energy.md) to (4), which has a neutral scalar. Set $u=(f^2+3s^2)^{1/2}$ and $w_\epsilon(u)=\sqrt{u^2+\epsilon^2}-\epsilon$. For fixed large $K$ set $\epsilon=K/\ell$, $\ell=\log L$, and $e=\mathcal E-|d w_\epsilon(u)|^2$. Then
$$
            E=\frac{8\pi v^2L}{\ell-\log\ell}+O(L/\ell^2),\qquad
                       \int e\le C L/\ell^2 .                       \tag{6}
$$
For the upper bound use $s=f$ with the [capsule profile](higgs-energy.md#2-trial-fields) outside the region of the broken curvature and zero amplitudes inside. The vacuum length for the scalar metric is $2v$. For the lower bound on $u>0$ use the unit pair $n=(\zeta,\sqrt3 s)/u$. The residual controls $u^2|Dn|^2$ and $\epsilon^2|du|^2/(u^2+\epsilon^2)$. Use the phase of $\zeta$ with a second cutoff in $|n_1|$ rising from zero to one between $1/8$ and $1/4$ as in [the sphere estimate](higgs-energy.md#3-detecting-low-values-on-a-sphere). On $|n_1|\le1/4$ one has $(f^2-s^2)^2\ge c u^4$, so the potential controls exactly the omitted part. The phase current differentiates to $F_-$ where defined. Thus on each interior sphere in the two radial families the area with $u\le C(\epsilon+e_r/\epsilon)$ is at least $c/k_r$, with $e_r=\int_{S_r}e$, $k_r=\int_{S_r}\kappa(|F_1|^2+|F_2|^2)$. Sections 4–5 of the capacity proof now apply verbatim to these scalar inequalities. The free Coulomb choice costs $O(1)$ and is already included in (6).

**Filling.** Use [the cutoff and annular primitive construction](split-evolution.md#3-opening-the-ends-to-free-evolution) inside radius $d=L/\ell^3$ about each end. Cut both scalars to zero together at excess cost $O(d)$, which decreases the potential. Make the curvatures radial on smaller annuli at cost $O(L/\ell^2)$ by (6). The first period is the full rotation in a real plane of one $SU(8)$, a contractible loop in that factor. In the plane $SU(2)$ use the ordinary smooth trivialization of the radially reduced unit connection. Explicitly the $K=0$ angular part of [the hedgehog (7)](split-monopole.md#4-two-smooth-cores) with its sign chosen in the local torus frames realizes the period, since $J$ has eigenvalues $\pm\mathrm i$. Change $K$ smoothly from zero to one toward the center on an annulus of scale $d$ and use the zero connection further in. Its energy is $O(1/d)$ by scaling. The second factor is trivial there. The scalars vanish throughout this last transition. This construction gives a smooth connection on the full space. It requires no independent core Higgs field. No claim of a protected monopole at either end is involved.

Use zero electric fields and scalar velocities. The global temporal-gauge evolution with the two spatial spectators suppressed is covered by the Yang–Mills–Higgs argument of [Eardley and Moncrief I](https://doi.org/10.1007/BF01976040) and [II](https://doi.org/10.1007/BF01976041), with compact group and a nonnegative invariant quartic potential. Localize to smooth compactly supported data by cutting off the potentials in a smooth frame and the scalars outside any chosen large ball, keeping zero momenta, then patch by causal uniqueness. To spell out the role of flat directions, in [Taujanskas (4.4)–(4.5) and Lemma 4.4](https://arxiv.org/pdf/1902.08519v1#page=6) the only new differentiated potential term is bounded by $C|X|^2|DX|$ for the full scalar vector $X$. This is the same cone integral as the term estimated on p. 12 there. The cone $L^4$ bound there follows from the tangential kinetic energy and the initial $L^2$ norm, without using a lower quartic bound. Nonnegativity suffices for the flux inequality. The initial cubic term in the differentiated data is smooth. Thus the local curvature and covariant gradient bounds and [the first-order continuation argument](split-evolution.md#3-opening-the-ends-to-free-evolution) also apply here.

**Measurement.** The region farther than $d+|t|$ from both centers agrees with the stationary exterior. Use the spheres about the first center with radii in $[L/4,L/3]$. As in [the single-loop proof](split-evolution.md#4-one-loop-and-the-open-sphere) use the deficit $((v-f)^2+3(v-s)^2)^{1/2}$ in place of $v-u$. Extended by its constant boundary value, its gradient has squared integral $O(L/\ell)$, so Sobolev and averaging give the same unit-sphere $H^1$ bound $O(\ell^{-1/2})$. The phase term $f^2|d\arg\zeta+a_-|^2$ and the curvature squares are controlled by the residual in (6). A regular deficit level between $\ell^{-1/4}$ and $2\ell^{-1/4}$ gives total boundary length $O(L/\ell^{21/4})$ and absolute phase-current integral $O(\ell^{-5/4})$. The level lies where $f>v/2$ for large $L$. As before, at least one small disk bounded by a component has odd winding, and its $F_-$ flux is an odd integer up to $o(1)$ in period units. The $F_+$ flux through it is $o(1)$ by the Coulomb bound. Hence each plane rotation tends to a half turn modulo one. The limiting simultaneous rotation is in the diagonal $SO(8)$ and is noncentral even after passage to $\operatorname{PSO}(8)$.

Two timelike arcs realize the same transport in the static region for $|t|\le L/6$. Choosing each of the four planes in turn gives exactly the Cartan tests $(-1)^{q_i}$ of [the root-lattice calculation](centerless.md#6-minimal-magnetic-tests). This use of a fixed Cartan frame does not assert gauge-invariant access to an isolated colored particle.

## 5. A negative direction on the stationary portion

Let $r$ denote distance from the first center and work in $L/5<r<2L/5$. The initial data here are still exactly the stationary minimizer of the restricted problem. The fluctuation $\eta$ of §3 is in the magnetic line of $a_+$, with quadratic energy
$$
 \mathcal Q(\eta)=\int |D_+\eta|^2+2\lambda(f^2-s^2)|\eta|^2
                   =\int |D_+\eta|^2-3\frac{\Delta s}s|\eta|^2 .    \tag{7}
$$
The second equality uses (5). In particular there is no unknown core potential in this calculation. Integrate by parts for compact support and use $6ab\le6a^2+\tfrac32 b^2$ to obtain
$$
          \mathcal Q(\eta)\le 7\int |D_+\eta|^2
                      -\tfrac32\int|\eta|^2|\nabla\log s|^2 .        \tag{8}
$$
The sign follows from $d(s^{-1})=-s^{-2}ds$. We will produce a test with
$$
           \frac{\mathcal Q(\eta)}{\|\eta\|_2^2}
                    \le -c\left(\frac{\ell\log\ell}{L}\right)^2 .    \tag{9}
$$

Choose finitely many smooth local frame sections $b_i$ of the $a_+$ line, cut off in their charts, with $\sum|b_i|^2=1$ and $\sum|D_+ b_i|^2\le C/L^2$ on the annulus. This is possible by rescaling to the unit annulus, where the specified Coulomb pair is fixed up to gauge, and taking a partition of squares. Write
$$
   \eta_i=\chi(r/L)(1-s/v)^3 b_i
$$
with $\chi$ smooth supported inside $(1/5,2/5)$ and one on $[1/4,1/3]$. With $s$ extended by zero in the original unit balls, the Sobolev inequality and (6) give
$$
       \sum_i\|\eta_i\|_2^2\le C\int |1-s/v|^6\le C L^3/\ell^3 ,
             \qquad
       \sum_i\int |D_+\eta_i|^2\le C L/\ell .                       \tag{10}
$$
The derivative bound follows from (6), $0<s\le v$ and the $O(L^{-1})$ derivatives of the cutoff and frames.

For the negative term take a function $H$ on $(0,v]$ with $H(v)=0$ and $H'(s)=-(1-s/v)^3/s$. Then $H(s)=\log(v/s)+O(1)$, with a bounded remainder on this entire interval. Summing the second integrals in (8) on the region where $\chi=1$ gives the Dirichlet integral of $H(s)$ there. This integral has a forced large lower bound.

On a set of radii of measure at least $c L$ in $[L/4,L/3]$, averaging (6) and (10) gives both
$$
                    e_r\le C/\ell^2,\qquad
             \int_{S_r}|1-s/v|^6\le C L^2/\ell^3 .
$$
On each such sphere the low-area test in §4 gives a set of area at least $c\ell^2$ where $s\le C/\ell$. Here $k_r\le e_r$. Also $s\ge v/2$ on at least half the sphere for large $L$. The difference of the averages of $H(s)$ on these two sets is at least $\log\ell-C$. The difference of the corresponding uniform probabilities has Green energy at most $C\ell$ on $S_r$. Indeed both densities are bounded by $C/\ell^2$, and the [spherical logarithm](split-circuits.md#22-keeping-the-angular-square) has negative part uniformly bounded. Each positive self integral is at most $C+\log(2r/\ell)/(2\pi)$ by the chord-disk bound. Green duality therefore implies
$$
                  \int_{S_r}|\nabla_S H(s)|^2
                        \ge c(\log\ell)^2/\ell .
$$
Integration over the retained radii makes the negative term in (8) dominate (10). In particular $\sum_i\mathcal Q(\eta_i)\le-c L(\log\ell)^2/\ell$. Comparing with the total squared norm proves (9) for at least one nonzero test. This calculation does not posit a radial vortex profile or continuity of the low sets as the sphere varies.

## 6. Linear growth before the ends can affect the test

Use temporal gauge for the full rigid model. Fix a test of §5 and take a displacement $u_0$ only in this scalar variation, with zero velocity. Normalize to unit $L^2$ norm in the kinetic metric. The linearized Gauss constraint holds because the background and initial variation have zero electric fields and scalar momenta. With the kinetic normalization the full spatial Hessian $\mathcal L$ satisfies
$$
                 (u_0,\mathcal L u_0)\le-\sigma_L^2,\qquad
                 \sigma_L=c\ell\log\ell/L .                          \tag{11}
$$
Changing between a second derivative and a quadratic coefficient affects only the fixed constant. We now evolve all components, allowing arbitrary mixing of the fluctuation with gauge and other scalar modes.

For an auxiliary time-independent operator extend the smooth background in a global frame by cutoff outside $L/8<r<L/2$, keeping the fields unchanged on $3L/20<r<9L/20$. Such a frame exists since the full bundle is trivial. Its static energy Hessian on the whole space is bounded below for each fixed $L$. In fact the derivative terms are sums of squares of linearized curvature and scalar gradient, with only zeroth order bounded terms from pairing with the background and differentiating the potential twice. Use the Friedrichs extension. The auxiliary background need not be a solution in the cutoff region.

For $0\le t\le L/100$ the solution of
$$
            \ddot u+\mathcal L u=0,\qquad u(0)=u_0,\quad\dot u(0)=0
$$
coincides on its entire support with the true linearization about the evolving pair. One way to verify the use of this operator without an elliptic gauge assumption is to evolve the true smooth linearized first-order system in temporal gauge. Its support grows at speed at most one, by the same Maxwell and gradient-divergence principal parts as in [the continuation argument](split-evolution.md#3-opening-the-ends-to-free-evolution). Its support stays inside the unchanged annulus, in the stationary region of the true solution. The smooth compactly supported displacement there satisfies the auxiliary second-order equation globally by extension by zero. It lies in the operator domain, so uniqueness by spectral resolution identifies it with the spectral solution. The true evolution preserves Gauss.

Let $\mu$ be the probability spectral measure of $u_0$ for $\mathcal L$. The squared velocity norm satisfies
$$
 \begin{split}
       \|\dot u(t)\|_2^2
        &\ge \int (-x)_+\,\sinh^2(t\sqrt{(-x)_+})\,d\mu(x)\\
        &\ge \sigma_L^2\sinh^2(t\sigma_L).                           \tag{12}
 \end{split}
$$
The first inequality keeps the negative spectrum only. The function $y\mapsto y\sinh^2(t\sqrt y)$ on $y\ge0$ is increasing and convex by its power series. Apply Jensen and (11) to obtain the second inequality. In temporal gauge this velocity consists of the electric field variation and the covariant scalar velocity variation. These transform homogeneously at linear order about a stationary zero-velocity background. A pure gauge variation has both equal to zero. Thus the growth in (12) cannot be attributed to the use of a gauge-dependent norm of potentials.

At $t=L/100$ the lower bound for the velocity norm exceeds $L^A$ for every fixed $A$ at sufficiently large $L$. This statement concerns the norm of the **linear** response for a sequence of backgrounds. It does not give an order-one nonlinear change of the holonomy, a decay rate or a bound on the lifetime of a quantum state.

## 7. Consequence for the search

At the classical level the same mechanism supplies a noncentral half turn and an instability of the restricted minimizer that carries it. The charge loop used on one side contracts in the enhanced group. There is no conserved $U(1)$ winding of the full theory requiring the fields to stay in (4). If a physical test accepts this family of prepared solutions, the four rotations detect every site with an odd coordinate. If physical admissibility requires more stability, the mere restriction to (4) cannot establish that stability. Other sources of the rotations remain possible. The smooth K3 spectrum and the four-dimensional orbifold spectrum also cannot be identified merely because they have the same connected gauge group.

The [checks](checks/k3_half.py) verify the two wall lattices, index counts, matrix moments, charges and negative-variation formulas. The analytic estimates, nonlinear fate of the mode and status in quantum gravity require further work.
