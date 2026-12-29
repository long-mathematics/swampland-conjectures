# Spin fillings of a magnetic meridian with a flat three-form

**29 December 2026.** Here is a test in the original six-dimensional internal geometry. It uses no auxiliary spacetime circle or duality. A meridian is the circle encircling a proposed codimension-two arm. We classify smooth spin fillings of its product with the internal space, allowing a change of topology in the core. The field throughout the filling is flat in the cohomological model below.

Let $X$ be a connected closed spin six-manifold, $U=\mathbb R/\mathbb Z$ and $\chi\in H^3(X;U)$ any flat three-form class. Put
$$
  \mathcal A=H^2(X;\mathbb R)/\operatorname{im} H^2(X;\mathbb Z),
  \qquad \lambda=p_1/2,\qquad
  \kappa_X=\operatorname{PD}_X(p_1/4)\in H_2(X;\mathbb Z)/{\rm Tor}.
$$
The division defining the last class is unambiguous in the free quotient. We view $\mathcal A$ as the group of characters of free curve charges. On $S^1\times X$ with bounding circle spin structure take
$$
        c_\alpha=\chi+\theta\smile\alpha\in H^3(S^1\times X;U),
            \qquad \int_{S^1}\theta=1,\quad\theta\in H^1(S^1;\mathbb Z).
$$
In particular the phase on the meridian times a two-cycle $Q$ is $\alpha(Q)$ in turns.

A filling in this note is a smooth compact spin eight-manifold $W$ with that spin boundary, with an extension of $c_\alpha$ in $H^3(W;U)$ and a class $e\in H^4(W;\mathbb Z)$ such that
$$
                   2e=\lambda_W,\qquad e|_{\partial W}
                              \in{\rm pr}_X^* H^4(X;\mathbb Z).       \tag{1}
