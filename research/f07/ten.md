# Ten dimensions for the rank-415 Fermat flux

**Result.** For the specific shifted primitive class $G_b$ in
[the curve paper, §2](../../papers/fermat-curve.tex), the germ of its
Hodge locus in the 426-dimensional marked sextic deformation space has
dimension **10** and codimension **416**. The cost per codimension is
$435/1664$. The period equations give a nonreduced germ with a unique
top-dimensional component, smooth as a reduced germ. This does not
exclude additional components of smaller dimension.

The [quintic calculation](README.md) gives the upper bound. We prove
the lower bound by extending [the eight-dimensional family](conics.md).
We use its notation $a,b,d,e,f,c$ for the original coordinates,
$u=\exp(\pi i/6),\ v_j=u^{2j+1},\ w=u^4$ and
$X=d/u^9,\ Y=e/u^5,\ Z=-f$. All cohomology classes are marked
near the Fermat point. The argument uses the decomposition of $3G_b$
in [moving triples, §1](cubics.md), including its phase conventions.

The two new parameters come from one quadratic term $H=\tau ac$ and
one choice of hyperplane. It helps to work temporarily in projective
six-space. There the triples will be hyperplane sections of families
of planes. Two particular planes also have to survive individually.
We make them meet in a point and choose the hyperplane through both.
An independent presentation of the sextic moves the two remaining
classes $J_1,J_3$.

## 1. The cubic forms

Keep the eight parameters $r,t,m,p,\sigma,q,k,l$ of
[conics.md, §1](conics.md), with $\sigma$ near one and the rest near
zero. Adjoin a linear coordinate $V$. Put
$$
\begin{aligned}
 g&=1+q+q^2,\qquad \Lambda=g/(1-q)^2,\qquad H=\tau ac,\\
 U&=X+w^2Y+wZ+V/(1-q),\\
 P&=U-(1-q)X,\quad Q=U-(1-q)w^2Y,\quad R=U-(1-q)wZ .
\end{aligned}
$$
Thus $P+Q+R=(2+q)U+V$ and $(P,Q,R,U)$ are linear coordinates.
Use $\mathcal B$ of [the weighted identity, §1](toric.md), always
with the displayed $U,H$. Set
$$
\begin{aligned}
 j&=q-w,\qquad n=q-w^2,\qquad C=1+jk,\quad D=1+nk,\\
 E&=l+1/3,\qquad I=jl-(2w+1)/3,\\
 (d_A,e_A,t_A)&=\left(\frac{wC}{kj},\frac{(w-1)k}{D},
                           \frac{(2w+1)D}{nC}\right),\\
 (d_B,e_B,t_B)&=\left(\frac{(w-1)E}{ln},\frac{(2w+1)l}{I},
                            \frac{wI}{Ej}\right).
\end{aligned}
$$
Each triple has product $3/g$. Use the same scalars as before,
$$
 \alpha=-3kgCD,\qquad \beta=-27wlgEI ,
$$
and take
$$
\begin{aligned}
 S&=\Lambda(U^3+UH-3PQR/g),\\
 A&=\alpha\Lambda\,\mathcal B(d_A P,e_A Q,t_A R),\\
 B&=\beta\Lambda\,\mathcal B(d_B Q,e_B P,t_B R).
\end{aligned}
$$
The apparent poles cancel. The first argument of $\mathcal B$ occurs
squared only when multiplied by the second argument. The latter
vanishes to first order with the corresponding parameter. Restricting
to $V=H=0$ gives exactly the three cubics of [conics.md](conics.md).
These substitutions and the ones in §§3–4 are checked in
[scrolls.py](scrolls.py).

## 2. The sextic

Write $R_\pm$ for the two roots of $R_*^2+2rR_*+1=0$, with initial
values $\pm i$. Use $T_\pm$ similarly for $t$. Put
$$
 x=a^3,\qquad y=b^3-3pabc,\qquad z=c^3,\qquad
 d_0=1/(i\sigma),\qquad d_1=-\Lambda^2\tau^3/(27d_0).
