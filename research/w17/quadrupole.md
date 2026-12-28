# A gravitational quadrupole test for lifting half-BPS particles

**Conditional result in six dimensions.** Consider a massive long multiplet approaching the electric shortening bound in the pure ungauged theory with 16 supercharges. Write $M$ for its mass, $Z>0$ for the bound and $y=M/Z-1$. With the on-shell and scalar-coupling hypotheses below, a dimensionless projection $\mathcal H$ of its **graviton** three-point function obeys
$$
 \boxed{\displaystyle
 y-\frac{1}{\sqrt2}\frac{dy}{d\Phi}
     =\frac{8 y^2}{1+y}\,\mathcal H .}                                 \tag{1}
$$
Here $\Phi$ increases toward the perturbative weak-coupling limit. For a real pole with $y>0$, (1) has two consequences.

* The mass cannot meet the shortening bound at a finite scalar value if the projected quadrupole is locally integrable up to that value.
* If $y\to0$ toward weak coupling then the projected quadrupole cannot stay bounded. A correction to $y$ smaller than every power of the string coupling requires a moment exceeding every fixed power of the inverse coupling along a sequence.

The test applies equally to the two residues where the [free reduced character vanishes](characters.md). For example a lifting of the 256 polarizations at the first [ambiguous charge](electric.md) into a smooth long branch with bounded gravitational moments is excluded. This does not show that the required pole branch and moment bounds exist in the island. In particular massless continua and collinear charged thresholds need analysis. This is an internal derivation with independent matrix checks, without external review.

## 1. Conventions and input

Use the two-derivative normalization
$$
 \frac{1}{2\kappa_6^2}\int\sqrt{-g}
 \left[R-\tfrac12(\partial\Phi)^2-\tfrac14 e^{\Phi/\sqrt2}F^2+\cdots\right]
