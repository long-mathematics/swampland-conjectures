# Quantizing a slice of the joined initial data

**29 December 2026.** We can realize the [two profile spaces](profile-levels.md) on **one closed spatial five-brane**, with no periodic identification of the two ends of a straight leg. Use short straight collars at the turns. Separate the variation of the longitudinal flux from the variation of the holomorphic curve. Then the symplectic form on the profile slice is exactly the signed sum of the two arm forms, with a computable common effective length. There are no turn terms coupling the profiles. The pullback of the initial energy is also additive, with analytic rotation-invariant corrections of bounded size at the ends.

With the [normal ordering specified here](profile-levels.md#1-the-model) the product vectors retaining the nonintegral phase are approximate energy eigenvectors for this **restricted Hamiltonian**. Their error stays small through times $o(\sqrt L)$ at fixed nonzero small internal moment. This is not yet quantization of the full five-brane. In particular fixed spatial shapes of the turns are built into this slice. They can accelerate in the full probe dynamics.

## 1. The data

Use [the joined construction](moving-caps.md) and take $z$ periodic with length $Z$ as a regulator for the spectator. One can also read the classical formulas per unit length in $z$. The other longitudinal coordinate $\ell$ runs around the stadium curve. Let $s$ run around the transverse circle and use a smooth identification of the curve family over a small regular disk centered at zero. The spatial manifold is
$$
                 S^1_z\times S^1_\ell\times P_0,\qquad
                           P_0=S^1_s\times C .
$$
Fix a real $c>0$ and a positive integral flux label $N$. Put $I_*=N\mu c$. Choose two independent small smooth mean-zero internal profiles $w_i(s)$ in the parameter disk. On the straight portions of length $L$ take
$$
               R_i^2=\frac{I_*-I_{\rm int}(w_i)}{2\pi A_C},\qquad
               \beta_i=\frac{R_i^2+|V_i|^2}{c}\,J\wedge ds .
$$
The exterior positions are the oppositely oriented circles of [the signal calculation](moving-signal.md#1-matching-radii-and-reflecting-electric-densities), now allowing different radii. Both top forms $\beta_i$ have integral $N\mu$. Use $\beta_0$ and $R_0$ for the same formulas with the zero profile. Denote by $\epsilon_i=1,-1$ the two signs for the longitudinal flux, in the order of the two arms.

On each turn use the following sequence, going first from an arm to the rounded part. The reverse sequence joins the next arm. All tapers are smooth with constant collars.

1. On a straight interval of length $d$ keep $R_i,w_i,\beta_i$ fixed. Taper the coefficient $b=\epsilon_i$ to zero as $\epsilon_i\kappa(q)$ with $q$ the distance along the interval, $0\le\kappa\le1$. Here the three-form is $B=\beta_i+b c\,dz\wedge d\ell\wedge ds$.
2. On a second straight interval keep $b=0$. Contract $w_i$ to zero by multiplication by a smooth cutoff and interpolate $R_i$ to $R_0$. Independently put $B=\beta_0+d_{\rm sp}(\lambda\tau_i)$ with $\lambda$ tapering from one to zero and $d_{P_0}\tau_i=\beta_i-\beta_0$. Use the linear primitive $d^*\Delta^{-1}$ on exact forms for a fixed circle-invariant product metric on $P_0$. This includes the mixed correction containing $d\lambda$.
3. Make the rounded part independent of both profiles, with $w=0$, $R=R_0$, $B=\beta_0$. Use sufficiently widely spaced turns for uniform embeddedness.

The field is closed. Its class is exactly $[\beta_0]$. Indeed the coefficient $b$ has zero integral over the closed $\ell$ direction since both lengths and tapers match. Thus $b\,d\ell$ is exact, even with compact $z$. There is no extra longitudinal three-period. The two absolute flux integers of an isolated periodic arm need not be separately conserved on this connected manifold. Only the common label $N$ is used as an independent nonzero compact period. The map to $X$ still factors through the curve family over a disk. The cap functional for one turn is $P_Q(w_1)-P_Q(w_2)$ up to overall sign, writing $P_Q(w)$ for the boundary integral of the disk primitive. It is unchanged by this choice of contraction.

## 2. Symplectic pullback

Use zero embedding velocity and the electric field determined by the probe constitutive equation, including on the turns. The resulting canonical one-form on the profile slice, modulo an exact differential, is
$$
              -\Lambda_{\rm eff}
                   \big(\theta_g(w_1)-\theta_g(w_2)\big),
 \qquad \Lambda_{\rm eff}=T_5 Z\left(L+2\int_0^d\kappa(q)\,dq\right).  \tag{1}
$$
Here $\theta_g$ is the [internal one-form](profile-form.md#2-pullback-of-the-kinetic-one-form). To verify the field term, fix the tensor coordinates relative to a reference flux. The variations of the spatial field are exact with potentials pulled back from the four-dimensional factor $S^1_\ell\times P_0$. Indeed use $\tau_i$ on a leg and the first collars, $\lambda\tau_i$ on the second collars, and zero on the bends. The two-form potential variation wedged with any part of $B$ on that four-dimensional factor vanishes by degree. The part containing $dz$ is fixed independently of the profiles, so its contribution to the one-form is exact.

For the embedding term recall that the momentum at rest comes solely from the shift, with contractions $\tfrac12(\iota_j B)\wedge B$. Wherever $b=0$, all these products vanish by support in the four-dimensional factor. Thus even the mixed terms of the flux interpolation produce **zero** canonical momentum there. On the remaining intervals the calculation of the arm momentum still applies, with signed skew product $b$ instead of a constant sign. It uses the shift derivative, which is independent of the electric constitutive derivative. Variations of the external radius are radial and orthogonal to the angular velocity, so drop out. Integrating gives exactly (1).

By the analytic coordinate change on each mean-zero slice this is a nondegenerate two-form after taking the exterior derivative, in the sense of a weak symplectic form on the loop spaces. For example the constant leading operator is a nonzero multiple of $\partial_s$ there. The fixed mean and the external angular marking matter. Rotating only the internal profile moves the curve relative to the marked external positions.

The total transverse angular momentum from the shift has magnitude
$$
          \Lambda_{\rm eff}\big(2I_*-I_{\rm int}(w_1)-I_{\rm int}(w_2)\big).
$$
The two signs of $b$ compensate the reversal of the oriented circles. The position of each external center drops out because the external momentum integrated in $s$ vanishes. This expression uses the fixed transverse rotation axis along $u$ and the same center line for evaluating both contributions. To impose an integral total angular momentum in the reduced model we may, for example, take lengths with $\Lambda_{\rm eff}I_*\in\mathbb Z$. There are arbitrarily large such lengths at fixed $Z$.

## 3. Energy on the slice

The pullback of the probe energy at the initial time has the form
$$
       H_{\rm slice}
          =2T_5 Z L(N\mu+2\pi c A_C)+C_Z+
                                F_1(w_1)+F_2(w_2) .                 \tag{2}
$$
In this formula $C_Z$ comes from the fixed turns, and the $F_i$ come from the two pairs of collars. They do not depend on $L$ for fixed $Z$. The long part is constant by [the energy identity](moving-curves.md#3-charges-tension-and-opposite-arms). There is no overlap of the two profile-dependent regions.

Each $F_i$ is invariant under $w_i(s)\mapsto w_i(s+\alpha)$. In those straight collars this is a relabeling of $s$ and a rigid external rotation about the corresponding center. The primitive for $\tau_i$ commutes with this relabeling and the reference form is invariant. The local energy density is invariant under the ambient rotation. No global isometry of the joined shape is needed, since the density is being integrated only over the corresponding collars.

After the analytic coordinate change $F_i$ is real analytic near zero on the mean-zero $H^3$ loop space. To detail the regularity, the proof of [the coordinate change](profile-form.md#3-local-coordinates-for-all-nonconstant-modes) works also from $H^3$ to $H^2$ for the first-order operator, by the Sobolev algebra property. The metric, internal embeddings and pointwise products on a fixed compact curve are analytic functions of the local parameter and its first derivative, using the analytic identification from the profile calculation. On a sufficiently small $H^3$ ball these give analytic maps into Hölder coefficients with a fixed positive exponent less than one. Only $w,w'$ occur. The linear primitive is bounded from these Hölder top forms to one derivative higher by elliptic estimates. Smooth fixed cutoffs cause no loss. The determinant and square root in the energy are analytic near the positive initial determinant uniformly on the compact collars. Integration gives the claimed analyticity. One may likewise bound the classical collar energy uniformly for profiles in a smaller ball with all other data fixed.

## 4. Times in the reduced quantization

Use normal ordering at scale $\Lambda_{\rm eff}^{-1}$ in (1). Both (2) and the cap functional preserve each internal level separately. Write $n$ for the common level nearest $\Lambda_{\rm eff} I$, with $I>0$ sufficiently small and fixed. Matching levels also matches the two squared radii, since each is an affine function of the corresponding moment. The [all-mode bound](profile-levels.md#2-an-all-mode-bound) applies to each $F_i$ as well. In its proof the polydisks $\delta\,2^{-k}$ still fit into a fixed $H^3$ ball because $\sum k^5 4^{-k}<\infty$.

Let $\psi_n$ be the product with opposite first-mode orientations, $\widehat H$ the matrix of (2), and $\widehat P$ the difference of the two cap matrices. There are real $E_n$ and a fixed $p$ such that
$$
          \|(\widehat H-E_n)\psi_n\|+\|(\widehat P-p)\psi_n\|
                                       \le C n^{-1/2}.
$$
Here $p$ is the difference in [the two-axis calculation](profile-levels.md#3-the-paired-measurement), nonintegral when $f(0)\ne0$ and $I$ is sufficiently small. The actual Hamiltonian includes the extensive term. It is a scalar and is included in $E_n$. For the phase unitary $U=\exp(2\pi i\widehat P)$, the spectral theorem and the triangle inequality give
$$
      \|(U-e^{2\pi i p})e^{-it\widehat H}\psi_n\|
                            \le C'(1+|t|)n^{-1/2}.                    \tag{3}
$$
Indeed the error in replacing the evolved state by $e^{-it E_n}\psi_n$ is bounded by $|t|$ times the energy residual. No commutation between the energy and cap matrices is required. Thus (3) applies, in this model, even for times growing like $L^{1/4}$ at fixed $Z$. By the [density span](moving-caps.md#4-enough-disks-for-a-basis), each nonzero free charge has a choice of a regular pencil disk for which $f(0)\ne0$.

This is a statement about the initial symplectic and Hamiltonian pullbacks and a quantization **after restriction**. The full classical equations need not preserve the slice. In particular the estimate cannot yet be combined with [the free bulk fluctuation bound](moving-quantum.md) as an estimate on an interacting state. Motion away from the slice, the true worldvolume quantization and the relation of an operator on profiles to a charge of an end remain to be established.

The [checks](checks/joined_profile.py) test the shift in every direction, including a nonzero correction when the tapers overlap, and the evolution estimate for noncommuting finite matrices.
