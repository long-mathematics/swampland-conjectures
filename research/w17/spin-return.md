# A separate smooth end with compact return flux

**29 December 2026.** We construct a source-free topological end for two [meridian phases](flat-meridian.md). The flux seen outside a fixed core returns through a compact region of the core. In the first example a quantized period on a closed four-cycle prevents this configuration from being a globally exact four-form on the measuring link. In the second there is no magnetic field at all in the core.

Use the simply connected Gross–Popescu cover $X$ with its Ricci-flat metric, hyperplane and fiber $H,A$, and any fixed $\chi\in H^3(X;\mathbb R/\mathbb Z)$. Let $L$ be an integral line class and $t$ a real number chosen from either row.

| $L$ | $j=\int_X L\,p_1/4$ | Allowed $t$ | Measured flux on $(m,n)$ |
|---|---:|---|---|
| $H-A$ | $-32$ | $32t\in\mathbb Z$ | $t(m-n)$ |
| $A$ | $0$ | all real | $tn$ |

Take $b_L$ any smooth closed representative of $L$ in real cohomology, for example the harmonic one. Take a two-form $\Omega$ compactly supported in the interior of a disk with integral one. All forms below use integral period units.

There is a compact smooth spin nine-manifold $E$ with boundary $N$ consisting of a measuring disk $D^2\times X$ and a core $P^8$ joined on $S^1\times X$. The following properties hold.

1. The cap $E$, its link $N$ and the core $P$ are simply connected. Both $P\to E$ and $N\to E$ are onto on $\pi_2$.
2. The spin class $\lambda_E=p_1/2$ admits an integral half. There is an ordinary degree-four differential character with curvature $G$ such that
$$
                 dG=0,\qquad G\wedge G=0,\qquad
                    G|_{D^2\times X}=t\,b_L\wedge\Omega .            \tag{1}
$$
   It can be taken product on boundary collars. On the meridian its flat class is $\chi+\theta\smile tL$. Thus (1) uses the same vacuum difference in both examples. We are specifying the conventional cohomological flux shift and an ordinary differential character after separating the shift.
3. The core is flat for this field except for a compact return in the first row. For $t=1/32$ the return has a period of absolute value one. The remaining flux on the disk after deleting the whole core is exactly the reading in the table.
4. Given a smooth positively curved two-sphere with a designated open disk for the core replacement, one can give $E$ a positive-scalar-curvature metric, product near $N$, retaining the given two-sphere times $X$ metric on the exterior of the replacement. This is a metric extension statement, before matching to a long tube.

The common integral kernel of the first row at $1/32$ and the second at any irrational $t$ is $32\mathbb Z\times\{0\}$. These are statements about geometry and fields. We have not assumed that every topological filling represents a dynamical defect.

## 1. A reduced bordism

The argument through §4 works for any simply connected closed spin six-manifold with a line class $L$ satisfying
$$
                   \int_X L^3=j,\qquad j=\int_X Lp_1/4 .
