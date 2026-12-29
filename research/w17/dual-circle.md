# A magnetic denominator on the dual circle bundle

**29 December 2026.** Let $X$ be the very general Gross–Popescu resolution in [the vertical calculation](vertical-orientations.md), $G=(\mathbb Z/8)^2$ its translation group and $B=X/G$. A nonzero torsion component of the flat three-form on $X$ has order $a=2,4$ or $8$. It determines a flat circle bundle $p:Z\to B$ by the topological Fourier–Mukai transform below.

On $Z$ the following three tests on a free vertical charge $m$ agree.

* The charge has a lift to a single slice of the mapping torus.
* Some integral membrane of that charge attains the Kähler area bound.
* The charge pairs integrally with the magnetic cap in §4.

Their common condition is $a\mid m$. At orders four and eight it is also exactly [the support condition on $X$](vertical-orientations.md) for positive charges in the twisted sheaf model with a global orientation. In particular the cap detects the doubled ruling at both orders. [Isometry caps on $X$](isometry-kernel.md) miss it.

The result concerns an auxiliary seven-manifold, including a linear bulk calculation with prescribed sources. Whether the cap gives a physical confined magnetic source in the original five-dimensional vacuum is a further question.

## 1. Two integral normalizations of the transform

Write $H,A$ for hyperplane and fiber on $X$. Use the free divisors $\widehat H,\widehat A$ on $B$ pulling back to $8H,A$ respectively. We use the [section differences](section-torsion.md) and [integral degree coordinates](elliptic-degrees.md#1-the-degrees), in particular
$$
 \operatorname{Tor}H_2(X)=G,\qquad H_2(B)=\mathbb Z^2,\qquad \pi_1(B)=G .
$$
Use the relative Poincaré equivalence with the chosen zero section $R$ and the polarization identification of the dual fibration. See [Schnell, Theorem 4.1 and Lemmas 5.1–5.3](https://www.math.stonybrook.edu/~cschnell/pdf/papers/gross-popescu.pdf#page=5), [Bak, §§5–7](https://arxiv.org/pdf/0903.5488v1) and [Addington on the induced topological K-theory isomorphism](https://arxiv.org/pdf/1306.6538v4). Take the kernel from $X$ to $B$, normalized along $R$ on the smooth locus. Transposing a kernel giving the equivalence in the opposite direction works here by duality and the adjoint formula. The two computations only require its ordinary Poincaré restriction over smooth fibers.

**Flat component.** Write the Bockstein of the flat difference as
$$
             \beta\chi=\operatorname{PD}_X([R_h]-[R]),\qquad R_h=hR .
$$
In complex topological $K^0(X)$ take $\xi_h=[\mathcal O_{R_h}]-[\mathcal O_R]$. It is torsion by the rational Chern character, since both curves have Euler characteristic one. Its leading class is the displayed difference and its order is exactly $a=\operatorname{ord}(h)$. Indeed the leading degree-four class of a structure sheaf on a smooth curve is the integral Thom class pushed to the ambient threefold. In the Atiyah–Hirzebruch filtration the only possible incoming differential there comes from $H^1=0$. The last group in degree six is free of rank one since the differentials vanish rationally and $H^6=\mathbb Z$. Thus no torsion can be hidden in the next step. On $B$ the same argument with $H^4(B)=\mathbb Z^2$ shows that the determinant is injective on torsion in $K^0(B)$.

The determinant of the transform of $\xi_h$ is a torsion line on $B$. On a smooth fiber $\widehat U=U/G=\operatorname{Pic}^0(U)$ it is the line corresponding to $h\in U$ by biduality, by restriction to the two points of the sections. There is no normalization ambiguity from a common line on the target. Since $H^1(B,\mathbb R)=0$, the flat character is unique, and $\pi_1(\widehat U)\to G$ is onto. In a symplectic level basis the character is, with a choice of sign,
$$
                       c_h(x)=\frac{\det(h,x)}8\bmod 1 .              \tag{1}
$$
Indeed if $U$ has lattice $\Lambda$ and polarization form $E$, the lattice of $\widehat U$ in this description is $\Lambda^\#=\{v:E(v,\Lambda)\subset\mathbb Z\}$. A loop lifting $x\in\Lambda^\#/\Lambda$ evaluates by $E(\tilde h,\tilde x)$ modulo one. The elementary divisors $1,8$ give (1). Inverting the convention inverts the resulting character.

**Free vertical unit.** In rational cohomology the transform of a vertical curve of degrees $(m,0)$ with zero Euler component has degrees $(-m,0)$ and still zero Euler component. To see the normalization take the class on a smooth $U$ given by
$$
            [\mathcal O_U(H)]-[\mathcal O_U]-8[\mathcal O_{\rm pt}] .
$$
Its Chern character is just $H|_U$. Pushing into $X$ gives 16 vertical units with zero Euler component, since $\int_U H^2=16$ and the normal line is trivial. The fiber transform on this class is integration against $\exp(c_1(\mathcal P))$ for the Poincaré bundle $\mathcal P$. The two blocks with coefficients $(1,8)$ go to $(-8,-1)$ in dual coordinates. This is $-\widehat H|_{\widehat U}$, whose pushforward has degree $-16$ since $\int_{\widehat U}\widehat H^2=16$. Both pushforwards are pure degree four. This proves the assertion by division over $\mathbb Q$ in the primitive integral free coordinates. For instance a unit on $X$ is $[\mathcal O_L(-1)]$ on a ruling $L$. This free calculation makes no assertion about a torsion summand in its image.

## 2. The mapping torus and the obstruction to a constant circle coordinate

Set $d=8/a$, $K=\ker c_h$, $Y=X/K$ and $f:Y\to B$. Choose a basis $g,j$ of $G$ with $\det(g,j)=1$, $c_h(g)=1/a$, $c_h(j)=0$. Such a basis follows by completing a primitive lift of $h/d$ modulo eight, with the sign chosen for the determinant. Then
$$
           K=\langle ag,j\rangle\simeq\mathbb Z/d\oplus\mathbb Z/8 .
$$
Write $D,F$ on $Y$ for divisors pulling back to $dH,A$ on $X$. Modulo torsion
$$
 f^*\widehat H=aD,\quad f^*\widehat A=F,\quad
 f_*D=\widehat H,\quad f_*F=a\widehat A .
$$
Write $T$ for translation by $g$ on $Y$. Use
$$
 Z=(Y\times\mathbb R)/((y,t)\sim(Ty,t+1)),\qquad
 p([y,t])=f(y),\qquad \tau([y,t])=t\bmod1 .
$$
Thus $p$ is the flat circle bundle of (1) up to inversion, with coordinate period $a$ on the circle over $B$. The map $\tau$ has period one and fiber $Y$. Use the product metric $f^*g_B+\lambda^2dt^2$ with $g_B$ Kähler. It is locally Ricci-flat for a Ricci-flat choice of $g_B$.

For $Q\in H_2(Z)$ write $(m,n)=(\widehat H,\widehat A)\cdot p_*Q$. The Gysin sequence gives all $(m,n)$ since the Euler class is torsion. On the other hand the Wang sequence gives
$$
  0\longrightarrow H_2(Y)_{T}\longrightarrow H_2(Z)
      \xrightarrow{\ \partial\ } H_1(Y)^T\longrightarrow0,\qquad
  H_2(Y)_T=\mathbb Z^2,\quad H_1(Y)^T=K .                            \tag{2}
$$
Indeed $T$ kills no free coordinate in passage to coinvariants, and $(T_*-1)[R]$ generates the entire torsion of $H_2(Y)$ by [the section calculation](section-torsion.md). The action on $K$ is trivial by commutativity. The first group in (2) projects injectively to $a\mathbb Z\oplus\mathbb Z$ in the indicated degrees. The boundary is the oriented slice at a regular value of $\tau$, with $dt$ first.

There is an exact formula
$$
        \det(g,\partial Q)=m\bmod a,\qquad
        \partial(\operatorname{Tor}H_2(Z))=aG\simeq(\mathbb Z/d)^2 .  \tag{3}
$$
In fact $\ker p_*$ injects into $K$ and has order $|K|/a=d^2$ by (2). The full circle over a loop in $B$ of class $x$ gives a torus with zero pushforward and slice $ax$ up to orientation. This follows by lifting the loop and concatenating its $a$ translates at fixed $\tau$. Hence these tori account for the entire kernel, which equals the torsion subgroup. The first identity holds there and on the first group in (2). To check the last generator take loops in $\widehat U$ lifting $g,j$ in the enlarged lattice, using just the block of elementary divisor eight upstairs. Their torus has $\widehat H$-degree $\det(g,j)=1\bmod8$ since the enlarged block has degree one. Lift the two circles with windings $1,0$ in $t$. The identifications defining $Z$ make this a torus with slice $j$. This proves (3).

A specified lift $Q$ can have an extra torsion obstruction to lying in a slice. Existence of **some** lift in a slice is exactly $a\mid m$.

## 3. A positive gap for each forbidden residue

Let $\omega$ be the Kähler form pulled back from $B$. Write $\ell(k)$ for the infimum of lengths of integral one-cycles of class $k$ in $Y$. For $k\ne0$ it is positive. For smooth multicurves this follows by putting each sufficiently short loop in a contractible ball. The same conclusion for integral cycles follows by the small-mass deformation theorem. Every closed oriented membrane $\Sigma$ of class $Q$, allowing disconnected surfaces and multiplicity, satisfies
$$
           \operatorname{area}(\Sigma)^2
              \ \ge\ \left(\int_Q\omega\right)^2+
                         \lambda^2\ell(\partial Q)^2 .               \tag{4}
$$
Indeed on a unit tangent two-plane choose the first unit vector horizontal for $p$. The square of the Kähler evaluation is at most the squared horizontal length of the second vector. Adding $\lambda^2|dt|_{\rm tan}^2$ gives at most one. Integrate this two-component estimate using the triangle inequality and then coarea for $\tau$ of period one. Almost every slice represents $\partial Q$. The same proof applies to an integral two-cycle using rectifiable tangent planes and slicing.

If $a\nmid m$, (3) makes the gap uniform over lifts of the fixed free charge since $K$ is finite. If $n=0$ and $a\mid m$, the elliptic double curve in a singular fiber on $Y$ has $D$-degree $8d/|K|=1$. Take $|m|/a$ copies in a single slice with appropriate orientation, attaining the area bound. This is a statement about cycles. Even saturation by several copies need not give a single particle.

## 4. The magnetic cap

Translation changes an integral divisor by a flat line. In the orientation of (1), up to the common sign of the commutator convention, the character of $T^*\mathcal O_Y(D)\otimes\mathcal O_Y(-D)$ on $k\in K$ is
$$
                       \frac{d\det(g,k)}8=\frac{\det(g,k)}a
                            \pmod1 .                                 \tag{5}
$$
To see this, lift $D$ to $dH$ and compare its $K$-linearization with the translate using a lift of $g$ in the theta group. The ratio is the scalar commutator on the $d$th power. This also shows that the character is independent of the chosen descent. It has order $a$ by evaluation on $j$. Consequently
$$
          P=T^{-1}D-D
$$
in cycle notation has nonzero class of order $a$ in $H_4(Y)$. It bounds in $Z$ by the sweep $W=D\times[0,1]$ with increasing $t$, since $(y,1)$ is identified with $(T^{-1}y,0)$.

For the free pairing let $\eta_{p_*Q}$ be harmonic Poincaré duality on $B$. Orient $Z$ by $dt$ and $B$. Its harmonic form dual to $Q$ is
$$
               \eta_Q=\frac{dt}{a}\wedge p^*\eta_{p_*Q} .
$$
It is harmonic by the local product metric. Pairing against pullbacks of two-forms proves the normalization since a full circle has $t$-period $a$ and $H^2(Z,\mathbb R)=p^*H^2(B,\mathbb R)$ by Gysin and $b_1(B)=0$. Therefore
$$
       \int_W\eta_Q=\frac1a\int_D f^*\eta_{p_*Q}=\frac ma .            \tag{6}
$$
Any other four-cycle of the same class as $P$ in the slice can be reached by adding a five-chain in that slice, with zero change in (6). Changing the filling in $Z$ adds an integer. Equations (3) and (5) recover the same fractional part by linking in $Y$.

For an embedded construction replace $D$ by a smooth divisor $D'$ in $|rD+sF|$ with $r\equiv1\bmod a$. Such choices exist. The product of the contraction by $H$ and the fibration on $X$ is finite onto its image, since the contracted curves are sections. Thus $D+F$ is ample by finite pullback and descent. Take $r=s$ sufficiently large in the specified progression and use Bertini. The period becomes $rm/a+sn$, with the same fractional part.

In $\mathbb R^3\times Z$ use two parallel long arms over $D'$ and $T^{-1}D'$ in the same slice at distinct external positions. Each straight part individually is calibrated with its own orientation. Join them at one end by sweeping $D'$ along an embedded bend in external space with $t$ increasing smoothly from zero to one, constant near each seam. Return at the other end with the opposite sweep. The external curve can be a smooth elongated oval with straight sides. This gives a smooth closed spatial five-manifold even if the divisors meet in $Y$. Its ends have opposite periods.

In the static linear product equations $dG_4=\operatorname{PD}(M_5)$, $d^*G_4=0$ for this prescribed spatial locus $M_5$, project by $\int_Z G_4\wedge\eta_Q$. As in [the relative pair calculation](translated-pair.md#3-exterior-magnetic-charge-in-the-linear-product-theory) the projected two-form is the decaying Coulomb field of the projected end sources. The arms have internal rank four and contribute zero to the projected source. A sphere of radius $R$ about one bend with fixed-width holes about the arms misses $O(R^{-2}+(L-R)^{-2})$ projected flux at arm length $L$. Thus (6) modulo one is the exterior measurement in the limit $1\ll R\ll L$.

## 5. What transfers

[The finite check](checks/dual_circle.py) integrates the exterior algebra kernel on a marked torus and tests the arithmetic in (1)–(6) for all 63 nonzero labels, including the choice of deck generator and every pair of projected loop classes. It does not test a dynamical duality.

The suggested physical route is an extra spacetime circle on the $X$ side, a fiberwise transform of the resulting type IIA data and an M-theory circle on the $B$ side. The calculation identifies torsion in topological K-theory and the free vertical coordinate. It does not identify the complete differential fields, prove equivalence of the particle spectra or include the backreaction of magnetic sources. In particular neither a four-dimensional magnetic probe nor a very heavy pair at finite circle radius automatically produces a five-dimensional dynamical string with a physical confining membrane when the original circle decompactifies. The scaling of the arms and the nature of their inverse transform matter.
