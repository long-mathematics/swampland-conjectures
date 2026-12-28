# An order-five magnetic array in six-dimensional supergravity

**Classical result, 28 December 2026.** In the ungauged two-derivative theory with the graviton, a dilaton, a two-form and four graviphotons there is a static array of magnetic two-brane horizons with a specified order-five phase. Translation by one spacing rotates the four gauge fields. Five consecutive magnetic charges are primitive and sum to zero. Together they generate the ordinary magnetic lattice of the [theta-on island](electric.md) in the stated normalization. The metric is smooth on every gap. There are no material currents or conical struts.

In this symmetry class the phase is **fixed by the integral charge of a single rod**. There is no fitted real fraction. Its kernel on the full electric lattice is exactly the perturbative string lattice $E$. The symmetry concerns the classical solution. The existence of an endable quantum defect with that symmetry and the spectrum at nonzero coupling are separate questions.

## 1. Charge and translation

Write $A=A_4$ with roots of squared length two. In simple-root coordinates use
$$
 \rho_*=(2,0,0,4)^t,\quad m=(1,2,2,1)^t,\quad
 E=A^*+\mathbb Z\rho_*/5,\quad \Gamma=E^*/5,\quad
 \Lambda=\Gamma^*=5E .
$$
This is the common embedding assumed in the [electric test](electric.md). The [right rotation](symmetry.md) acts by
$$
 g=\begin{pmatrix}
 0&0&0&-1\\1&0&0&-1\\1&0&-1&0\\0&1&-1&0
 \end{pmatrix}.
$$
It is orthogonal in the Cartan metric, has order five, preserves $\Lambda$ and satisfies $\det(1-g)=5$. For all integers $j$ set
$$
 b_j=m-g^jm,\qquad p_j=b_{j+1}-b_j=g^jp_0,\qquad p_0=(2,2,3,1)^t .
$$
All $b_j,p_j$ are in $\Lambda$. The Gram matrix of $p_0,\ldots,p_3$ is five times the $A_4$ Cartan matrix and the four vectors form a basis of $\Lambda$. Indeed $5A^*$ has index five in $\Lambda$, of covolume $25\sqrt5$ in this metric, and the displayed Gram matrix has determinant $5^5$. The fifth $p_j$ closes the affine diagram. Inner products of $p_0$ with the five vectors in order are $10,-5,0,0,-5$. In particular there is an orthogonal involution $C$ taking $p_j$ to $-p_{-j-1}$, with $CgC=g^{-1}$ and $Cm=m$. It takes $b_j$ to $b_{-j}$.

Here is a general observation about such an array. Choose an angular gauge coefficient $a$ in turns, using the gap at zero as origin. A change of this origin is by a constant in the magnetic lattice. If a translation by $h$ acts on the curvature as $g$ and the jump to the next gap equals $p_0$, then
$$
 a(r,z+h)=g a(r,z)+p_0 .                                              \tag{1}
$$
For the axial fields below the derivatives of the two sides agree and the gap values fix the constant. A $z$-independent limit at large radius then satisfies $(1-g)a_\infty=p_0$. Its value is $m$. An integral origin change $a\mapsto a+\lambda$ changes the affine constant by $(1-g)\lambda$, leaving the physical reading fixed. In fact
$$
 \Lambda/(1-g)\Lambda \ \xrightarrow{\ (1-g)^{-1}\ }\
 (\Lambda_{\mathbb R}/\Lambda)^g
$$
is an isomorphism whenever $1-g$ is invertible over the reals. Both groups here have order five, and $p_0$ gives a generator because $m\notin\Lambda$. The value on $Q=m/5$ is $4/5$ in turns and all of $E$ is annihilated. Since $[\Gamma:E]=5$, this proves the asserted kernel. This argument is unchanged if $p_0$ is multiplied by any positive integer congruent to one modulo five.

The argument does not need the two-derivative equations. More generally, for meridians related by translation the same conclusion follows if one can lift their torus holonomies continuously to the real vector space, the lift changes as in (1), and distant meridians have a common limit. A loop measurement in the torus alone, without a choice of jump, would give only $g$-invariance and would allow zero.

## 2. Six-dimensional equations

