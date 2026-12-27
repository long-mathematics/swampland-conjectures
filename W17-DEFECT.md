# W17 · The six seven-plane intersections of the RR fibre pair

26 December 2026 · [Paper II](papers/heterotic-fivebranes.tex) · [Tensor transport](W17-TRANSPORT.md) · [Transfer theorem](W17-TRANSFER.md) · [Checks](check_w17_defect.py)

**Where the argument lands.** A unit D4 endpoint has a unit magnetic weight and a single charged index line. In the split Cartan model with matched scalar boundary conditions its entire position-dependent classical self-energy cancels. Exactly one wall receives magnetic flux. The unbroken-wall problem in the literature prevents identifying this model with a derived microscopic boundary theory. In particular a torsion phase of the index line and an unpaired response of the boundary fields are different issues.

## 1. Select the correct planes

Use $T_i=\mathbb C/L_i\mathbb Z[\omega]$ with $\omega=\exp(2\pi i/3)$, rotation weights $(1,-1)$, and wall coordinate $0\le s\le H$. The trivial wall two is at zero. Wall one at $H$ has numerators in its first $E_8$
$$
 S_0=(1,-1,0^6),\qquad S_1=(0,0,1,1,2,0,0,0).
$$
Consider the RR Wilson generator with $m\cdot S_0=0\bmod3$, $m\cdot S_1=1\bmod3$. An example is $m=e_3+e_6$. The two occupied columns have $i=\pm1$ with three sites per column. The anti-generator reverses the signs. This choice does not address the entire marked-moduli magnetic group.

The unbroken local roots are $r\cdot(S_0+i S_1)=0\bmod3$. There are 126 at zero and 72 at each occupied column. In the latter case they span rank eight with scalar second moment $18 I_8$. The simply laced root system therefore has Coxeter number 9 on every component, giving $A_8$. Its lattice has index three in $E_8$ by determinants. The local connected subgroup in $E_8$ is $SU(9)/\mathbb Z_3$ (the root lattice is also the coroot lattice). This is local information before intersecting different centralizers. A lattice vector $m$ has class $m\cdot(S_0+iS_1)\bmod3$ in that quotient of cocharacter lattices, since the functional is surjective and kills the index-three sublattice.