$$
Define cubic forms $v,s$ by
$$
 y=v+p^3s,\qquad S=d_0s+d_1v .
$$
This linear change is invertible. Define
$$
\begin{aligned}
 Q_0={}&x^2+v^2+z^2+s^2+
     2(rxv+tvz+mxz+txs+(2rt-m)vs+rzs),\\
 L={}&\frac{d_0R_-(R_+z-s)+d_1(x-R_-v)}{R_+-R_-},\\
 M={}&\frac{d_0(T_+s-x)+d_1T_+(v-T_-z)}{T_+-T_-},\\
 F={}&Q_0+2(A-\alpha L)(B-\beta M).
\end{aligned}
$$
When $\tau=V=0$ these are the equations of the eight-dimensional
family after substituting $s=i\sigma S$ in its old notation. In
particular at the center of the original parameters, with $V=\tau=0$,
we have the Fermat sextic. All hyperplane sections near $V=0$ are
smooth after shrinking the parameters. No smoothness assumption on
the ambient fivefold is needed.

For each choice of $R_i$ take $x=R_i v,\ s=R_i z$. Then $Q_0=0$.
For each $T_j$ take $v=T_j z,\ x=T_j s$, again giving $Q_0=0$.
In these two cases the conditions on $x,y,z$ are, respectively,
$$
\begin{aligned}
 x-R_i y+p^3R_i^2z &= \prod_{\xi^3=R_i}(a-\xi b+p\xi^2 c)=0,\\
 y-T_jz-p^3x/T_j &= \prod_{\xi^3=T_j}(b-\xi c-p a/\xi)=0.
\end{aligned}
$$
Conversely impose one of the three linear factors in the appropriate
row and the following two cubic equations. They recover the indicated
relations in $x,v,z,s$ by the invertible change above and give $F=0$.

| Row | First equation | Second equation |
|---|---|---|
| $D_+$ | $S=d_1 x/R_++d_0R_+z$ | $A=\alpha d_1 x/R_+$ |
| $D_-$ | $S=d_1 x/R_-+d_0R_-z$ | $A=\alpha d_0R_-z$ |
| $E_+$ | $S=d_0 x/T_++d_1 T_+z$ | $B=\beta d_1T_+z$ |
| $E_-$ | $S=d_0 x/T_-+d_1 T_-z$ | $B=\beta d_0 x/T_-$ |

## 3. A second presentation of the same equation

This step moves the classes $J_1,J_3$. Regarding $S,A,B$ as formal
variables, we complete the square in $x,y,z$. First add a correction
term. Put
$$
 D_0=1-r^2-t^2-m^2+2rtm,\qquad
 \theta=\frac{d_0^2+d_1^2+2d_0d_1(m-2rt)}{D_0},
 \qquad j_0=\frac{4d_0d_1}{\theta}.
$$
For the form $Q_0+j_0xz$ in $x,v,z,s$, write $\langle\ ,\ \rangle$
for the inverse pairing on covectors. Direct multiplication gives
$$
 \langle S,S\rangle=\theta,\qquad
 \langle K,K\rangle=0\quad(K=L,L-S,M,M-S).
$$
For example these can be checked after multiplying the matrix by
$\theta D_0$, using its adjugate and replacing $R_-=-2r-R_+$,
$T_-=-2t-T_+$.

Add the hyperbolic pair $A-\alpha L,B-\beta M$. The inverse of the
residual matrix on $S,A,B$ after completing the square in $x,y,z$
is the restriction of the full inverse to those three covectors.
Its matrix is
$$
 \begin{pmatrix}
  \theta&\alpha\theta/2&\beta\theta/2\\
  \alpha\theta/2&0&c_0\\
  \beta\theta/2&c_0&0
 \end{pmatrix},
 \qquad c_0=1+\alpha\beta\langle L,M\rangle .
