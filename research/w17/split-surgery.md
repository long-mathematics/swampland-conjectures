# Selecting a quarter by magnetic energy on a smooth tube

**Classical field result, 29 December 2026.** Fix a single smooth polarized threefold $N=N_s$ and the 60 calibrated vanishing spheres $V=\coprod_a V_{a,s}$ with their [connected embedded cap](split-spheres.md). Denote that oriented four-manifold by $C$, with $\partial C=V$. We hold $s$ fixed below. The width parameter $\epsilon$ is a new variable.

We replace the singular core of the candidate magnetic membrane by a smooth eight-dimensional cross-section $\Sigma_\epsilon$ with boundary $S^1\times N$. Its metric has positive scalar curvature. Consider a unit interior magnetic class, in period units, and minimize the squared norm of a closed four-form in that absolute class, requiring zero tangential restriction at the outer wall. This leaves the boundary three-form periods free to adjust. Write $h_\epsilon\in H^2(N,\mathbb R)$ for the resulting meridian, in the lift described in §2. Then
$$
                   h_\epsilon=\tfrac14 D_1+O(\epsilon^{1/2}).         \tag{1}
$$
The exterior reading at a cap with the orientation used below is $-h_\epsilon$. For all sufficiently small $\epsilon$ except a countable set, every integral two-cycle $Q$ with $D_1\cdot Q\notin4\mathbb Z$ pairs nonintegrally with this reading. This statement holds simultaneously for all these cycles, including arbitrary components in the other charge directions.

This is energy selection on a **fixed cross-section**. The topology by itself allows arbitrary meridians. The proof does not hold the projected charge fixed at the boundary and does not assert minimization over metrics, topologies or position of the vanishing spheres.

## 1. Replacement and metric

Start with $X=D^2\times N$ and the product metric
$$
             dr^2+f(r)^2 d\phi^2+g_N .
$$
The angle has period $2\pi$, the axis is smooth and $f''<0$ off the axis with $-f''/f$ positive also at zero. Take $f$ analytic near zero, for example a sine profile there. Use the rotation and reflection group $O(2)$ on the disk. The central submanifold $V$ at zero in the disk has codimension five. The cap $C$ lies at disk coordinate zero. If $F=\nu_{C/X}$ is its rank-four normal bundle, then
$$
              \nu_{V/X}=\mathbb R\oplus F|_V ,
$$
using the inward normal in $C$ for the first line. Remove a small normal disk bundle of $V$. Insert the unit sphere bundle $S(\mathbb R\oplus F)\to C$ along the identified sphere bundle over $V$. This is a smooth replacement with the original outer boundary. The $O(2)$ action rotates the first two normal directions from the disk and acts trivially on the cap.

The truncated cap joins the positive pole section of the new sphere bundle to make a closed oriented four-manifold $P$ in the interior. Orient it by the original cap on the outside. Equivalently first straighten the cap radially near $V$ in normal coordinates, making it the inward ray subbundle there. This is an isotopy with boundary fixed. One may interpolate to the tangent rays on a small fixed annulus by the inverse function theorem in tubular coordinates. We use the straightened cap in this construction. The relative class and all integrals on it of closed four-forms are unchanged. Every inserted four-sphere fiber meets $P$ with unit intersection up to sign.

