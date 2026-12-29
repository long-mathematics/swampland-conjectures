# Two orbits of calibrated spheres and an eighth from a lens space

**29 December 2026.** On a nonempty open family of the [Gross–Popescu covers](scroll.md) there are **sixteen disjoint embedded special Lagrangian three-spheres** in the Ricci-flat metric. Write them in two translation orbits of eight, with independent free homology classes for the two orbits. They are individually volume minimizing in their oriented homology classes.

Consider integral caps $W$ whose boundaries are signed sums of these spheres, allowing multiplicity. More generally allow **any** closed Lagrangian arms contained in their respective small neighborhoods. Require the whole boundary to be zero in integral homology. Then the common kernel of all the harmonic cap periods on free degrees $(m,n)$ is
$$
                              \mathbb Z\times 8\mathbb Z .             \tag{1}
$$
Either orbit alone already gives (1). A second difference of three translates with coefficients $1,-2,1$ gives a primitive eighth on $(0,1)$. It uses four arms counting multiplicity. The two outward orientations need not preserve the same supersymmetry.

These are caps with stationary internal arms in the pure volume problem. Each arm separately carries free homology. We have not proved stability of their combination, force balance with an end, an M5 solution with its tensor field, or a physical magnetic charge in a specified quantum vacuum. In particular the test does **not** detect the [doubled ruling](ruling-chains.md) at $(2,0)$.

## 1. Two real charts in the same family