$$
Consequently with $\nu=-\theta/(2c_0)$ and
$\delta=1/(\theta(1+\nu\alpha\beta))$ we have
$$
\begin{aligned}
 F={}&x'^2+y'^2+z'^2+\delta\big[
 (S+\nu(\alpha B+\beta A))^2-4\nu(1+\nu\alpha\beta)AB\\
 &\hspace{44mm}+\tfrac4{27}\Lambda^2(1+\nu\alpha\beta)H^3\big].
\end{aligned}
$$
Indeed the first two terms in brackets give the inverse of the
displayed matrix after multiplication by $\delta$. The last one
removes $j_0xz$ since $H^3=\tau^3xz$. The three primed cubic forms
can be chosen holomorphically, initially $a^3,b^3,c^3$, by taking a
symmetric square root of the matrix in $x,y,z$ near the identity.

Here is the exact change to [the weighted identity](toric.md).
Put $b_0=t_A/(2+w)$ and use its variables and parameters with stars,
$$
\begin{aligned}
 P_*&=P,\quad Q_*=Q/(gb_0),\quad R_*=b_0R,\\
 k_*&=1/d_A,\quad z_*=\frac{t_B}{(1+2w)b_0},
 \quad l_*=\frac1{gb_0d_B z_*},\quad d_*=z_*-1,\\
 a_*&=3k_*,\quad b_*=-3wl_*z_*^2,\qquad
 \nu_*=\nu\frac{\alpha\beta}{a_*b_*}.
\end{aligned}
$$
The ratios $\alpha/a_*$ and $\beta/b_*$ are units with initial value
one. Also $b_0,z_*$ start at one and $\nu_*$ at $1/2$. The products
of the two triples in §1 ensure
$S=\Lambda S_*,\ A=\Lambda(\alpha/a_*)A_*,\
B=\Lambda(\beta/b_*)B_*$. Hence the bracket is exactly
$\Lambda^2\mathcal D_*$.

By the certificate there are a cubic $\Gamma$ and three quadrics
$N_j$ with
$$
 F=x'^2+y'^2+z'^2+\Gamma^2+\text{unit}\cdot N_0N_1N_2.
$$
Take $\Gamma=\Lambda\sqrt{\delta/D_*}\,J_*$ with square root
initially $i$, using the scalar and cubic from that certificate.
At the center on $V=0$, $\Gamma=d^3+e^3+if^3$. By $P+Q+R=2U$
the initial factor for $t=w^{j+2}$ in the certificate is
$w^{-1}(X-w^j Z)(Y-w^{j+1}Z)$. Therefore the complete intersections
$$
 x'-iy'=z'+i\Gamma=N_j=0
$$
on the moving hyperplane have the initial cycles of
[conics.md, §4](conics.md). They consist of the 18 planes for
$J_{2j+1}$ with multiplicity one. The central codimension is three,
so these relative complete intersections are flat near the center.
This transports all the required $J$ classes.

## 4. The moving triples in one more variable

For this step work near generic small parameters with $kl\ne0$ in the
original eight-dimensional family. We explain below why the dense
choice suffices for the dimension at the Fermat point.

In the $D$ rows take $(x_1,x_2,x_3)=(d_A P,e_A Q,t_A R)$.
In the $E$ rows use $(d_B Q,e_B P,t_B R)$.
Let $L_0,M_0,N_0$ be the three sums with coefficients
$(1,1,1),(1,w,w^2),(1,w^2,w)$ on this triple, each divided by
three. In this section use linear coordinates
$$
 \xi=\frac{1-w}{3}U+\frac{2+w}{3}L_0,\qquad
 \eta=M_0,\qquad \zeta=3N_0,\qquad \chi=3(U-L_0).
$$
Then $\mathcal B(x_1,x_2,x_3)$ and
$S/\Lambda-\mathcal B(x_1,x_2,x_3)$ are respectively
$$
\begin{aligned}
 f_w &= -\eta^3+\xi\eta\zeta+\xi^2\chi+\xi H,\\
 g_w &= -\zeta^3/27+\frac{w-1}{9}\chi
            (\eta\zeta-w\xi\chi-(1+w)H).