Here are quantitative details of the metric surgery, using the normal tube calculation as in [Hoelzel §2](https://arxiv.org/pdf/1303.6531v1). They will be needed in estimating the energy. Use geodesic distance $l$ to $V$ in $X$, and write the product metric as $dl^2+g_l$ near $V$. The radial hypersurface has second fundamental form $B_l$ and mean curvature $H_l$ with
$$
         H_l=4/l+O(1),\qquad |B_l|^2=4/l^2+O(1/l).
$$
These follow from normal Jacobi fields, with four collapsing angular directions and bounded remaining derivatives. After substituting $dt^2+g_{l(t)}$ the scalar curvature becomes
$$
 {\cal R}_{\rm old}
 +(1-\dot l^2)\big(2\,{\rm Ric}_{ll}+H_l^2-|B_l|^2\big)
                   -2\ddot l H_l .                                  \tag{2}
$$
Indeed use the Gauss equation and the radial derivative of the trace of the second fundamental form. All old quantities are evaluated at $l(t)$.

Choose $5/2<p<3$, for instance $8/3$. Start at $l=\epsilon$, $\dot l=0$ with a cylindrical collar, and solve
$$
       2l\ddot l=p\chi(t/\epsilon)(1-\dot l^2),
$$
where $\chi$ is smooth, zero through 1, one from 2 on and between 0 and 1. The middle terms in (2) added to the old curvature are bounded below by
$$
          (1-\dot l^2)\big((12-4p)/l^2-O(1/l)\big).
$$
Beyond a fixed multiple of $\epsilon$ the metric in the old radius is
$$
                \frac{dl^2}{1-b(\epsilon/l)^p}+g_l
$$
for a fixed $b>0$ determined by the dimensionless equation. Cut off $b(\epsilon/l)^p$ to zero on a small fixed annulus. The $C^2$ perturbation there tends to zero and the old scalar curvature has a positive lower bound. Thus positivity holds throughout.

On the new bundle use a connection metric with round fiber radius $\epsilon$ and a smooth metric on $C$, product near its boundary and inducing $g_V$. Extend the normal connection on the boundary using a collar and a cutoff. For this one takes account of the full boundary connection on $\mathbb R\oplus F|_V$, which need not preserve the chosen inward line. Average the data equivariantly as needed. Its scalar curvature is $12/\epsilon^2+O(1)$ by the fiber submersion formula. On an extra cylindrical interval of length $\epsilon$ interpolate from the radius-$\epsilon$ tube metric to the connection metric on the cross-section. In base charts of size $\epsilon$ with fiber coordinates on the unit sphere, after division of the metrics by $\epsilon^2$ both converge in $C^2$ to the product of Euclidean space with the unit round sphere. This follows by Taylor expansion of the normal exponential map. The cutoff on a fixed rescaled interval preserves that limit. This gives the required positive smooth metric. In particular the construction has no scalar curvature defect at the join.

## 2. The magnetic class and its free meridian

Use the absolute integral class Poincaré dual to $P$, meaning the image of its compactly supported Thom class. Choose a smooth Thom form $G_P$ supported off the wall. Use the convention
$$
                 \int_{\Sigma_\epsilon} G_P\wedge\eta=\int_P\eta
$$
for closed test forms of degree four. For a smooth closed $G$ in the same real class with zero tangential restriction, write
$$
               G-G_P=dB,\qquad
               h(G)=\left[\int_{S^1} B|_{\partial\Sigma_\epsilon}\right]
                       \in H^2(N,\mathbb R) .                        \tag{3}
$$
Orient the meridian as the boundary of the disk. The specified compactly supported class fixes the lift of $h$. The expression is independent of primitive and of the representative of that relative Thom class. For example, choose integral cycles spanning the free part of $H_2(N)$ disjoint from $V$ by transversality. For small $\epsilon$ their products with the meridian bound their disk products in the unreplaced region. Any two primitives differ by a closed form with zero periods on those products. The integral Thom pairing on these disks shows that $h(G)$ modulo the integral lattice is also the disk flux modulo one. All real changes in $h$ are possible by adding $d(\chi_0(r)d\phi/(2\pi)\wedge b_2)$ with $b_2$ closed and $\chi_0$ zero near the surgery and one near the wall.

For any harmonic four-form $\eta$ on $N$, define a closed extension $\widehat\eta$ on $\Sigma_\epsilon$. Start with its pullback from $N$ on the product exterior. In the normal coordinates collapse distances to zero at the inner boundary, using the identity for $l>K\epsilon$ with fixed large $K$. Pull back $\eta$ by the resulting map to $N$. The collapse has bounded derivative, since the radial profile is a fixed smooth scaled cutoff times the distance. Near the replacement the map takes values in $V$, so the form is identically zero there. Extend it by zero over the inserted piece. Its norm on the altered annuli stays uniformly bounded in the new metric. In the collar where the radial derivative in (2) may be small we can take it zero.

The integral of $\widehat\eta$ on $P$ is exactly $\int_C\eta$. The exterior part with the collar collapsed represents the original cap relative to $V$, and the interior contributes zero. In particular
$$
  \begin{aligned}
    \int_{\Sigma_\epsilon}G\wedge\widehat\eta
        &=\int_C\eta+\int_N h(G)\wedge\eta\\
        &=\int_N \left(h(G)-\tfrac14 D_1\right)\wedge\eta .          \tag{4}
  \end{aligned}
$$
The last step is the [exact harmonic identity](split-nodes.md#6-an-exact-harmonic-reading-at-finite-smoothing) for the [calibrated representatives](split-spheres.md). This formula identifies the quantity that must be small. Its vanishing is not imposed as a boundary condition.

## 3. Orthogonality and the cost of the small region

There is a unique smooth minimizer $G_*$ of $\|G\|_2^2$ with the stated conditions. In each relative de Rham class the Dirichlet harmonic representative minimizes by orthogonal projection. Then minimize the positive quadratic norm over the nonempty affine space of relative classes mapping to the required absolute class. See [Al-Zamil and Montaldi, introduction](https://arxiv.org/pdf/1004.2687v3) for the ordinary boundary Hodge decomposition. In particular
$$
         \langle G_*,dA\rangle=0
             \quad\text{whenever}\quad (dA)|_{\partial\Sigma_\epsilon}=0 .
                                                                         \tag{5}
$$
The primitive $A$ need not vanish at the wall. Fixing it there would remove the variations that measure the meridian.

Two estimates suffice. The first one is
$$
                           \|G_*\|_2\le C\epsilon^{-2}.               \tag{6}
$$
Use a Thom representative in a tube of width $c\epsilon$ about $P$. We give details to account for the collapsing dimensions. The cap has uniformly bounded four-volume on the outside including the straightened collar (the radial length in the changed region is bounded). On the inserted piece its pole section has bounded induced metric by the connection formula. In charts of size $\epsilon$ with metric divided by $\epsilon^2$ the ambient geometry and that of $P$ have uniform smooth bounds and a fixed normal tubular radius. On the inserted piece and seam this follows from the scaled product charts in §1 and the fixed smooth pole section. On the old radial part the straightened ray subbundle has bounded scaled derivatives on annuli of radius at least a large multiple of $\epsilon$, and the rest is a fixed compact embedding. These chart descriptions give a uniform local graph radius with no other sheets in a smaller ball, so one fixed small multiple of $\epsilon$ suffices globally.

A Thom form there has norm $O(\epsilon^{-4})$ and support volume $O(\epsilon^4)$. For example use the oriented Euclidean normal bundle with its projected connection. The usual Gaussian Thom form is the normalized alternating sum of products of covariant fiber differentials and curvature pairs with the Gaussian in fiber length. In the rescaled charts the connection and its curvature are bounded. Pull this form back by the radial diffeomorphism from the fixed scaled disk to the whole normal fiber, with radius proportional to $t/(1-t^2)$ on the unit disk. Gaussian decay makes the extension by zero smooth and bounded in scaled norm. Equivalently one may use an angular transgression of the Euler form with a compact radial cutoff. Undoing the scale gives the claimed estimates. Minimality gives (6).

For the second estimate choose an exact test
$$
       T=d\left(\chi_\epsilon(l)
           \left(\int_0^r f(v)\,dv\right)d\phi\wedge *_N\eta\right),
                                                                         \tag{7}
$$
zero on the inserted piece. The cutoff is zero through $K\epsilon$ in distance to $V$ and one from $2K\epsilon$ on, extended by one off the node collars. The primitive is smooth on the axis and its trace on the wall is closed. Off the cutoff region on the product side, $T$ is the disk volume form wedged with $*_N\eta$, since the latter is closed. We claim
$$
                         \|*\widehat\eta-T\|_2
                                       \le C_\eta\epsilon^{5/2}.      \tag{8}
$$
Both terms vanish on the inserted side. Within $O(\epsilon)$ on the outside they are bounded, since the angular primitive has norm $O(r)$ and $r\le l$ when the cutoff is differentiated. The changed cylindrical part there has volume $O(\epsilon^5)$, with four small angular directions and one short direction. Outside the cutoff, the only error is the Hodge star change in §1. Its norm is $O_\eta((\epsilon/l)^p)$ on the remaining affected annuli. Its squared integral is bounded by
$$
            C_\eta\epsilon^{2p}
                     \int_{K\epsilon}^{l_0}l^{4-2p}\,dl
                           =O_\eta(\epsilon^5).
$$
This explains the choice $5/2<p<3$. The lower bound makes this estimate summable at the inner scale, while the upper bound gives the positive curvature margin in (2).

Apply (5) to (7) and use (6)–(8). Since the star squares to one on four-forms in dimension eight,
$$
 \left|\int_{\Sigma_\epsilon} G_*\wedge\widehat\eta\right|
          \le C_\eta\epsilon^{1/2}.
$$
Equation (4) and a harmonic basis prove (1) for $h_\epsilon=h(G_*)$. In fact any admissible form with energy within $o(1)$ of the minimum has the same limit. Its norm difference from $G_*$ is $o(1)$ by orthogonality, and $\widehat\eta$ has bounded norm in $L^2$. This tolerance is absolute in the reference units.

## 4. One finite width for all the indicated charges

The family in §1 may be taken real analytic in $\epsilon>0$ as a family of metric coefficients in fixed local identifications. Only parameter analyticity is used. Here are the details.

* The Ricci-flat metric is real analytic in harmonic coordinates by analytic elliptic regularity for the Einstein equation. The normal coefficients of $g_l$ are analytic in $l$ by the geodesic and Jacobi equations, with a locally uniform radius on the compact normal sphere bundle. This requires no analytic dependence of the embedding on its own parameters. The disk profile can be taken analytic throughout the surgery region.
* On the bending part keep $t/\epsilon$ fixed in a bounded interval. Then $l$ is $\epsilon$ times a fixed dimensionless profile. In the next annuli use the radius rescaling $l\mapsto l\,\epsilon/\epsilon_0$ for parameters near $\epsilon_0$, changing to the identity by a fixed spatial cutoff before the fixed outer annulus where the radial defect is turned off. This is a diffeomorphism for a small parameter interval. All moving cutoffs are constant in these identifications. In particular the smooth cutoff in the bending equation need not itself be real analytic. Connection metrics on the new side and interpolations on the rescaled cylinder have the same parameter property. This gives analytic dependence locally in the uniform norms of the metric and inverse, with positive bounds for each fixed parameter interval away from zero.
* The old outer wall and the relative class of $P$ stay fixed in these identifications. In a fixed $L^2$ Hilbert space take the closure of the subspace of smooth exact forms with vanishing tangential trace. Its translates by a fixed Thom representative give the same minimizer by (5). The operator of the varying inner product compressed to this closed subspace is bounded, positive, locally bounded below and analytic. Its inverse is locally analytic by the Neumann series. This proves analytic dependence of the minimizing form in $L^2$. Formula (4) with a fixed pulled-back test representative gives the assertion for $h_\epsilon$ as well. In fact after any local identification one may keep the test at $\epsilon_0$, since its boundary value and its integral on $P$ stay fixed, and the first line of (4) still holds.

For each integral cycle $Q$ with $D_1\cdot Q\notin4\mathbb Z$ and each integer $n$, the analytic function $h_\epsilon(Q)-n$ has a nonzero limit at zero. Its zeros in the connected parameter interval are isolated. A countable union proves the simultaneous assertion. This step is needed for arbitrarily large charges, since the error in (1) evaluated on $Q$ can grow with $Q$.

## 5. Smooth gluing and the field-square constraint

The compactly supported Thom class and its absolute image are invariant under rotation of the disk and change sign under reflection. The orientation of $P$ is preserved and the orientation of its normal bundle is reversed by reflection. With the equivariant metric, uniqueness makes $G_*$ invariant under rotations and odd under reflection. Thus
$$
                                G_* \wedge G_* = 0 .                  \tag{9}
$$
At a point off the fixed axis choose a reflection fixing that point. In our action its derivative has a one-dimensional negative eigenspace, the angular direction, so an odd form has that covector as a factor. This argument also applies in the new sphere bundle, using the reflected line in the two rotating normal directions. Extend by smoothness.

One may make the form zero on an open collar for gluing with arbitrarily small increase of energy at each fixed width and **no change** in (3). Indeed the relative Poincaré formula gives $G_*=dB_*$ near the wall with tangential primitive zero on the wall and $|B_*|=O(\text{wall distance})$. Subtract $d(\chi B_*)$ in an arbitrarily thin collar using an invariant cutoff equal to one near the wall and derivative bounded by a constant over the collar width. This preserves the relative class, (9) and the limit of the energies as the collar shrinks. It does not make the modified form harmonic.

This calculation concerns a magnetic cross-section with field strength in the stated bulk cohomology class. The choice to minimize over relative lifts, the choice of interior topology and the passage from a long tube to an endpoint all require scrutiny in a physical application. In particular an arbitrary variation of the meridian is possible at the level of the Bianchi identity alone.
