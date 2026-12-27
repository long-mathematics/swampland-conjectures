# W17 · A strong-coupling boundary for the six occupied sites

26 December 2026 · [Paper II](papers/heterotic-fivebranes.tex) · [Seven-plane setup](W17-DEFECT.md) · [Quiver proof](W17-QUIVER.md) · [Checks](check_w17_boundary.py)

**Result.** The proposed strong-coupling Higgs branch passes the principal-pole boundary test that fails on the weak tensor branch. In the model there is a real, translation-invariant Nahm vacuum preserving $SU(9)$. The transverse spectrum has precisely two fundamentals and one antisymmetric hypermultiplet. Both signs of the required order-three winding have finite boundary sigma-model energy. A filling preserving the local $SU(9)$ has to reach a **singular** Higgs-branch stratum. This last qualification matters for the existence of a physical endpoint.

## 1. Which completion is being tested?

The six occupied sites of the Reece–Rudelius (RR) Wilson generator have local algebra $\mathfrak{su}(9)$ at wall one and $\mathfrak e_8$ at wall two. See the [lattice and endpoint calculation](W17-DEFECT.md) for the choice of columns, signs and global-form test. Work separately at one site. Make the following physical assumptions.

1. At the unbroken wall $s=0$ take a principal Nahm pole for the seven-dimensional $SU(3)$ algebra. At $s=H$ use the local $3'$ orbi-instanton theory with gauge instanton number $8/3$ in the positive convention. Couple to the three-dimensional **flavour block** of $SU(12)$, distinct from the tensor-branch colour group. This instanton number and this choice of the opposite terminus require input beyond the flat shift.
2. Use its proposed magnetic quiver for the protected complex Higgs branch $X$ and the usual hyperkähler cone structure, with the compact flavour action triholomorphic and the R-symmetry rotating the triplet. Use the moment-map coupling $T_i(H)=c\mu_i$, $c>0$, in the conventions below. For the disk energy use a continuous moment map on the stratified cone, Hamiltonian on each stratum.
3. For the magnetic application allow the projective seven-plane bundle compatible with the common order-three centre. The standalone simply connected group would exclude the unit cocharacter.