\end{aligned}
$$
They exchange roles on passing to
$$
 (\xi,\eta,\zeta,\chi)\longmapsto
 ((2+w)\chi/9,\ \zeta/3,\ 3w\eta,\ 3(2+w)\xi),
 \qquad w\longmapsto w^2 .
$$
Use the exchanged coordinates for each minus row. In the formulas
below let $\omega$ denote $w$ for a plus row and $w^2$ for a minus row.

Inside one of the linear factors from §2 eliminate $b$. Put
$(A_1,A_2)=(a,c)$ for $D$ and $(c,a)$ for $E$. The two cubic conditions
of the chosen row are
$$
 f_\omega=\phi A_1^3,\qquad g_\omega=\psi A_2^3,\qquad
 (\phi,\psi)=
 \begin{cases}
  (d_1/R_i,d_0R_i)/\Lambda& (D_i),\\
  (d_1 T_j,d_0/T_j)/\Lambda& (E_j).
 \end{cases}
$$
They satisfy $\phi\psi=-\tau^3/27$ and $\psi$ is a unit. Choose one
of the three holomorphic roots $\mu^3=-27\psi$, put
$\lambda=-\tau/\mu$, and let $s_1=\lambda A_1,\ s_2=\mu A_2$.
Thus $H=-s_1s_2$.
For each $\rho$ the following equations give a projective plane with
free homogeneous coordinates $\xi,A_1,A_2$,
$$
\begin{aligned}
 \eta &=\rho\xi+s_1,\\
 \zeta &=(2+\omega)\rho^2\xi+3\rho s_1+s_2,\\
 \chi &=-(1+\omega)\rho^3\xi-(2+\omega)\rho^2s_1-\rho s_2 .
\end{aligned}
$$
Substitution gives $f_\omega=-s_1^3,\ g_\omega=-s_2^3/27$, exactly as
required.

These planes extend over $\rho=\infty$. In fact, the three-by-three
minors of their six-by-three coordinate matrix have degree at most
three in $\rho$. For the possible degree-four minor the cancellation
is $(2+\omega)^2=3(1+\omega)$. The minor using $\chi,A_1,A_2$ has
nonzero degree-three term. Thus the Plücker map has no base points,
including when $\lambda=0$, and the determinant of the tautological
subbundle has degree $-3$. Take the projective bundle of lines in
this rank-three subbundle over the parameterized projective line.
Writing $h_0$ for the hyperplane class on the image pulled back to
this bundle, $\int h_0^3=3$ by the projective bundle formula.
The map is generically one-to-one by
$\rho=(\eta-s_1)/\xi$ on $\xi\ne0$.

Intersect on this bundle with the chosen hyperplane near $V=0$.
It is a relative Cartier divisor, flat over the parameters whenever
the hyperplane contains no entire three-dimensional image. For the
initial hyperplane this follows also from the description below.
One may have whole **planes** in the intersection. The divisor still
has degree three after pushforward. Proper pushforward of its
fundamental cycles gives flat cohomology classes in the smooth family
of sextics, as in [moving triples, §4](cubics.md).

## 5. Identifying the classes

At $\tau=V=0$ the base plane cubic in $X,Y,Z$ is $f_\omega=0$, up to
a scalar. These are precisely $A,A-\alpha S,B,B-\beta S$ in the four
rows. On $\xi\ne0$ the formula of §4 picks the unique section
$$
 A_2=\frac1{\mu}\left(\zeta-(2+\omega)\eta^2/\xi\right)
$$
with $\rho=\eta/\xi$, leaving $A_1$ free. Indeed the first cubic
then determines $\chi$. In each row $\xi$ is a nonzero linear form
on $V=0$ for generic parameters. The scroll at $\tau=0$ projects
onto the surface $f_\omega=0$ in the four linear coordinates of §4
on that open chart. This surface is not contained in a hyperplane,
since its equation is irreducible, linear in $\chi$ with relatively
prime coefficients. Thus the Cartier condition in §4 holds.