$$
We require existence of a division with no circle component. We do not prescribe its internal two-torsion ambiguity. The motivation is the [shifted flux law of Witten, (1.1)–(1.2)](https://arxiv.org/pdf/hep-th/9609122v2). This is an explicit topological problem with ordinary flat differences and a choice of integral division. It leaves open the full shifted differential field and the equations of motion.

**Theorem.** The set of fillable phases in $\mathcal A$ is exactly
$$
                    \{\alpha:\alpha(\kappa_X)=0\text{ in }U\}.       \tag{2}
$$
Its common annihilator in free homology is $\mathbb Z\kappa_X$, including the case $\kappa_X=0$. The construction gives another spin manifold $B^9$ with boundary made from the filling and the ordinary $D^2\times X$ joined along the meridian. The division in (1) extends over $B$.

## 1. Necessity and the role of the division

On a closed spin manifold of dimension at most seven the fourth Wu class is zero by instability of $\operatorname{Sq}^4$ on complementary degrees. It equals $w_4$ in the spin case, and $w_4$ is the mod-two reduction of $\lambda$. Thus $\lambda$ is divisible by two. For manifolds with boundary use a spin double and restrict. This applies to $X$ and to the spin seven-dimensional bordisms below.

If the two classes extend as required then
$$
            0=\int_{\partial W} c_\alpha\smile e
                   =\int_X\alpha\smile e|_X=\alpha(\kappa_X).
$$
Indeed the boundary fundamental cycle is null in $W$. The internal degree-seven term vanishes and a real-liftable $\alpha$ kills the torsion ambiguity. If a division with circle component $\theta\smile v$ is allowed, $2v=0$ and the extra term is up to sign $\int_X\chi\smile v$. It can change this argument by at most a half turn. We make no necessity claim for (2) after dropping (1).

The annihilator assertion follows by putting the single vector $\kappa_X$ in Smith form. If it is $d$ times a primitive vector, (2) allows all multiples of $1/d$ on that vector and unrestricted characters in every other direction.

## 2. Spin bordism with the flat background retained

Choose integral line classes $L_1,\ldots,L_b$ spanning the free part of $H^2(X)$ and write $\alpha=\sum_i t_i L_i$ in $U$ coefficients. Use $P=(\mathbb{CP}^\infty)^b$ for the line data and $E=K(U,3)$ with $U$ an abstract abelian coefficient group. We need an actual spin bordism of maps. In degree six there is a splitting
$$
       [X,(L_i),\chi]=[X,0,\chi]+[X,(L_i),0]
                              \quad\text{in }\Omega_6^{\rm Spin}(P\times E). \tag{3}
$$
The coefficient group at a point is zero. The mixed summand from $P\wedge E$ vanishes. Indeed $E$ is two-connected, $H_3(E)=U$ and $H_4(E)=0$. One construction starts with a Moore space from a free resolution in degrees three and four and kills higher homotopy with cells of dimension at least five. Thus the smash has no reduced homology below five, $H_5=U^b$, $H_6=0$ and $H_5(-;\mathbb Z/2)=0$ by divisibility. The reduced spin bordism spectral sequence now has no terms of total degree six. This proves (3) by the stable splitting of a product and works for nonzero Bockstein as well as purely continuous data.

For reference the low coefficient computation used here is the isomorphism of spin bordism with connective real K-theory below degree eight under the Atiyah–Bott–Shapiro orientation. See [Francis, §4.2](https://sites.math.northwestern.edu/~jnkf/writ/bspin2011.pdf#page=18) and the [coefficient ring in Sati, (4.33)](https://arxiv.org/pdf/1005.1700v3). In degrees zero through six the groups are $\mathbb Z,\mathbb Z/2,\mathbb Z/2,0,\mathbb Z,0,0$. The stable Hopf element acts by the nonzero $\eta$ in degree one, with $\eta^2\ne0$ in degree two. Equivalently its framed circle carries the nonbounding spin structure and its square has odd Arf invariant.

## 3. Only two auxiliary six-manifolds are needed

The second term in (3) is a signed sum of the following manifolds with line classes and zero flat three-form.

* $\mathbb{CP}^3$ with each $L_i$ an integral multiple of the hyperplane $h$.
* $(S^2)^3$ with each $L_i$ an integral combination of the unit classes $x,y,z$.

Here is an integral verification, including the possible two-primary contributions. Use the stable splitting of $P$ into smashes indexed by nonempty subsets. Only subsets of sizes one, two or three contribute. Put $K=\mathbb{CP}^\infty$ within this calculation.

**One factor.** For a line class $L$ use its cubic $c=\int L^3$ and the twisted spin Dirac index
$$
                 I=\frac{4c-\int p_1 L}{24}.
$$
On $\mathbb{CP}^3$ with $L=h$ they are $(1,0)$, since $p_1=4h^2$. On $(S^2)^3$ with $L=x+y+z$ they are $(6,1)$. They generate all pairs. For completeness, the skeletal filtration has a degree-two part from $\Omega_4^{\rm Spin}$, a degree-four quotient of order at most two from $\Omega_2^{\rm Spin}$ and a degree-six quotient detected by the cubic. The degree-two part is infinite cyclic with index values $2\mathbb Z$, using a K3 surface times the bottom sphere. The product of spheres minus six copies of the projective generator has cubic zero and index one, so it uses the full middle quotient. This proves generation and excludes a hidden torsion class.

**Two factors.** The six-skeleton of $K\wedge K$ has bottom $S^4$ and two six-cells attached by the stable Hopf map. Cells of dimension at least eight do not affect degree six. The exact sequence has the segment
$$
 (\Omega_1^{\rm Spin})^2\longrightarrow\Omega_2^{\rm Spin}
   \longrightarrow\widetilde\Omega_6^{\rm Spin}(K\wedge K)
   \longrightarrow\mathbb Z^2\longrightarrow\Omega_1^{\rm Spin}.
$$
The first arrow is onto by $\eta^2\ne0$, the last is sum modulo two. Thus the mixed numbers $(\int L_i^2L_j,\int L_iL_j^2)$ have even sum and completely determine the mixed class. The sphere product with labels $(x+y,z)$ or the reverse gives $(2,0)$ and $(0,2)$. The projective space with labels $(h,h)$ gives $(1,1)$ after projection to the mixed summand. Subtract the two single-label classes to isolate that summand.

**Three factors.** The bottom six-sphere suffices and the labels $(x,y,z)$ on the product give the unit mixed number. The lower summands can be subtracted, or vanish here because labels omitting a sphere extend over its ball. This proves the asserted list.

In any such signed decomposition, put $b_j=\sum_i n_{ji} t_i$ on a projective summand where $L_i=n_{ji}h$. For a fixed real lift of the coefficients use the same formula over $\mathbb R$. The signed sum satisfies
$$
             \sum_j \operatorname{sign}_j b_j
                           =\int_X\left(\sum_i t_i L_i\right)p_1/4 . \tag{4}
$$
Indeed $p_1/4=h^2$ on projective space and the tangent bundle of the product of spheres is stably trivial.

## 4. A smooth filling and a bordism at its end

Choose a spin seven-dimensional bordism $V$ supplied by (3) and §3, with one specified boundary $X$ and the other boundaries the copy $X_0$ with zero lines and the signed projective and sphere pieces. It carries the common line classes and a class $\chi_V$ as specified. Connect components by interior tubes if necessary. Start with the nine-manifold $V\times D^2$. Leave $X\times D^2$ as one distinguished boundary face. On the face $V\times S^1$ take
$$
                      \chi_V+\theta\smile\sum_i t_i L_i .
$$
This agrees on $X_0\times S^1$ with the pullback of $\chi$, so keep the $X_0\times D^2$ face with this pullback.

**Projective pieces.** If any occur, take one $\mathbb{CP}^3\times D^3$. On its boundary take disjoint disk patches of $S^2$ indexed by the projective summands. Glue the corresponding $\mathbb{CP}^3\times D^2$ faces of $V\times D^2$ to these patches, reflecting disk coordinates as needed by the signs. The new boundary face is projective space times a punctured sphere. On it we need a class $h$ times a flat class of degree one on that surface. The prescribed boundary periods in the induced orientations are the signed $b_j$ up to a common sign. They extend if and only if their sum vanishes in $U$. This is exactly (2) by (4). There is no division by the number of summands in the integral cohomology of $X$.

**Sphere pieces.** At a copy $Y=(S^2)^3$ write the requested coefficient as $b_x x+b_y y+b_z z$. Glue in $Y\times D^3$ along one disk as above and use three other disk patches for outgoing faces. On the four-holed sphere one may separate the three terms, one per outgoing circle, since the signed boundary coefficients sum to zero in each coordinate. Each outgoing term extends over $S^1$ times the seven-manifold obtained from $Y$ by replacing a different, unused sphere by its three-ball. For the nine-manifold attach this seven-manifold times $D^2$ along the corresponding $Y\times D^2$ face.

Use collars and round the corners. All gluings preserve spin structures, since the patches use the bounding circle and the auxiliary six-manifolds have unique spin structures. Denote the resulting nine-manifold by $B$. Its boundary outside the open distinguished face gives $W$, with the orientation chosen for the specified meridian. The flat classes glue by Mayer–Vietoris along disjoint common faces using collars. All curvature in this topological construction can be zero on $W$ in the sense that the class belongs to $H^3(W;U)$.

To check (1), take a division $e_V$ of $\lambda_V$ as in §1. On each auxiliary overlap it is forced to be $h^2$ or zero by absence of torsion. Use these same divisions on the added pieces. The overlaps retract to disjoint unions of the auxiliary six-manifolds, with $H^3(-;\mathbb Z)=0$. Therefore the matching divisions glue to $e_B$, and $2e_B=\lambda_B$ since equality is detected on the pieces by the same exact sequence. On $X\times S^1$ this restricts to the pullback of $e_V|_X$. This establishes sufficiency.

## 5. The Gross–Popescu cover

Use $H,A$ as in [the curve calculation](scroll.md) and the intersection and second Chern numbers in [Hosono and Takagi, (2.6)](https://arxiv.org/pdf/2103.08150v2#page=7). We have $H^3=H^2A=16$, $A^2=0$, $c_2 H=64$ and $c_2 A=0$. Since $p_1=-2c_2$,
$$
                  \kappa_X=(-32,0),\qquad
  \alpha=\frac{k}{32}H+t A,\qquad k\in\mathbb Z,\quad t\in U .       \tag{5}
$$
For example $D=H-A$ has cubic $-32$ and index zero. Just 32 negatively oriented copies of $(\mathbb{CP}^3,h)$ suffice for this one line, so the meridian $D/32$ is obtained using one connected planar surface in the projective step. For both labels simultaneously a decomposition has 32 negative projective copies with $(H,A)=(h,0)$, eight sphere products with $(x+y+z,0)$ and eight with $(x+y,z)$. These match all the numbers of §3.

The common integral kernel of (5) is $32\mathbb Z\times\{0\}$. In particular the doubled ruling has a nontrivial phase already from $D/8$. At background orders four and eight every positive charge remaining in this kernel has [nonzero twisted sheaf cohomology with a global orientation](vertical-orientations.md). Thus **if** these meridians are realized by physical endable arms with the corresponding exterior flux, and **if** this cohomology supplies qualifying particles and their charge conjugates, the nonzero-site W17 inclusion follows in this example. Neither identification follows from bordism.

[The checks](checks/flat_meridian.py) cover the generators, parity conditions and the explicit intersection and character arithmetic. A topological end still needs compatible flux and magnetic sources. Even those data alone do not produce dynamical sources or low-energy geometry.
