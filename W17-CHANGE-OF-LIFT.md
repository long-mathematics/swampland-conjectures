# W17 · Replacing the seven-plane monopole by a change of lift on the wall

27 December 2026 · [Earlier contact calculation](W17-TRANSFER-ENERGY.md) · [Wall fields](W17-WALL-CAPACITY.md) · [Stationary cones](W17-WALL-CONE.md) · [Audit](W17-CHANGE-AUDIT.md)

**Question.** Can the seven-plane return to its pole vacuum after contact while retaining the Wilson character? There is a local bundle operation that does exactly this on the complement of a wall defect. The price is a definite change in the lift seen by the localized fields. We construct outgoing configurations and give independent restrictions on the history connecting them to the incoming charge.

Three different tests enter. There is an obstruction on a closed transverse sphere. There is an energy cost for the outgoing field on the ten-dimensional wall. There is a further action cost for changing the seven-plane bundle in time. Satisfying any one of these tests does not imply the others.

## 1. The relative class

Use the six-dimensional Reece–Rudelius (RR) model and the candidate [Wilson-wall group](W17-BOUNDARY-WARD.md). At one occupied site write
$K_9=SU(9)/\mu_3$, $K_7=PSU(3)$ and

$$
 L=\frac{SU(9)\times SU(3)_7}{\langle(\omega I_9,\omega I_3)\rangle},
 \qquad \omega=e^{2\pi i/3}.
$$

The map $L\to K_9\times K_7$ has central kernel $\mu_3$. If the colour block is included, a joint lift to the group of the tensor-branch calculation requires the colour obstruction to be the negative of the nine-block one as well. We work with the necessary flavour condition, using a flat lift of all three blocks for the outgoing example. We do not assume an independent symmetry implementing the ALE rotation on these fields.

Let $\Sigma$ be an oriented sphere obtained by exterior framing of the transverse plane. Let $k_i\in\mathbb Z/3$ be the obstruction to lifting each projected bundle on $\Sigma$ to its simply connected cover. A lift of the pair to $L$ exists precisely when $k_9=k_7$. In fact lift their transition functions on contractible overlaps. The triple products define the two centre cocycles. Their difference is the obstruction, since equal central factors are divided out in $L$. When the difference vanishes one can modify one set of lifts by a central cochain to make the products equal.

Suppose the projected bundles extend topologically over $\Sigma$, with specified disk extensions, and a joint lift is given off marked points $p_j$. Compare it with the disk lift around each point. The mismatch is a flat $\mu_3$ bundle on the circle, of class $d_j$. Orient the circles using the disk clutching convention for $k_i$. Then

$$
 k_9-k_7=\sum_j d_j .
 \tag{1}
$$

This is the relative obstruction sequence. In explicit frames the two projected clutching loops have lifts starting at the identity, with endpoints central. Their ratio is $\omega^{d_j}$. Changes of the exterior lift have total boundary class zero. In particular with one point the difference is forced. A change of the chosen disk extension can change the bookkeeping, which is why the microscopic extension has to be specified.

Take an interval with the [principal pole](W17-BOUNDARY.md) at one end and this wall at the other. If the seven-plane bundle extends up to the wall in its own frame, the bottom reduction is trivial and there is no lateral flux, then $k_7=\sum_a q_a$, the oriented sum of interior monopole classes. This follows by deleting the link balls and evaluating the obstruction on the oriented boundary. Consequently

$$
 \boxed{\qquad k_9=\sum_a q_a+\sum_j d_j .\qquad}
 \tag{2}
$$

A puncture carrying a winding between the seven-plane bulk and its own trace as in [the previous contact calculation](W17-TRANSFER-ENERGY.md) must also be counted on the right if present. In (2) the bulk and its own trace agree. The new puncture concerns the lift **between two gauge groups on the wall**.

At a unit site, the incoming arrangement is $(k_9,k_7,d)=(1,1,0)$ up to sign. A source-free slab with the same exterior character requires $(1,0,1)$. A smooth joint bundle with a source-free slab therefore fails. Even a smooth filling of the Higgs target cannot by itself change this condition on bundles.

## 2. What an outgoing lift looks like

Let $m=e_3+e_6$ in the first $E_8$ in the basis of [the site calculation](W17-DEFECT.md). With $S_0=(1,-1,0^6)$ and $S_1=(0,0,1,1,2,0,0,0)$, the local class is $m\cdot(S_0+iS_1)=i\bmod3$. There are three sites of each sign and three zero sites. We use the local choice of generator for the identification with $\mu_3$, so that opposite columns give opposite signs. The $K_9$ image of the loop $\exp(i m\theta)$ is closed, and its $SU(9)$ lift ends at a nonidentity scalar of order three. The embedding into $E_8$ has index one on the regular $A_8$ roots.