Here are details ensuring that this chart meets all the components
we need. The two plus cubics specialize at $V=H=0$ to a line and a
conic, with the line $X+qY+Z=0$ for $A$ and $X+wqY+w^2Z=0$ for $B$.
For generic small parameters the conic is smooth. Both minus cubics
are irreducible with one node. To see these generic assertions use
the vertices and numbering of [moving triples, §2](cubics.md).
At $q=0$ the values of the first derivatives in $k$ for $A$ and
$l$ for $B$, at vertices $12,13,23$ respectively, are
$$
\begin{array}{c|ccc}
 A &0&0&-3\\
 A-\alpha S &-3&-3&0\\
 B &0&3(2+w)&0\\
 B-\beta S &3(2+w)&0&-3(2+w).
\end{array}
$$
Use $Z=1$ at finite vertices, $X=1$ at the infinite vertex of $A$
and $Y=1$ at the infinite vertex of $B$. A nonzero entry smooths the
corresponding node. The retained nodes are given in
[conics.md, §1](conics.md). Compactness and the ordinary central
nodes rule out other singularities nearby. A reducible plane cubic
cannot have just one ordinary node and no other singularity.

For the plus rows $\alpha\xi$ or $\beta\xi$ tends respectively to
$(2+w)P/3$ or $(1-w)Q/3$ at the center. Neither line is the respective
separate line. For the minus rows the new first coordinate is
$U-\xi$ in terms of the plus coordinate, so it too is nonzero as a
form. The chart therefore meets a dense open of every component.
The graphs over these components, joined to the free coordinate,
already have total degree at least three. Indeed linear projection
onto each base curve with the free coordinate adjoined has degree one
on the open graph, hence the degree is at least that of the cone on
the curve. Equivalently one can intersect it with two general
hyperplanes in the projected coordinates, away from the vertex.
The degree from §4 shows that the graphs occur once each and there
are no other surface contributions.

The section extends regularly to the normalization of each component.
Its cube is a regular section of $\mathcal O(3)$ there, so it has no
poles. On a minus row the three choices of root are exactly the
three sections on the connected partial normalization of
[moving triples, §4](cubics.md). On a plus row we must also compare
the phases on the line and conic. For $A$ use the intersection near
vertex $13$, for $B$ the one near $23$. At those points $\xi$ is
nonzero by the limits just calculated. The two sections therefore
agree at this intersection. In the central notation the prescriptions
on these two lines agree as well. For $A$ they give $e/v_k=d/v_k$
at $13$, and for $B$ they give $v_n e=v_n d$ at $23$. The prescribed
values there are nonzero, so agreement persists for the sections
previously constructed, by continuity of cube roots. This matches
the relative phases, including when the two components in the partial
normalization are disjoint.

Thus each of the three choices gives one of the specified triples
$D_{hk}$ or $E_{hk}$ for the external linear factor indexed by $h$.
This transports all the triples simultaneously for nearby
$\tau$ and hyperplane. The remaining individual planes require a
choice of that hyperplane.

## 6. Keeping two individual planes

By [the decomposition](cubics.md) we also need
$C_{012435}^{040}$ and $C_{031524}^{222}$. These are the separate
line of $D_+$ for the external root $v_D$ near $u$, and the separate
line of $E_+$ for the root $v_E$ near $u^5$, each with a specified
choice of $\mu$. At $\tau=0$ and $V=0$ the corresponding graphs are
members of the two plane families of §4. In fact $\eta/\xi$ is
constant on a separate line. The linear form $\xi$ has a zero there,
and $f_\omega=0$ makes $\eta$ vanish at the same point. The graph
fills the whole plane for that constant $\rho$.

