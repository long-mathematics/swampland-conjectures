# W17 · A strong-coupling boundary response and a unit-flux test

27 December 2026 · [Boundary model](W17-BOUNDARY.md) · [Slab fields](W17-CORE.md) · [Magnetic completion](W17-SUSY-COMPLETION.md) · [Tensor link](W17-TENSOR-LINK.md) · [Audit](W17-SUSY-AUDIT.md)

**Follow-up.** The [nonlinear response](W17-NONLINEAR-RESPONSE.md) derives a conditional cubic using normal rotation and compares it with an [exact matter calculation at integer flux](W17-PAULI-RESPONSE.md).

At the proposed Wilson end one can determine part of the response without a weakly coupled Lagrangian at the origin of the Higgs branch. The six-dimensional parent has flavour coefficient $\tau=162$ in the normalization below. Supersymmetry pairs its quadratic magnetic response with an auxiliary source. The two values cancel on a BPS source, but the derivative with respect to the auxiliary source is nonzero and has a fixed scale anomaly. This distinguishes a cancellation of energy from a solution of the boundary equation.

The same tensor-branch calculation gives a unit-flux anomaly including the Green–Schwarz contribution. It supplies a test of possible defect spectra. Neither computation assumes that isolated localized matter accounts for the whole compact anomaly.

## 1. The interacting parent and the tensor

Adopt the candidate $3'$ orbi-instanton of [the boundary note, §§1–3](W17-BOUNDARY.md). At the Wilson end its tensor branch has one colour $SU(3)_c$ on a $-1$ curve and twelve fundamentals. Use the $9+3$ flavour block of $SU(12)$, with $SU(3)_7$ the block coupled to the seven-plane. Keep this separate from $SU(3)_c$. The opposite end has the principal Nahm pole. The calculation here uses the **parent** current before gauging, R-symmetry locking, giving a Higgs expectation, or adding other wall fields. Its application to this particular compactification remains a hypothesis.

Use formal Chern roots, $p_1=p_1(T)$, R-symmetry roots $\pm r$, $C=c_2(R)=-r^2$, $f_c=\operatorname{tr}_3 F_c^2$ and $h_j=\operatorname{tr}_{12} F^j$. In the sign convention of the earlier anomaly calculation, the rank-one tensor couples to

$$
 X_4=\tfrac12(f_c-h_2)+p_1/4+3r^2,\qquad
 I_8^{\mathrm{GS}}=\tfrac12 X_4^2 .
 \tag{1}
$$

These signs are fixed by colour cancellation. To see the flavour terms, the hypermultiplet contributes $3h_4/24+f_ch_2/4-3p_1h_2/48$. The tensor square removes $f_ch_2$ and adds the remaining terms, giving

$$
 I_8\big|_{\text{flavour dependent}}
   =\tfrac18(h_4+h_2^2)-\tfrac3{16}p_1h_2-\tfrac32 r^2h_2 .
 \tag{2}
$$