Use the four quadrics with parameters $[w_0:w_1:w_2]=[2ac:-b^2:a^2+c^2]$ of [Hosono and Takagi, (2.3)–(2.5), §3.1 and Proposition 3.5](https://arxiv.org/pdf/2103.08150v2). The general point of $w_0=0$ has eight additional nodes. We will need only the local equations. Put $w_1=-1$ and choose real parameters close to $[0:-1:2]$ with
$$
                     w_0>0,\qquad w_0+2w_1+w_2>0.
$$
Take a general smooth resolved member in this wedge. It meets the open conditions for the pencil since a real open set is Zariski dense. We do not need a description of all the singularities at the corner itself.

The antiholomorphic involution $c:x_j\mapsto\overline{x}_{-j}$ lifts to the small resolution with sections. Indeed both reversal and complex conjugation preserve the family of Heisenberg-invariant abelian surfaces in the nodal model, hence the pencil, up to action on the base. Use [Gross and Pavanelli, Theorem 1.1](https://arxiv.org/pdf/math/0512182v1) and the [graph description](exchanged-fibers.md#1-an-involution-with-two-smooth-invariant-fibers) applied also to the conjugate model. It acts as minus one on both real divisor classes as two-forms, since the polarizations are conjugated. Thus for the Ricci-flat Kähler form $J$ in any positive class $uH+vA$, the form $-c^*J$ is the same by uniqueness. The fixed locus is Lagrangian. The holomorphic volume form goes to a constant unit multiple of its conjugate after normalization, so each orientable component is special Lagrangian with a suitable phase, hence calibrated.

In the chart $x_0=1$ near the coordinate point, the last three equations at $w_0=0$ have independent linear parts $w_1x_2,w_2x_4,w_1x_6$. Solve them for the even coordinates other than $x_0$. Their solutions vanish to second order in the odd coordinates, also for nearby parameters. On the fixed locus the first equation becomes
$$
                 w_0/2+w_1(|x_1|^2+|x_3|^2)+O(|x_{\rm odd}|^4)=0 .
$$
The exact equation is real. This gives a small embedded three-sphere $P$, by radial solution in every direction, with radius asymptotic to $\sqrt{-w_0/(2w_1)}$. The local complex equation has nondegenerate quadratic part $w_1(x_1x_7+x_3x_5)$, so the small sphere is in the smooth locus. In particular the resolution changes nothing here. The clock $K=\langle\tau\rangle$ preserves $P$ and acts on its directions with weights $1,3$ up to a common sign. It is free and orientation preserving. Thus $P/K$ is a lens space with universal cover $P$.

Translating by the shift $g=\sigma$ gives the eight spheres $P_j=g^jP$. They have the transported orientations. In Fourier coordinates the parameters are, up to common scale,
$$
                       (w_0+2w_1+w_2,\ w_0-w_2,\ w_0-2w_1+w_2).
$$
This is the action of $T$ in the cited §3.1. The first entry is again small positive and the second negative, with the third away from zero. The same construction gives eight spheres $P'_j$ with the roles of the two cyclic factors interchanged, up to inversion. The Fourier transformation transports the pencil and the Ricci-flat metric by the polarization argument. All sixteen spheres are disjoint for sufficiently small parameters, since the two coordinate systems give sixteen distinct limiting points.

## 2. Persistence under complex perturbations

For clarity, one can pass to very general nearby parameters without assuming a metric gluing estimate at the singular corner. Start at the smooth real member just constructed. The Ricci-flat structures vary smoothly locally in smooth trivializations, by the scalar implicit function theorem on the Kähler potential with constants removed. One can use a smooth local family of Kähler representatives from the polarizations and normalize the volume forms and potentials. The linearized equation on zero-mean functions is the scalar Laplacian.

For each sphere choose the phase of the varying volume form by its period on that oriented sphere, real positive after rotation. This is possible since its initial calibrated period is nonzero. On graphs of small normal fields take the two pullbacks of $J$ and the imaginary part of the rotated volume form. Both are exact on the sphere, by $H^2(S^3)=0$ and by the phase choice. At the solution identify the normal field with a one-form $\alpha$ by contraction with $J$. The derivative is
$$
                            \alpha\longmapsto(d\alpha,\ \pm d{*}\alpha)
$$
for compatible unit normalization. This follows by differentiating the closed forms and using a unitary frame with real tangent plane. It is an isomorphism from one-forms to exact two- and three-forms with one less derivative in Hölder spaces. The kernel consists of harmonic one-forms and surjectivity follows by solving separately for the coexact and exact parts using the Hodge Laplacian. The implicit function theorem and elliptic regularity give unique nearby smooth special Lagrangian graphs. All are still disjoint. Translation symmetry persists by uniqueness, since translations fix the volume form on the smooth torus bundle and preserve the metric. In particular the quotient remains a lens space, by equivariant isotopy. We can use an arbitrarily small common neighborhood of parameters.

Thus the construction uses real loci followed by a local deformation argument at a **smooth** metric. It does not need to infer convergence of rescaled Ricci-flat metrics at the nodes. For the separate general vanishing-sphere approach see [Hein and Sun, Appendix A](https://arxiv.org/pdf/1607.02940v2) and the discussion of the gluing issue in [Di Lorenzo, Chapter 4](https://discovery.ucl.ac.uk/id/eprint/10189058/2/20240313Asymptotically_conical_Calabi_Yau_conifolds.pdf).

## 3. The second difference downstairs

Use the first orbit and write $p:X\to Y=X/K$, $M=P/K\subset Y$. Write $D$ for a descent of $H$, which exists since $K$ is cyclic, and $F$ for the fiber divisor downstairs. A translation $g$ complementary to $K$ also acts on $Y$. Here and below $g$ denotes the same action where no confusion is possible.

The integral three-cycle
$$
                           (g_*-1)^2 M
$$
bounds a four-chain $V$ in $Y$. In fact translations act trivially both on rational third homology and on torsion third homology. The former follows by pullback to $X$ and [restriction to the smooth bundle](flat-action.md#2-the-cross-term-on-a-graph), and the latter by the [torsion calculation for the quotients](section-torsion.md#1-generators-from-the-cover-and-one-fiber). Consequently every such second difference is nullhomologous.

Let $d,f$ be the harmonic representatives of $D,F$, and use degree-two differential characters $\widehat D,\widehat F$ of these curvatures and characteristic classes. They are unique with these data since $\pi_1(Y)=K$ is finite. In particular $\widehat F$ is invariant. We have
$$
                        g^*\widehat D-\widehat D=\alpha
$$
where $\alpha$ is a flat line with **primitive** holonomy on $K$. Indeed pull back the two descents to the cover. Conjugating the chosen lift of the clock to $H$ by the shift changes it by the scalar commutator, a primitive eighth root. Their quotient is the trivial bundle upstairs with this deck character. It gives the indicated flat line downstairs by uniqueness. Also $g^*\alpha=\alpha$ as the lifts commute on $X$.

Write $\Delta=g^*-1$. Differential character multiplication now gives
$$
           \Delta^2(\widehat D^2-\widehat D\,\widehat F)=2\alpha^2.
$$
By [Simons and Sullivan, (1.18)–(1.20)](https://arxiv.org/pdf/math/0701077v1), evaluating $\alpha^2$ on $M$ amounts, up to the Bockstein sign convention, to pairing the flat class in $H^1(M,\mathbb R/\mathbb Z)$ with its integral Bockstein in degree two. This has value $\lambda/8$ for an **odd** $\lambda$. Indeed $\pi_1(M)\to\pi_1(Y)$ is an isomorphism by the connected simply connected lifted sphere. The Bockstein is an isomorphism on this lens space and Poincaré duality takes its generator to a generator of $H_1(M)$. We obtain
$$
                       \int_V (d^2-df)=2\lambda/8\pmod1.             \tag{2}
$$
Products of forms denote wedge products. In addition $\int_V f^2=0$ **in the reals**. The class $F^2$ vanishes, and a primitive of $f^2$ can be averaged to be $g$-invariant. It evaluates to zero on the second difference.

## 4. Transfer and the factor of two

Write $h=p^*d$, $a=p^*f$, $r=v/u$ and $j=J/u=h+ra$. The dual harmonic forms of the two electric degrees upstairs are
$$
              \eta_{(1,0)}=\frac{ja}{16},\qquad
              \eta_{(0,1)}=\frac{j(h-(1+r)a)}{16}.
$$
Indeed multiplication by the Kähler form preserves harmonicity and the intersection numbers give the dual periods. In particular the second numerator is $h^2-ha-r(1+r)a^2$.

Take the transfer $W$ of $V$ under $p$. Its boundary is $(g_*-1)^2P$ with **one** copy for each lift of each simplex. The covering degree on the cap is eight. Thus
$$
             2\int_W \eta_{(0,1)}
                =\int_V(d^2-df-r(1+r)f^2)
                \equiv 2\lambda/8\pmod1.
$$
This forces $\int_W\eta_{(0,1)}$ to be a primitive eighth modulo one, since either division by two gives odd numerator over eight. On $(1,0)$ the period is integral by the [translation-invariant ruling character](isometry-kernel.md#3-the-first-degree). This proves the detecting direction of (1). Only the embedded sphere, its stabilizer and the freeness of the actions enter the second-difference computation. Calibration supplies the separate stationarity property.

## 5. All arms in these neighborhoods

Let $z=[P]$, $z'=[P']$ and write $\varphi_z$ for the values on $z$ of the [translation pairing](flat-action.md)
$$
                  B(x,y)=T_x^*\chi_y-\chi_y
$$
on flat characters of component $y$. This is a symmetric bilinear form with values in the connected torus of flat characters, killed by eight. Thus $\varphi_z$ depends only on the free image of $z$.

The form $\varphi_z$ has radical containing $K$, since $K$ preserves $P$. Moreover its value at $(g,g)$ is a primitive eighth. Indeed for the [section character](isometry-kernel.md#4-the-second-degree) $c_R$ the difference $b_g=g^*c_R-c_R$ is flat with component $\pm g$. Hence
$$
             \int_W\eta_{(0,1)}=(\Delta^2 c_R)(P)
                               =\pm\varphi_z(g,g)\pmod1 .
$$
Therefore in coordinates $(x_1,x_2)$ for shift and clock, the two forms are
$$
              \varphi_z(x,y)=\frac{l\, x_1 y_1}{8},\qquad
              \varphi_{z'}(x,y)=\frac{l'\,x_2 y_2}{8}
$$
for two odd integers $l,l'$. This proves that $z,z'$ are independent modulo torsion. Any integral relation in the free quotient would have both coefficients divisible by eight, and repeatedly dividing there would force both zero. It also proves that $(g_*-1)z$ and its analogue for the other orbit generate independent cyclic subgroups of order eight in torsion. Evaluate them against $\chi_y$ to see the two independent primitive characters. The torsion exponent upstairs is eight.

Consequently a sum of oriented spheres with coefficients $k_i,k'_i$ bounds exactly when, for **each orbit separately**,
$$
                       \sum_{i=0}^7 k_i=0,\qquad
                       \sum_{i=0}^7 i k_i=0\pmod8.                   \tag{3}
$$
Here we used that each translation fixes the torsion differences. For the second degree use $8b_g=4B(g,g)$ up to sign, as in the cited section calculation. Since differences on $8c_R$ are translation-invariant flat characters of exponent at most two, their contribution on the orbit of $P$ is $8b_g(P)\sum i k_i$, zero by (3). The same holds for the other orbit. The first degree was already integral by the invariant ruling character. Together with §4 this proves (1) for these sixteen spheres.

Finally choose disjoint tubular neighborhoods of the spheres. In any one of them $h$ and $a$ are exact because $H^2(S^3)=0$. Both harmonic forms in §4 therefore have local primitives of the shape $j\wedge\beta$ for one-forms $\beta$. These pull back to zero on every Lagrangian arm. Replacing such an arm by its integer multiple of the central sphere in local homology costs **zero** period on both degrees by Stokes' theorem. This proves the stronger assertion for all local Lagrangian arms. The argument only needs closed oriented cycles with vanishing pullback of $J$ on their smooth pieces.

The [checks](checks/vanishing_spheres.py) verify the two charts, the action on the lens space, transfer and harmonic normalizations, and the finite difference arithmetic including arbitrary multiplicities. This leaves open the periods of arms outside the specified neighborhoods, and the physical status of even the elementary second difference as an endable tube.