Take the ungauged limit of the bosonic action in [Cvetič, Lü and Pope (5)](https://arxiv.org/pdf/hep-th/9906221v1#page=3). The vanishing two-form is consistent for the fields used here since all $F^i\wedge F^j$ vanish. With a Euclidean dot on the four vector indices and $F^2=F_{\mu\nu}\cdot F^{\mu\nu}$ the terms retained in the action density divided by the volume density are
$$
 R_6-\tfrac12(\partial\Phi)^2-\tfrac14 e^{\Phi/\sqrt2}F^2 .
$$
Use the same constant normalization of all four charges. Fix the scalar origin at the desired vacuum, absorbing a constant into the common gauge normalization. This is a local ungauged action. The higher-dimensional sphere reduction in the cited paper is not used to define the island.

Let $r>0,z$ be Weyl coordinates, $\varphi$ of period $2\pi$ and $y_1,y_2$ flat spectator coordinates along the magnetic branes. Set
$$
 ds_6^2=e^\phi ds_4^2 +e^{-\phi}(dy_1^2+dy_2^2),\qquad
 \Phi=-\sqrt2\phi,\qquad F=2F_4,
$$
$$
 ds_4^2=-e^{2U}dt^2+e^{-2U}\left[e^{2k}(dr^2+dz^2)+r^2d\varphi^2\right],
 \qquad F_4=\frac1{\sqrt2}\,da\wedge d\varphi .
$$
In this section $a$ is the unscaled field coefficient. The reduced action has terms $R_4-2(\partial\phi)^2-e^{-2\phi} F_4^2$. For example, introduce an independent spectator scale $e^{2b}$ and base multiplier $e^{-2b}$. Up to a divergence the Einstein term contributes $-4(\partial b)^2$ in addition to $R_4$. The vector exponent is $\Phi/\sqrt2+2b$. With $\chi=2\sqrt2 b$ the scalar kinetic term is $-\tfrac12[(\partial\chi)^2+(\partial\Phi)^2]$ and the orthogonal combination $\Phi-\chi$ has no source. Taking $\Phi=\chi=-\sqrt2\phi$ gives the ansatz. Traceless spectator deformations and mixed metric terms have zero source by the spectator symmetries.

Use an ordinary vacuum rod potential $H$ with its Weyl coefficient $k_0$. Take $V,a$ solving the vector version of the [magnetic Weyl equations](periodic.md), with the same rods. Put $p=e^{2V}/r$ and write $Q(f)=(|f_r|^2-|f_z|^2)dr+2 f_r\cdot f_z\,dz$. The equations are
$$
 \begin{aligned}
 \operatorname{div}(r\nabla H)&=0, &dk_0&=rQ(H),\\
 \operatorname{div}(r\nabla V)&=p|\nabla a|^2,\qquad
 \operatorname{div}(p\nabla a)=0, &dk_1&=rQ(V)+pQ(a).
 \end{aligned}
$$
Set
$$
 U=(H+V)/2,\quad \phi=(H-V)/2,\quad k=(k_0+k_1)/2 .                 \tag{2}
$$
Then $U-\phi=V$. The source of $\operatorname{div}(r\nabla U)$ is $p|\nabla a|^2/2$ and the scalar has its negative. The quadratic expressions $Q(U)+Q(\phi)$ add to $(Q(H)+Q(V))/2$. These are the reduced equations. As an independent check the [script](checks/rotating.py) forms the six-dimensional connection and verifies **all** components of
$$
 \begin{aligned}
 R_{\mu\nu}&=\tfrac12\partial_\mu\Phi\partial_\nu\Phi+
 \tfrac12 e^{\Phi/\sqrt2}\left(F_{\mu\lambda}\cdot F_\nu{}^\lambda
                                      -g_{\mu\nu}F^2/8\right),\\
 \nabla^2\Phi&=e^{\Phi/\sqrt2} F^2/(4\sqrt2),\qquad
 \partial_\mu(\sqrt{-g}\,e^{\Phi/\sqrt2} F^{\mu\nu})=0 .
 \end{aligned}
$$

## 3. Existence and force balance

Take period one and $h=1/5$. Put identical rods of half-length $0<\tau<h/2$ at $z=(j+1/2)h$. On the gap centered at $jh$ prescribe $a=\epsilon b_j$, with $\epsilon>0$ small at fixed $\tau$. Use the vacuum $H$ from these rods with zero additive constant at infinity. The small-data proof in [§§2–4 of the periodic calculation](periodic.md#2-small-magnetic-data-at-fixed-rods) applies as follows.

* The linearized operator for $V-H$ is unchanged. For $a$ one takes four copies of the same lifted operator with weight $r^3 e^{-2H}$. In the corner charts the nonlinear source is the sum of the four regular scalar expressions. The estimates at infinity are preserved under finite sums. Thus the same inverse and implicit function theorem give local uniqueness, smoothness and the stated end expansions.
* Translating by $h$, subtracting $\epsilon p_0$ and acting by $g^{-1}$ reproduces the prescribed data. This map preserves the local solution class. In particular the limit of the magnetic potential is allowed to vary in that class. By uniqueness (1) holds with $p_0$ replaced by $\epsilon p_0$. Thus $a_\infty=\epsilon m$ exactly. The same argument gives $a(r,-z)=C a(r,z)$. Both $H$ and $V$ are even and have period $h$.
* The closed one-forms $dk_0,dk_1$ have zero period even over $h$, by taking $r$ to infinity. Their coefficients have period $h$. Every gap therefore has the same constant in each quadrature. Choose it to be zero. This removes all struts. The logarithmic rod terms of $H,V$ cancel in the scalar. Each quadrature has the same leading corner singularity, and their average has the required regularity and the correct surface gravity by (2). The dilaton and spectator metric are smooth even functions across the bifurcation surfaces.

Use $G_4=1$ for the reduced equations and a common normalization $e>0$ such that $e\int F/(2\pi)$ takes values in $\Lambda$ on closed two-cycles. Scale lengths by $L$ and the six-dimensional field strength by $L$, where $L=1/(\sqrt2\,e\epsilon)$. In physical turns the coefficient is now $a/\epsilon$, as in §1. The magnetic periods of the horizons are the $p_j$ up to common orientation. The fields are independent of $y_1,y_2$. For noncompact spectators all extensive quantities are interpreted per unit coordinate area. For the static calculation one can also take a flat spectator torus with vanishing additional holonomies.

## 4. The large-radius end

With $c_0=10\tau$ and $c_1=c_0+\int p|\nabla a|^2\,dr\,dz$ over one period, define
$$
 \kappa=(c_0+c_1)/2,\qquad s=(c_1-c_0)/2,\qquad
 D=(c_0^2+c_1^2)/2=\kappa^2+s^2 .
$$
The integral identity follows by the radial flux of $r\nabla V$. One has $s>0$, with $s=O(\epsilon^2)$ at fixed $\tau$. Up to exponential remainders with derivatives the end is
$$
 U=\kappa\log r,\quad \phi=-s\log r,\quad k=D\log r+k_\infty,\quad a=\epsilon m.
$$
The condition $0<s\ll\kappa\ll1$ can be imposed in this order by choosing the neutral size first and the magnetic parameter second. The transverse proper distance in both metrics is infinite. The far scalar runs logarithmically. The [finite construction](dilaton-cap.md) returns the dilaton to its vacuum value at one asymptotically flat transverse end.

For example the four-dimensional proper Maxwell energy per period is
$$
 E_F=\tfrac18\int \frac{e^{U-2\phi}}{r}|\nabla a|^2\,dr\,dz .
$$
The proper scalar gradient energy is $\tfrac14\int r e^{-U}|\nabla\phi|^2\,dr\,dz$. Both converge, including at the rods. At large radius the latter has integrand of order $r^{-1-\kappa}$. Lapse weighting would change this scalar tail to logarithmic divergence. Neither local energy fixes the tension of a quantum defect.

The [symbolic test](checks/rotating.py) additionally verifies the lattice, the affine constant, the reversal and the fixed phase. The argument uses the integral periods of ordinary magnetic branes. Translation covariance guarantees rigidity **within** this symmetry class. A localized end necessarily interrupts that translation. A [deformation calculation](balance.md) tests the phase when the symmetry is broken.
