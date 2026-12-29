# A neighborhood without stationary Yang–Mills tubes

**Classical product geometry, 29 December 2026.** On the [smooth K3 backgrounds](k3-pairs.md), nine adjoint hypermultiplets give massless deformations. A strictly positive quadratic mass in all vertical directions is unavailable. We give a different variation of the full gauge field. It leads to a local exclusion of stationary tubes, even at a singular point of the instanton moduli space.

## 1. Statement

Let $X$ be a closed hyperkähler four-manifold with its parallel self-dual triple, $G$ compact with an invariant positive inner product, and $A_*$ a fixed smooth anti-self-dual connection. Use the product metric on $\mathbb R^2\times X$ and the pullback bundle. Write $B=F_{12}$, $M_i=F_{iX}$ and $\Phi=F_X^+$ for the plane, mixed and self-dual vertical curvatures of a smooth Yang–Mills connection. Suppose the excess tension is finite,
$$
 \mathcal E=\int_{\mathbb R^2}
        \left(\|B\|_2^2+\sum_i\|M_i\|_2^2+2\|\Phi\|_2^2\right)<\infty .       \tag{1}
$$
Unless otherwise indicated all norms in integrands are on $X$. This is exactly the energy with the ASD energy of one fiber subtracted on each slice, by the Chern–Weil identity.

**Theorem.** There is an $\epsilon>0$ depending on the fixed data with the following property. Assume a smooth gauge in which the vertical connection is $A_*+a$, with
$$
              d_*^*a=0,\qquad \sup_{\mathbb R^2}\|a\|_4\le\epsilon ,
              \qquad d_*=d_{A_*}.                                    \tag{2}
$$
Assume also **either** $\sup_{\mathbb R^2}\|B\|_2\le\epsilon$ **or** $\mathcal E\le\epsilon$. Then (1) vanishes. The connection is gauge equivalent to a product with an ASD connection on $X$. In particular its plane holonomy is trivial. This only assumes stationarity under compactly supported variations. It does not require local minimization or a decay rate at infinity.

In §7 we make (2) independent of the gauge choice. With small total tension we can replace it by **mean-square proximity modulo gauge on unit disks**. The two-dimensional base and the product action matter here. There is no bound on the length of the tube or on its angular flux in the hypotheses. A nontrivial small-tension solution must leave the neighborhood (2). This restricts the classical gauge mechanism. It excludes neither large changes of the compact connection nor singular or dynamical sources. No statement about a string completion follows just from (1).

## 2. An orbit projection with variable rank

We first record a finite-dimensional lemma. Let $H$ be a compact Lie group acting orthogonally on a real inner product space $K$. Write $D_x u=u\cdot x$ for its infinitesimal action. Use any fixed number of copies, say three, and write $D=\operatorname{diag}(D_x,D_x,D_x)$. Suppose $T(x)$ is a smooth equivariant operator on $K^3$, and $p(x)$ a smooth equivariant vector there. Assume $\langle Tz,z\rangle\ge c|z|^2$ for a $c>0$. Symmetry of $T$ is unnecessary. Consider
$$
        z=Du,\qquad D^*(Tz+p)=0.                                    \tag{3}
$$
There is a unique $z$. It is locally Lipschitz **across rank changes** and a lift $u$ can be chosen locally bounded. The result is joint with smooth auxiliary parameters on which $H$ acts trivially. In particular, when $p$ vanishes through degree two at zero, on a ball of radius $r$ sufficiently small,
$$
         |u|\le C r^2,\qquad |z|\le C r^3,\qquad
         \operatorname{Lip}(z)\le C r^2 .                            \tag{4}
$$

**Proof.** Existence and uniqueness on the image follow from coercivity. We may use the identity component for the regularity proof since only the Lie algebra enters. Argue by induction on its dimension, starting with dimension zero. First work near any point $x_0$ moved by that component. Put $H_0$ equal to its stabilizer there, $\mathfrak m$ the orthogonal complement of the stabilizer algebra under an invariant metric, and $S$ the normal space to the orbit at $x_0$. The map
$$
     (v,s)\longmapsto \exp(v)(x_0+s),\qquad (v,s)\in\mathfrak m\times S