The quiver follows from [Mekareeya–Ohmori–Tachikawa–Zafrir, (4.2)–(4.6)](https://arxiv.org/abs/1707.04370), using $N_3=1$, $n_{3'}=1$ and the length-two tail. Their discussion of (4.12) gives the triplet coupling. The global-form evidence is in [Ohmori–Tachikawa–Zafrir, §2.2](https://arxiv.org/abs/1812.04637). [Gaiotto–Witten, §§2.3, 3.3, (3.79)](https://arxiv.org/abs/0804.2902) give the Nahm and boundary-moment prescriptions. The application to this compact pair of walls is conditional. In particular the old anomaly and D-brane descriptions in [Kaplunovsky et al., §5.1](https://arxiv.org/abs/hep-th/9912144) and [Gorbatov et al., conclusions, item 9](https://arxiv.org/abs/hep-th/0108135) do not jointly supply these assumptions.

## 2. The vacuum

On the weak branch preserving $SU(9)$ leaves only two three-by-three maps with $AB$ scalar. The traceless part of $BA$ squares to zero. Complex Nahm transport from a principal pole requires nonzero square. This was the obstruction in [the preceding calculation](W17-DEFECT.md).

On the strong branch the [quiver proposition](W17-QUIVER.md) gives an $SL_3$ nilpotent cone inside the $SL_9$ fixed locus. Its regular orbit is smooth in the parent and fills the local fixed locus. Its complex flavour moment is the nilpotent itself. The proof first takes a minimal slice in the **twelve** coordinates. Its enhanced $\mathfrak{so}_{20}$ and a pure spinor produce the second Jordan link. The physical pole instead slices the **three** flavour coordinates. Conflating the two slices would remove the wrong number of modes.

### The real equation and sign

Use Hermitian $\mu_i$, $N=\mu_1+i\mu_2$, $R=\mu_3$. Normalize the invariant pairing by the fundamental trace and use $\iota_{\xi_A}\omega_3=-d\operatorname{tr}(AR)$, where $\xi_A$ generates $\exp(i\theta A)$ and $\omega_3(v,w)=g(I_3v,w)$. Pick the regular fixed point with

$$
 N=\sqrt2(E_{12}+E_{23}),\qquad D=\operatorname{diag}(1,0,-1).
$$

The circle rotating the complex moment by $e^{i\theta}$ and the compact flavour action $\exp(i\theta D)$ give the same curve locally by injectivity of the moment on the smooth fixed locus. Thus $R=\operatorname{diag}(a,b,d)$ commutes with $D$. Small R-symmetry rotations remain in that locus. The twistor moment $N+2zR-z^2N^\dagger$ is therefore nilpotent for all $z$, since this holds up to a scalar near zero and the traces are polynomial. The quadratic and cubic traces give

$$
 a+b+d=0,\qquad a^2+b^2+d^2=2,\qquad b(2ad-1)=0.
$$

If $ad=1/2$ the squared sum is at least three. Hence $R=\pm D$. Along $\exp(tD)$ the derivative of $\operatorname{tr}(DR)$ is $\|\xi_D\|^2>0$ by the moment convention. This curve coincides locally with dilation by $e^{t/2}$ because their complex moments agree. Thus $R=D$.

Let $J_i$ be the resulting spin-one matrices. In temporal gauge the solution is

$$
 T_i(s)=J_i/s,\qquad T'_1=i[T_2,T_3]\quad\text{and cyclically}.
$$

The right end of a left interval contributes $-T_i(H)$ to the gauge moment, by integration by parts with covariant derivative $\partial-iA$. Dilate the boundary point by $(cH)^{-1/2}$. All three real boundary equations now hold. This solves the vacuum equations for every $H>0$ in the stated model.

### Spectrum and the discrete group

The orbit has complex dimension six and the principal Slodowy slice in the three-block is transverse to it. Equivalently the framed pole interval contributes the group and principal slice in complex Nahm data, and gauging at $H$ cancels the group factor and sets the endpoint moment in the slice. There is no continuous pole centralizer to divide out again. The resulting local complex dimension is $114-6=108$. The tangent is

$$
 2(\mathbf9\oplus\overline{\mathbf9})\ \oplus\
 \mathbf{36}\oplus\overline{\mathbf{36}} .
$$

This is 54 quaternionic dimensions, with no neutral tangent. It agrees with the local shifted shells and oscillator multiplicity in the [RR site calculation](W17-DEFECT.md) and the unprojected $SU(9)\times E_8$ entry of [the heterotic spectrum, Table 2](https://abhirammk.github.io/papers/k3t2z3.pdf). It is a tangent calculation before any extra discrete gauging or compact identifications. The common stabilizer of the three $J_i$ in $SU(3)$ is its centre. On the fixed vacuum this centre acts trivially, since $(\omega I_9,\omega I_3)$ is trivial. It acts on fluctuations as an inverse $SU(9)$ scalar. A decision to gauge a discrete remnant or correlate bundles has physical consequences.

## 3. Independent perturbative anomaly check

Test the boundary SCFT using its tensor branch, without the quiver Hilbert series. Use formal Chern roots, $p=p_1(T)$, $r,-r$ the roots of the diagonal $SU(2)$ combining R-symmetry with the principal flavour embedding. Let $u$ couple to $\operatorname{diag}(3I_3,-I_9)$ on flavour. This is a useful continuous background of the local model. No compact massless $U(1)$ is assumed. Let $f=\operatorname{tr}_{\mathbf3}F_c^2$ in colour, $g_j=\operatorname{tr}_{\mathbf9}F^j$ and $g=g_2$. Define

$$
 A_8=\frac{7p^2-4p_2(T)}{5760},\quad
 K(E)=\dim(E) A_8-\frac p{48}\operatorname{tr}_E F^2+
 \frac1{24}\operatorname{tr}_E F^4 .
$$

Use $K$ linearly on characters. Write $\chi_j$ for the dimension-$j$ character of the diagonal $SU(2)$, so $\chi_2=e^r+e^{-r}$. For even traces a complex hyper can be represented by either conjugate. Put $L=e^{-u}\mathbf9+e^{3u}\chi_3$, with $\operatorname{tr}_L F^2=g+36u^2+8r^2$. In the tensor-branch prescription of [Ohmori–Shimizu–Tachikawa–Yonekura](https://arxiv.org/abs/1408.5572) the restricted polynomial is

$$
\begin{aligned}
 I={}&K(\mathbf3_c L)-K(\mathrm{ad}_c\,\chi_2/2)
 +\frac{23p^2-116p_2(T)}{5760}+K(\chi_2/2)-A_8\\
 &+\frac18\big(f-\operatorname{tr}_L F^2+p/2+6r^2\big)^2 .
\end{aligned}
$$

The last term is fixed here by colour cancellation for the single tensor with pairing one. Indeed $\operatorname{tr}_{\mathbf3}F_c^4=f^2/2$ and the adjoint second and fourth traces are $6f,9f^2$. Expanding gives the exact identity

$$
 \boxed{I=K\big(e^{-4u}\mathbf9\,\chi_2+e^u\Lambda^2\mathbf9\big)
           + K\big((\chi_2+\chi_4)/2\big).} \tag{1}
$$

The exterior-square second, third and fourth traces are $7g,5g_3,g_4+3g^2$. The first term in (1) uses the shifted grades of the quiver tangent, with the hyperino weights one below scalar grades. The second is precisely the orbit contribution from $\mathrm{ad}\,\mathfrak{sl}_3=\mathbf3+\mathbf5$ under the principal embedding, using the Goldstone rule of [the Bestiary, (4.4)](https://arxiv.org/abs/2312.13347). It contributes $3A_8-11pr^2/48+83r^4/24$. Dropping it before comparing the **parent** gives an incorrect identity. The gravitational count is $36-8+29=57=54+3$.

This compares the parent with its transverse and orbit modes. Assigning boundary anomalies in the full interval also requires seven-dimensional inflow and the boundary conditions of the fermions. Equation (1) neither derives those conditions nor determines a torsion-valued tensor anomaly.

## 4. A compulsory singularity for the unit charge

The regular fixed orbit is $SL_3/(\mu_3\cdot U)$ with $U$ the two-dimensional connected unipotent centralizer. Thus its fundamental group is $\mathbb Z/3$. Here $\mu_3$ denotes the group of cube roots. The compact triplet orbit $PSU(3)$ has the same winding. The two weights

$$
 P_+=\operatorname{diag}(2,-1,-1)/3,\qquad
 P_-=\operatorname{diag}(1,1,-2)/3
$$

are opposite up to Weyl symmetry. They exponentiate to $\omega^{-1}$ and $\omega$ respectively. Both pair to one with $D$. For the normalized vacuum the holomorphic disks on the three-block are

$$
 N_+(z)=\sqrt2(zE_{12}+E_{23}),\qquad
 N_-(z)=\sqrt2(E_{12}+zE_{23}),\qquad |z|\le1 .
$$

Compose with the closed embedding of the quiver proposition. On the punctured disk these are the actions of $z^{P_\pm}$, single-valued because the centre fixes the point. Their boundary loops generate opposite classes. At zero they have Jordan type $[2,1]$, on the singular locus of the **parent**. More precisely each centre is a translate and rescaling of the vertex of the 92-complex-dimensional first slice in the proof. To see this, put the surviving link in position 12 and normalize it to one. The point is fixed by the Kazhdan dilation by equivariance and homogeneity of the embedding. The positive grading of that slice has only its vertex fixed. Thus the local transverse modes there have the orthogonal moment and half-spinor characters computed in the proof. Any continuous $SU(9)$-fixed filling confined to smooth points would stay in the same regular orbit: that orbit is open in the smooth fixed locus by transversality and closed there because its two lower orbits are singular. Its fundamental group forbids the filling. Leaving the local $SU(9)$-fixed sector can invalidate this argument.

**Flux consequence.** Compactify the external transverse plane by the vacuum framing and assume there is no other outgoing flux. On $S^2\times[0,H]$ with a small ball about the source deleted, the obstruction to lifting a $PSU(3)$ bundle to $SU(3)$ is a class in $H^2(-;\mathbb Z/3)$. Evaluation on the oriented boundary is zero. The principal pole reduces the projective bundle at zero to the trivial stabilizer. Consequently wall one carries the unit link class, up to orientation, at every interior height of the source. A section on that sphere taking values everywhere in the regular fixed orbit would reduce the projective complex bundle to the contractible group $U$, impossible. This is a topological transfer statement, with the common-centre bundle assumption of §1. It fixes neither a continuous flux density nor a rate of wall absorption. In particular it cannot replace the mixed wall characteristic class of [Paper II](papers/heterotic-fivebranes.tex) by a smooth change supported at isolated internal points.

### What the disks cost

Write $q(z)$ for either disk after the vacuum rescaling and $P$ for its weight. On an annulus $\partial_\theta q=\xi_P$, and holomorphicity gives the ordinary Dirichlet energy in the normalization $\tfrac12\int |dq|^2$ as

$$
 E_{\epsilon,1}
 =\int q^*\omega_3
 =2\pi\,[\operatorname{tr}(P\mu_3(q(\rho)))]_{\rho=\epsilon}^{1}.
$$

Here $\mu_3$ is again the real moment. The centre point is fixed by this circle. The pairing is zero there by homogeneity and the Hamiltonian identity along its fixed dilation ray, using the stratified-moment assumption. Continuity therefore gives $E_{0,1}=2\pi/(cH)$. This is the bare disk kinetic term. It is finite even though the disk hits the lower stratum. One can attach an angular connection equal to zero near the centre and $P\,d\theta$ outside a larger circle, keeping the vacuum loop radially constant outside. The transition has finite gauge and covariant scalar energy on a compact annulus and zero covariant derivative outside. This gives finite **boundary** trial data. It imposes no dynamical wall current equation, and the bare disk value is not a lower bound for gauged configurations.

## 5. Audit and status of W17

- The [quiver derivation](W17-QUIVER.md) checks the nonzero moment component using brackets and a differential test. A Hilbert series with an allowed operator would not alone imply a principal moment.
- The [script](check_w17_boundary.py) checks all 32,659,200 elementary charge layers of the reduced quiver, its low characters, the transfer recursion at exact rational values, direct background sums through degree nine at four ranks, the nonzero leaf bracket, the polynomial identity with formal backgrounds, the real moment traces and both disks. Run it with Python 3, NumPy and SymPy.
- The orbi-instanton dictionary, the orthogonal spinor spectrum, the principal slice prescription, the twisted matter and the Goldstone anomaly rule have prior sources cited here and in the proof. The application tested here is their simultaneous realization on this particular fixed component and its two centre disks. This is a targeted priority check with no claim of exhaustive priority.
- The conclusion about forced singularities applies site by site under the local symmetry and bundle assumptions. The compact Wilson line preserves a smaller common group. A solution that excites charged modes, modifies the global bundle, or changes the terminus requires a separate analysis.

**What remains.** The calculation identifies a candidate boundary vacuum and the precise extra sector a symmetric filling encounters. It does not prove that the compact wall realizes the candidate or that the singular filling lifts to a finite-renormalized-energy solution of the coupled seven-plane, wall and fivebrane equations. The intrinsic three-primary tensor phase, interaction with a displaced source, and the energy of charge conversion remain independent tests. The cancellation of the isolated self-force in the [matched Cartan calculation](W17-DEFECT.md) assumes commuting fields and cannot be imported into this principal-pole background. The [transfer barrier](W17-TRANSFER.md) still requires its energy hypotheses. The W17 confined-monopole conjecture remains open.

AI-generated research note. Internal adversarial checks only.
