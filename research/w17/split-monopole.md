# Smooth magnetic sources at the K3 enhancement

**A construction in the rigid gauge model, 29 December 2026.** Let $q,b$ be the two primitive circles of [the six plus ten split](split-photon.md#1-the-parent-and-the-two-circle-generators). The loop $b$ by itself is noncontractible in the ten-dimensional gauge group. But the two loops
$$
     m_3=q+b=(1^6,0^{10}),\qquad m_5=q-b=(0^6,1^{10})              \tag{1}
$$
are contractible, and their surviving magnetic projections are $3/4$ and $5/4$. Thus either one suffices for the quarter reading modulo ordinary charge. Here we realize both by smooth monopoles in the enhanced six-dimensional gauge model. Each has three transverse dimensions and extends along two spatial directions.

There are three parts to the result.

* The enhanced K3 zero modes admit an explicit set of fields with gauge algebra $\mathfrak{sp}(1)\oplus\mathfrak{sp}(1)$, two adjoint scalars and a quaternionic bifundamental. Every solution of these reduced equations solves the full rigid gauge and scalar equations. The split and recombined directions also occur in the smooth K3 ASD problem.
* In the two-circle vacuum there are nonsingular finite-energy monopoles of both charges. They are local minima even against variations outside this reduction when a fixed hierarchy of scalar values holds. The argument uses an energy comparison in a neighborhood of the monopoles.
* A constant bifundamental value can break the relative circle with **unit** charge. The retained Abelian equations are the scalar and magnetic system used in [the fixed-source calculation](split-photon.md#4-the-fixed-source-confinement-problem), now with smooth parent sources available in the same larger theory.

The stability assertion is for the parent solitons. It does not assume a static isolated monopole after Higgsing. The rigid theory keeps the flat kinetic terms at enhancement and the moment map potential. Its solutions need not solve the full K3 field equations with massive modes, gravity or string corrections.

## 1. Fields at enhancement

Use the [projective doublet on a quartic K3](split-photon.md#2-construction-of-the-bundle-and-deformations) of instanton number three, repeated eight times. Regard the real 32-space locally as $\mathbb H^8$. The original doublet group acts on the right. Its connected commuting algebra is $\mathfrak g=\mathfrak{sp}(8)$ acting from the left. The central minus sign dies in the semispin group. Indeed a simultaneous half turn in the eight quaternion coordinates has sixteen half entries up to an even number of sign changes, in $D_{16}^+$. The connected group is $Sp(8)/\{\pm1\}$.

Write $\mathcal V=\operatorname{Herm}_8(\mathbb H)$ with the real trace inner product. The real skew endomorphisms of $\mathbb H^8$ decompose as
$$
                  \mathfrak g\ \oplus\ (\mathcal V\otimes\mathbf 3)
$$
under the right doublet, by multiplying a Hermitian left matrix by right multiplication by an imaginary quaternion. The summands have dimensions $136$ and $120\cdot3$, exhaust the algebra, and descend under the central sign. The trivial summand has no harmonic one-forms on K3. The adjoint bundle has quaternionic deformation dimension three by the [K3 index](k3-pairs.md#1-a-minimal-projective-connection). Thus there are three hypermultiplets with coefficients in $\mathcal V$, including their singlets. As a count, $3\cdot120-136+20=244$.

Choose a quaternionic orthonormal basis in that harmonic space. The rigid model uses fields $X_{p\alpha}\in\mathcal V$ with $p=1,2,3$ and $\alpha=0,1,2,3$, with gauge action by conjugation. Up to constant choices of normalization its three moment maps are
$$
                \mu_i=\sum_p\big([X_{p0},X_{pi}]+[X_{pj},X_{pk}]\big)
                        \quad ((i,j,k)\text{ cyclic}).
$$
This follows by pairing with a gauge generator and using the quaternionic complex structures on the four slots. Take the static energy per unit longitudinal area in flat units
$$
    E=\tfrac12\int_{\mathbb R^3}
             (|B_{\mathcal A}|^2+|D_{\mathcal A}X|^2)
                               +\int_{\mathbb R^3} V(X),             \tag{2}
$$
where $B_{\mathcal A}=*F_{\mathcal A}$, the gauge norm uses minus real trace, and $V$ is a positive multiple of the sum of the squared moment maps. Constant gauge and scalar normalizations can be absorbed by overall energy and field units. We keep the full nonabelian action on all slots.

## 2. Matrices for a consistent reduction

Use real Euclidean spaces $U=\mathbb R^3$ and $W=\operatorname{Sym}^2_0\mathbb R^3$ with the trace metric. We will use them as the two quaternionic multiplicity spaces of dimensions three and five after scalar extension. Set
$$
 S_p x=e_p\times x,\qquad T_p Z=S_pZ-ZS_p,\qquad R_p Z=Ze_p
$$
for $x\in U,\ Z\in W$. Here $S_p,T_p$ are skew, $R_p:W\to U$. Put
$$
       D_p=S_p S_3+S_3 S_p,\qquad
       E_p=-(T_p T_3+T_3 T_p)/3,\qquad
       D_p^0=\operatorname{diag}(D_p,E_p).
$$
In particular $D_p^0$ is real symmetric. The identities used below are
$$
\begin{gathered}
 \sum S_p^2=-2I,\quad\sum T_p^2=-6I,\quad
 \sum R_pR_p^*=\tfrac53 I,\quad\sum R_p^*R_p=I,\\
 \sum S_pR_p=\sum R_p T_p=0,\qquad
 \sum [S_p,D_p]=\sum [T_p,E_p]=0,\qquad
 \sum D_p R_p=\sum R_p E_p=-R_3 .                                 \tag{3}
\end{gathered}
$$
All sums are over $p$. These follow by substitution with $R_p^*x=(xe_p^t+e_px^t)/2-(x\cdot e_p)I/3$. The factor $-1/3$ in $E_p$ makes the two contractions in the last identity agree. The [exact checks](checks/split_monopole.py) also evaluate them in a rational basis.

Let $\mathfrak l=\mathfrak{sp}(1)_3\oplus\mathfrak{sp}(1)_5$ act by imaginary scalar matrices on the two blocks. For a fixed positive constant $H$ use the affine family
$$
\begin{split}
     X_{p1}&=H D_p^0,\qquad X_{p2}=X_{p3}=0,\\
     X_{p0}&=
         \begin{pmatrix}
           S_p\Phi_3/\sqrt2 & R_p u/\sqrt{10}\\
           R_p^* \bar u/\sqrt{10} & T_p\Phi_5/\sqrt6
         \end{pmatrix},\qquad
        \Phi_3,\Phi_5\in\operatorname{Im}\mathbb H,\quad u\in\mathbb H .
                                                                    \tag{4}
\end{split}
$$
Real skew matrices times imaginary quaternions are Hermitian. Write $D$ for the fixed array with $D_p^0$ in slot one only, $I(Z)$ for the linear array in slot zero and $Z=(\Phi_3,\Phi_5,u)$.

* All moment maps vanish by the second line of (3), for arbitrary $Z$. Thus the potential and its first derivative vanish.
* The stabilizer of $D$ is exactly the two scalar quaternion groups modulo their common sign. The real matrix commutant of the $D_p^0$ is the span of the two block identities. One proof is to complexify. In each spin $j=1,2$ the combinations of the anticommutators with the raising and lowering operators are opposite weighted shifts with consecutive factors proportional to $2m\pm1$, nonzero on every interior link. These shifts generate the full matrix algebra by taking extreme powers and obtaining matrix units. The irreducibles have different dimensions. Taking each quaternion coefficient separately gives the assertion. An exact rank check is included.
* The family is $\mathfrak l$-equivariant, with $u\mapsto g_3u g_5^{-1}$, and
  $$
                   |I(Z)|^2=3|\Phi_3|^2+5|\Phi_5|^2+|u|^2 ,
  $$
  by (3). The two scalar metrics on the imaginary quaternions are precisely their gauge metrics. Moreover for **any** $Z,Z'$,
  $$
                   \sum_p [I_p(Z),I_p(Z')]\in\mathfrak l .          \tag{5}
  $$
  The cross terms are zero by the contractions with $R_p$, while each diagonal term is a scalar matrix by the first line of (3).

Consequently (2) restricts at $\mathcal A=A\in\mathfrak l$ to two Yang–Mills fields with the two adjoints and the bifundamental, with just covariant kinetic terms. The reduction is exact at the equation level. The curvature and its covariant derivative stay in $\mathfrak l$, (5) puts the entire current there, $D$ is parallel, and the covariant wave or Laplace operator preserves the linear family. This verifies the normal equations as well as the reduced ones, including the time component of the current. Compare [Lepora, (11)–(14)](https://arxiv.org/pdf/hep-th/0106254v3#page=2) for the embedded-monopole criteria.

## 3. The two circles and a unit Higgs field

Take
$$
         \Phi_j=v_j\mathbf i/2,\quad v_j>0,\qquad u=0
                     \quad (j=3,5).
$$
By the stabilizer calculation the remaining continuous group is the product of the two complex unit circles modulo the simultaneous sign. Each scalar quaternion circle rotates $2j$ complex coordinates with equal sign, using left $\mathbf i$ as complex structure. The two periods $m_j$ in (1) generate the lattice in the simply connected covering group $Sp(8)$. The quotient adds their half sum, giving precisely $\mathbb Z q+\mathbb Z b$. The kernel of the map on fundamental groups to the enhanced group is $\mathbb Zm_3+\mathbb Zm_5$. These are genuine magnetic sectors of the two-circle orbit, by the homotopy sequence of the stabilizer.

Write $u=\zeta+\chi\mathbf j$ for complex $\zeta,\chi$ in the $\mathbf i$-plane. They have charges $(Q,B)=(0,1),(1,0)$ respectively. A nonzero constant $\zeta$ alone breaks the relative circle. More generally keep the adjoints fixed and retain only the Cartan potentials $\mathbf i(A_Q\pm A_B)/2$ and $\zeta$, with $\chi=0$. This is again an exact reduction. The current from $u$ is in the two Cartan directions and all adjoints are parallel. The magnetic and scalar energy density in these units becomes
$$
 \tfrac12\left(2|F_Q-F_B/4|^2+\tfrac{15}8|F_B|^2+
                        |(d+\mathbf i A_B)\zeta|^2\right).           \tag{6}
$$
The free photon periods of the two sources are respectively $1-1/4$ and $1+1/4$ in units of $2\pi$. The normalization of the real scalar kinetic term in (6) corresponds to a complex field of magnitude $|\zeta|/\sqrt2$ with unit kinetic coefficient.

## 4. Two smooth cores

In either block $j$, write $T(x)$ for half the imaginary quaternion with coordinates $x$, using an oriented orthonormal basis with the third axis $\mathbf i$. Then $[T(x),T(y)]=T(x\times y)$. For $r=|x|$, $n=x/r$, use the [Prasad–Sommerfield profiles](https://doi.org/10.1103/PhysRevLett.35.760)
$$
 \begin{split}
     A_j&=(K-1)T(n\times dn),& \Phi_j&=-fT(n),\\
     K&=v_jr/\sinh(v_j r),& f&=v_j\coth(v_jr)-1/r .
 \end{split}                                                        \tag{7}
$$
Set $u=0$, keep the other block in its constant vacuum and insert (4). The origin is regular since $(K-1)/r^2$ and $f/r$ are smooth even functions. In an orthonormal spatial frame the radial and tangential magnetic components are $(K^2-1)T(n)/r^2$ and $K'T(e)/r$ for a unit tangent direction $e$. Since $K'=-fK$ and $r^2 f'=1-K^2$, these give $B_j=D_{A_j}\Phi_j$. At infinity, in local frames with $-T(n)$ brought to $\mathbf i/2$, the limiting curvature integrates to $4\pi\mathbf i/2$ on the block. This is $m_j$. Reversing the adjoint sign in (7) reverses the reading in the corresponding vacuum frames.

Complete the magnetic and adjoint squares in the reduction of §2. The boundary term is $\int_{S^2_\infty}\langle\Phi_j,F_j\rangle=\pi j v_j$ by the Bianchi identity and $|T(n)|^2=j/4$. Every smooth compactly supported reduced variation preserves the boundary term, and the other block and bifundamental energies are nonnegative. Thus (7) is an energy minimum in this class, with finite tension $\pi jv_j$. This is a Bogomolny square completion for (2). We make no supersymmetry assertion about the soliton.

## 5. Local stability in the full rigid model

For fixed $v_3,v_5>0$ the parent solutions are local energy minima of (2) for all sufficiently large $H$. The neighborhood can be chosen using compactly supported perturbations small in $H^s(\mathbb R^3)$ with integer $s\ge4$ in the smooth frames of (7). There is no assertion of strictness. Translations, gauge transformations and the flat scalar directions require care in any stronger stability claim.

Here is the comparison. Use the orthogonal splitting $\mathfrak g=\mathfrak l\oplus\mathfrak p$. Write $U\cdot X$ for the infinitesimal action. Since $\mathfrak l$ is the stabilizer there is a $c>0$ with $|U\cdot D|\ge c|U|$ on $\mathfrak p$. Fix the slot-one component pointwise in the affine slice perpendicular to $\mathfrak g\cdot D$ at $HD$. The implicit function theorem with a gauge parameter in $\mathfrak p$ gives a smooth choice near that value, equal to the identity off the perturbation. This operation ignores the other slots. Decompose the result as
$$
  \mathcal A=A+P,\quad A\in\mathfrak l,\quad P\in\mathfrak p,\qquad
  X=HD+I(Z)+Y,\quad Y\perp(\operatorname{im} I+\mathfrak g\cdot D).
$$
The two indicated subspaces are orthogonal and $\mathfrak l$-invariant. Assume a common bound $M$ on
$$
       \|F_A\|_\infty,\quad \|I(Z)\|_\infty,\quad
       \|Y\|_\infty,\quad \|D_A I(Z)\|_3 .
$$
One can take $M$ independent of $H$ for the unperturbed solutions, since their covariant gradients decay as $O(r^{-2})$ and their slot-one values are parallel. Increasing $M$ once, these bounds hold in a sufficiently small neighborhood for each fixed $H$ by Sobolev embedding and the smooth slice map. The connection transformation costs one derivative. The bounds need no restriction on the diameter of the perturbation.

The curvature difference in the magnetic energy is bounded below by $-CM\|P\|_2^2$, since $D_A P$ is in $\mathfrak p$ and only the quadratic term can pair with $F_A$. For the scalar term write
$$
 D_{\mathcal A}X=D_A I(Z)+D_A Y+H P\cdot D+P\cdot I(Z)+P\cdot Y .
$$
The first term is orthogonal to the next three, using (5) for the fourth. The second and third are orthogonal. Squaring the sum of terms two through five therefore retains at least half the squares of terms two and three, at cost $CM^2|P|^2$. The remaining integrated cross term has absolute value bounded by
$$
       C\|D_A I(Z)\|_3\|P\|_2\|Y\|_6
                    \le CM\|P\|_2\|D_A Y\|_2
$$
by the scalar Sobolev inequality applied to $|Y|$ and the metric connection inequality. Absorb part into the gradient term. Since $V\ge0$ with equality on the reduction, for sufficiently large $H$ we obtain
$$
       E(\mathcal A,X)\ge E(A,HD+I(Z))
                 +c_1\|D_A Y\|_2^2+c_2 H^2\|P\|_2^2                \tag{8}
$$
for positive constants $c_1,c_2$. Section 4 now proves the claim. Extra spatial gradients and electric energy are also nonnegative for localized perturbations of the extended solution, by applying the comparison on transverse slices.

The hierarchy concerns ratios. Under $(\mathcal A(x),X(x))\mapsto(\lambda\mathcal A(\lambda x),\lambda X(\lambda x))$ all three vacuum scales shrink together, and (2) scales by $\lambda$. Thus the construction can use arbitrarily small scalar values. Equation (8) uses a global $L^3$ bound. It does not yield a uniform stability theorem for arbitrarily long tubes after Higgsing.

## 6. Matching the K3 directions

We verify that the two constant configurations of §3 describe genuine directions of a **common** ASD family, including recombination arbitrarily close to each fixed small split point. This is a statement about internal connections. There is no consistent truncation of the entire higher-dimensional dynamics asserted here.

Work inside $\mathfrak{su}(16)$ with complex structure left $\mathbf i$. The harmonic space at the repeated doublet is the three quaternionic coordinates with complex Hermitian multiplicity matrices. This follows either from [the doublet decomposition](split-photon.md#2-construction-of-the-bundle-and-deformations) or by restricting the right-multiplication construction of §1. Its parallel algebra is $\mathfrak h=\mathfrak{su}(8)$. Let $x_0$ be the harmonic array (4) with the split values of §3. Let $w=I(0,0,1)$, so $x_0+t w$ is the desired leading family for real $t$. The stabilizer in $\mathfrak h$ at $x_0$ is the line $\mathfrak a$ generated by $\ell=\mathbf i\operatorname{diag}(5I_3,-3I_5)$. Moreover $w$ is perpendicular to the gauge orbit through $x_0$ by (5), since the contracted commutator with the diagonal part is off-diagonal and belongs to $\mathfrak l$, hence vanishes. It belongs to $\ker d\mu_{x_0}$ by (3). We use the following two successive implicit function arguments.

1. Let $A_0$ denote the repeated connection. In a Coulomb slice at $A_0$ solve the orthogonal ASD equation with harmonic term $\tau x$, as in [the local ASD test](split-photon.md#2-construction-of-the-bundle-and-deformations). After division by $\tau^2$ the residual is a smooth equivariant map $f(\tau,x)=\mu(x)+O(\tau)$ in $\mathfrak h^3$. Set $x=x_0+t z+m$, where $z$ is in the off-diagonal part of $\ker d\mu_{x_0}$ and $m$ in the image of the adjoint of $d\mu_{x_0}$. Solve the $(\mathfrak a^\perp)^3$ part uniquely for $m=m(\tau,t,z)$ near $(0,0,w)$. The derivative is an isomorphism by the three orthogonal complex-structure translates of $[\mathfrak h,x_0]$. At $t=0$ the solution is block diagonal by the stabilizer circle. The central residual there vanishes as well. Its pairing with a parallel self-dual form times $\ell$ kills the linear differential by integration by parts and the bracket by block trace. The residual in $\mathfrak a^3$ is even in $t$ by a circle element acting by $-1$ on the off-diagonal part. It therefore divides smoothly by $t^2$.
2. At $\tau=t=0$ this final quotient is $\mu_{\mathfrak a}(z)$ because $m(0,0,z)=\partial_t m(0,0,z)=0$ and $d\mu_{x_0}$ has no central component. Its zero at $z=w$ is regular. Indeed the horizontal space perpendicular to the orbit in $\ker d\mu_{x_0}$ is quaternionic, being perpendicular to the orbit and all three of its complex-structure translates. It is circle invariant. The three off-diagonal vectors $I_i[\ell,w]$ in this space give an invertible derivative, by their orthogonality and $[\ell,w]\ne0$. Here $I_i$ denote the complex structures on the harmonic space. Solve on the affine three-plane through $w$ with these directions. At $\tau=0$ we have $z=w,\ m=0$ for all small $t$, by (3) and uniqueness.

This gives a smooth family of ASD connections
$$
             A(\tau,t)=A_0+\tau(x_0+t w)+O(\tau^2)                  \tag{9}
$$
with differentiable remainders. At $t=0$ it lies in the two traceless blocks. A central one-form in a block diagonal solution in this slice is co-closed with vanishing self-dual differential, hence zero on K3.

For completeness we check holonomy. At $t=0$ apply the limiting parallel-projector argument of [the split construction](split-photon.md#2-construction-of-the-bundle-and-deformations) to each block. The six harmonic vectors in slots zero and one are linearly independent. Consequently the limiting algebra contains the original $\mathfrak{su}(2)$ with all coefficients $1,D_p,\mathbf i S_p$ in the first block, and $1,E_p,\mathbf i T_p$ in the second. Each generates the full traceless algebra. The [bracket check](checks/split_monopole.py) gives ranks $35,99$ by reducing complexified generators at $\mathbf i=10$ modulo 101 in a rational basis. Nonzero scaling of the individual generators does not matter. These are lower bounds in characteristic zero by lifting a nonzero minor. The same check gives rank 255 for a specialization with both blocks joined, though this last rank alone would only give a generic test. The nonisomorphic full simple factors force the product at $t=0$ for sufficiently small nonzero $\tau$.

Fix such a $\tau$ and put $A_*=A(\tau,0)$. The off-diagonal derivative $a=\partial_t A(\tau,0)$ is $\tau w+O(\tau^2)$ and has no diagonal component by the sign symmetry. It is **not** $d_{A_*}$-exact for all sufficiently small nonzero $\tau$. Otherwise, along a sequence write $a=d_{A_*}\xi$ with $\xi$ off-diagonal. Split $\xi=\xi_0+\xi_\perp$ using the $A_0$-parallel subspace. The Poincaré inequality gives $\|\xi_\perp\|_2\le C|\tau|(1+|\xi_0|)$ after absorption. Projecting onto the original harmonic space and dividing by $\tau$ gives
$$
                  [x_0,\xi_0]=w+O(|\tau|(1+|\xi_0|)).
$$
The bracket is injective on the off-diagonal parallel space, so $\xi_0$ stays bounded. The limit contradicts horizontality of $w$.

Now if proper holonomy occurred along nonzero $t\to0$, limiting parallel holonomy projectors $P_t\to P$ would again contain the split product in their limiting image. They must omit the whole off-diagonal space in the limit, by irreducibility under this product and generation of the remaining diagonal direction by brackets. In particular $b\mapsto[\operatorname{ad} b,P]$ is a parallel injection there, since its kernel would commute with the split product. It has a parallel left inverse on the full endomorphism bundle by orthogonal projection. But
$$
              d_{A_*}((P_t-P)/t)\ \longrightarrow\
                                 -[\operatorname{ad} a,P].
$$
The covariant differential on sections on a compact base has closed range by the same Poincaré estimate perpendicular to its kernel. Applying the parallel left inverse would make $a$ exact, a contradiction. Thus for every sufficiently small nonzero $\tau$, all sufficiently small nonzero $t$ give full traceless holonomy, with the single photon of [the recombined model](split-photon.md).

## 7. What is left

The quarter residues require neither a singular magnetic field nor a nonzero sphere obstruction in the parent construction. This removes one classical source issue for the split test. The remaining problem already in (2) is to join smooth sources through the broken phase and identify a long-lived exterior reading. In that phase $m_3,m_5$ are no longer separate conserved asymptotic magnetic charges. The fixed-source bound in [the Abelian model](split-photon.md#4-the-fixed-source-confinement-problem) alone cannot prevent the full nonabelian cores from moving or disappearing.

If either residue is physically realized and the stated tree spectral-flow test applies, the inclusion follows at that level as in [the conditional implication](split-photon.md#6-conditional-implication-and-open-tests). A common interacting vacuum with the required magnetic and one-particle properties, as well as the general W17 claim, remains open.