We give the incidence argument in detail since imposing independent
hyperplane conditions on the two marked planes could lose a parameter.
The two external linear factors meet at
$$
 c=1,\qquad a=v_Dv_E,\qquad b=v_E+p v_D,
$$
up to scaling. In particular $x=R_+T_+$, so the two values of $S$ in
§2 agree for **all** $\tau$. In the four internal affine coordinates
this common level of $S$ is a smooth threefold near the initial point,
by homogeneity at $\tau=0$ and nonzero level.

At $\tau=V=0$ the two graphs meet in this slice. The two separate
lines of §5 are transverse in the projective plane. Their intersection
has $S\ne0$ near the center, and at the center the chosen lifts meet
at $d=f=0,\ e=u$ for $c=1$. Selecting the nearby scaling by the
specified value of $S$ makes them meet for the eight parameters,
because the three scalings remain distinct. They meet transversely as
affine lines on the surface cut by $V=0$ in the level threefold.
Indeed projection to the projective plane is locally invertible on
that surface by the nonzero level. We can and do require the meeting
point to be smooth on each plane cubic and to have $\xi\ne0$ in each
chart. These are open conditions holding generically. At $q=0$ the
intersection is $[0:1:0]$ in $(X,Y,Z)$, away from the other factor
of $A$, and the conic of $B$ there has nonzero linear term in $l$.
A smooth point of $f_\omega=0$ at $H=0$ cannot have $\xi=0$, since
then $\eta=0$ and all first derivatives in the internal variables
vanish.

Fix the $D$ plane parameter $\rho_D$ at its initial value as $\tau$
varies. This initial value varies holomorphically with the original
eight parameters. In the affine slice the plane gives a line on the
level threefold. Let the $E$ plane parameter vary. The union of its
lines is locally a smooth surface there at $\tau=0$, cut out by
$f_w=0$ for $E$. Indeed the $V=0$ section is the smooth branch of the
separate line just described, and $\xi\ne0$ recovers $\rho_E$
regularly. The cube root on that branch is fixed by its initial
nonzero value. More explicitly, the surface is parametrized by
$(\rho_E,\xi)$ in §4 with a regular inverse on its image. Its section
by $V=0$ is transverse, since on the $V=0$ level surface $f_w$
has nonzero derivative across the separate line. The $D$ line is
therefore transverse to the swept $E$ surface inside the common
threefold. The analytic implicit function theorem keeps the intersection
and gives a holomorphic choice of $\rho_E$ for small $\tau$ and nearby
values of the eight parameters.

At the initial parameters the marked projective planes meet in just
one point. This remains so since they meet and span at least a
projective four-space by openness of the rank condition. They span
exactly that four-space in projective six-space. The hyperplanes
through it form a pencil depending holomorphically on the parameters.
Choose an affine parameter $\epsilon$ on the pencil near the initial
hyperplane, with $\epsilon=0$ giving $V=0$ for $\tau=0$ on the entire
eight-parameter base. This is possible by solving the linear conditions
in a fixed nonsingular minor. The marked planes are now both contained
in the chosen hyperplane. Their classes, and hence every summand needed
for $3G_b$, move in this family.

## 7. Dimension in the marked space

Use the six independent coordinates $a,b,c,X,Y,Z$ on a hyperplane near
$V=0$ by solving for $V$. At $\tau=\epsilon=0$ this construction has
the original eight independent derivatives. The independence was
checked in [conics.md, §1](conics.md) at the center and persists nearby.

Separate forms by total degree in $a,b,c$ modulo three. At these base
points the polynomial has only degrees divisible by three, so the
Jacobian quotient respects this decomposition. The eight derivatives
have residue zero. Variation of the hyperplane contributes in residues
zero and one only. At the central limit the second hyperplane equation
through both marked planes inside $V=0$ can be taken as
$$
 L_1=e-u c-u^{-5}(a-u b)=0 .
