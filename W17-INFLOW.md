# W17 | Fivebrane inflow and the endpoint problem

21 December 2026. Internal derivation and reproducible checks, without external review. [Geometry and flux conventions](W17-SINGULARITY.md) · [Exact certificate](check_w17_inflow.py) · [Independent computation](audit_w17_inflow.py) · [Magnetic reduction](W17-MAGNETIC.md)

**Status.** The W24 resolution passes several necessary smooth fivebrane tests for all 27 characters of the original gauge lattice. The same characters encounter a local torsion issue on the orbifold. A frozen smooth product cap is impossible for a single tube of nonzero class. A regulated four-dimensional model has linear pair energy and finite endpoint excess. Physical W17 remains open, even for W24.

**Subsequent work.** The [endpoint note](W17-ENDPOINTS.md) constructs smooth classical trial fields and records spreading in selected simulations. [Paper II](papers/heterotic-fivebranes.pdf) adds an ambient constraint to the point-source calculation in §4. A zero total degree on the wrapped surface does not ensure that the ends can be joined in the orbifold. See the [audit](W17-II-AUDIT.md) for the assumptions on wall charge and the tensor class.

## 1. Which charges and which flux?

Use the $E_8\times E_8$ W24 bundle on the compact crepant resolution $X$ of the factorized $T^6/\mathbb Z_3$ in [§5 of the resolution note](W17-SINGULARITY.md). The 27 exceptional planes $E_f$ are indexed by $f=(i,j,k)$ over $\mathbb F_3$. Write $h$ for their hyperplane class, $c$ for the Cartan Chern class, $a_1,a_2$ for the two half-norm gauge classes, and $\lambda=p_1(TX)/2=-c_2(X)$. Then

$$
3c=-\sum_f X_f E_f,\qquad c|_{E_f}=X_f h,\qquad a_1+a_2=\lambda.
$$

For the specific selector in that note the two squared norms of $X_f$ are $4+2i,8-2i$ with $i=0,1,2$ as integers. Thus $a_1,a_2$ restrict with coefficients $2+i,4-i$. The sums of the coordinates in each block are $4(1-i),-4(1-i)$.

Consider a clutching $m\in\Lambda=E_8\oplus E_8$. Its three residues are $m\cdot S_j\bmod3$ for $S_j=3V,3W_1,3W_2$. The group tested is $\Lambda/\Gamma^\vee$ of order 27. This is smaller than the 81 sufficient classes of the two-frame argument and the 243 candidate classes in $M/\Gamma^\vee$. Put

$$
d=-(m,c)=\tfrac13\sum_f l_f E_f,\qquad l_f=m\cdot X_f .
$$

Then $d$ is the cancelling integral string class on $X$ and $d|_{E_f}=-l_f h$. Signs can be reversed with the string orientation. With no background bulk fivebranes, the Hořava–Witten wall imbalance relevant for the integrated M5 tensor tadpole is, up to wall orientation,

$$
t=(a_1-a_2)/2=a_1-\lambda/2.
$$