$$
This is vanishing of the twisted spin Dirac index. The [intersection numbers](flat-meridian.md#5-the-grosspopescu-cover) give $-32$ for both numbers in the first row, zero in the second. By [the spin bordism computation](flat-meridian.md#2-spin-bordism-with-the-flat-background-retained), choose a connected seven-manifold $V$ with the following spin boundary data.
$$
          (X,L,\chi) - (X_0,0,\chi)
                          - j\,(\mathbb{CP}^3,h,0) .
$$
Here $X_0$ is a copy of $X$, $h$ is the hyperplane and the notation includes orientations. Both the line and the flat three-form class extend over $V$. No products of spheres are required.

We may make $V$ simply connected. Perform surgery on disjoint interior circles normally generating the fundamental group, choosing framings extending the spin structure. Both classifying spaces $K(\mathbb Z,2)$ and $K(\mathbb R/\mathbb Z,3)$ are simply connected, so the maps extend over the surgery traces. Choose a representative $b$ of the real line class on $V$, equal on collars to $b_L,0,b_h$ on the respective components. Take it as the curvature of a line connection with this boundary behavior. Denote the extended flat class by $\chi_V$.

## 2. Closed fields on a cap with an extra boundary

Start with $V\times D^2$. Write $\Omega=d\eta$ where $\eta$ equals the unit angular one-form near the boundary circle. Such a primitive exists by the stated integral and adjustment by an exact form on the collar. Take the flat character $\chi_V$ plus the character of the ordinary three-form $t b\wedge\eta$. Its curvature is $t b\wedge\Omega$ and its square as a four-form vanishes. Retain the $X_0\times D^2$ boundary face as part of the core. At $j=0$ this is already the required cap, up to collars and rounding. In particular the meridian is flat although it may have an irrational reading.

For $j\ne0$ glue in
$$
                   \mathbb{CP}^3\times S^2\times[0,1]
$$
along the $|j|$ projective disk faces of $V\times D^2$ using disjoint disks at the outer end of the interval. As in [the filling construction](flat-meridian.md#4-a-smooth-filling-and-a-bordism-at-its-end), the signs determine the disk orientations. On $S^2$ take the sum $\Xi$ of the transported $t\Omega$ forms, extended by zero. Its period up to common orientation is $jt\in\mathbb Z$. Use the four-form $b_h\wedge\Xi$ on this entire piece. It is closed with square zero and is the curvature of the product of two line characters. On each attaching patch the two characters agree, since they have the same curvature and $H^3(\mathbb{CP}^3\times D^2;\mathbb R/\mathbb Z)=0$. They glue. Equivalently use the differential cohomology Mayer–Vietoris sequence on collar neighborhoods. All forms here have product representatives on collars, and the curvature vanishes near the disk rims.

The boundary now includes an additional closed $J=\mathbb{CP}^3\times S^2$ at the inner end of the interval. This step has kept the interior nonsingular. Trying instead to fill this $S^2$ by a ball without a source would fail for $jt\ne0$, by integration on $\mathbb{CP}^1\times S^2$.

## 3. Putting the return inside the core

Choose a point outside all the angular patches and an arc through the interval at that point and at a fixed projective point. It joins the core boundary to $J$. Drill out a thin open normal tube of this arc. On the boundary this joins the two components by a neck, taking the connected sum inside the core. The form vanishes on a neighborhood of the surgery and the flat character is trivial there. The return piece now lies in the same connected cross section. Its four-period on $\mathbb{CP}^1\times S^2$ survives, by choosing the line to avoid the drilled ball.

For $e$ an integral half of $\lambda$ the two contributions to $\int_N e\smile [G]$ cancel. The exterior gives $jt$, and the interior gives $-jt$ with the induced boundary orientation. The division on $V$ exists by the spin double argument and restricts on each projective face to $h^2$. The same division works on the whole added block and glues, as $H^3$ of each attaching patch vanishes. Drilling just restricts it. Consequently the cancellation also follows by Stokes on the compact cap. At the level of the [shifted period law](https://arxiv.org/pdf/hep-th/9609122v2#page=2), the integral periods in (1) are consistent with the shift.

## 4. Connectivity and the extra loops

Before the drilling the cap is the union of two simply connected pieces attached along $|j|$ disjoint simply connected patches. Its fundamental group is free of rank $|j|-1$. Drilling the arc does not affect the first two homotopy groups by transversality. The union of $V\times S^1$ and $X_0\times D^2$ in the core is simply connected since the disk kills the circle. In the projective region the other piece of the core is projective space times a punctured sphere. Its fundamental group is generated by the boundary circles, all killed by the previous piece. There is exactly one free graph generator for each gluing beyond the first by van Kampen. The connected sum with $J$ changes none of these generators. Inclusion in the cap identifies the two free groups. At $j=0$ both groups were already trivial.

The map on $H_2$ from the core to the cap is onto. Before drilling, Mayer–Vietoris generates the latter group from $V$ and the projective product since all attaching patches have $H_1=0$. Use representatives in $V\times\{\mathrm{point}\}$ and in $J$ away from the drilled ball. For $j=0$ just use $V$.

Remove the free graph generators by attaching two-handles to the cap on disjoint loops in the core boundary, with the spin framings. These loops can be chosen in the original flat part by joining the disk patches outside their field supports, avoiding the return. Since $H^3(S^1\times D^7;\mathbb R/\mathbb Z)=0$ the characters extend with zero curvature there. The division extends uniquely by the cohomology sequence of the handles in degrees four and five. Both the new cap $E$ and the resulting core $P$ are simply connected. The degree-two relative handle group maps isomorphically to the old $H_1$, so no new $H_2$ is introduced in the cap. The core representatives of the generators of $H_2$ can avoid the surgery loops. This proves surjectivity on $H_2$ and hence on $\pi_2$ by Hurewicz. Gluing back the measuring disk times $X$ gives the same conclusions for the full link $N$.

In particular $H^8(E;\mathbb Z)=H_1(E,\partial E;\mathbb Z)=0$ by duality and the connected boundary. There is no degree-eight absolute integral obstruction on the cap. This does not check a relative quantum phase or solve the corrected field equations.

## 5. A positive cap metric with fixed exterior

Separate the common edge of the two faces of $E$ by a product side collar, viewing $E$ as a bordism from a disk times $X$ to $P$, relative to their common boundary. Extend the side by gluing on the complementary disk times $X$ times an interval. This gives an ordinary cobordism from $S^2\times X$ to $N$. Both the outgoing inclusion in the full cobordism and the outgoing inclusion outside the fixed product are two-connected. Indeed the latter assertion is §4. For the former the added piece and its intersection with the side both retract to their outgoing ends. The relative homology through degree two is unchanged by relative Mayer–Vietoris, and the spaces are simply connected by van Kampen.

Give the incoming sphere any smooth positive Gauss curvature metric and use the product with the given Ricci-flat $X$. Use [Ebert and Randal-Williams, Theorem 3.1.2(i) and its proof](https://arxiv.org/pdf/1711.11363v1#page=16) with the complementary disk interior times $X$ held fixed. Concretely the handle cancellation is available on the changing part itself, since its outgoing inclusion is two-connected. Handles of index at most $9-3=6$ suffice. Their attaching spheres on eight-dimensional slices have codimension at least three. The positive-scalar-curvature surgery traces are supported away from the fixed exterior, with product collars at the two ends. See also [Burkemper, Searle and Walsh, Theorem A at $p=0$](https://arxiv.org/pdf/2110.12069v1#page=2). Thus the outgoing metric is unchanged on the complementary disk times $X$, with its smooth boundary jets.

Fill the incoming end by $D^3\times X$. To see the metric detail, write the incoming sphere after uniformization as $e^{2v}g_{\rm round}$. All $e^{2sv}g_{\rm round}$, $0\le s\le1$, have positive curvature since $1-s\Delta v>0$. A sufficiently slow path with constant end collars gives positive scalar curvature after adding a line element, by the uniform positive minimum and the small first and second path derivatives. Cap the round end by a rotational ball with concave radius function, equal to a round profile near the center and constant near the boundary, with derivative strictly below one away from the center. The curvature formula $-4f''/f+2(1-(f')^2)/f^2$ gives strict positivity. Scaling the ball matches the desired round radius.

Topologically the complementary cylinder and ball together just thicken the original disk face of $E$ and move it to the exterior disk. Indeed in dimension three the added ball with the disk collar is a ball attached along a boundary disk. Take its product with $X$. We use this identification to prescribe the fields of §§1–4 on the **finished** cap, with $\Omega$ supported in the exterior disk. No nonzero net flux on a sphere bounding the added three-ball is required. The metric and the fields can use a common collar by pullback, or the field construction can be made with that collar fixed from the outset.

[Checks](checks/spin_return.py) verify the indices, period signs, graph relations and two-character kernel. Scalar curvature alone does not give the gravitational constraint equations. Those require the spatial embedding data and the choice of electric and magnetic fields on the entire slice.
