# Calibrated sheets and an embedded filling for the quarter

**Geometric probe calculation, 29 December 2026.** Take the partial resolution with 60 remaining nodes in [the two-section model](split-nodes.md#3-rank-of-the-smoothing-map). Fix a transverse complex one-parameter smoothing, denoting the nearby threefold by $N_s$ for small real $s>0$. Fix a relative ample line bundle and the Ricci-flat metrics in its polarization. The external metric in the probe interpretation is flat. Volumes below are for the internal Ricci-flat metric.

We obtain disjoint embedded special Lagrangian spheres $V_{a,s}$, one per node, with the orientations of [the unique relation](split-nodes.md#5-the-relative-four-cycle-and-all-its-cup-products). There is an embedded oriented four-dimensional filling $C_s$ of their sum with
$$
 \begin{aligned}
       \tau_s&=\sum_a {\rm vol}(V_{a,s})\sim c s,\qquad c>0,\\
       0<c_0&\le\inf_{\partial C=\sum_a V_{a,s}}{\bf M}(C)
              \le {\rm vol}(C_s)\le C_0<\infty .
 \end{aligned}                                                        \tag{1}
$$
Here $\mathbf M$ is mass, allowing integral currents in the infimum. The filling can be chosen in the relative class of the broken divisor. Its reading on **every** harmonic four-form $\eta$ is
$$
                    \int_{C_s}\eta=-\tfrac14\int_{N_s}D_1\wedge\eta . \tag{2}
$$
Thus the volume cost of capping the collection stays separated from zero while its tension goes to zero. Each sphere is a global volume minimizer in its own homology class. The whole collection bounds and its phases cannot all agree.

## 1. Which metric result is needed

The sphere existence statement is the setting of [Hein and Sun, Corollary A.2](https://arxiv.org/pdf/1607.02940v2#page=32). The partial resolution is projective and has canonical ordinary double points and trivial canonical bundle. The family is polarized after shrinking the disk and has trivial relative canonical bundle by the cubic residue and the simultaneous small resolution. Transversality at every one of the 60 nodes gives versality separately at each. Joint surjectivity on all node parameters would be false, by the rank 59 calculation.

The gluing step of that corollary is brief. See also [Di Lorenzo, Chapter 4](https://discovery.ucl.ac.uk/id/eprint/10189058/2/20240313Asymptotically_conical_Calabi_Yau_conifolds.pdf#page=81) for discussion of a technical difficulty and a noncompact construction, and [Benabida, Theorem C, Example 1.4, Remark 5.2](https://arxiv.org/pdf/2503.16702v3) for more detailed asymptotics under homogeneous local smoothing hypotheses. To specify the uniformity used in (1), we give an argument for transverse nodal smoothings of compact polarized threefolds. It uses the **central metric** theorem and potential estimate of [Hein and Sun, Theorem 1.4 and Lemma A.1](https://arxiv.org/pdf/1607.02940v2). We do not require a full asymptotic expansion on the smoothing.

Put $\epsilon=s^{1/3}$. At each node the holomorphic Morse lemma for the total family gives coordinates
$$
                 Q(z)=\sum_{j=1}^4z_j^2=a s,\qquad a\ne0,\qquad
                 r=|z|^{2/3}.
$$
We use a constant $a$ which may differ at the nodes. In suitable such coordinates the central metric potential has the form
$$
                 c_* r^2 + u,\qquad u=O_{\rm sc}(r^{2+\kappa}),
                 \quad 0<\kappa\le1,\quad c_*>0 .                    \tag{3}
$$
The subscript means the estimate holds in every fixed differentiability norm after rescaling an annulus at radius $R$ to unit size by $z=R^{3/2}z'$. Indeed the quadric cone is strongly regular, with link circle bundle over a smooth quadric surface. Apply the cited theorem and lemma. The cone chart they give on the central fiber extends as a holomorphic germ in ambient coordinates, since its component functions do. Its linear part is invertible on the Zariski tangent space and preserves the quadric up to scalar. Taking just this linear change in the Morse coordinates gives the displayed equation. The remaining change is identity plus $O(|z|^2)$, hence changes the leading potential by $O_{\rm sc}(r^{2+3/2})$. Shrink $\kappa$ if necessary. The local potentials can be used as weights of the polarization. Their difference with the original central weight is pluriharmonic off the node, the real part of a holomorphic function there since the link is simply connected. Normality extends the function across the node, and changing the local frame absorbs it.

## 2. Local matching and the approximate metric

On $Q=1$ write $|z|^2=\cosh b$. The radial Stenzel potential $f(b)$ can be taken with
$$
                    f'(b)=A(\sinh(2b)-2b)^{1/3},\qquad A>0 .
$$
For instance at $z=(\cosh(b/2),i\sinh(b/2),0,0)$ take tangent vectors $(-i\sinh(b/2),\cosh(b/2),0,0)$ and the last two coordinate vectors. The complex Hessian of the potential in this frame has entries $f''(b),f'(b)/\sinh b,f'(b)/\sinh b$ on the diagonal and zero off it. The residue of the quadric is constant in this frame. Hence the displayed derivative makes the metric Ricci-flat. The potential is smooth as a function of $|z|^2$ at 1 and the limiting Hessian is positive. Real rotations cover the quadric by these frames. For details of the model see also [Di Lorenzo §4.1.1](https://discovery.ucl.ac.uk/id/eprint/10189058/2/20240313Asymptotically_conical_Calabi_Yau_conifolds.pdf#page=84).

Choose $A$ to match $c_*$. At infinity
$$
 f(b)-c_*(\cosh b)^{2/3}={\rm constant}
                  +O((1+b)e^{-4b/3})
$$
by expanding the derivative, with the corresponding differentiated bounds. **Subtract this constant** before interpolating potentials. Scale the model by $z=\sqrt{as}\,z'$ and the potential by $|as|^{2/3}$. On annuli $r\gg\epsilon$ the scaled potential differs from $c_*r^2$ by
$$
                      O_{\rm sc}\big(r^2(\epsilon/r)^4\big).          \tag{4}
$$
In fact the relative order is six up to a logarithm. An unremoved constant of order $\epsilon^2$ in the potential would spoil the estimate used below.

In the same region the graph
$$
         F_s(w)=w+\frac{as}{2|w|^2}\overline w,\qquad Q(w)=0
$$
maps the punctured cone to $Q=as$ and is a diffeomorphism on matching exterior annuli, allowing their boundaries to move. This follows directly by solving for $w$ in the real and imaginary directions after rotating $as$ to a positive real number. Its rescaled graph differs from inclusion in all fixed norms by $O((\epsilon/r)^3)$. Use $c_*r(z)^2+u(F_s^{-1}z)$ as outer potential there. On a fixed annulus interpolate the local weights with a smooth extension of the central Hermitian metric on the exterior in the given line bundle. The weights match at $s=0$, giving $O(s)$ errors on the fixed region. This produces a curvature form in the specified polarization. It avoids transporting a Kähler form by a nonholomorphic identification.

Take a radius $R=\epsilon^\gamma$ where
$$
               \frac{5/2}{5/2+\kappa}<\gamma<1 .
$$
Glue the scaled model inside $R$ to the outer weights beyond $2R$ by a fixed rescaled smooth cutoff. Equations (3) and (4) show that the resulting form $\omega'$ is Kähler, uniformly comparable with the cone on intermediate annuli and the scaled Stenzel metric on the inner region. Rescaled charts of radius comparable to $\rho$ have uniformly elliptic smooth metric bounds, where $\rho$ is comparable to $\max(r,\epsilon)$ near the nodes and to 1 off their charts.

Take a relative holomorphic volume form $\Omega_s$ normalized to the central metric at $s=0$. Let $E$ be the log of the ratio of $\omega'^3$ to the corresponding multiple of $i\Omega_s\wedge\overline{\Omega_s}$. In fixed rescaled norms we have

| Region | Bound on $E$ |
|---|---|
| Fixed exterior | $O(\epsilon^3)$ |
| $2R\le r$ inside a node chart | $O((\epsilon/r)^3)$ |
| $R\le r\le2R$ | $O(R^\kappa+(\epsilon/R)^3)$ |
| Inner model | $O(\rho^{3/2})$ |

For the second row compare to the central identity using the graph, including the quadric residue in rescaled coordinates. In the third use the two potential estimates and the graph error. For the last row the relative form is a holomorphic unit times the quadric residue. The constant at zero matches the model by the central cone limit, and the error in the unit is $O(|z|+|s|)$. These estimates include Hölder bounds by using one extra derivative.

## 3. The uniform inverse and the correction

Fix $k\ge4$, $0<\alpha<1$, $\delta=-1/2$. Use $C^{k,\alpha}_b$ for the supremum of local rescaled Hölder norms multiplied by the chart weight $\rho^{-b}$, with $\rho$ evaluated at each chart center. The table gives
$$
                   \|E\|_{C^{k,\alpha}_{\delta-2}}
                              =o(\epsilon^{2-\delta}) .              \tag{5}
$$
Indeed the powers of $\epsilon$ to compare with $5/2$ are $3$, $3-\gamma/2$, $\gamma(5/2+\kappa)$ and $4\gamma$, all strictly larger. We solve the log volume equation up to an unknown constant.

The map
$$
       (\phi,b)\longmapsto\Delta_{\omega'}\phi-b,
       \quad \int\phi\,\omega'^3=0,
       \qquad C^{k+2,\alpha}_\delta\oplus\mathbb R
                       \longrightarrow C^{k,\alpha}_{\delta-2}        \tag{6}
$$
has uniformly bounded inverse. The Laplacian here is the complex trace of $i\partial\bar\partial$. For each smooth compact fiber the usual Poisson theorem gives invertibility. The constant is estimated by averaging, since $\rho^{\delta-2}$ has bounded integral (an annulus of radius $r$ has volume $O(r^6)$) and the total volume is fixed. Interior Schauder on slightly larger rescaled charts reduces the rest to the weighted supremum estimate. If this fails, take weighted supremum one, right side tending to zero and points achieving at least half the supremum. Subsequence convergence on compact sets after rescaling gives the following alternatives.

1. In the fixed exterior we get a harmonic function on the smooth part of the central fiber, with growth $O(r^\delta)$ and derivative $O(r^{\delta-1})$. It has mean zero by convergence away from the nodes and uniform smallness of the integrals near them. Integration by parts at radius $r$ has boundary errors $O(r^{4+2\delta})$, so it is zero.
2. At bounded $r/\epsilon$ use the metric scaled by $\epsilon^{-2}$ and functions scaled by $\epsilon^{-\delta}$. The local limit is the complete Stenzel model up to a fixed scale, and the harmonic function decays at infinity. It vanishes by the maximum principle.
3. At $r_j\to0$ with $r_j/\epsilon_j\to\infty$, rescale instead with $r_j$. On the whole punctured cone we obtain a harmonic function of size at most $C r^\delta$. Compare both signs between radii $l$ and $L$ with $C(L^\delta+l^{4+\delta}r^{-4})$, a positive harmonic function. Send $l$ to zero and $L$ to infinity.

In every case the half-supremum contradicts the conclusion. This proof allows any fixed finite number of nodes with nonzero local first derivatives.

For the nonlinear remainder of the log determinant, the difference at two inputs in a radius $B$ ball in (6) is bounded in the target norm by
$$
                C\epsilon^{\delta-2}B
                 \|\phi_1-\phi_2\|_{C^{k+2,\alpha}_\delta}
$$
when $\epsilon^{\delta-2}B$ is small. Indeed the relative complex Hessian on each scaled chart has norm bounded by $C\rho^{\delta-2}B$ and the remainder has zero linear part. Take $B$ twice the uniform inverse bound times (5). The contraction principle gives a correction with relative rescaled metric error $o(1)$ uniformly. Positivity persists and elliptic regularity gives smoothness. Its volume ratio is constant so this is the polarized Ricci-flat metric by uniqueness. In particular the Stenzel comparison near the core holds through at least four derivatives, and the metrics on fixed exterior compact sets converge in the same sense. The same argument works for higher fixed $k$.

## 4. Calibrations and the relative class

Rescale a bounded neighborhood of the model zero section by the inner scale. The Ricci-flat Kähler form and the holomorphic volume form, in length weights two and three, converge to the model pair up to constant normalization and phase, by §3 and the residue formula. Normalize the volume form to calibration norm one. The real zero sphere in $Q=1$ is special Lagrangian by conjugation. For the nearby pair choose phase equal to the argument of the period on this oriented sphere. The period is nonzero by convergence after scaling.

For completeness, use small normal graphs on the real sphere, identifying model normal vectors with one-forms by contraction with the model symplectic form. Impose vanishing of the pullbacks of the Kähler form and the imaginary part of the phase-adjusted volume form. These are exact two- and three-forms since $H^2(S^3)=0$ and the imaginary integral vanishes. The derivative at the model is
$$
                    \beta\longmapsto(d\beta,\ \pm d *\beta),
$$
by differentiating closed forms and the special Lagrangian linear algebra in an orthonormal frame. It is invertible onto these exact forms, from $C^{2,\alpha}$ to $C^{1,\alpha}$, by Hodge decomposition, elliptic estimates and $H^1(S^3)=0$. The implicit function theorem gives a small special Lagrangian graph, smooth by elliptic regularity. Equivalently one works with a neighborhood of the model tensors, projecting the equations to exact forms before applying the theorem. Choose the sign of the real part positive on the graph. In a unitary frame this real part has comass one by the determinant inequality and equals volume on the graph.

Use disjoint inner charts. The orientation choices in the homology relation may require changing some phases by $\pi$. The scales $|as|^{1/3}$ and the positive model volumes give the first assertion in (1). All spheres are isotopic to the local zero sections within the filling neighborhoods. They can be used in the exterior comparison of [§§5–6 of the cup-product calculation](split-nodes.md#5-the-relative-four-cycle-and-all-its-cup-products). In particular no Moser choice of representatives is required there. The restriction of the actual Kähler form vanishes on each sphere, so (2) follows for the relative class specified in §5 below.

## 5. An embedded filling with uniform mass bounds

Cut each node chart at a fixed small radius. The link on the smoothing can be identified with $S^3\times S^2$ by the unit tangent bundle of the round three-sphere, using a smooth global orthonormal frame, for instance left translation by unit quaternions. More explicitly, after a fixed phase rotation let $as$ be positive real, and write
$$
       z=(|as|+p^2)^{1/2}x+i p\,y,\quad x\in S^3,\quad
       y\in T_xS^3,\quad |y|=1 .
$$
Here $p\ge0$ is the length of the imaginary part. At $p=0$ the direction is forgotten. A constant unit frame direction $y=y(x)$ gives a smooth embedded radial strip from the zero sphere to the link. In each dyadic annulus with $r$ above a large multiple of $\epsilon$, its four-volume is $O(r^4)$ by the scaled coordinates and §3. In the innermost bounded scaled region its volume is $O(\epsilon^4)$. Use a small ambient graph isotopy there to reach the calibrated sphere. It has bounded derivative in the scaled metric. Thus the strip volumes are uniformly bounded.

On the common exterior take a smooth complex line bundle with first Chern class the restriction of $D_2$. On each link the class is a signed generator from $S^2$ by the local unit intersection. Prescribe a section on a collar with transverse zero set exactly the outer rim of the strip times the collar. This is possible by pulling back a degree-one line bundle and its simple-zero section on the sphere of directions, conjugating for the negative generator. Extend and perturb transversely away from the collars. The oriented zero manifold has bounded volume because we can fix it in a smooth exterior trivialization with the above collars. Join to the strips. The resulting embedded filling represents precisely the relative class in [the exterior comparison](split-nodes.md#5-the-relative-four-cycle-and-all-its-cup-products), by relative Poincaré duality on the exterior. Closed components, if present, can be retained or connected to the component with boundary by narrow oriented tubes along disjoint arcs in the fixed region. The single primitive relation forbids a proper nonempty subset as the boundary of a component.

For the lower bound let $\beta_a$ in one chart be the pullback of a unit-integral volume form of $S^3$ by $z\mapsto x$, cut off smoothly to zero in a fixed outer collar. Choose the orientation to give integral one on $V_{a,s}$. The exterior derivative is supported in the collar with comass bounded by a constant independent of $s$, even though $\beta_a$ itself need not have a uniform bound on the core. For any filling of the indicated sum,
$$
                   1=C(d\beta_a)\le C_*\,\mathbf M(C) .
$$
This also holds if the filling projects from a product with additional flat directions using the product metric.

Equations (1) and (2) concern bare volume and harmonic projection. They do not compute a five-brane action with a self-dual tensor, quantum flux shifts, external fields or gravitational reaction. In particular individual calibrations impose no lower bound on the volume of a global competitor in the zero class. A separate barrier argument is needed for a claim about collective decay.