Compare [Martucci, Risso & Weigand, eqs. (7.10), (7.25)](https://doi.org/10.1007/JHEP03(2023)197). Their gauge convention uses the opposite sign for the second Chern character. We use the characteristic-number condition for a bulk M5 on a smooth four-cycle. Their BPS existence or positivity conditions for effective divisors do not follow for our oriented cycles. No identification of the weakly coupled orbifold C-field including torsion follows from the smooth formula.

## 2. Simultaneous smooth tests

**Proposition 1.** In every one of the 27 classes there is $m\in2\Lambda$ perpendicular to both block sums and all surviving roots for which

$$
\int_X d\,a_1=\int_X d\,a_2=\int_X d\,\lambda=\int_X d^3=0.
$$

Also, writing $b$ for the first-block sum of the components of $c$, one has $\int_X d b^2=\int_X d^2 b=0$. The second-block sum is $-b$ in rational cohomology. Each nonzero character has $d\ne0$.

*Proof by finite certificate.* Reconstruct the 27 doubled vectors $2X_f$ from the shifted shells. Enumerate sums $v$ of at most two doubled roots with each block sum zero. For each of the six orthogonal unbroken roots $\alpha$ (one per sign pair), project away its component by setting

$$
m=-2v+\sum_\alpha(v\cdot\alpha)\alpha .
$$

This is $-2$ times the orthogonal projection. Each pairing is even and $\alpha\cdot S_j$ is divisible by three, so $m\in2\Lambda$ and $m,v$ have the same residues. The roots are orthogonal to each $X_f$ and each block sum. The checker filters for the two cubic sums $\sum l_f^3=0$ and $\sum (1-i)l_f^2=0$, then verifies all stated conditions separately on the resulting vectors. For clarity, the basic intersection formulas are

$$
\int_X d\,a_1=\tfrac13\sum_f l_f(2+i),\quad
\int_X d\,a_2=\tfrac13\sum_f l_f(4-i),\quad
\int_X d^3=\tfrac13\sum_f l_f^3.
$$

Indeed $E_f^3=9$ and distinct exceptional planes are disjoint. The two remaining integrals are $\sum_f l_f[4(1-i)]^2/3$ and $-\sum_f l_f^2[4(1-i)]/3$. Nonzero residues force some $l_f\ne0$. The script prints each witness and compares the residue set with the entire three-dimensional vector space. The zero class uses $m=0$. ∎

**Consequences.** For nonzero $d$ choose a transverse section of a line of Chern class $d$. Join its oriented zero-set components by tubes along disjoint arcs in the six-manifold. This preserves its integral class. The resulting connected closed $D$ has normal Euler class $x=d|_D$ by self-intersection. Since $d$ is even, both normal and tangent bundles are spin. The following vanish as integral classes on $D$, since $H^4(D,\mathbb Z)=\mathbb Z$ and all their periods vanish:

$$
a_1|_D,\quad a_2|_D,\quad \lambda|_D,\quad x^2,\quad
p_1(TD)=2\lambda|_D-x^2.
$$

In particular the integrated relative M2 tadpole is zero on a **single connected representative**. For a contractible string worldsheet times $D$ there is no torsion in ordinary degree four. This tests the background class, subject to the usual choice of effective C-field. It does not determine flat differential data or the fivebrane partition function. For the effective C-field and the possible torsion shift see [Monnier, eq. (2.12)](https://arxiv.org/abs/1310.2250).

**Calibration check.** At equal exceptional volumes the slopes vanish, so $\int_X J^2d=0$. A nonempty effective divisor has strictly positive Kähler volume, and an anti-effective one has negative pairing. Hence no nonzero class here admits either representative. A proof based on a single calibrated holomorphic wrapping at that point fails. An oriented smooth representative need not minimize energy or be supersymmetric.

## 3. Smooth perturbative anomaly inflow

For a rank-one E-string coupled to the first wall use [Tachikawa & Zhang, eqs. (2.5)–(2.6), (2.14)–(2.17)](https://arxiv.org/abs/2403.08861). In their characteristic-class conventions $Q=T\oplus N$, with tangent $T$ and oriented real rank-four normal $N$ in ten dimensions, $n,n'$ the two gauge classes and $e=e(N)$,

$$
I_8=Y_8+Z_4W_4,\quad Z_4=p_1(Q)/2-n-n'+e,\quad
W_4=p_1(Q)/24+(e-2n+n')/6 .
$$

Here $Y_8=(3p_1(Q)^2-4p_2(Q))/192-p_1(Q)(n+n')/24+(n^2-nn'+n'^2)/6$. The two inflows have the opposite sign. This is the known smooth local polynomial identity. We test its pushforward in this background. This worldvolume description is at a wall, whereas the smooth M2 test concerns the bulk tensor branch.

Take a product worldsheet and $D$ with external normal rotation Euler variable $u$. Split $N$ into the two normal planes, so $e=ux$. Allow external worldsheet gravity and gauge curvatures commuting with the internal flux. Write $A,B$ for the terms of internal degree two and external degree two in $n,n'$, and $z=ux$. For example in a Cartan background $A=(c_1^{\rm block},F_1)$ with the first block of $c$ and external curvature in integral units. Terms proportional to pure internal degree-four characteristic classes integrate to zero by Proposition 1. This includes the internal Pontryagin factors in $p_2(Q)$ by the product splitting. The mixed terms give

$$
6\int_D I_8=\int_D [A^2-AB+B^2+(-A-B+z)(-2A+B+z)]
=\int_D [3A^2-3Az+z^2].
$$

The last three terms integrate to zero on the original six $SU(2)$ factors and $Y$. For the simple factors the linear trace against the flux is zero. On $Y$, $A$ is proportional to $b|_D$ and $B=-A$. Proposition 1 makes each of the mixed products vanish separately, so $\int_D Y_8=\int_D Z_4W_4=0$ there as well. The other wall exchanges the blocks. For general Cartan backgrounds the mixed terms must be retained, with cancellation by the full smooth inflow above. The test covers tangent gravity, external normal rotations and the specified gauge backgrounds. It omits other backgrounds, possible global anomalies, localized orbifold sectors and boundary degrees of freedom. In particular a rational anomaly polynomial cannot be divided by three to deduce a torsion counterterm.

## 4. Orbifold torsion and fixed-point sources

**Proposition 2.** Let an oriented connected closed four-manifold $D$ carry an orientation-preserving action of $G=\mathbb Z/p$, free off a nonempty finite fixed set $F$, with nondegenerate tangent weights at the fixed points. Then

$$
H^4_G(D,\mathbb Z)\simeq
\mathbb Z^F / p\{(s_f)\in\mathbb Z^F:\sum s_f=0\}.
$$

A unit vector gives the equivariant Gysin class of a fixed point. Its restriction there is the tangent Euler class, a unit times the square of the standard degree-two generator of $H^*(BG)$. Forgetting equivariance takes a tuple to its sum.

*Proof.* Excise invariant balls around $F$. The complement has free action and quotient a connected compact oriented four-manifold with nonempty boundary, of zero absolute top cohomology. In the pair sequence the relative degree-four group is $\mathbb Z^F$ by equivariant Thom. The previous arrow comes from degree three of the quotient core. Its boundary restrictions have image precisely the tuples of sum zero by the sequence of the core and its boundary and the relative orientation class. Lifting a boundary lens space to its covering sphere multiplies the degree by $p$. The connecting map into each Thom group is this lifted degree, since the forgetful map on the local relative degree-four group is an isomorphism. This proves the presentation, with consistent orientations on all links. The self-intersection and forgetful formulas follow from Thom naturality. ∎

Thus any torsion class has integral point coefficients summing to zero, unique modulo $p$ componentwise together with the exact sum condition. This works for both prime twists on the corresponding four-dimensional source. One can connect the equivariant zero set of [Theorem 1](W17-SINGULARITY.md) by adding free orbits of oriented tubes. Choose disjoint arcs in the free quotient away from the interiors of the four-manifold, connecting different component orbits to a component containing a fixed point. The latter is invariant, and all lifts connect to it. The surgery is an equivariant bordism preserving the class and local weights. The new normal Euler class remains the restriction of the equivariant dual by self-intersection.

**A general local criterion for the two prime twists.** For Cartan shifts in $E_8\times E_8$, the restriction of the candidate $t_{\rm orb}=(a_1-a_2)/2$ at a fixed point indexed by $f$ is $q(f)u_G^2$, where $q$ has degree at most two over $\mathbb F_p$. Indeed the local gauge weight is affine in $f$ modulo $p\Lambda$, and the half-norm forms are integral. Use the natural three or one translation coordinates for $p=3$ or 7, respectively, obtained from the cyclotomic determinant $|\det(1-\theta)|=p^{6/(p-1)}$. For a connected equivariant source with normal weight $w(f)$, the restriction to that source vanishes exactly when $q$ vanishes wherever $w\ne0$. Necessity follows by restriction. For sufficiency the class is torsion, and the presentation above shows injectivity of fixed-point restriction on torsion. A free component adds no torsion in top degree.

If $w$ is a nonzero constant this requires $q=0$. For a nonconstant affine $w$ change coordinates to make $w$ the first coordinate. At $p=7$ the univariate quadratic would have six roots, hence $q=0$. At $p=3$, writing $q=q_0+wq_1+w^2q_2$ and evaluating at both signs gives $q_1=0$ and $q_0=-q_2$, with $q_2$ constant. Thus the only extra possibility is $q=C(1-w^2)$. Polynomial identities here hold as polynomials since each degree is below $p$. In particular, if the translation and twist characters generate the full affine space of source weights, a nonzero $q$ obstructs at least the constant-weight bare test. The theorem concerns this candidate class only.

**Conditional local test for W24.** Work at the odd prime 3. Take the natural *candidate* orbifold tensor class to be $t_{\rm orb}=(a_1-a_2)/2$ in degree-four Borel cohomology with 2 inverted. This is a well-defined three-torsion class from the flat gauge bundles. Identifying it with the complete effective tensor obstruction without a localized shift is an extra physical hypothesis. Neither a smooth wall calculation nor de Rham periods establish that identification.

At $f=(i,j,k)$ the restricted class is $(i-1)u_G^2$ modulo three by the block norms, where $u_G$ is the standard degree-two generator. Write the **source** normal character $w_f=a+b i+c j$ (opposite to the clutching character). The equivariant zero set meets exactly the fixed points where $w_f\ne0$. There $e_G(TD)=u_G^2/w_f$ in residue notation, since the ambient Euler coefficient is $1$ and the oriented normal coefficient is $w_f$. Consequently the coefficients for $t_{\rm orb}|_D$ are

$$
r_f=(i-1)w_f\pmod3
$$

at those points. A nonzero affine character cannot vanish on both planes $i=0,2$. **Every nonzero W24 character has nonzero restricted candidate tensor class.** This conclusion also detects any representative forced through such points by its equivariant dual. With the unshifted prescription a bare source-free tensor trivialization is impossible. It is not a proof that string theory uses that prescription.

Proposition 2 gives exact formal compensating point sources with residues $-r_f$ and sum zero. If $U,V$ count residues $1,2$, the least sum of absolute coefficients is $U+V+|U-V|/3$. Indeed start with $+1,-1$ and flip $|U-V|/3$ majority entries to the opposite sign of magnitude two. Each change by a multiple of three costs at least its absolute change divided by three over the balanced residue representative. Direct enumeration, also checked by integer minimization, gives

| Nonzero local residues | Minimum absolute coefficient sum | Number of characters |
|---:|---:|---:|
| 0 | 0 | 1 |
| 9 | 12 | 4 |
| 12 | 12 | 18 |
| 18 | 18 | 2 |
| 18 | 24 | 2 |

These are coefficients of integral Borel point classes. Interpreting them as realizable M2 boundaries would require the orbifold charge normalization, effective C-field shift, allowed membrane sectors, their other ends and their own anomaly inflow. They are **not** physical multiplicities inferred from a cohomology computation. Proposition 2 also applies to a different torsion shift once specified.

## 5. Endpoint obstruction and a regulated field-theory calculation

**Cap obstruction.** On a linking sphere in the smooth background the gauge class has slant product $(m,c)=-d$ with the sphere. No smooth extension of that gauge bundle over $B^3\times X$ exists if $d\ne0$, even allowing a non-Abelian connection in the interior. Every degree-four class there pulls back from $X$ and has zero slant product on the boundary. The same argument in Borel cohomology applies over the orbifold with nonzero character. A compensating Bianchi source cancels a sum of classes, but leaves this obstruction to extending the clutching bundle itself. The argument assumes the full specified bundle on the linking sphere, including the tube puncture after filling it by the prescribed bundle. It allows cores that change this data, a bundle singularity or a non-product topology. A horizon by itself gives no interior construction.

**Regulated pair theorem.** The following is a separate statement about the far-field model on the resolution. Freeze moduli, gravity and all other fields. Use positive definite constant Maxwell and axion metrics and normalize them to identity over the reals, retaining the transformed charge lattice. Let $K$ be the matrix of axion shifts from the internal flux, with integral version $m\mapsto(m,c)$. Use a smooth nonnegative radial unit-mass mollifier $\eta$ with compact support of nonzero radius, and $J=\eta*(\mathbf e_3\,ds|_{[0,L]})$ on a straight segment of length $L$ along the third axis in $\mathbb R^3$. Prescribe external opposite charges and string current by

$$
\nabla\cdot B=2\pi m\,\nabla\cdot J,\qquad
\nabla\times v=K(2\pi mJ-B),\qquad
E=\tfrac12\int_{\mathbb R^3}(|B|^2+|v|^2).
$$

Here $B$ is the magnetic field and $v$ is the covariant axion gradient. Reversing the convention for axion winding reverses the string sign. This is the quadratic London model with specified external sources, including a finite core regulator. Compare [Gubarev, Polikarpov & Zakharov](https://arxiv.org/abs/hep-th/9805175) for the probe pair problem.

Diagonalize $K$ by singular values $\mu_j$, including unscreened gauge modes with $\mu_j=0$, and write $m_j$ in the right singular basis. At momentum $q$ the longitudinal part of $B_j$ is fixed to $2\pi m_j J_L$. The minimum has $v$ longitudinal part zero. For transverse $B_j$ minimize $|B_{j,T}|^2+\mu_j^2|2\pi m_jJ_T-B_{j,T}|^2/|q|^2$. Substitution gives the unique finite-energy minimum up to null sets,

$$
E_{\min}=2\pi^2\sum_j m_j^2\int
\frac{|q\cdot\widehat J|^2+\mu_j^2|\widehat J|^2}{|q|^2+\mu_j^2}\frac{d^3q}{(2\pi)^3}.
$$

Put $G_j(s)=(\eta*\eta*[\exp(-\mu_j|x|)/(4\pi|x|)])(s\mathbf e_3)$. The divergence of the segment gives two end profiles. Thus the term for mode $j$, divided by $2\pi^2 m_j^2$ for nonzero charge, is

$$
2[G_j(0)-G_j(L)]+2\mu_j^2\int_0^L(L-s)G_j(s)\,ds .
$$

The smoothed kernel is bounded at zero. For positive mass it has an exponential tail, and the zero-mass mode has only the endpoint term. Consequently $E_{\min}=T_\eta L+C_\eta+o(1)$, where

$$
T_\eta=4\pi^2\sum_{\mu_j>0}m_j^2\mu_j^2\int_0^\infty G_j(s)\,ds .
$$

Both coefficients are finite at fixed regulator and $T_\eta>0$ exactly when $Km\ne0$. This applies to each nonzero representative of Proposition 1 under the stated smooth effective theory assumptions. With a shrinking scaled mollifier the endpoint self energy diverges as the inverse radius and a massive-mode tension diverges logarithmically. These follow from the Coulomb singularity on the scales between the core and the screening length and scaling at the origin. The regulated excess is not a finite mass proof for a microscopic monopole. There is no corresponding rank-nine shift assumption at the orbifold point.

## 6. Audit and remaining physical question

The ordinary smooth tensor test, the wall anomaly polynomial, the fixed-point calculation and the regulated pair problem use distinct inputs. In particular, a vanishing integrated polynomial cannot rule out a torsion obstruction. The Borel point calculation is integral, while the physical choice of tensor class on the singular theory remains undetermined. The 27 characters belong to one frame. No step establishes the complementary magnetic lattice, a global duality of the orbifold, an all-orders stabilized vacuum or the inherited black-hole extremality criterion. The counts use the specific W24 flux choice and the effective pair energy depends on the explicit regulator. Run `python3 check_w17_inflow.py` and `python3 audit_w17_inflow.py` from the repository root. The second implementation uses fixed magnetic witnesses, the alternate Weyl-group and minimum-norm dynamic program of W24, and rational triple intersections in exceptional coordinates. It shares the embedding and the proposed flux selection rule. The point counts also use a separate dynamic program. This is an internal audit without external peer review.

The immediate microscopic questions are the effective C-field and localized defect degrees of freedom on the fixed strings, and the core that changes or terminates the clutching bundle. The obstruction to a smooth product cap makes the latter essential. See also [localized heterotic orbifold anomalies](https://arxiv.org/abs/hep-th/0208146) and [Reece & Rudelius on monopole confinement](https://arxiv.org/abs/2603.04494). The prior inflow identities, smooth M2 tadpole and London mechanism are established tools. No claim of priority is made for them.
