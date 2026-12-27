# W17 · Smoothing the wall core and the sign of the wall gauge equation

26 December 2026 · [Core energy](W17-CORE.md) · [Quiver calculation](W17-QUIVER.md) · [Checks](check_w17_core.py)

## Statement

There are two distinct issues at the Wilson wall. A filling preserving the entire local $SU(9)$ has to hit a singular stratum of the Higgs cone. Allowing a charged field removes that singularity at arbitrarily small extra energy. In a reduced model in which $SU(9)$ itself obeys a planar vortex equation, the zero of the completed energy **cannot be attained** with the specified minuscule splitting and asymptotic vacuum. There is a minimizing sequence with spreading gauge flux.

In all statements the bulk magnetic source remains prescribed. The word smooth here refers to the wall field avoiding the singular target and being regular in local gauge frames. The ten-dimensional dynamical wall and the six simultaneous sites are not identified with six independent planar gauge theories.

**Follow-up.** The [ten-dimensional wall calculation](W17-WALL-SPREADING.md) realizes these six planar traces with one smooth connection and gives strict descent for a specified finite-width moment coupling. The [degree-flag argument](W17-WALL-FLAG.md) extends the ideal sign test to a holomorphic wall with internal curvature. The regulator qualifications in that note matter.

## 1. Model and square identity

Use [the slab energy and notation](W17-CORE.md). Assume the compact flavour action on the cone is $SU(12)/\mu_3$, with the diagonal cube root in $SU(3)\times SU(9)$ acting trivially. At the wall take a nine-block connection $A^9$, and use it also in $Dq$. Write $F^9=F^9_{12}$ and let $R_9$ be the traceless real nine-block moment. Add

$$
 \frac1{2e^2}\int_{\mathbb R^2}\big(|F^9|^2+e^4c^2|R_9|^2\big),
 \qquad e>0 .
$$

By the same Kähler identity, (8) of the core note now has the additional square

$$
 \frac1{2e^2}\int |F^9+e^2cR_9|^2. \tag{1}
$$