$$
is a smooth chart near zero by its differential. Equivariance reduces the problem to $x_0+s$. There the range is the direct sum of the smoothly varying $U=(D_{x_0+s}\mathfrak m)^3$ and $W=(\mathfrak h_0 s)^3\subset S^3$. These are transverse since at $s=0$ the first summand is the entire normal complement to $S^3$.

Let $R$ be the smooth operator defined by $Rf\in U$, $TRf-f\perp U$. After eliminating $U$ we have
$$
 z=-Rp+(1-RT)w,\qquad w\in W .
$$
On $S^3$ the new operator and vector are the orthogonal projections there of $T(1-RT)|_{S^3}$ and $(1-TR)p$. For $v\in S^3$, $v'=(1-RT)v$ satisfies $Tv'\perp U$, so
$$
             \langle Tv',v\rangle=\langle Tv',v'\rangle\ge c'|v|^2
$$
by transversality. The new data are smooth and $H_0$-equivariant. Induction gives the claims for $w$ and its lift. The $U$ component has a bounded lift in $\mathfrak m^3$ by constant rank. The chart transports these estimates to an open neighborhood.

At a fixed point, split off all fixed coordinates as parameters. In the moving space project the data to that space in each copy. The projected vector vanishes at zero by equivariance. Write the moving coordinate as $r y$ with $|y|=1$. For $r>0$ the range is unchanged from $y$, and the equation for $z/r$ has data $T(ry),p(ry)/r$ in the moving space, smooth through $r=0$ on an annulus in $y$. Every point of the unit sphere is moved, so the case just proved gives uniform bounds and joint local Lipschitz estimates there by compactness. The lift for $z/r$ at $y$ is a lift for $z$ at $ry$. Multiplication by $r$ gives the ordinary Lipschitz estimate at and across zero, using $\min(r,s)|y-y'|\le2|ry-sy'|$. If there is no moving space the result is immediate. Finally rescale the **whole** ball by $x=r y$, $|y|\le1$, and use the result with $p(ry)/r^3$ and parameter $r$ to obtain (4). $\square$

## 3. Correcting a radial variation

Suppose $K$ has an orthogonal quaternionic triple $I_i$ commuting with $H$. Let $N$ be another such space, possibly Hilbert with bounded infinitesimal action. Let $m:K\to N$ be a smooth equivariant graph with $m(0)=0$, $dm(0)=0$. On either space use the quadratic maps
$$
  \mu_i(v)(t)=\tfrac12\langle I_i(t\cdot v),v\rangle,\qquad
  s_i(x)=\mu_i(x)+\mu_i(m(x)),\qquad t\in\mathfrak h.
$$
There is an equivariant Lipschitz variation $Y(x)$ on a sufficiently small ball of radius $r$ with
$$
  Y(0)=0,\qquad \operatorname{Lip}(Y-\operatorname{id})\le Cr^2,\qquad
                |ds_x(Y)-2s(x)|\le Cr^2 |s(x)|.                     \tag{5}
$$
The error here is relative to the **actual** obstruction $s$. An absolute higher-order Taylor remainder need not suffice near its zero set.

Put $A=dm_x$ so $D_m=A D_x$ by equivariance. Use (3) with
$$
 \begin{split}
 p_i&=A^* I_i^*(Ax-m),\\
 T_{ij}&=\delta_{ij}(1+A^*A)+A^* I_i^*(A I_j-I_j A),\\
 Y&=x+\sum_j I_j z_j .
 \end{split}                                                        \tag{6}
$$
The operators $I_i$ in these expressions act on the indicated source or target. We have $p=O(|x|^3)$ and $T=1+O(|x|^2)$. Thus (4) proves the required size and regularity, and uniqueness of the projected vector gives equivariance.

