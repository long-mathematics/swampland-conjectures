# Causal evolution of the joined five-brane in the probe theory

**29 December 2026.** Use the smooth [two-arm data with integral three-form](moving-caps.md) on a fixed flux-free spacetime, invariant along the common noncompact spatial direction $z$. In this sector of the nonlinear bosonic M5 equations the data have a smooth local development, unique locally up to coordinate and potential gauge. For fixed profiles and end geometry its guaranteed time can be taken independent of the length $L$. The development also has a continuation on the middle region
$$
               |t|<\min(u,L-u),\qquad 0<u<L,                       \tag{1}
$$
where the arms remain exactly stationary. Take $0,L$ at the ends of the straight portions and choose the turns to stay outside this interval. The continuation on (1) is local in spacetime. No long-time smoothness of the turns or solution of the backreacted system is claimed.

We give details because the electric field on a straight arm has a component of unit magnitude. A singular constitutive law or an acausal disturbance could invalidate a measurement even if the static equations hold. Compare [Gibbons and West](https://arxiv.org/pdf/hep-th/0011149v2) on five-brane causality. Our argument uses a first-order evolution in the translation-invariant sector.

## 1. Reduction to a regular electric problem

In a local graph gauge take the coordinate along the invariant factor to be $z$. The other worldvolume coordinates consist of $t$ and four spatial coordinates. Write
$$
             B=\beta+dz\wedge f,\qquad E=dz\wedge e+E_s .
$$
The two-form in the reduced problem is $F=f-dt\wedge e$. The sign follows by contraction of $B+dt\wedge E$ with $\partial_z$. Use the four-dimensional spatial volume coordinate element $d^4x$, with $\beta=\iota_D d^4x$ for a vector density $D$. Then the electric displacement density for $F_{0i}$ will be $-D$. Denote the four-dimensional spatial metric by $k$, and the spacetime induced metric on the reduced brane by $g$, of signature $(-++++)$.

The reduction to Dirac–Born–Infeld theory is familiar from [Aganagic, Park, Popescu and Schwarz, §6](https://arxiv.org/pdf/hep-th/9702133v2). Here is the local calculation in the conventions of [the arm solution](moving-curves.md#1-local-equations-and-energy-comparison). Put $M=k-fk^{-1}f$. The M5 determinant term per unit $z$ at unit lapse and zero shift has density
$$
                     {\cal H}=\sqrt{\det(k+f)+D^t M D}.              \tag{2}
$$
In an oriented orthonormal frame take $f=p\,dx^{12}+q\,dx^{34}$. The spatial dual of $B$ is $dz\wedge D^\flat+{*}_4 f$ in that frame. The determinant is
$$
             (1+p^2)(1+q^2)+(1+p^2)|D_{12}|^2+(1+q^2)|D_{34}|^2 ,
$$
with subscripts denoting the two plane projections. Restoring the density weight of $D$ gives (2).

Let the lapse be $N_0>0$ and shift be $s$. The M5 kinetic term reduces modulo total derivatives to $e\wedge\beta$. Indeed with spatial potential $-dz\wedge A+C$ one has $f=dA$, $\beta=dC$ locally and the two terms $\tfrac12 e\wedge\beta$ and $\tfrac12 E_s\wedge f$ have equal integrals up to boundary terms by integration by parts. The shift term is $(\iota_s f)\wedge\beta$, since $\tfrac12(\iota_s B)\wedge B=-dz\wedge(\iota_s f)\wedge\beta$. Thus the first-order density is
$$
                -D^t(F_{0\cdot}-\iota_s f)-N_0{\cal H}.            \tag{3}
$$
Here $F_{0\cdot}$ denotes the column of electric components. Variation of $C$ enforces the displacement equation up to an exact one-form locally, absorbed in $A_0$. Equivalently use independent $D$ and enforce the Gauss law by $A_0$. Variation of $A$ gives the other evolution equation for $\beta$, reconstructing the spatial electric two-form from the derivative with respect to $f$. This uses local potentials only. The spatial constraints are $d\beta=df=0$.

With $v=(F_{0\cdot}-\iota_s f)/N_0$ the algebraic relation is $v=-MD/{\cal H}$. Since $M$ is positive definite,
$$
             1-v^t M^{-1}v=\det(k+f)/{\cal H}^2>0 .                 \tag{4}
$$
Eliminating $D$ gives $-\sqrt{-\det(g+F)}$, by the block determinant formula. This also gives the embedding equation because the reduction kept lapse, shift and spatial metric variable. The constitutive relation is local and invertible in the open region (4), so the field strengths lift back consistently. Equations on fields independent of $z$ solve the local unreduced equations there, since $z$ derivatives of the coefficients and currents vanish. No compactification of the physical $z$ direction is needed.

In particular at rest on the straight arms (4) is $c_0^2/(h^2+c_0^2)$. The spatial field $f$ is essential in this check. At a zero of the interpolated $b$ on a turn (4) remains strictly positive by smoothness of the finite initial displacement and positive definiteness of $k$.

## 2. Principal system including the embedding

Choose local target coordinates so the reduced brane is a graph of five spatial functions $\phi^I$ over $x^a$, $0\leq a\leq4$, with $x^0=t$. The reduced ambient metric can be written
$$
            k^0_{ab}\,dx^a dx^b +
           h_{IJ}(d\phi^I+R^I_a dx^a)(d\phi^J+R^J_b dx^b)
$$
by completing the square. Here $h$ is positive, $k^0$ Lorentzian and all coefficients are smooth in $x,\phi$. Introduce five auxiliary indices with all auxiliary derivatives identically zero. Use the block metric $G=\operatorname{diag}(k^0,h^{-1})$. Form a skew matrix $W$ with blocks
$$
                  W_{ab}=F_{ab},\qquad W_{a I}=\partial_a\phi^I,
                         \qquad W_{IJ}=0 ,
$$
and let $\mathcal R$ be the skew matrix with only the corresponding mixed terms $R^I_a$. Then
$$
 U=G+W+\mathcal R,\qquad
 \det U=\det(h^{-1})\det(g+F)
$$
by a Schur complement. The graph action has density $-\sqrt{\det h}\sqrt{-\det U}$. Thus the graph equations are the divergence equations of a skew field in this enlarged notation, with algebraic source terms in the $I$ equations from explicit $\phi$ dependence. In addition $dW=0$. The extra indices are a method of writing the derivatives, with no extra spatial dependence or branes.

Write $U^{-1}=S+A$ for its symmetric and skew parts. For any skew variation $Z$ at fixed metric and fields in the coefficients one has
$$
 \frac{\delta(\sqrt{-\det U}\,A^{mn})}{\sqrt{-\det U}}
       =-(SZS)^{mn}
         -\tfrac12 (A^{mn}A^{pq}-A^{mp}A^{nq}+A^{mq}A^{np})Z_{pq}. \tag{5}
$$
This follows by differentiating the inverse and determinant. The coefficient in parentheses is totally antisymmetric. In the divergence equation its derivative term is a contraction of $dW$, so can be removed using that equation. Derivatives of coefficients involving $\phi$ are lower order once $\partial_a\phi^I$ is replaced by $W_{aI}$. The principal system is therefore the first-order Maxwell system on two-forms for the co-metric $S$.

For its signature, $S=U^{-t}G U^{-1}$ is Lorentzian. Its upper left block is
$$
        ((g+F)^{-1})_{\rm sym}=(g-Fg^{-1}F)^{-1},                    \tag{6}
$$
so $dt$ is timelike by (4), equivalently by the $00$ cofactor of $g+F$.

## 3. Evolution and constraints

Here are details of a symmetric hyperbolic reduction, since agreement of characteristic polynomials alone would not suffice. Regard all skew entries of $W$ as unknowns for evolution. Let $n$ be the future $S^{-1}$-unit normal to constant $t$. Call the divergence expression with the fully antisymmetric derivative removed $J^m$, including its lower-order terms and unscaled density factor. Use
$$
           \iota_n dW=0,\qquad J\ \text{parallel to }n,\qquad
                           n^a\partial_a\phi^I=n^a W_{aI}.                  \tag{7}
$$
In the second equation substitute $W_{aI}$ for first derivatives of $\phi$ in coefficient derivatives. At frozen coefficients choose an orthonormal frame adapted to $n$. With a harmless sign and nonzero scale on the second block the principal equations in that frame are
$$
        \partial_0 B'_{ij}-\partial_i E'_j+\partial_j E'_i=0,\qquad
                  \partial_0 E'_j-\sum_i\partial_i B'_{ij}=0 ,
$$
where $E'_i=W_{0i}$ and $B'_{ij}=W_{ij}$ in the frame. These are symmetric with positive time matrix on the independent components $E'_j,B'_{ij}$ for $i<j$. The frame change on unknown variations is invertible. Multiplying also by its transpose gives a smooth positive symmetrization in coordinates locally, with $dt$ future time covector up to the sign convention. Setting the auxiliary derivatives to zero preserves symmetry and positivity. The scalar evolution block is transport along the projection of $n$ and has positive time coefficient.

No extraneous solutions are needed. The identity $d(dW)=0$ and the first equation in (7) give $\mathcal L_n dW=0$. The initial spatial constraints and (7) thus force $dW=0$ throughout. This preserves $W_{IJ}=0$ by the components with two auxiliary indices. The one-forms $d\phi^I-W_{aI}dx^a$ are closed by the components with one auxiliary index and contract to zero against $n$ by (7). They too are Lie transported from zero data. Now $J$ is exactly the original divergence expression with the scalar sources. It satisfies $\partial_m J^m=0$ identically by skew symmetry and the absence of auxiliary derivatives on the sources. Since $J$ is parallel to $n$, this is a homogeneous transport equation for its multiplier. The initial Gauss constraint $J^0=0$ gives $J=0$. The Bianchi identities on the lift preserve compact flux periods as well.

The usual [local existence and uniqueness theorem for quasilinear symmetric hyperbolic systems](https://doi.org/10.1007/BF00280740) applies to smooth data in this open region. One can work on relatively compact graph patches with smaller initial interiors. Uniqueness after graph and gauge changes identifies the local solutions on smaller common domains. The initial compact section modulo $z$ is embedded, hence a short smooth deformation remains embedded. For the family with varying $L$, the two turns and fixed collars use fixed patches and the straight part is covered by translates of fixed patches. Local existence times, separation away from adjacent patches, and the required uniform open condition (4) can be chosen independent of large $L$.

## 4. What can propagate into the middle?

In the adapted frame the Maxwell principal matrices in every unit spatial direction have eigenvalues $0,\pm1$, as seen by taking the first axis in that direction and pairing $E'_j$ with $B'_{1j}$ for $j>1$. The remaining components and scalar transport have speed zero there. Thus the symmetric system has positive time form on the whole appropriate timelike covector cone. Restricting to covectors with zero auxiliary components gives the cone of (6). The local energy estimate on a truncated cone uses just this positivity of the flux matrix, with bounded derivatives of the smooth coefficients absorbed by Gronwall's inequality. It gives finite propagation in the dual causal cone, also for differences from a smooth solution.

The effective vector cone of $g_F=g-Fg^{-1}F$ lies inside the induced light cone. For any $g$-null vector $w$,
$$
            g_F(w,w)=g^{-1}(\iota_wF,\iota_wF)\ \geq 0
$$
since the one-form annihilates $w$. To fix which side is timelike, replace $F$ by $\lambda F$ for $0\leq\lambda\leq1$. The strict admissibility condition (4) holds along the path. In an orthonormal spatial frame the subtracted term on the left becomes a sum of terms $\lambda^2 |v_j|^2/(1+\lambda^2 p_j^2)$ for the skew blocks of $f$, increasing with $\lambda$. Thus the Lorentzian cones vary continuously with common timelike covector $dt$. The future normal vector starts $g$-timelike and cannot cross the $g$-null cone, and neither can any vector in its connected open timelike cone. Pass to the closure. This proves the assertion, including configurations with a critical electric component.

Every such signal maps to an ambient causal curve, so $|du|\leq |dt|$ along it. In particular the static solution on the two infinite straight arms gives the solution on (1) by domain of dependence. More explicitly, glue the exact straight restrictions on (1) to the short-time Cauchy solution. Uniqueness on their overlap follows by the energy estimate on regions with sides moving inward slightly faster than unit external speed, then taking the speed down to one. This constructs the claimed continuation without assuming a later solution near the turns. For a disturbance coming **from** the turns one must still allow ordinary ambient light speed. A conclusion in a theory with backreaction would also have to account for the initial fields of the whole object.

The [checks](checks/moving_evolution.py) test the reduction with nonzero shift and off-diagonal metric, the variation and antisymmetry in (5), and the speed matrices. Smooth local evolution and a long stationary middle in the probe equations do not give the quantum status of the magnetic response.