$$
It vanishes on both planes and is unique up to scaling, since they span
a four-space. The residue-one part of $\partial_\epsilon F$ at the
base therefore has a nonzero limit up to normalization. In detail,
the pencil direction can be normalized continuously so that the
limiting variation of $V$ is $L_1$. At zero the coefficient of $X^4Y$
in $\partial_V F$ is $6w^2$, and the external part of $L_1$ is nonzero.
Their product survives modulo the ideal of fifth powers.

The residue-two part of $\partial_\tau F$ is independent of the
hyperplane variation. At zero it is $ac\,\partial_H F$, with
coefficient $-2$ on $acX^4$. Here $d_1$ starts in order three in
$\tau$. These coefficients are checked in [scrolls.py](scrolls.py).
For clarity, the limiting cubic forms at the central parameters,
keeping $V,H$ free, are
$$
\begin{aligned}
 A&=\tfrac{2+w}{3}P\,[3U^2+H-(2+w)PQ-3wR^2+3(w-1)RU],\\
 B&=\tfrac{1-w}{3}Q\,[3U^2+H+(w-1)PQ+3(w+1)R^2-3(w+2)RU].
\end{aligned}
$$

The relevant Jacobian quotients have locally constant dimension
by smoothness of the hypersurfaces and the regular sequence of first
partials. Equivalently, project locally along a fixed nonsingular
minor of the trivial deformation directions in each residue. The
nonzero transverse projections persist at generic small base points.
This argument takes limits only of the initial pencil direction and
the $H$ variation. No uniform estimate on the derivative of the
incidence solution in §6 is required.

We have ten independent directions in the marked slice at points
arbitrarily close to the Fermat point. The Hodge locus is an analytic
germ there, cut out by the period equations for the fixed marked class.
Its local dimension at the center is at least ten by upper
semicontinuity. This proves equality by the obstruction in
[README.md](README.md).

## 8. Local algebra of the period equations

After eliminating the 415 pivot directions, write the remaining
potential as $\Psi$ in eleven variables as in [README.md](README.md).
Its initial form up to a nonzero scalar is $z^3 Q_2(x,y,z)$ where
$Q_2$ has rank three, and its restriction to $z=0$ has rank two.
The variables here are those of the eliminated potential. The ideal
is generated by the potential and its first derivatives.

A dimension-ten component gives a common irreducible divisor $h$
of the generators in the factorial ring of convergent series.
It must occur at least twice in $\Psi$. In characteristic zero some
derivative of $h$ has smaller order than $h$, so a simple factor
could not divide all derivatives. The quadratic $Q_2$ is irreducible
by its rank. Comparing initial forms now shows that $h$ has initial
form proportional to $z$, and has multiplicity two or three in
$\Psi$. There can be only one such factor up to units. This proves
uniqueness and smoothness of the reduced top component. Its tangent
space is the entire reduced tangent cone by the upper bound.

Moreover $\Psi/h$ is in the radical of the ideal since its square
is divisible by $\Psi$. It is not in the ideal. In degree four its
initial form $z^2Q_2$ would have to be a linear combination with
constant coefficients of
$$
 z^3 Q_{2,x},\quad z^3 Q_{2,y},\quad
 3z^2 Q_2+z^3 Q_{2,z}.
$$
Comparison modulo $z$ after removing $z^2$ fixes the last coefficient
to $1/3$, and what remains would make the three first partials of
$Q_2$ linearly dependent. This contradiction proves nonreducedness.

## Checking the argument

From the repository root, with Python 3, NumPy and SymPy, run

~~~sh
python3 research/f07/scrolls.py
python3 research/f07/toric.py
~~~

The first script checks polynomial identities after clearing
denominators and reducing in the cyclotomic ring. The second verifies
the [weighted identity](toric.md). The inputs from [moving
triples](cubics.md) and the [quintic obstruction](README.md) have their
own reproduction instructions. The incidence, specialization and local
analytic arguments require mathematical review. No independent
referee verdict is claimed. The calculation concerns a particular
flux and gives no general tadpole inequality.