Here are the details of the cancellation. For either representation,
$$
 \langle I_i D_v t,I_j D_v u\rangle
     =\delta_{ij}\langle D_v t,D_v u\rangle
        -\sum_k\varepsilon_{ijk}\mu_k(v)([u,t]).
$$
Indeed $I_i^*I_j=\delta_{ij}-\sum_k\varepsilon_{ijk} I_k$, and differentiating equivariance of $\mu_k$ along $D_v t$ gives the bracket. In $ds_i(Y)-2s_i$ the radial part is $\langle I_iD_m t,Ax-m\rangle$. For the correction on the graph use
$$
           A I_j z_j=I_jD_m u_j+(A I_j-I_j A)z_j .
$$
The radial term, both diagonal terms and the last commutator now give $(D^*(Tz+p))_i(t)=0$. The remainder is exactly $-\sum_{jk}\varepsilon_{ijk}s_k([u_j,t])$. The bounded lift estimate in (4) gives (5). No derivative of a lift is used.

## 4. The vertical variation in the full connection space

Let $H$ be the compact group of parallel automorphisms of $A_*$, with $\mathfrak h=\ker d_*$ on zero-forms. Work in the real $L^2$ space of adjoint one-forms. Put
$$
 K=\ker(d_*^*\oplus d_*^+),\quad N=K^\perp,\quad
 L=d_*^+,\quad \Phi(a)=La+Q(a,a),\qquad Q(a,a)=(a\wedge a)^+ .
$$
Here $Q$ denotes the symmetric polarization, with $(a\wedge a)_{ij}=[a_i,a_j]$. The parallel complex structures act on one-forms by metric identification. The four kernel equations for $K$ are the Coulomb condition on $a$ and on all $I_i a$, so $K$ and $N$ are quaternionic. The kernel of $L^*$ on self-dual forms is precisely the parallel space
$$
          P=\omega_1\mathfrak h\oplus\omega_2\mathfrak h\oplus\omega_3\mathfrak h .