At each occupied column the shifted shells of squared length $8/9,14/9$ have 9 and 36 elements. The latter are exactly the negatives of sums of two distinct weights of the former. The charge phase on either shell is $\omega^{i m\cdot S_1}$ for the chosen twist residue. The doubled-coordinate enumeration also finds **90** roots with nonzero Wilson residue and zero twist residue. For comparison see the unprojected local shift types in [the heterotic spectrum table, Table 2](https://abhirammk.github.io/papers/k3t2z3.pdf). The $SU(9)\times E_8$ and $SU(9)\times E_6\times SU(3)$ entries differ. Transplanting the second example's bifundamental to the first would change the centre test.

## 2. Local endpoint and tensor source

The local M5 is on $\mathbb R^{3,1}$ times a coordinate line in $\mathbb C^2/G$. The ALE circle acts by opposite phases on the two coordinates (one can conjugate a coordinate to change conventions). Reduction gives a D4 on a ray ending on three D6s. This is the localized construction in [Hashimoto, §2](https://arxiv.org/abs/hep-th/9812159). The circle is local to a singularity. There is no assumed circle reduction of the compact torus quotient.

On the D6 the link of the endpoint in $(x_4,x_5,s)$ is $S^2$. A single endpoint on one colour has magnetic weight $(1,0,0)$ up to permutation and sign. The traceless part
$$
 P=(2,-1,-1)/3
$$
has norm squared $2/3$, pairs with the simple roots as $(1,0)$, and exponentiates to $\omega^{-1}I_3$. Reversing the endpoint gives the inverse. Thus a projective order-three class is necessary after discarding the trace. A standalone simply connected $SU(3)$ bundle would not admit this cocharacter. The same discriminant weight follows by intersecting the proper transform of the coordinate line with an end of the $A_2$ exceptional chain and solving $C_{A_2}u=(1,0)^t$. No one of these local tests fixes the global form of the dynamical gauge group.

### Which anomaly does the endpoint calculation actually test?

Let $Z$ denote the four common directions. In a product neighbourhood, use the split link bundle $(\mathcal O(1)\boxtimes L)\oplus E_0$ with $E_0$ pulled back from $Z$. The spin Dirac index along $S^2$ is exactly $L$ in $K^0(Z)$. Indeed the positive kernel is $H^0(\mathbb{CP}^1,\mathcal O(-1+1))$, a single constant, with no negative kernel. The uncharged terms have zero index. Reversal gives the negative index. For the standard lift the constant is a singlet of rotations of the **link sphere**. This fact by itself says nothing about rotations in the ALE factor.

Equivalently integrate the D6 Ramond–Ramond charge form over the sphere. Its Chern character gives $\mathrm{ch}(L)$ since $\int_{S^2}\exp(c_1\mathcal O(1))=1$. With product spectators and the common factors suppressed, the $C_5$ gauge variation thus counts one endpoint, and the $C_3$ variation sees $c_1(L)$. The incoming D4 contributes the opposite charge with its boundary line $L_4$. The split charge matches in K-theory for $L=L_4$. This is the local gauge part of the D-brane charge calculation ([Minasian–Moore](https://arxiv.org/abs/hep-th/9710230)). It does not include an arbitrary normal-bundle anomaly or the M5 determinant.

There is a useful diagnostic for proposed lifts. If a commuting $G$ acts trivially on the linking sphere with endpoint weights $a,b$ on $L,L_4$, respectively, their equivariant index difference is $\chi^a-\chi^b$. Its first Chern class is $(a-b)y$, $y\in H^2(BG)$. Pushing through the weight $-1$ tangent line of the M5 multiplies by $-y$. The **possible** localized degree-four correction in this lift is therefore $-(a-b)y^2$. In particular an identified equivariant endpoint line gives zero. All three residues occur if one specifies only the ordinary index. The ALE rotation is part of the reduction circle. One cannot turn it into an independently adjustable Chan–Paton symmetry and then declare a choice of weights to be the physical lift.

There is an additional obstruction to using the smooth tensor formula without further input. For the wrapped internal orbifold,
$$
 H_G^3(T_2;\mathbb Z)=0,\qquad H_G^4(T_2;\mathbb Z)=(\mathbb Z/3)^3.
$$
Use the three fixed disks and the free complement with annular overlaps, as in [the transport calculation](W17-TRANSPORT.md). In the Mayer–Vietoris sequence the overlaps have zero degree two and three, the complement retracts onto a graph and $H^3(BG;\mathbb Z)=0$. These groups cannot be paired perfectly in the manner used for a smooth compact six-manifold. Even as a closed test, replacing the external directions by $S^4$ leaves degree three zero and the degree-four torsion unchanged by Künneth. This rules out an argument that infers absence of the localized tensor shift just from the absence of smooth torsion gauge transformations.

For the isolated local germ one can reflect a common transverse coordinate of the M5 *within* the seven-plane, together with $C\mapsto-C$. Both the orientation of the linking sphere and the magnetic field reverse, preserving magnetic charge. If this is a symmetry of a single fixed defect sector acting by inversion on its tensor source, the sector's intrinsic odd shift vanishes by $S=-S$. This is sufficient. The symmetry of the smooth bulk does not prove it in the presence of chiral walls. The relevant smooth results are [Belov–Moore §5.2](https://arxiv.org/abs/hep-th/0605038), [Monnier (2.12)](https://arxiv.org/abs/1310.2250), and [Freed–Hopkins](https://arxiv.org/abs/1908.09916). A sign-valued refinement in a perfectly paired smooth theory supplies only two-torsion.

**Conclusion of the test.** Under minimal corner transport the three-primary background residue in degree four is zero. The matched endpoint has no extra charge in the split index. The total intrinsic orbifold shift is not computed by either assertion.

## 3. The boundary-choice problem

[Kaplunovsky, Sonnenschein, Theisen and Yankielowicz, §5.1](https://arxiv.org/pdf/hep-th/9912144) describe local cancellation with an unbroken $E_8$ by retaining the Cartan $U(1)^2$ on a $\mathbb Z_3$ seven-plane with neutral twisted states, no mixing, and vanishing intersection coefficient $\rho$. This is an anomaly bookkeeping prescription. [Gorbatov et al., conclusions, item 9](https://arxiv.org/pdf/hep-th/0108135) identify the degenerate D6 terminus at a single outlier D8 and report a failure of local anomaly cancellation with their naive Dirichlet and empty localized spectrum prescription. This does not establish a contradiction in the string vacuum. It makes it essential to specify the boundary completion.

A different possible test comes from the local orbi-instanton dictionary. For the $A_8$ holonomy, take the **additional** local gauge instanton number $8/3$ in the positive instanton convention, as for local saturation of the gravitational contribution. For $k=3$, the alcove representative has norm squared eight (the displayed numerator has this norm and integral root pairings of absolute value at most three). The Kac label is $3'$ in the conventions of [Mekareeya et al., §§2–3](https://arxiv.org/abs/1707.04370), deleting the mark-three endpoint of the short arm to leave $A_8$. Their equations give
$$
 N_{\rm inst}=8/3+8/6=4,\quad N_3=1,\quad N_S=1,\quad N_6=1.
$$
Here use the odd case 3 with $n'_3=1$, all other labels zero (at the endpoint of the inequality use the explicit case on p. 9). The tensor-branch description has one $SU(3)$ on a $-1$ curve with twelve fundamental equivalents, counting the antisymmetric as an antifundamental. This is a candidate **local** theory with a tensor branch. The flat shift alone fixes only the fractional part of the instanton number. The perturbative compact model has no such additional free tensor per site. One needs an actual boundary flow or gluing to use the candidate there.

[Ohmori, Tachikawa and Zafrir, §2](https://arxiv.org/abs/1812.04637) give evidence for global form $SU(12)/\mathbb Z_3$. In the $9+3$ block inclusion the kernel of $SU(9)\times SU(3)\to SU(12)/\mathbb Z_3$ is precisely $\langle(\omega I_9,\omega I_3)\rangle$. Thus the two projective transition functions close together if their centre classes agree, or are inverse after conjugating one block. The RR weight and unit endpoint pass this necessary test up to the orientation choice. The block test must not be combined indiscriminately with the neutral Cartan prescription.

**Further check on a possible gluing.** Suppose one tries to impose an irreducible three-dimensional Nahm pole at the trivial wall and an ordinary zero-triplet Neumann-vector end at the Wilson wall with no boundary moment map. A translation-invariant undeformed Nahm solution cannot do this. The first-order polynomial ODE with zero triplet at a regular end has the unique zero solution after putting the interval connection in temporal gauge. Even if one uses just the weak tensor-branch hypers of the candidate above, preserving $SU(9)$ forbids a vev for its nine flavours (there is no nontrivial $SU(9)\to SU(3)$ colour compensation). Let $A,B$ be the remaining three by three flavour maps. Vanishing complex colour moment map gives $AB=cI$. If $c\ne0$, $BA=cI$. Otherwise $(BA)^2=0$. The complex traceless flavour moment map can never be regular nilpotent of Jordan type $[3]$. In fact this excludes **all** Nahm profiles with that pole and a regular endpoint matched only to those vevs. In temporal gauge the complex equation is $\partial_s X=[Y,X]$ for $X=T_1+iT_2$ with $Y$ proportional to $T_3$. At the pole $sX$ tends to the raising matrix of the principal three-dimensional representation. Its square is nonzero. Thus $X(s)^2\ne0$ for small positive $s$, and conjugation by the complex evolution on each compact subinterval preserves nonvanishing through the regular end. But the possible traceless flavour values there all have square zero. This is a contradiction, with no assumption of a pure $1/s$ profile away from the pole. The same local argument applies along a regular line where the complex transport equation is covariant and unchanged. It does not exclude a different singular end, extra source terms, strong-coupling operators or another boundary theory.

**Strong-coupling follow-up.** The [boundary calculation](W17-BOUNDARY.md) and [quiver proof](W17-QUIVER.md) now give a principal triplet in the proposed strong theory. In the local $SU(9)$-fixed sector the unit winding can be filled only through a singular stratum. The Cartan calculation below uses different boundary conditions.

## 4. Isolated force and wall flux in the matched Cartan model

In the two-dimensional transverse plane times the interval take a Cartan magnetic field $B=*F$ and the scalar $\Phi$ measuring displacement along the D4 ray. Use common kinetic normalization and a smooth compact charge density $j$ approaching a unit source at $(0,a)$, $0<a<H$. Fix $\nabla\cdot B=j$ and impose
$$
 B_s=0,\ \partial_s\Phi=0\quad(s=0),\qquad
 B_{\parallel}=0,\ \Phi=0\quad(s=H).
$$
These are the magnetic and scalar conditions corresponding to a simple vector Dirichlet end and a vector Neumann end, respectively. They exclude a noncommuting pole and dynamical boundary currents. The endpoint energy includes the change of D4 length in the scalar background. In BPS units its position-dependent functional is
$$
 \frac1{g_7^2}\left[\frac12\int(|B|^2+|\nabla\Phi|^2)-\int j\cdot\Phi\right]
 =\frac1{2g_7^2}\int|B+\nabla\Phi|^2 .
$$
The boundary term vanishes at both ends. Solve $-\Delta\Phi=j$ with the indicated mixed conditions and take $B=-\nabla\Phi$. Thus the minimum is zero independently of $a$, **before** removing a common regulator. Reversing the BPS sign gives the other square. Equivalently the magnetic and scalar spatial stresses cancel pointwise off the source. This calculation uses equal scalar and magnetic couplings. A magnetic image sum alone gives a spurious force here. Each of the six sites is on a different plane, so this isolated argument sums when those fields are independent. It does not cancel the mutual bulk attraction of the oppositely wrapped pair.

In transverse Fourier momentum $k=|p|$, suppressing the magnetic weight, the scalar kernel is
$$
 G_k(s,a)=\frac{\cosh(k\min(s,a))\sinh(k(H-\max(s,a)))}{k\cosh(kH)}.
$$
It is continuous with derivative jump $-1$. The outgoing flux at the Wilson wall is therefore
$$
 \widehat P_a(p)=-\partial_sG_k(H,a)=\frac{\cosh(ka)}{\cosh(kH)}. \tag{1}
$$
It is a positive measure of mass one by the mixed Green function maximum principle and the zero mode. There is no outgoing flux at wall two. At $a\uparrow H$ the flux converges weakly to a point mass. At scale $h=H-a$ the rescaled density $h^2 P_a(hx)$ tends to $(2\pi)^{-1}(1+|x|^2)^{-3/2}$, by Fourier inversion of $e^{-|p|}$ and domination by $2e^{-|p|}$. The same profile follows by reflecting at zero and summing strip images. This shows that **wall flux is already present at finite separation**. The existence of a field on the wall does not imply that the magnetic source can disappear there.

With different boundary kernels $G_B,G_\Phi$, the on-shell residual is proportional to $\frac12\langle j,(G_B-G_\Phi)j\rangle$ for equal couplings. It can have either sign. In particular boundary scalar data which differ from magnetic data cannot be suppressed by simply taking large volume. At fixed shape a three-dimensional slab image contributes on the scale $1/(g_7^2H)$ by rescaling its Green function. In the usual M-theory units $g_7^2$ scales as $l_{11}^3$, the same order in length as the bulk pair interaction $\kappa_{11}^2 T_5^2 L_2^2/H^3$. The matching including the localized sector matters at leading order.

For a numerical cross-check of (1) at $H=1$, the on-axis density obeys
$
 2\pi P_a(0)=\int_0^\infty k\,\frac{\cosh(ka)}{\cosh k}dk
 =\sum_{n\ge0}(-1)^n\big[(1-a+2n)^{-2}+(1+a+2n)^{-2}\big].
$
The check compares quadrature and the even-minus-odd trigamma sum at five heights. It also solves the two matching equations separately in momentum space and checks the earlier saddle against the competing self term. Run `python3 check_w17_defect.py` with NumPy, SciPy and SymPy. None of these checks simulates the strong-coupling boundary.

## 5. What can be absorbed?

No smooth change of the mixed gauge class confined to isolated internal balls can do the job. For $A=T_1\times T_2$, let $U$ be a disjoint union of small invariant balls around the sites. Equivariant Thom gives
$$
 H_G^2(A,A\setminus U;\mathbb Z)=\bigoplus_f H_G^{-2}(\mathrm{pt};\mathbb Z)=0.
$$
If two smooth wall bundles over $S^2\times A$ agree off $S^2\times U$, integrate the difference of their characteristic classes over $S^2$. The relative degree-two group above forces zero change. This does not prohibit an expanding transition or a singular defect. In particular it does not prohibit the extended current on wall one of Paper II.

[The transfer theorem](W17-TRANSFER.md) allows arbitrary holes ending on wall one and boundaries on the fixed lines. Under its energy hypotheses, even a succession of arbitrarily thin contacts cannot discharge an entire sheet below the leading migration barrier. The theorem uses no lower bound on off-shell thickness.

**Status.** The remaining input is the joint defect and boundary state. It must determine the lifted tensor phase, the response kernels (or a replacement for the BPS square), and the energy released during conversion. No identification of magnetic flux with an allowed terminating object, and no resolution of the general confined-monopole conjecture, is claimed.

AI-generated research note. Internal audit and numerical checks only.