Prescribe the following data on the wall.

* Use the compactified $E_8$ clutching by $m$ at the exterior. For $r>0$ the restriction of the connection to the fixed plane at each occupied site is $m\,d\theta$ in the interior frame. It is zero in the exterior frame, which extends as a projective frame across the punctured plane.
* Use the empty seven-plane magnetic configuration, with the original vacuum scalar and pole fields. Its projective bundle is trivial.
* Use the flat joint lift in the exterior frame on the entire punctured site. Then even the localized charged fields can be in their vacuum there. The lift differs from the one obtained using the interior disk frames by just $d=k_9$. For a field on which the kernel acts by $\omega^j$ the transition defect is measured by $\omega^{jd}$. In particular the two lifts have different transport for the [transverse fundamentals](W17-BOUNDARY.md).

Thus the outgoing projected trace is flat off the puncture and its prescribed lift relative to the microscopic disk is nontrivial. The meridian seen in the exterior joint frame has trivial transport. One must specify the **comparison of frames** to diagnose the charge. Dropping the comparison would also erase the distinction from an ordinary vacuum. The radial free-hyper calculation for a smooth flux disk with an uncompensated centre [uses different boundary data](W17-PAULI-RESPONSE.md). It cannot set the tension of this insertion.

There are explicit smooth-off-the-point connections with these properties. The [wall construction](W17-WALL-CAPACITY.md) has zero gauge Pontryagin form, finite curvature costs and zero infimum in several functionals. The [Hermitian Yang–Mills example](W17-WALL-CONE.md) solves the source-free gauge equation locally but has a compulsory singular Bianchi field. The singularity in either case concerns the wall with **six** real normal dimensions. No relative twist between the seven-plane and its own magnetic trace has been retained. This explains how the previous three-dimensional magnetic bound is avoided in the outgoing configuration.

## 3. What the Bianchi identity retains

The following statements use Borel equivariant characteristic classes for the fixed finite group, with vacuum data subtracted. The larger group including the lattice translations is encoded by the flat bundle on the torus. Let $\chi_m(g)=m\cdot\rho(g)\bmod1$ for the flat holonomy $\rho$. On the compactification the change of the basic $E_8$ class is

$$
 a(P_m)-a(P_0)=[\Sigma]\smile\beta\chi_m.
 \tag{3}
$$

Indeed the torus polynomial is half the lattice square and only the cross term survives. The local restrictions of $\beta\chi_m$ are the multiples $i y$ of the generator of $H^2(B\mu_3;\mathbb Z)$. The clutching proof works directly in equivariant cohomology. Compare [the original obstruction](W17-FLUX-TUBES.md).

Removing finitely many isolated fixed points in the **six** normal dimensions induces an isomorphism in degree four. Equivariant excision and the oriented Thom isomorphism give relative groups $\bigoplus H_G^{k-6}(\mathrm{pt};\mathbb Z)$, zero for $k=4,5$. Thus even excising the new punctures leaves (3) nonzero. A compact Bianchi trivialization requires a compensating class or a different boundary prescription. In particular a local change of lift on the sites alone cannot be the entire substitute for the wrapped magnetic source on this closed test.

