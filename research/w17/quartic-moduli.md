# A smooth component with zero index on both sides of the flop

**29 December 2026.** Take the [elliptic family of quartics](quartic-family.md) on the very general Gross–Popescu model. For each integer $j\ge1$ the moduli of pure stable sheaves of Euler characteristic one has a connected component isomorphic to the abelian surface $S$ of that family, on **both** small resolutions. On $X$ the free degree is $(4j,8j)$ in the $(H,A)$ coordinates. On $X^+$ it is $(4j,0)$ in $(H,2H-A)$ coordinates. Stability holds for any ample polarization.

With the ordinary canonical line as orientation on this component, its vanishing-cycle hypercohomology has dimensions
$$
                            (1,4,6,4,1)
$$
in degrees $-2$ through $2$. Its contribution to **every numerical genus index** of the Maulik–Toda definition is zero. This is a nonvanishing cohomological summand in the geometric calculation. We do not identify it with a physical state in M-theory, and we do not assume this component exhausts the moduli.

## 1. The family in either chamber

On $X^+$ we have a smooth fiber $S$ of the second abelian fibration and an elliptic quotient $S\to B$. Write $E_b$ for its fibers. The $E_b$ meet the exceptional locus at finitely many parameters. Each such intersection is transverse to the exceptional curve in the sense of distinct tangent directions, since $S$ itself is transverse there. By [the collision analysis](quartic-family.md#3-exactly-64-double-points), no one $E_b$ ever contains both preimages of a node.

On $X$ take the blowup $\widetilde S\to S$ at all 128 preimages of the nodes. It maps to $X$ through the common blowup of the two small resolutions. Each fiber over $b$ maps as an embedded curve $C_b$. The only change from $E_b$ is that each incident node contributes one rational tail, a whole exceptional curve of $X$, meeting the main branch once. Indeed the exceptional line in the blown-up surface maps isomorphically to that curve by the opposite contraction of the quadric. The incident nodes on each quartic are distinct. The local coordinates in §3 verify the ordinary nodes of the union. Elsewhere the map on the fiber is already an embedding.

The family over $B$ is flat, by torsion-freeness over a smooth curve. Its map to $X\times B$ is a closed immersion. This follows from properness, finiteness on fibers, and the fiberwise closed immersions by Nakayama applied to the finite pushforward. In particular every $C_b$ has the free degree $(4,8)$ computed on the [reflection member](reflection.md). Distinct parameters give different supports in either chamber since their images are distinct quartics.

## 2. Stable bundles and their relative parameter

On a smooth elliptic curve $E$ a line bundle of degree one determines a stable bundle $V_j$ of rank $j$ and degree one with that determinant. Here is a construction sufficient for the family. Starting with the line, take the nonsplit extension at each step
$$
             0\longrightarrow\mathcal O_E\longrightarrow V_j
                            \longrightarrow V_{j-1}\longrightarrow0 .
$$
The extension group is one-dimensional by duality, stability and Riemann–Roch. Every proper subsheaf of $V_{j-1}$ has Euler characteristic at most zero. A subsheaf of $V_j$ with positive Euler characteristic must therefore map onto $V_{j-1}$. If it has zero kernel the extension splits. If the kernel is nonzero it has full rank and cannot be proper with positive Euler characteristic since a proper full-rank subsheaf loses positive length. This proves the assertion by induction.

Use the diagonal line bundle on $S\times_B S$ for the rank-one family, with the first copy parametrizing the degree-one divisors on the fibers of the second. The construction extends relatively. For the projection $p$ to the first copy, $p_*V_{j-1}^\vee=0$ and $L=R^1p_*V_{j-1}^\vee$ is a line bundle by base change. Taking the kernel line in the extension to be $p^*L^{-1}$ gives the relative extension from the unit section of $L\otimes L^{-1}$ by Leray. This restricts to a nonsplit extension everywhere. The determinants on each curve distinguish all the resulting bundles indexed by that curve.

In the $X^+$ chamber push forward the bundles on $E_b$. In the $X$ chamber first pull back to $C_b$ by contracting the tails. The pullback $V_C$ is trivial of rank $j$ on each tail, with full identifications at the attachment points. The family is obtained by the same pullback on $S\times_B\widetilde S$. Its fibers have Euler characteristic one and are stable by [the several-section argument](several-sections.md#2-ranks-at-the-attachment-points), with rank $j$ at each attachment. Indeed the kernel on each tail is $\mathcal O(-1)^j$, and any subsheaf surjecting onto the main bundle has full generic rank on every tail. This proves the bound of zero on the Euler characteristic of each proper subsheaf, also when there are no tails. We obtain a proper family parametrized by $S$ with pairwise distinct closed points.

## 3. Normal sections through a flopping curve

First, on $X^+$ the normal bundle of $E=E_b$ is an extension
$$
             0\longrightarrow\mathcal O_E\longrightarrow N^+
                         \longrightarrow\mathcal O_E\longrightarrow0 .
$$
This uses translation in $S$ and its trivial normal line as a fiber. The extension is nonsplit for the reflection member by [the normal rank calculation](reflection.md#4-an-infinitesimal-check), since this member avoids the exceptional locus. It is nonsplit everywhere in the family. Indeed a neighborhood of the smooth fiber of the second fibration admits local translations extending any translation of $S$. Over a small analytic disk choose an origin section of the smooth family of abelian varieties and a section through the chosen translation point, using the submersion theorem. Fiberwise translation is an automorphism over the disk. The elliptic curves $E_b$ are all translates on $S$.

Put $V=V_j$ on $E$. Stability gives $H^0(\operatorname{End} V)=\mathbb C$, and in characteristic zero the trace splits off the scalar line from $\operatorname{End} V$. The remaining summand has no global sections, including after tensor with $N^+$ by the extension above. Hence
$$
                 h^0(E,N^+\otimes\operatorname{End} V)=1 .          \tag{1}
$$

For $C=C_b$ on $X$ we claim the same dimension for $N_{C/X}\otimes\operatorname{End} V_C$. The issue is a possible normal pole at an attachment. Use a local rank-one matrix description at the node with the two resolutions
$$
     X^+:\ \begin{pmatrix}x&y\\sx&sy\end{pmatrix},\qquad
     X:\ \begin{pmatrix}x&rx\\z&rz\end{pmatrix}.
$$
The curve on $X^+$ can be taken as $y=s=0$. In fact its transverse direction makes $x$ a parameter after choosing bases. Subtracting the graph functions of $x$ from $s$ and from $y/x$ is achieved by row and column operations depending on $x$ and preserving the upper left entry. These are legitimate local coordinate changes on both resolutions. On $X$ the union is the complete intersection $(z,xr)$ of the main branch $z=r=0$ and the tail $x=z=0$.

In these coordinates a normal section on the main branch has values $(\delta z,\delta(xr))$. Away from the origin they correspond to $(x\,\delta s,\delta y)$ on $X^+$. On the tail the original normal bundle is $\mathcal O(-1)^2$ with local components $\delta z,\delta x$. Passing to the union permits one simple pole in $\delta x$ at $r=0$ and no pole in $\delta z$, since the second equation is now $rx$. The tail restriction is therefore $\mathcal O(-1)\oplus\mathcal O$, with global sections taking exactly the values $(0,\delta(rx))$ at the attachment, each value attained uniquely. Here the two normal coordinates on the total space of $\mathcal O(-1)^2$ give the splitting, or one may choose a constant basis in the two summands adapted at the attachment.

The bundle of endomorphisms is constant on the tail, identified at the node with $\operatorname{End} V$ there. Matching thus imposes precisely $\delta z(0)=0$ on the main branch. This removes the putative pole in $\delta s$ and leaves $\delta y$ free. The matching solution on the tail is unique. The same calculation at each distinct node identifies the global normal sections with those in (1).

## 4. The component and its cohomology

For a bundle pushed forward from either of these local complete intersection curves the sheaves of self-Hom and first self-Ext are the endomorphism bundle and its tensor product with the normal bundle, by the local Koszul resolution. The first cohomology of the endomorphism bundle has dimension one on the smooth elliptic curve by duality. On a tree of attached tails the same statement follows by normalization, since the constant endomorphisms on each tail map isomorphically to its node fiber and have zero first cohomology.

Consequently local-to-global Ext gives tangent dimension two at every point of our family on either threefold. The parametrization has closed image of dimension two since $S$ is proper and the fibers are single points over the image. Thus the moduli is smooth of dimension two along it and the image is a connected component. The finite parametrization is birational in characteristic zero, hence an isomorphism onto this normal component.

Use [Maulik and Toda, Definition 3.7 and Remark 7.4](https://arxiv.org/pdf/1610.07303v4) on this component with its ordinary canonical line as square root of the virtual canonical line. This line is trivial on the abelian surface and in particular pulled back from the Chow image. The perverse sheaf is $\mathbb Q_S[2]$. The total hypercohomology ranks are therefore the Betti numbers of a real four-torus.

The support map factors through $B$ followed by the finite map sending $b$ to its cycle with multiplicity $j$. The elliptic quotient $S\to B$ has translation transition functions, so its fiber cohomology systems are constant of ranks $1,2,1$. In perverse degrees $-1,0,1$ we obtain the corresponding copies of $\mathbb Q_B[1]$ followed by finite pushforward, which is perverse exact. All three Euler characteristics vanish since $B$ is elliptic. Hence the entire component disappears from the numerical generating function. This also indicates why a list of numerical zeros cannot decide the electric side of W17.

The [local checks](checks/quartic_moduli.py) cover the flop charts, both poles, the normal section and cohomology arithmetic. The component calculation uses the indicated orientation. Other choices of local system and the physical interpretation need separate arguments.