$$
Indeed the self-dual Weitzenböck formula [Feehan (3.2)](https://arxiv.org/pdf/1412.4114v6) reduces to $2LL^*=\nabla_*^*\nabla_*$ since the scalar curvature, self-dual Weyl tensor and $F_*^+$ vanish. Let $\Pi$ project orthogonally to $P$ and $R=1-\Pi$. Pairing the curvature with $\omega_i t$ gives precisely $\mu_i(a)(t)$ by the invariant trace and $\omega_i(v,w)=g(I_i v,w)$. For $a=x+n$, $x\in K$, $n\in N$, this splits as $\mu_i(x)+\mu_i(n)$ without cross terms. Norms in these finite-dimensional coordinates are equivalent, and scalar multiplication in them is unchanged.

On $N\cap\ker d_*^*$ the inverse $G_0$ of $L$ onto $P^\perp$ gains one derivative in $L^p$, $1<p<\infty$. This follows, for instance, from $G_0=L^*(LL^*)^{-1}$ on that complement and $Ld_*=0$. In particular it maps $L^2$ to $L^4$ and $L^{4/3}$ to $L^2$. Solve near zero
$$
          m(x)=-G_0 R Q(x+m(x),x+m(x)).
$$
The implicit function theorem in $L^4$ applies by the product estimate $L^4 L^4\subset L^2$. It gives a smooth equivariant $m=O(|x|^2)$ as used in §3. This graph solves $R\Phi=0$. For $x$ the projection of $a$ to $K$, put $\tilde a=x+m(x)$ and $b=R\Phi(a)$. Subtracting the two inverse equations and absorbing a term of size $C\epsilon\|a-\tilde a\|_4$ gives
$$
                       \|a-\tilde a\|_4\le C\|b\|_2 .                \tag{7}
$$
Choose $V=a+w$ in the Coulomb slice so that its $K$ component is $Y(x)$ and $R\,d\Phi_a(V)=b$. Explicitly
$$
        w=Y(x)-x-G_0 R\{Q(a,a)+2Q(a,w)\}.                            \tag{8}
$$
This is uniquely solvable for small $\epsilon$ and equivariant. It obeys
$$
 \|w\|_4\le C\epsilon^2,\qquad
 \|w(a)-w(a')\|_p\le C\epsilon\|a-a'\|_p\quad(p=2,4).               \tag{9}
$$
For $p=4$ use the first mapping estimate on (8) and then on its difference, with (5) on a ball of radius $C\epsilon$. For $p=2$ use the second estimate and Hölder on products of an $L^4$ coefficient with the $L^2$ difference. Absorb the small linear term in each case. Equation (8) also gives local $W^{1,2}$ control in the vertical variables.

At $\tilde a$ the variation is $Y+dm_x(Y)$ by the defining tangent equations and uniqueness. Hence (5) applies to the harmonic projection there. The harmonic derivative at $a$ is $2\Pi Q(a,V)$, so (7) and (9) give
$$
 \begin{split}
  \|\Pi\Phi(a)-\Pi\Phi(\tilde a)\|_2 &\le C\epsilon\|b\|_2,\\
  \|\Pi\,d\Phi_a(V)-2\Pi\Phi(a)\|_2
       &\le C\epsilon^2\|\Pi\Phi(a)\|_2+C\epsilon\|b\|_2 .
 \end{split}
$$
Combining with $R\,d\Phi_a(V)=b$ yields, for a fixed $c>0$ and sufficiently small $\epsilon$,
$$
                 \langle\Phi,d\Phi_a(V)\rangle_2\ge c\|\Phi\|_2^2 . \tag{10}
$$

## 5. Plane and mixed terms

Split each plane component of the connection as $h_i+c_i$, with $h_i\in\mathfrak h$ and $c_i\perp\mathfrak h$ on $X$. Use $D_i=\partial_i+[h_i,\cdot]$ in this section. Vary $a$ by $V$, $h$ by zero and $c$ by $c$. We have
$$
       M_i=D_i a-d_*c_i+[c_i,a].
$$
The first two terms are orthogonal since $D_i a$ is in the Coulomb slice. The inequality $\|c_i\|_4\le C\|d_*c_i\|_2$ follows by Poincaré and Sobolev on the complement to parallel sections. Thus (2) gives
$$
     \|D_i a\|_2+\|d_*c_i\|_2+\|c_i\|_4\le C\|M_i\|_2 .
$$
Equivariance and (9) give $\|D_i w\|_2\le C\epsilon\|D_i a\|_2$ almost everywhere, by parallel transport of $h$ along the coordinate line and the Lipschitz estimate. This avoids estimating $h$ itself. Consequently
$$
      \delta M_i=M_i+D_i w+[c_i,V],\qquad
      \|\delta M_i-M_i\|_2\le C\epsilon\|M_i\|_2 .                  \tag{11}
$$

Let $B^\perp$ be the orthogonal component of $B$ off $\mathfrak h$, and put $U=[c_1,c_2]$. We have $B=F_h+D_1c_2-D_2c_1+U$, with the middle terms perpendicular to $\mathfrak h$. Thus $\delta B=B^\perp-U^\perp+2U$ and
$$
  \langle B,\delta B\rangle_2
       \ge\|B^\perp\|_2^2-C\|B\|_2\sum_i\|M_i\|_2^2 .             \tag{12}
$$
This is the only step requiring an upper bound on the plane curvature. For sufficiently small $\sup\|B\|_2$, (10)–(12) bound half the first variation density of (1) below by a positive multiple of
$$
                  \|\Phi\|_2^2+\sum_i\|M_i\|_2^2+\|B^\perp\|_2^2 .
$$
Multiply the variation by a nonnegative cutoff equal to one on the plane disk of radius $R$, zero outside radius $2R$, with derivative $O(1/R)$. This is an admissible weak first variation by local $W^{1,2}$ regularity and approximation since the original connection is smooth. The extra mixed term is bounded by
$$
         C\sup\|V\|_2\,\left(\int_{R<|y|<2R}\sum_i\|M_i\|_2^2\right)^{1/2}
$$
using the bounded $L^2$ norm of the cutoff derivative in two dimensions. The extra plane term is bounded by $C R^{-1}\|B\|_{L^2(\mathbb R^2\times X)}\|c\|_{L^2(\mathbb R^2\times X)}$. Both vanish in the limit. Stationarity gives $\Phi=M_i=B^\perp=0$ everywhere. In particular $c_i=0$ and $D_i a=0$. The plane Yang–Mills equations with zero mixed curvature make $B$ covariantly constant in both plane directions. Finiteness forces $B=0$. The flat plane connection can be gauged away on $\mathbb R^2$, leaving a constant family of ASD connections.

## 6. From small total tension to small plane curvature

Here the threshold for $\|B\|_2$ in (12) is fixed first. We may reduce both the allowed size in (2) and the allowed total excess to reach that threshold.

For a small fixed radius $\rho$ and a ball $D_\rho\subset X$, apply the elliptic estimate for $d_*^*\oplus d_*^+$ to $a$ times a cutoff in $D_{2\rho}$. The derivative of the cutoff costs at most $C\rho^{-1}\|a\|_{L^2(D_{2\rho})}\le C\epsilon$. The quadratic term costs at most $C\epsilon^2$. Adding the bounded background curvature yields
$$
        \int_{D_\rho}|F_X|^2
             \le C(\rho^4+\epsilon^2+\|\Phi\|_2^2).
$$
After integrating over a plane disk and including the other components, every six-dimensional ball satisfies
$$
   \rho^{-2}\int_{B_\rho}|F|^2
           \le C(\rho^4+\epsilon^2+\rho^{-2}\mathcal E).             \tag{13}
$$
The constant is independent of the center and of sufficiently small $\rho$. Choose $\rho$ first, then the two smallness bounds, so that this is below the smooth Yang–Mills regularity threshold.

We recall the argument for this last implication to make clear the use of ordinary energy. The divergence-free Yang–Mills stress tensor tested against the radial vector field with cutoff gives, for $E(s)=\int_{B_s}|F|^2$ in dimension six,
$$
       sE'(s)-2E(s)=2s\int_{\partial B_s}|\iota_{\partial_s}F|^2
                      +O(s^2 E(s)).
$$
Here $|F|^2$ counts each unordered pair once, and the error comes from $\nabla^2(s^2/2)=g+O(s^2)$ in bounded geometry. Thus $e^{Cs^2}s^{-2}E(s)$ is nondecreasing for small radii. At a maximum of $(\rho-d)^2 |F|$ inside a radius-$\rho$ ball, where $d$ is distance from its center, put $\lambda=|F|^{1/2}$ there. If the maximum is large then $\lambda^{-1}\le(\rho-d)/2$, and on that smaller ball $|F|\le4\lambda^2$. In the metric rescaled by $\lambda^2$, the center has unit curvature norm and the unit ball has bounded curvature norm. The curvature equation from Bianchi and Yang–Mills gives
$$
                \Delta |F|^2\ge -C(|{\rm Rm}|+|F|)|F|^2
$$
with $\Delta=\operatorname{div}\nabla$. The local scalar mean-value inequality then bounds the center value by a constant times the rescaled ball energy. By monotonicity and (13) at the new center this is arbitrarily small, a contradiction. Hence $|F|\le C_\rho$ everywhere.

On the product, the plane component of the same curvature equation has bounded covariant Laplacian once $|F|$ is bounded. Thus $\Delta |B|^2\ge-C_\rho$. Applying the scalar mean-value inequality, or adding a suitable multiple of squared distance on a small ball, gives
$$
          |B(p)|^2\le C\delta^{-6}\mathcal E+C_\rho'\delta^2
                  \qquad (0<\delta<\rho/2).
$$
Choose $\delta$ sufficiently small and then decrease $\mathcal E$ sufficiently to obtain the desired uniform fiber $L^2$ bound. This proves the second alternative. $\square$

## 7. Removing the gauge choice and weakening the proximity test

For a vertical connection $A'$ put
$$
        d_p(A',A_*)=\inf_g\|g(A')-A_*\|_{L^p(X)}
$$
over smooth gauges, independently at each plane point. The following are sufficient versions of the theorem, with small constants allowed to depend on the fixed data.

1. $\sup_y d_4(A_y,A_*)$ and $\sup_y\|B(y)\|_2$ are small.
2. $\mathcal E$ and $\sup_z\int_{|y-z|<1}d_2(A_y,A_*)^2\,dy$ are small.

**Critical slice.** In a faithful orthogonal representation use the induced background derivative on matrix sections as well. For a smooth connection $A_*+a_0$ with $\|a_0\|_4$ small, continue along $A_*+t a_0$ starting at $t=0$. Seek a gauge $g$ and a small Coulomb representative $A_*+b$. The equations in one convention are
$$
            d_*g=g b-t a_0 g,\qquad d_*^* b=0 .
$$
The linearization of the Coulomb equation in the gauge direction is $d_*^*(d_*+[b,\cdot])$ on the complement to parallel Lie algebra sections. It takes values there and is invertible for small $\|b\|_4$. Indeed the perturbation of the coercive form is bounded by $C\|b\|_4$ times the gradient norms by the four-dimensional Sobolev estimate and Poincaré. Use elliptic regularity and the implicit function theorem in higher Sobolev norms for smooth data.

Apply $d_*^*$ to the matrix equation. The term with $b$ contains just the contraction of $d_*g$ with $b$. Inverting the covariant scalar Laplacian off its parallel kernel gives
$$
   \|d_*g\|_4\le C(\|d_*g\|_4\|b\|_4+\|a_0\|_4).
$$
Here the inverse followed by a derivative maps $L^2$ to $L^4$ and a divergence of $L^4$ to $L^4$. Thus as long as $\|b\|_4$ is below a fixed threshold, it is actually bounded by $C'\|a_0\|_4$ by the original equation. This closes the smallness bound. For closedness of continuation apply the $W^{2,3}$ estimate to $g$. The $d_*g$ contraction with $b$ costs at most $C\|g\|_{W^{2,3}}\|b\|_4$ since $W^{1,3}\subset L^{12}$. Absorb it, with the remaining terms bounded by smoothness of $a_0$, compactness of $G$ and the established $L^4$ bound on $d_*g$. Now $b$ and $d_*g$ are bounded in $L^{12}$, giving $W^{2,6}$ and then smooth compactness by bootstrapping. This proves existence up to $t=1$.

For two small Coulomb representatives joined by $g$, both divergences vanish, and the inverse estimate instead gives
$$
        \|d_*g\|_4\le C(\|b_1\|_4+\|b_2\|_4)\|d_*g\|_4 .
$$
Thus the transition is parallel. The local implicit functions give smooth gauges on plane neighborhoods, with transitions in $H$ only. The resulting principal $H$-bundle on the plane is trivial since the plane is contractible. A smooth trivialization gives (2). This proves version 1 and applies also when the second alternative of §1 is used.
**Mean-square version.** Suppose to the contrary there is a sequence of nonproduct solutions with both quantities in version 2 tending to zero. There is a useful identity on each fiber in **any** gauge with $A_y=A_*+a$,
$$
 \|F_X-F_*\|_2^2
     =2\|\Phi\|_2^2-2\langle F_*,a\wedge a\rangle_2
     \le 2\|\Phi\|_2^2+C\|a\|_2^2 .
$$
Indeed $\|F_X\|^2-\|F_*\|^2=2\|\Phi\|^2$ and $\langle F_*,d_*a\rangle_2=0$ by the background equation. On a fiber ball $D_\rho$, estimate $|F_X|^2$ by twice the background term plus twice the squared difference and then take the infimum. No measurable choice of minimizing gauges is needed. For fixed small $\rho<1$ the scaled energy in (13) is now bounded uniformly by
$$
    C\rho^4+C\rho^{-2}\left(\mathcal E+
               \sup_z\int_{|y-z|<1}d_2(A_y,A_*)^2\,dy\right).
$$
Thus the curvature is uniformly bounded. The last scalar mean-value argument of §6 works for each of $B$ and the mixed components, since the split projections are parallel. Both tend uniformly to zero. Parallel transport along straight segments of length at most one in the plane shows
$$
 |d_2(A_y,A_*)-d_2(A_z,A_*)|
       \le |y-z|\sup_\xi\left(\sum_i\|M_i(\xi)\|_2^2\right)^{1/2} .
$$
In segment gauge the derivative of the vertical connection is contraction of the mixed curvature. The mean-square hypothesis therefore gives $\sup_y d_2(A_y,A_*)\to0$.

Finally we claim $\sup_y d_4(A_y,A_*)\to0$. If this fails, pick one offending fiber from each of a subsequence. Bounded curvature of the smooth Yang–Mills solutions on the whole product gives uniform local bounds on all covariant curvature derivatives. One way to see this is to use radial gauge on fixed small six-balls, which bounds the connection coefficients by the curvature integral along radii. The first-order system $d_AF=d_A^*F=0$ then gives interior $W^{1,p}$ bounds for every finite $p$. Take $p>6$, recover Hölder bounds on the coefficients from the radial formula, and iterate the interior elliptic estimates on smaller balls. On the selected fibers a finite cover by such local frames gives smooth subsequential limits for the connections and transitions. Indeed the transitions are group valued and their first derivatives are expressed by the two bounded local connections. The limiting bundle is smoothly identified with the members of the sequence for large indices. For example nearby transition functions give local identifications differing by uniformly small group elements. Combine them with a partition of unity in a faithful matrix representation and project inside an invariant tubular neighborhood of the compact group. The projection commutes with left and right group multiplication, giving actual identifications converging locally to the frame identifications with all derivatives.

Denote the resulting smooth limit by $A_\infty$. It is gauge equivalent to $A_*$ because $d_2\to0$. In fact in the converging gauges choose isomorphisms $g_n$ carrying the connections to $A_*+a_n$ with $\|a_n\|_2\to0$. Their first derivatives are bounded in $L^2$ by the transformation equation. Pass to a strongly $L^2$ convergent subsequence with group-valued limit almost everywhere. The equation in the limit says that this is a parallel isomorphism from $A_\infty$ to $A_*$, hence smooth. Smooth convergence in the identified gauges now contradicts the failure of $d_4\to0$. The critical slice argument and §1 finish the proof of version 2. $\square$

## 8. Scope and checks

The [exact algebra check](checks/k3_tubes.py) uses an $SO(3)$ action on four real triples, a nonlinear equivariant graph, and rational samples of ranks 0, 2 and 3. It solves (3) and compares the full graph derivative with the bracket formula, including a sequence approaching a change in stabilizer. It does not certify the analytic estimates. The main points for independent review are the uniform projection at changes of rank, the relative estimate (5), the critical Sobolev exponents in (8)–(9), and compact support in the stationarity argument.

The proof uses the full Yang–Mills first variation. The [published theorem of Stern, Theorems 1.3 and 6.21](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/852-JDG-86-1-A5-stern.pdf) concerns stable critical points of the separate functional proportional to $\|F^{0,2}\|^2$. Ordinary Yang–Mills stability alone does not provide that hypothesis by the decomposition into a sum of energies. We do not use the stronger-looking assertion of [the earlier manuscript §5](https://arxiv.org/pdf/0808.0667v3). In particular no assumption of a covariantly constant Kähler contraction is hidden in the argument above.