Here one uses the anomaly conventions of [Ohmori, Shimizu, Tachikawa and Yonekura](https://arxiv.org/abs/1408.5572). This tensor is the tensor of the six-dimensional **wall SCFT**. The chiral tensor on the wrapped fivebrane has a separate source equation, treated in [the link calculation](W17-TENSOR-LINK.md).

For the normalization of Córdova, Dumitrescu and Intriligator (CDI), [equations (1.13), (1.14), (2.6), (3.4)](https://arxiv.org/pdf/1912.13475), write the mixed terms as $c_2(F)(\alpha_T p_1+\alpha_R C)/24$. Since $h_2=-2c_2(F)$ we obtain

$$
 \alpha_T=9,\qquad \alpha_R=-72,\qquad
 \boxed{\ \tau=2(\alpha_T-\alpha_R)=162\ } .
 \tag{3}
$$

A full fundamental hypermultiplet gives 2 in these units. Each simple block has embedding index one. The $SU(9)$ and $SU(3)_7$ two-point coefficients are each 162 with no mixed two-point function. This gives 81 times the response of one full fundamental hypermultiplet. Counting only the three colour copies would give 6. The tensor contribution to the mixed anomalies is essential. We apply the CDI anomaly relation as a physical input.

## 2. Completing the quadratic source response

Use Euclidean six-dimensional coordinates, four common directions and a two-plane. Write $\mathcal B=F_{12}$ for the flavour source and $Y_i$ for the triplet coupling to the three real moment operators. Take the real continuation of the auxiliary source in which its contribution to the quadratic functional has opposite sign to the magnetic one. This is a source derivative, not a physical negative kinetic energy. For the preserved four-dimensional supercharge choose the convention

$$
 D_{4}=\mathcal B-Y_3,\qquad Y_1=Y_2=0 .
$$

The other projection reverses the relative sign. This follows by the two-plane spin projection in the background gaugino variation. For the same convention see [Abe, Kobayashi, Uemura and Yamamoto, §II](https://doi.org/10.1103/PhysRevD.102.045005). In the slab equations the real Nahm combination obeys $-(D_s T_3+[X_c,X_c^\dagger]/2)=B_s$ on a smooth BPS solution. Identifying the corresponding boundary auxiliary source uses the usual supersymmetric gauging prescription. Extra boundary degrees of freedom may modify this matching.

For generators with $\operatorname{tr}_{\mathrm{fund}}(T_a T_b)=\delta_{ab}/2$, let $C_J=5\tau/(4\pi^6)$. For small commuting sources supported on the plane the universal nonlocal part of $W=-\log Z$ per common four-volume at the conformal vacuum is

$$
 \boxed{\quad W^{(2)}_{\log}
 =K\int\frac{d^2k}{(2\pi)^2}|k|^2\log\frac{|k|^2}{\mu^2}
 \left(\mathcal B^a(k)\mathcal B^a(-k)-\sum_{i=1}^3Y_i^a(k)Y_i^a(-k)\right),
 \qquad K=\frac{\tau}{1536\pi^3}.\quad}
 \tag{4}
$$

There is freedom to add a local polynomial. The momentum-space conventions use $\widehat u(k)=\int e^{-ikx}u(x)\,d^2x$. Equivalently start in six dimensions and set the four common external momenta to zero.

**Derivation.** At separated points the correlator of the conserved current is $C_J(\delta_{mn}-2x_mx_n/x^2)/|x|^{10}$. The tensor factor equals $(\delta_{mn}\partial^2-\partial_m\partial_n)|x|^{-8}/40$. Continuing the power from $4-\epsilon$ in $(x^2)^{-4+\epsilon}$ gives $\pi^3 k^2\log(k^2/\mu^2)/24$ up to local terms. Insert this in $-\langle JJ\rangle/2$ for the quadratic response. The transverse projector converts $k^2 A_T^2$ to $\mathcal B^2$ for a two-plane field. Thus $K=C_J\pi^3/1920$.

There is a single separated-point normalization for the current supermultiplet, as in [CDI §3](https://arxiv.org/pdf/1912.13475). The relative coefficient can be fixed in a full free hypermultiplet. With the source $Y_3$ acting by the two opposite mass-squared insertions, the moment correlator has coefficient $2\operatorname{tr}(T_aT_b)/(4\pi^3)^2=\delta_{ab}/(16\pi^6)$ on $|x|^{-8}$ by Wick contraction. This is $C_J/40$ at $\tau=2$. The sign in (4) follows using the same real-source convention. Supersymmetry fixes the same ratio at the interacting conformal point.

With $Y_3=\eta\mathcal B$, $\eta=\pm1$, the value of (4) is zero. Yet

$$
 \mathcal M_3^a(k)=\frac{\delta W_{\log}^{(2)}}{\delta Y_3^a(-k)}
   =-2\eta K |k|^2\log(|k|^2/\mu^2)\mathcal B^a(k).
 \tag{5}
$$

A variation moving **along** the BPS locus cancels between the two terms. Varying the source that sets the moment map is a different operation. This matters when $T_3(H)$ is determined by the induced moment. For a sum of opposite projections in the same generator, $\mathcal B=B_++B_-$, $Y_3=B_+-B_-$, (4) has the cross term $4K\operatorname{Re}(B_+\overline{B_-})$ inside the weighted integral. Independent sites have no such cross term until an interaction connects them.

### Supersymmetric representative including the gaugino

One can realize (4) as a rigid six-dimensional $(1,0)$ source invariant. Let $I_0(\mathcal V)$ be the free off-shell vector kinetic action normalized to give $\tfrac12(\mathcal B^2-Y_i^2)$ on this static slice, with $\mathcal V=(A,\lambda,Y)$ including the gaugino. Let $I_0(\mathcal V,\mathcal V')$ denote its polarization, equal to $I_0(\mathcal V)$ on the diagonal. For the three real auxiliary components use $Y^{ij}Y_{ij}=\tfrac12\sum Y_i^2$ in the [conventions of Bergshoeff, Sezgin and Sokatchev (28), (48)](https://arxiv.org/pdf/hep-th/9605087), with the continuation to static energy described above. Put $\mathscr D=-\Delta_6$ in Euclidean momentum space. The full quadratic logarithm is

$$
 I_0\big(\mathcal V,\,2K\mathscr D\log(\mathscr D/\mu^2)\mathcal V\big).
$$

This specifies the fermion kernel as well, by inserting the same multiplier on the gaugino kinetic term. The linear off-shell transformations commute with the scalar multiplier and the polarized invariance follows from that of $I_0$. This proof works with a general real scalar function of $\mathscr D$ on a common domain. The freedom includes the local kinetic and four-derivative counterterms.

A formal nonabelian extension of this **invariant part** is available. Use analytic harmonic superspace, analytic field strength $F^{++}$ of charge two and the analytic gauge-covariant box on the adjoint, with sign chosen for positive free Euclidean symbol,

$$
 \widehat{\mathscr D}=\pm\tfrac12(D^+)^4(\nabla^{--})^2,\qquad
 \mathcal I_M\ \propto\
 \operatorname{Re}\int d\zeta^{(-4)}du\,
 \operatorname{tr}\left[
 F^{++}\log\left(\frac{\widehat{\mathscr D}+M^2}{\mu^2}\right)F^{++}\right].
$$

Normalize by the displayed polarized action with the same infrared shift inside the logarithm. See [Buchbinder et al., (2.1)–(2.11)](https://arxiv.org/pdf/2007.02843) for the analytic box and [Ivanov, Smilga and Zupnik, (3.9)–(3.14)](https://arxiv.org/pdf/hep-th/0505082) for the component normalization of the local four-derivative invariant. Define the logarithm for $M>0$ perturbatively by the integral of $(t+\mu^2)^{-1}-(t+M^2+\widehat{\mathscr D})^{-1}$ over $t\ge0$, expanding the second resolvent about the free one. Each resolvent maps analytic fields to analytic fields of the same charge. The operator transforms by conjugation, so the trace is gauge invariant, and the analytic measure with total charge zero gives rigid supersymmetry. This is a formal background expansion, with no assertion of a positive spectrum on arbitrary noncommuting sources.

For sources in a common Cartan, all commutators acting on the Cartan strength vanish. The box on that strength is the free box, and the strength itself linearizes. The above invariant therefore has **exactly** its quadratic restriction. Its derivative in a single off-diagonal direction is zero by Cartan invariance. Thus the commuting vector sources in the [responding slab](W17-SCREENED-SLAB.md) can be obtained from a supersymmetric representative even though the other slab fields need not commute. A full anomaly functional must also reproduce the non-invariant descent, higher current correlators and the coupling to the other multiplets. Those requirements are not met just by covariantizing the logarithm.

### Local tensor equation on the wall branch

There is also a direct test of the Green–Schwarz supermultiplet. With zero fermions and without curvature probes, the standard off-shell vector source for a neutral tensor has three-form Bianchi source proportional to $\operatorname{tr}F\wedge F$ and scalar source proportional to
$\operatorname{tr}(-F_{ab}F^{ab}/4+Y^{ij}Y_{ij})$, with the same trace combination as in the tensor coupling. See [Bergshoeff, Sezgin and Sokatchev (28)–(34)](https://arxiv.org/pdf/hep-th/9605087). For the gauge part of (1) take the indicated signed sum over blocks. If every source is supported in the same two-plane and obeys the same BPS projection, the four-form is zero by dimension, and the scalar source is zero **pointwise** since $F_{ab}F^{ab}=2\mathcal B^2$ and $Y^{ij}Y_{ij}=\mathcal B^2/2$. The tensorino source is zero. A constant tensor scalar and zero three-form solve these local sourced equations and the tensorino variation vanishes. This is a statement about background vectors in the tensor equations. It does not put the tensor-branch colour vector on shell independently, and a separate external curvature, string insertion or torsion source can invalidate the conclusion. Equation (9) below gives an explicit test with an external curvature.

## 3. A test at small distance from the Wilson wall

Take the smooth flux profile

$$
 \mathcal B_\ell(x)=P\frac{\ell}{(|x|^2+\ell^2)^{3/2}},
 \qquad \widehat{\mathcal B}_\ell=2\pi P e^{-\ell|k|}.
$$

The integral is $2\pi P$. This is the scaling profile of [the nonlinear core, §5](W17-CORE.md), with $\ell=H-a$. Use the profile itself as a test source. Distributional convergence of the earlier solution by itself would not justify applying this unbounded momentum multiplier to its remainder.

In the logarithmic scheme of (4) its linear moment response at the origin is

$$
 \mathcal M_3(0)=-\frac{24\eta K}{\ell^4}
                  \big(\psi_{\mathrm{digamma}}(4)-\log(\mu\ell)\big)P .
 \tag{6}
$$

Indeed the inverse transform involves $\int_0^\infty k^3e^{-\ell k}\log(k^2/\mu^2)\,dk$. Here $24K=81/(32\pi^3)$ for the interacting parent. A finite supersymmetric subtraction proportional to $k^2(\mathcal B^2-Y_i^2)$ changes the constant term in the bracket.

**What persists beyond linear response?** In a flat, scale-free conformal source problem, restrict to the single Cartan generator, one auxiliary direction and no other backgrounds. Assume a regular generating functional with the ordinary local scale Ward identity and no extra defect inserted at the origin or at infinity. The coefficient of the logarithm in the one-point function on a rescaled profile is then fixed at arbitrary source amplitude. The local anomaly is a dimension-six density. On this locus its terms relevant to a $Y_3$ derivative reduce to the quadratic two-derivative term. A cubic in a single triplet direction has no invariant symmetric rank-three $SU(2)_R$ tensor. A term linear in the triplet and quadratic in the magnetic field is R-forbidden. Commutators vanish. A purely magnetic term has zero auxiliary derivative. Thus from (4),

$$
 \ell^4\mathcal M_{3,\ell}(\ell x)
  =\mathcal M_{3,1}(x)+4\eta K\log\ell\,(-\Delta)\mathcal B_1(x)
 \tag{7}
$$

in units where the comparison width is one. This uses a fixed renormalization scale and a conformal subtraction up to finite dimension-six terms. It follows by first differentiating the scale Ward identity at independent sources, then imposing the BPS relation. The right side at $x=0$ has the logarithmic coefficient in (6), since $-\Delta\mathcal B_1(0)=6P$. The finite profile at unit width is undetermined by (7). A nontrivial bundle sector, an infrared state introducing another scale, or additional defect anomalies require separate terms or hypotheses. In particular (7) is not an assertion about the entire compact wall at finite expectation value.

**Consequence for a proposed matching.** If the only response added to $T_3(H)=c\mu_3$ were a nonzero constant times (6) or the logarithm in (7), a uniformly bounded classical wall moment could not match it at arbitrarily small widths. For example, in the classical two-link solution the $P$ projection of the real moment is bounded by a constant times $1/H$ in the scaling region and vanishes at its centre. The conformal response instead has a nonzero $\ell^{-4}\log\ell$ coefficient. This is a consistency test of extrapolating the smooth Higgs solution to the conformal regime. It does not identify a new force in the compact model. The Higgs-branch state, the gauged seven-plane and the core have been omitted from this conformal response.

## 4. The global bundle and a unit of flux

The magnetic weights tested here require the common centre. Use the tensor-branch hyper in $(\mathbf3_c,\mathbf{12})$, with conjugation of the colour block if the opposite convention is used. The subgroup tested in the three blocks is

$$
 \mathcal G=\frac{SU(3)_c\times SU(9)\times SU(3)_7}
 {\langle(\omega^{-1}I_3,\omega I_9,\omega I_3)\rangle},\qquad
 \omega=e^{2\pi i/3}.
$$

For the parent flavour quotient see [Ohmori, Tachikawa and Zafrir, §2.2](https://arxiv.org/pdf/1812.04637). For the tensor integrality criterion see [Heckman et al., §3](https://arxiv.org/pdf/2205.03411). The following is a test for this proposed gluing, without assuming that a projective flavour bundle on each site can be varied independently in the compact theory.

Take the diagonal weights

$$
 \begin{aligned}
 P_c&=(1,1,-2)/3,\\
 P_9&=(2,2,2,-1,-1,-1,-1,-1,-1)/3,\qquad
 P_7=(2,-1,-1)/3 .
 \end{aligned}
$$

They close jointly and give one minuscule seven-plane class. Reversing all weights gives the other. Their half norms are $(1/3,1,1/3)$. The gauge part of (1) therefore has integral level
$Q(P)=\tfrac12(|P_c|^2-|P_9|^2-|P_7|^2)=-1$. Adding a coroot changes this by an integer by the even root lattice and integral root pairings. Every joint cocharacter is an integral multiple of this one modulo coroots. Equivalently the two $1/3$ contributions cancel for the common centre obstruction squared. Omitting the colour twist would fail both the hypermultiplet and fractional-level tests.

Let $u$ be the Chern class of an ordinary line inserted through this joint circle. The flavour weight $P_{12}=P_9\oplus P_7$ has entries $2/3$ four times and $-1/3$ eight times. Hence

$$
 h_2=\tfrac83 u^2,\quad h_4=\tfrac89 u^4,\quad
 f_c=\tfrac23u^2,\quad X_4=-u^2+p_1/4+3r^2.
$$

Substitution in (2) yields

$$
 I_8(u)-I_8(0)=u^4-(p_1/2+4r^2)u^2 .
 \tag{8}
$$

As an independent check the hyper weights in this circle are eight $+1$, eight $-1$ and twenty zero. The adjoint colour vector has two $+1$, two $-1$ and four zero. The one-loop part is therefore $u^4/2-(p_1/4+r^2)u^2$. Equation (1) supplies the remaining $u^4/2-(p_1/4+3r^2)u^2$.

### Descent on an external flux sphere

Let the two-plane be closed by the vacuum framing to $S^2$ and introduce an independent formal four-dimensional background $v$. Put $u=m\eta+v$ on the product with $\int_{S^2}\eta=1$, $m=\pm1$. Pull $p_1$ and $r$ from the four-dimensional factor without an R twist on the sphere. This is a characteristic-class probe and needs no supersymmetry on a curved sphere. With $\eta^2=0$,

$$
 \boxed{\quad\int_{S^2} X_4=-2m v,\qquad
         \int_{S^2} I_8=m\big(4v^3-(p_1+8r^2)v\big).\quad}
 \tag{9}
$$

At zero external probes this particular tensor charge is zero. In a background with $\int_\Sigma v=1$ the same winding induces $-2m$ units of the wall tensor source on $S^2\times\Sigma$. The flux sign matters. The two opposite columns can cancel against **identical** probes if the relevant responses are combined, but cancellation of the sum is not sitewise cancellation. If the source is shifted by other coroot fluxes, its integer part must be recalculated.

The unbroken nine-block admits a further check. Turn on commuting $SU(3)\times SU(6)$ backgrounds in the eigenspaces of $P_9$. At $v=0$ the pure cubic flavour part of the descent is

$$
 m\,\frac{2\operatorname{tr}_3 F_+^3-\operatorname{tr}_6 F_-^3}{6}.
$$

Only $h_4/8$ contributes, since $\operatorname{tr}(P_9 F)=0$ for these blocks. This is the anomaly of two fundamentals of the first block and one antifundamental of the second in the indicated orientation. It constrains the combined localized spectrum and inflow. It does not infer those particles in the compact spectrum or a worldvolume action from their net anomaly.

## 5. What a boundary completion still owes

The candidate boundary now has three simultaneous tests. It must reproduce the parent normalization (3) in a conformal window, the response to the independent auxiliary source including (5), and the flux descent (9) when those bundles are allowed. The noncommuting Nahm solution on the interval supplies a classical profile, and the tensor-branch factorization supplies anomaly data. Neither computes the full generating functional on that profile with the common gauge fields dynamical. In particular the two-point identity cannot be used to set the moment response equal to zero or to replace the wrapped fivebrane's intrinsic tensor state by the wall tensor.

AI-generated research note. Internal checks only.