There is a complementary check on the **open** transverse plane. On the regular complement the Cartan example is globally an addition $m a$ to the vacuum, with $a=h\,d\theta$ a smooth ordinary one-form there. The connection path $A_0+\tau m a$ has curvature along the base $\tau m\,da$. The differential characteristic-class homotopy formula gives a transgression proportional to $a\wedge da$, which vanishes identically. Equivalently the degree-four curvature on the product with the path interval vanishes since both $da$ and $d\tau\wedge a$ contain $d\theta$. In particular the differential class over the path is flat, hence belongs to ordinary equivariant degree-three cohomology with $\mathbb R/\mathbb Z$ coefficients, whose two endpoint restriction maps agree. This calculation is valid on the axis away from the punctures by smooth extension. Thus the **absolute differential gauge class**, including its flat part, is exactly unchanged on this open complement. We use the finite-group differential Borel prescription, for which see [Redden](https://arxiv.org/abs/1602.06921). This argument uses a globally specified path on the same bundle. Vanishing of a real four-form in isolation would not prove the assertion.

The path changes the exterior framing at intermediate $\tau$. Its difference from a fixed vacuum trivialization at infinity is measured topologically by the clutching transgression $[d\theta/(2\pi)]\smile\beta\chi_m$ on the equatorial overlap, modulo the classes from the two disks. Its Mayer–Vietoris boundary is (3). This reconciles the zero absolute change with the nonzero framed change. Choosing the exterior lift and a relative heterotic tensor trivialization consistently remains part of the microscopic state problem.

## 4. A charge-changing event on the wall

Give the wall a Euclidean time $\tau$. Suppose the $K_7$ bundle on $\Sigma\times[-1,1]$ is regular except at isolated events and the exterior framing is kept. Then

$$
 k_7(1)-k_7(-1)=\sum_e q_e^{\mathrm{wall}}
 \tag{4}
$$

with $q_e^{\mathrm{wall}}$ evaluated on small two-spheres in the **three wall coordinates** $(x_1,x_2,\tau)$. This is Stokes for the lifting obstruction, as in §1. In particular changing from the incoming to the outgoing data requires an event of nonzero class. The outgoing $d$ cannot remove this conclusion if the seven-plane trace itself is regular after the event. A persistently excised line for that trace or charge leakage at infinity is different.

The topology is consistent on the complement of the proposed history. For example let the interior source curve hit the upper wall once, transversely. In a product collar it can be represented as a straight ray normal to the wall in four-dimensional spacetime, with a transverse sphere carrying the $K_7$ monopole. Pull the monopole back by angular projection in the three transverse coordinates in this local description. On the wall the event then has unit flux up to orientation. Globally on the punctured three-dimensional wall history choose the seven-block bundle with the specified incoming and outgoing classes and event class satisfying (4). Such classes classify $K_7$ bundles there by obstruction theory, since $\pi_1 K_7=\mathbb Z/3$ and $\pi_2 K_7=0$. Equivalently the long exact sequence for removing a ball gives the event class equal to the difference of end classes. For the joint lift remove also the outgoing ray $\{p\}\times[0,1]$. The remaining wall history retracts to its incoming slice by pushing time down, so equality of the two classes there suffices for a joint lift throughout the complement. This gives the mismatch on the final slice. This argument specifies allowed bundles and does not assert regularity of a solution interpolating them.

### Sharp local action bound

Use fundamental trace and orthonormal components. For a nontrivial event put $P=\operatorname{diag}(2,-1,-1)/3$ up to Weyl symmetry and sign, $\mathcal D=2\pi\|P\|$. Every centered link of radius $b$ has

$$
 \int_{S_b^2}|F_7|\,dS\ \ge\ \mathcal D .
$$

To prove this, lift on the two hemispheres. Their equatorial holonomies, compared with the same orientation, differ by the centre up to conjugacy. The distance of this centre from the identity in $SU(3)$ is $\mathcal D$ by the shortest traceless logarithm. Each lifted holonomy is bounded in distance by the curvature integral on its disk. Apply the triangle inequality and sum. This uses the [holonomy estimate](https://arxiv.org/abs/1905.01869) and imposes no Abelian ansatz.

For $p\ge1$ Hölder and radial integration give the sharp lower bound

$$
 \boxed{\quad
 \int_{\epsilon<b<R}|F_7|^p\,d^3x
 \ \ge\ \mathcal D^p(4\pi)^{1-p}\int_\epsilon^R b^{2-2p}\,db .
 \quad}
 \tag{5}
$$

The spherical curvature $F_7=(P/2)\sin\vartheta\,d\vartheta\wedge d\phi$ is the Dirac connection on the projective bundle and gives equality. In particular at $p=2$ the integral is at least
$\pi\|P\|^2(1/\epsilon-1/R)$. The event has infinite local action for every positive coercive power $p\ge3/2$, including the logarithmic endpoint. The threshold differs from the static power two in the [slab problem](W17-TRANSFER-ENERGY.md). Here one studies a spacetime point on the wall and has made no source subtraction. If the action has a positive lower bound by the indicated curvature integral up to a bounded error, other dynamical fields cannot repair it. The claim does not assume such a lower bound for an unknown quantum effective action.

The same estimate applies to a real-time history for the **positive** sum of electric and magnetic costs integrated in time, using the Euclidean norm of the components in the specified coordinates. Uniformly bounded positive quadratic energy on a finite time interval would contradict (5). No bound on a signed Lorentzian action is inferred.

For six disjoint unit events the local bounds add regardless of sign. The finite-action obstruction can be evaded if the wall trace ceases to be an ordinary projective gauge connection on the linking spheres, if the action changes at small distances, or if the transition is carried away through a different boundary. A calculation of the relative weight of two static states does not supply an action for such a process.

## 5. Consequence for W17

The construction isolates a possible wall defect with a testable relative charge. A compact source-free joint bundle is excluded. A local outgoing field can exist with finite bare gauge cost, a singular change of lift, and the same six relative characters. Neither a finite action for reaching it nor a normalized finite tension for the microscopic defect follows. In particular the event bound uses an explicit coercivity assumption and does not establish confinement in string theory. The stronger dynamical question supplements the lattice proposal of [Reece and Rudelius](https://doi.org/10.1007/JHEP11(2026)222).

AI-generated research note. Internal checks only.