Use $D=d-iA$ and $\iota_{\xi_A}\omega=-d\langle R,A\rangle$. The sign is fixed by $\omega(D_1q,D_2q)=d(\lambda(Dq))_{12}+\langle R,F_{12}\rangle$. The model may also include a nonnegative complex nine-block moment potential, zero on the trials below. For general background see [Cieliebak–Gaio–Salamon on moment-map equations](https://arxiv.org/abs/math/9909122) and [Mundet i Riera on stability](https://arxiv.org/abs/math/9901076).

## 2. A smooth target for a charged filling

First justify using the full moment as a local orbit coordinate. At the principal fixed point the [quiver proof](W17-QUIVER.md) gives tangent

$$
 6\mathbf1+2(V+V^*)+\Lambda^2V+\Lambda^2V^*,\qquad V=\mathbf9 .
$$

Under $SL_9$, the Lie algebra of $SL_{12}$ has only trivial, adjoint and fundamental or dual summands. Consequently the orbit dimension is at most $6+36=42$. Its moment orbit has partition $[3,1^9]$ and dimension $144-(10^2+1+1)=42$. Thus the Lie stabilizers agree. The nilpotent centralizer in $SL_{12}$ is connected: its reductive quotient comes from $(a,B)\in GL_1\times GL_9$ with $a^3\det B=1$, which is connected, and its unipotent radical is connected. The moment therefore has a single-valued equivariant inverse on this orbit through our point. Its lift lies entirely in the smooth part of the parent cone.

In the upper frame of the core note write the two links of the three-block moment as $x,y$ including their phases. For $P=(2,-1,-1)/3$ set

$$
 M=xE_{12}+yE_{23}+\sigma E_{42}.
$$

For $P=(1,1,-2)/3$ use $\sigma E_{24}$ instead. These matrices have the same projected three-block moment and zero complex nine-block moment. In the first case rank two and nonzero square hold when $y\ne0$ and $|x|^2+|\sigma|^2>0$, even at $x=0$. In the second case exchange the links. Thus the inverse above supplies the desired smoothing. It suffices to turn on just one charged component.

The real moment along the ordinary chain, in the full twelve-block algebra, is $(u,v-u,-v,0^9)$ by (3) of the core note. Indeed the nine-block traceless component vanishes by invariance. The commuting block scalar also fixes the point by equivariance of the orbit lift, so its pairing vanishes by dilation. For the first smoothing replace $|x|$ in (3) by $X_0=\sqrt{|x|^2+|\sigma|^2}$ and conjugate by a compact rotation of coordinates 1 and 4. The new projected three-block real moment is

$$
 R_3^\sigma=\operatorname{diag}\left(u |x|^2/X_0^2,v-u,-v\right)_0,\qquad
 R_9^\sigma=u\,|\sigma|^2/X_0^2\,(E_{44}-I_9/9).
$$

Here $E_{44}$ in the second expression denotes the first spectator projector in the nine-block. The other case rotates coordinates 3 and 4 using $Y_0^2=|y|^2+|\sigma|^2$ and replaces $-v$ by $-v|y|^2/Y_0^2$, with nine-block coefficient $-v|\sigma|^2/Y_0^2$. The real response of the gauged block must be adjusted even though its complex moment did not change.

## 3. Trials with energy tending to zero

Fix $a\in(0,H)$ and the solution of the core note. For the first charge take

$$
 Q=\tfrac13\operatorname{diag}(2,2,2,-1,-1,-1,-1,-1,-1),\qquad
 A^9=Q\,\frac{\rho^2}{\rho^2+L^2}\,d\theta ,
$$

with the first nine-block entry at coordinate 4. For the second take $-Q$ instead, denoting the signed version by $Q$ in both cases. Its exponential at $2\pi i$ agrees with that of $P$. The flux is $2\pi Q$, the norm squared of $Q$ is two, and the curvature is $2 Q L^2/(\rho^2+L^2)^2$. In particular $\int |F^9|^2=4\pi\|Q\|^2/(3L^2)$.

Choose $\eta>0$ fixed in consistent length units and put

$$
 \sigma=\eta\,e^{\mp h_2(H)}\rho^{-1/3}(\rho^2+L^2)^{-1/3}, \tag{2}
$$

where the minus sign is for $E_{42}$, the plus for $E_{24}$. There is no angular phase in the regular frame. To check holomorphicity, a component of angular winding $n$ and connection coefficient $\mathcal A_\theta$ satisfies $\partial_\rho\log |f|=(n-\mathcal A_\theta)/\rho$. For $E_{42}$ use $\mathcal A_\theta=A^9_{44,\theta}-A_{22,\theta}$ and for $E_{24}$ its negative with the corresponding signed fields. This gives (2). The moment inverse is holomorphic and equivariant so $D_1 q+I_3D_2 q=0$. Near the centre the $\rho^{-1/3}$ is cancelled by the logarithm in $\mp h_2$, leaving a nonzero value for each finite $L$. At infinity $\sigma=O(\rho^{-1})$, with combined transition weight one. The fields extend in the outside frame with charged leading term proportional to $1/z$. The winding is paired in the centre, and there is no multivalued physical component.

Keep $A,X$ in the slab. Change $\Phi$ by

$$
 \delta\Phi(z,s)=c\,\chi(s)\big(R_3^\sigma(z)-R_3^0(z)\big)
$$

with a smooth cutoff supported strictly above the source and equal to one at $H$. This restores the exact wall moment condition. At fixed $a$, as $L\to\infty$,

$$
 \|R_3^\sigma-R_3^0\|_{H^1(\mathbb R^2)}
       +\|R_9^\sigma\|_{L^2(\mathbb R^2)}\longrightarrow0 . \tag{3}
$$

For details, take the first case. Near zero $|x|$ is comparable to $\rho$ with bounded derivative, $|y|$ is bounded away from zero and $\sigma$ is a bounded regular factor times $\eta L^{-2/3}$ with bounded logarithmic derivative, for $L\ge1$. In (3) of the core note the potentially singular factors are $(|x|^2+|\sigma|^2)^{1/3}$ and its product with $|x|^2/(|x|^2+|\sigma|^2)$ or the complementary fraction. Their derivatives are bounded by $C(1+\rho^{-1/3})$, square integrable in a disk. At large radius the two original magnitudes tend to positive constants, and the differences and their radial derivatives are $O(\rho^{-2})$ uniformly for $L\ge1$ by (2). On intervening compact annuli everything converges smoothly. This proves (3) by dominated convergence. The second case uses the other link.

The extra slab squares are controlled by the squared $H^1$ norm in (3), since $X$ is bounded on the cutoff support. The wall derivative square remains zero and (1) tends to zero. At the wall centre the lifted map is regular and stays off the singular locus. The homogeneous primitive in the integration by parts vanishes there on the shrinking circle by regularity and at infinity by covariant decay. The slab solution used as input has only finite Hölder regularity at the old wall centre. If classically smooth trial data there are desired, one can smooth the regular part of $h$ in a small upper patch after extracting $P\log\rho$ in the regular frame. In detail the regular part is in local $H^2$ up to the top: the Neumann data are in local $H^1$ by the derivative bound above and the volume forcing is bounded. Approximate in $H^2$ and uniformly by smooth radial functions. Rebuild $A,X$ by (4) of the core note and the wall lift by (2). At fixed finite $L$ the chain never degenerates, so these traces converge in $H^1$ locally for $q$. Use the **new** wall value of $cR_3^\sigma$ minus the new trace of $D/s-h_s$ as the top correction, extending the difference from the old correction by a bounded $H^{1/2}$ to $H^1$ right inverse of the trace in the upper patch. Equivalently approximate the already corrected $\Phi$ in $H^1$ with the prescribed smooth converging traces. These approximations cost arbitrarily little in (1) and the slab squares, and leave the interior source unchanged.

## 4. Why zero is unattainable in the reduced gauged model

The following obstruction allows arbitrary wall fields, beyond the preceding one-component family. Impose the usual vacuum framing at spatial infinity with the following precise asymptotic hypotheses.

- A zero of the squares would give a holomorphic wall section on the compactified plane $\mathbb P^1$ with value at infinity in the complex vacuum orbit. The paired bundle has holomorphic splitting cocharacters $(P,Q)$, where $P$ is minuscule as above and $Q$ is **any** trace-zero nine-block splitting with the matching centre. Use weights so a component of total weight $d$ is a section of $\mathcal O(d)$. The projective degrees are differences of ordinary degrees after removing the mean. The metric extends in the compactifying frames, or satisfies the corresponding degree formula with no boundary defect.
- Use the cone moment hypothesis on strata, including continuous Hamiltonian extension to limits of complex one-parameter subgroups. For the argument it is enough that the norm-square monotonicity for moment pairings holds along those flows. The regular sections of interest lie in the smooth part. Assume a finite-flux curvature with the integrals below defined.

The splitting hypothesis holds for a single minuscule Hecke modification of a holomorphically trivial incoming three-block. Up to a common line twist a modification of length one at one point takes the kernel of a nonzero quotient of the fibre onto a line, or its dual operation. A constant change of basis puts the quotient on one coordinate. This yields $\mathcal O(-1)\oplus\mathcal O^2$ or its dual, giving the two indicated trace-free cocharacters. In the explicit construction the lower bundle is trivial and the upper weight is read off from (4) and the framing at infinity. A centre residue alone does not prescribe a holomorphic splitting. See [Martens–Thaddeus](https://arxiv.org/abs/1210.8161) for the underlying projective-line splitting theory.

### A local coordinate bound at infinity

We need only enough functions for a local embedding near the vacuum, not a degree bound for generators of the whole cone. In the splitting frame, the three-block matrix at infinity preserves the higher-degree subspace because all entries of negative degree vanish. A regular nilpotent has a unique invariant subspace of the specified dimension. By a constant flag-preserving change at infinity we can use Jordan form. Such a change extends to a bundle automorphism because each allowed matrix coefficient has nonnegative degree and the evaluation at infinity is onto the corresponding parabolic. The nine-block still fixes the point.

The nonwinding Jordan link has weight zero and is nonzero at infinity. It is constant on the sphere. Normalize it to one and label it the 12 pivot, relabelling the other special index 3. In these coordinates $P=\pm(-1,-1,2,0^9)/3$ on the parent. Use the pivot chart of [the quiver calculation, §§2–7](W17-QUIVER.md). Its affine coordinates can be taken from the moment matrix. On its transverse factor the orthogonal moment $J$ and spinor $S$ together give an immersion at the vacuum. Indeed $\ker dJ$ is the symplectic orthogonal of the spin orbit tangent and hence equals that Lagrangian tangent. The derivative of $S$ is injective on it. This applies to both orientations. For the opposite link the vacuum is fixed under the opposite extremal grading $5d+3\ell$ by homogeneity and equivariance of the nilpotent lift. The one-dimensional equality spaces in the proof then put it on the opposite pure spinor line, with nonzero link.

All these local functions are regular on the pivot level, and the projection to the transverse factor is equivariant for the tori used here. The moment entries have $P$-weights of absolute value at most one. On the ten orthogonal vector axes the $P$-values up to overall sign are

$$
 (1/2,-1/6,\ldots,-1/6).
$$

Indeed the centralizer coefficient of $\operatorname{diag}(-5,-5,1^{10})$ is $1/15$ in the displayed positive ordering, acting as $-3/2$ on the vector block, and the remaining traceless ten-block has values $3/5,-1/15,\ldots,-1/15$. The roots therefore have absolute weight at most $2/3$ and the half-spin weights at most $(1/2+9/6)/2=1$.

### The sign contradiction

Each of these functions of negative $Q$-weight has total degree strictly less than one and integral. Its value at infinity vanishes by $SL_9$ invariance. It therefore vanishes as a section everywhere. The immersion implies that **all** affine coordinates of negative $Q$-weight vanish along the section in the splitting, even if they were not in this short list. To see this, choose independent weight coordinates from the immersion and centre them at the vacuum, which is fixed by $Q$. A holomorphic function of negative $Q$-weight has near that point a convergent series every monomial of which needs a negative coordinate, by the compact circle action. It vanishes on the section near infinity. Analytic continuation gives the assertion on the whole sphere, applied to regular weight functions on the parent.

Sort the eigenvalues of $Q$ decreasingly and let $\mathcal Q$ have those eigenvalues on the successive metric-orthogonal pieces of the holomorphic degree flag. Passing to a metric flag frame uses the parabolic preserving the flag, which can only maintain or raise weights. Thus at each point $\exp(t\mathcal Q)q$ has a limit for $t\to-\infty$, seen in any equivariant affine embedding. This limit is fixed by the circle and has zero moment pairing by homogeneity. Along the flow the derivative of the pairing is the squared Killing norm. Hence

$$
 \operatorname{tr}(\mathcal Q R_9)\ge0.
$$

On the other hand the subbundle curvature inequality gives

$$
 \int\operatorname{tr}(\mathcal Q F^9)\ \ge\ 2\pi\|Q\|^2>0 . \tag{4}
$$

Indeed for each initial subbundle the projection of the ambient curvature integrates to its degree times $2\pi$ plus the squared second fundamental form, using the Hermitian curvature convention. Subtract the mean degree for a projective lift, multiply by consecutive nonnegative eigenvalue gaps and sum. The right side telescopes to (4). Nontrivial common centre forces $Q\ne0$. This contradicts $F^9=-e^2cR_9$.

Thus the zero infimum given by §3 has no smooth attaining configuration in this model and asymptotic class. On a finite-area sphere of area $\mathcal A$, for holomorphic data with the same vacuum value and splitting, (1) alone costs at least $(2\pi)^2\|Q\|^2/(2e^2\mathcal A)$ by Cauchy–Schwarz. The bound disappears in the plane limit. No such estimate for arbitrary nonholomorphic data is inferred.

## 5. Physical interpretation and audit

This proves a spreading channel for a reduced **wall contribution**. The interior magnetic source and its centre transition are retained throughout. The wall trial does not erase the mixed characteristic class of a complete sheet. Nonattainment of a BPS energy bound does not preclude a metastable higher-energy critical point. A microscopic conversion, or a model with internal wall curvature, different holomorphic splitting, additional currents or multiple interacting sites can evade the sign test. In particular the physical gauge group is obtained from several local centralizers and the ten-dimensional gauge field also varies in internal directions.

The relevant prior methods are Hecke modifications, the projective-line splitting theorem and the moment-map stability inequality. The model-specific step above is the local weight bound from the quiver immersion, together with the centre-paired smoothing sequence. The literature check is targeted. The [script](check_w17_core.py) tests weights and conventions, not compact-vacuum identifications or the analytic proof.

AI-generated research note. Internal audit only.