$$
as in [the bulk calculation](rotating.md#2-six-dimensional-equations) and [Cvetič, Lü and Pope (5)](https://arxiv.org/pdf/hep-th/9906221v1#page=3) at zero gauging. The claim uses the following inputs.

1. A differentiable mass branch at fixed nonzero electric charge, with a one-particle representation of the six-dimensional $(1,1)$ superalgebra. For the derivation take $M>Z$ and a rest frame. Rotate the four central charge coordinates so the charge is in direction 9. This is a basis choice. We use $Z=\sqrt2\,|q_{\rm phys}|e^{-\Phi/(2\sqrt2)}$ for fixed gauge charge in the action convention. In the NS string frame the six-dimensional string coupling is proportional to $e^{-\Phi/\sqrt2}$ with internal volume fixed.
2. The cubic vertex between two equal-mass states and the gravity multiplet is defined on the complex massless three-point kinematics below and satisfies the linear on-shell supersymmetry Ward identities. It has the static soft limit of a normalized massive particle. We only require the soft limit of a particular spin average. The identity will itself fix the leading order of a second projection. We make no assumption about the sign of that projection.
3. The zero-transfer monopoles in the spin average are those of $-\int M(\Phi)ds+q_{{\rm phys},I}\int A^I$. This includes the scalar derivative at fixed charge. In an isolated pole calculation the scalar derivative follows by differentiating the inverse propagator at its zero and dividing out the pole normalization. At a continuum threshold this step needs its own justification. The scalar origin, gauge normalization and charge direction in the algebra and the monopole vertex must agree.

For related Ward identities in four dimensions see [Giannakis and Liu](https://arxiv.org/abs/hep-th/9711173v2) and [Giannakis, Liu and Porrati](https://arxiv.org/abs/hep-th/9909012v1). The calculation here uses four charges and the six-dimensional gravity multiplet. No four-dimensional formula for the quadrupole is assumed.

## 2. The massless matrix element

Use the ten-component description of the supersymmetry algebra, with coordinates $0,\ldots,5$ for spacetime and $6,\ldots,9$ for central charges. Write $\Sigma_i$ for real symmetric spatial Clifford matrices of size 16, $\{\Sigma_i,\Sigma_j\}=2\delta_{ij}$, and
$$
 C(v)=v^0 I+\sum_{i=1}^9 v^i\Sigma_i,\qquad
 \bar C(v)=-v^0 I+\sum_{i=1}^9 v^i\Sigma_i .
$$
The metric has negative time sign. The algebra for a column parameter $\epsilon$ has anticommutator $2\epsilon^t C(P)\epsilon'$ for momentum and charge vector $P$. Put
$$
 n=e_1+i e_2,\qquad k=\tau n,\qquad f=e_0+e_3,\qquad v_+=e_0+e_9 .
$$
All these polarizations are orthogonal to $k$. We first use dimensionless null direction $n$. The massless multiplet is an external transverse vector on the left, tensor the eight bosons and eight fermions of the right vector multiplet. On the right the bosons are $n^\perp/\langle n\rangle$ and fermions are $\ker C(n)$. An explicit realization of $Q_j(n)$ for parameter $\epsilon_j$ is
$$
 v\ \longmapsto\ \bar C(n)C(v)\epsilon_j,\qquad
 \chi\ \longmapsto\ w,\quad a\cdot w=-\epsilon_j^t C(a)\chi
                     \quad(a\perp n).
$$
The second formula defines a vector in the transverse quotient. These matrices obey the displayed algebra, as is also checked for all 256 ordered pairs. At $k=\tau n$ multiply them by $\sqrt\tau$.

Use $\Sigma_9=\operatorname{diag}(I_8,-I_8)$ and choose four real orthonormal parameters in its negative space. With the orientation in the [Clifford check](checks/quadrupole.py), these are the standard columns numbered $8,10,12,14$ starting at zero. In that order,
$$
 Q_8(n)Q_{10}(n)Q_{12}(n)Q_{14}(n)v
     =2(v^0-v^9)v_+ .                                                   \tag{2}
$$
The product kills the fermions. For reproducibility take $\Sigma_1$ with identity off-diagonal blocks and $\Sigma_2,\ldots,\Sigma_8$ with upper right blocks left multiplication by the seven imaginary octonion units and lower left blocks their transposes. The oriented triples in the multiplication table are $123,145,176,246,257,347,365$. Substituting the two maps above gives (2). For instance the only nonzero columns in the boson block are the time and last columns, equal to $2v_+$ and $-2v_+$ respectively. This is a finite Clifford identity.

Apply (2) on the right of $f\otimes f$. The latter is a **pure graviton** since $f$ is external, transverse and null. The product gives $2\tau^2 f\otimes v_+$ at momentum $k$. The left external vector is a spectator for the supercharges.
## 3. Pulling four charges through the full trace

Let $\delta=M-Z>0$. A long representation at rest has eight large and eight small Clifford generators. For the negative $\Sigma_9$ directions write $Q_j^{\rm rest}=\sqrt{\delta}\,\gamma_j$ with $\{\gamma_j,\gamma_l\}=2\delta_{jl}$. For the positive directions the scale is $\sqrt{M+Z}$. Use the spin frames at spatial momenta $\pm k/2$ given by the null boosts
$$
 B_\pm=1\pm\tau C(n)/(4M),\qquad
 Q^\pm_j=Q^{\rm rest}(B_\pm\epsilon_j).
$$
Indeed $C(n)^2=0$ and $C(n)$ anticommutes with $\Sigma_9$, so
$$
 B_\pm^t(M I+Z\Sigma_9)B_\pm=M I+Z\Sigma_9\pm \tau C(n)/2 .
$$
In particular $Q^+_j+Q^-_j=2\sqrt{\delta}\,\gamma_j$ for every selected $j$, and for $j\ne l$ the operators $Q^\pm_j$ anticommute with $\gamma_l$. Symmetric boosts matter here.

Write $A(v;k)$ for the cubic matrix on the massive states with incoming massless polarization $v$ and the stated massive frames. Strip a common scalar normalization so the static sources take the values in §4. In the incoming convention the Ward action on matrices of parity $|A|$ is
$$
 W_j(A)=Q^+_j A-(-1)^{|A|}A Q^-_j,\qquad
 W_j A(v;k)=A(Q_j(k)v;k).
$$
The anticommutator on matrices is the difference of the two massive anticommutators, as required. Write $\operatorname{tr}$ for the normalized **ordinary** trace across the entire long multiplet, including both parities. Moving the right factor around this trace at each step gives
$$
 \operatorname{tr} W_8 W_{10} W_{12} W_{14} A
 =16\delta^2\operatorname{tr}(\mathcal G A),\qquad
 \mathcal G=\gamma_8\gamma_{10}\gamma_{12}\gamma_{14},                   \tag{3}
$$
for even $A$. In detail the first argument inside $W_8$ is odd and the sum of the two massive charges enters. At the next step the argument is even and the incoming charge anticommutes with the extracted $\gamma_8$, giving a sum again. The pattern repeats since the generators are distinct. All terms proportional to the boosted large charges cancel. Equation (3) holds with a superspin multiplicity space too. The [matrix test](checks/quadrupole.py) verifies this pullback on the trace functional in dimension 256 in addition to the symbolic boost check.

Apply (3) to $A(f\otimes f;k)$ and use (2). For any $\tau$ in the domain of the Ward identity,
$$
 \tau^2\operatorname{tr} A(f\otimes v_+;k)
    =8\delta^2\operatorname{tr}(\mathcal G A(f\otimes f;k)).            \tag{4}
$$
This gives a direct definition of the projected quadrupole
$$
 \mathcal H=M\lim_{\tau\to0}\tau^{-2}
                     \operatorname{tr}(\mathcal G A(f\otimes f;\tau n)).
$$
The limit follows from the spin-averaged soft limit on the other side for fixed $\delta>0$. It is a component of the on-shell second moment in fixed spin frames. In particular it need not be the quadrupole of any one spin eigenstate.

## 4. Soft sources and the sign

Work in a transverse basis $e_0,e_3,e_4,e_5$ for the external massless quotient. The external part of $f\otimes v_+$ has trace $-1$, so its symmetric traceless time-time component is $1-1/4=3/4$. The dilaton state for positive canonical $\Phi$ is minus the external trace polarization divided by two. One can see the sign in string frame from $g_{\rm str}=e^{-\Phi/\sqrt2}g_{\rm E}$ with $\delta g_{\rm E}=2\kappa_6 h$ and $\delta\Phi=\sqrt2\kappa_6\varphi$. The scalar coefficient of $f\otimes v_+$ is therefore $+1/2$. Its antisymmetric part has no spin-averaged point-particle monopole. The vector along 9 has lower time component $-1$. With canonical vector fluctuation $\delta A^9=\sqrt2\kappa_6 e^{-\Phi/(2\sqrt2)}\mathcal A^9$, the point action in §1 gives, after dividing by the gravitational normalization,
$$
 \lim_{\tau\to0}\operatorname{tr} A(f\otimes v_+;\tau n)
 =\frac34 M-\frac{1}{\sqrt2}M'-Z,\qquad '=\frac{d}{d\Phi}.             \tag{5}
$$
A sign check is to substitute $M=Z$ and $Z'=-Z/(2\sqrt2)$. The terms cancel, as also required by (4) at shortening using the zero small charges. Equivalently the static interaction against a probe of mass $Z_{\rm probe}$ saturating this bound has attractive coefficient proportional to $3M Z_{\rm probe}/8+M'Z_{\rm probe}'-Z Z_{\rm probe}/2$. The same combination is obtained from the graviton trace subtraction, scalar and vector exchanges.

Now (4) gives $(3M/4-M'/\sqrt2-Z)=8\delta^2\mathcal H/M$. Substitute $M=Z(1+y)$ to obtain (1).
## 5. A pole dichotomy

Where $y>0$, put $u=1/y$. Then
$$
 u'+\sqrt2\,u=\frac{8\sqrt2}{1+y}\mathcal H,\qquad
 u(\Phi)=e^{-\sqrt2(\Phi-\Phi_0)}u(\Phi_0)
 +8\sqrt2\int_{\Phi_0}^{\Phi}e^{-\sqrt2(\Phi-t)}
                           \frac{\mathcal H(t)}{1+y(t)}\,dt .           \tag{6}
$$
Finite endpoint divergence of $u$ is impossible for locally integrable $\mathcal H$ up to the endpoint, in either direction. At $\Phi\to+\infty$ bounded $\mathcal H$ gives bounded $u$. More generally $\mathcal H=O(e^{c\Phi})$ for any fixed $c>0$ implies $u=O(e^{c\Phi})$. In particular a nonzero $y$ flat to every perturbative order at weak coupling would require growth of $\mathcal H$ beyond every such bound. Even without this perturbative hypothesis, if $y\to0$ then $\limsup y\mathcal H\ge 1/8$ by (1), since otherwise $y$ would be increasing on a late interval.

For a sharp check of what the differential equation alone allows, take $y=e^{-a\Phi}$ with $a>0$. Then $\mathcal H=(1+a/\sqrt2)(1+y)/(8y)$ solves (1). For $y=e^{-1/g}$ with $g=e^{-\Phi/\sqrt2}$, the required value is $(1+1/(2g))(1+y)/(8y)$. These are formal tests of the necessary condition. They are not spectra of constructed quantum theories.

The spin trace in (4) can also be taken at nonzero complex momentum if the vertex is holomorphic along this line. Indeed continuous rotations in the 12 plane multiply $n$ by a phase and fix $f,v_+$. In the stated boost frames they act by conjugation on the massive trace. Its holomorphic scalar value is constant by rotation invariance. Thus the projected pure graviton matrix element is exactly proportional to $\tau^2$ along the line. Bounds at a fixed nonzero fraction of $M$ in this complex kinematics would suffice. A physical bound for real scattering cannot be imported at such momentum without justification.

## 6. Why the ordinary dipole check does not give (1)

With two distinct selected charges one gets $4\delta$ in (3) and a soft vector $w=Q_a(n)Q_b(n) f$. It has $w^9=w^0$ by the negative $\Sigma_9$ eigenvalue, and $f\cdot w=0$ since $C(f)\bar C(n) C(f)=0$. The scalar term therefore vanishes from $f\otimes w$. The spin-averaged monopole is $(M-Z)w^0$, which cancels the single small factor exactly. This is consistent with a finite gravitational dipole even if the quadrupole is large. Using a universal spin coupling at first order would miss the condition at second order.

The [full linear Ward system](ward-vertex.md) admits the independent scalar source and reproduces the projected coefficient by constructing the vertex explicitly.

## Status for W17

The [exact matrix calculation](checks/quadrupole.py) verifies the massless algebra, rank-one action, boosts, ordinary-trace pullback and scalar signs. To apply (6) one needs control of the actual pole and moment. A disappearing pole, a branch point, mixing with a continuum, an extra massless sector or failure of a soft assumption would require separate treatment. No estimate for an interacting gravitational form factor follows just from the free polarization count. Even a proof of persistence on $E$ would need a physical confined charge detecting the other cosets.
