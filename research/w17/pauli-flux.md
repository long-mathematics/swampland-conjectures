# A noncentral Yang–Mills tube and an order-two obstruction to ending it

**Four dimensions, 29 December 2026.** We construct the half rotations sought in the [centerless electric example](centerless.md) by smooth stationary gauge fields in a related compactification. Each tube has finite positive tension in classical Yang–Mills theory. The two instanton numbers cancel in real cohomology. Still a single tube **cannot be capped by a smooth gauge field over a ball times the given internal space**, with the stated exterior framing. The obstruction has order two. Even products do admit a topological gauge filling, and their readings together miss the electric charge $(1,1,1,1)$.

This gives a test of both directions of W17. The failure of a particular filling does not exclude other probes or a cap with extra sources or topology. The construction uses the ordinary gauge sector on the flat geometric quotient. It omits the other heterotic fields, their backreaction and the dual shifts acting on winding strings. We do not claim a solution of string theory, dynamical stability, or a physical endpoint.

## 1. The assignments and the test

Use the geometry and shift phases of [§1 of the electric calculation](centerless.md). We write $G,H,U,V$ for the real gauge matrices corresponding to $g,h,u,v$. Our main example changes the assignment to
$$
  G=X_1,\qquad H=X_1 Z_1,\qquad U=Z_2,\qquad V=X_2 .             \tag{1}
$$
In particular the two translation matrices anticommute in the real lift. The four generators still give a basis of the projective Pauli group $P=\mathbb F_2^4$ on the block space $W=\mathbb R^4$. Write $Q(A)$ for the bit such that $A^2=(-1)^{Q(A)}I$ and $b$ for its polarization, the commutation bit. In coordinates $X^p Z^d$ the form is $p\cdot d$. We will allow **every ordered basis** with $b(U,V)=1$.

All these assignments have the anomaly cancellation of the electric example, since the gauge contribution there vanishes separately. All have the same invariant algebra, Cartan weights, and lightest one-string mass $\alpha'M^2/4=1$ at $(1,1,1,1)$ for the indicated radii. The latter uses the full Pauli invariant block sum and the twist exclusion by winding. The other massless representations can change.

For (1) the full finite-radius formula (1) of that calculation still holds. In its untwisted strict case take a simultaneous $u,v$ eigenvector in the minimizing weight space. This uses the commuting **physical** actions. The two $y$ momenta cancel its signs. The equality case was invariant under the full Pauli group already. For the winding bound the quarter-turn gauge shift has excess $1/2+\delta\ge1-\delta$ at the two failing residue types, even in the absence of a geometric rotation. The $u$ sector still has the sign shift. The action of $v$ preserves its minimizing space at fixed weight and acts there by an involution after the anomaly trivialization. One may take an eigenvector even when $v$ permutes the momenta. The projections by the other two operations still have a free orbit on the chosen $x$ momenta. This proves the same upper witnesses. We do not need the winding sufficiency statement for arbitrary bases.

Let $M$ denote the geometric quotient, with the $y_1,y_2$ periods already halved by $u,v$. Use period-one coordinates $Y_1,Y_2$ for these shorter circles, and write $Y_3=y_3$. The quotient fibers over
$$
 B=T^3_x/\langle g,h\rangle,\quad
 g(x)=(x_1+1/2,-x_2,-x_3),\quad h(x)=(-x_1,x_2+1/2,-x_3+1/2).
$$
The signs on $Y$ are those on $x$. Write $E$ for the flat $(Y_1,Y_2)$ torus. The four matrices give a flat bundle in $D=\operatorname{Spin}(32)/\mathbb Z_2$ via $PSO(W)$ repeated eight times. The unbroken $PSO(8)$ commutes with this subgroup. Both embeddings follow by lifting the even repetitions to Spin and checking the scalar $-I$ on the even-chirality lattice as in the electric calculation.

A flux tube extends along one external space direction and is static. Its other external coordinates $s$ range over $\mathbb R^2$. In the exterior the limiting flat connection has internal holonomies as in the vacuum and angular holonomy a rotation by $\pi$ in the $i$th of the four real planes of $\mathbb R^8$. Its reading is $m_i=e_i/2$ modulo $D_4^*$. At a prospective end, take the tube disk on a linking two-sphere and complete it by the usual exterior in the unbroken gauge group. We ask whether the resulting $D$ bundle on $S^2\times M$ extends over $D^3\times M$. The action on either disk is identified with the vacuum internally. We describe precisely the boundary loop used for gluing in §4.

## 2. An equivariant half instanton

Here is the analytic building block. Give the flat two-torus $E$ the $SO(3)=PU(2)$ bundle with $w_2[E]=1$, and choose the flat trivialization on its cover with holonomies $\operatorname{Ad}(iZ),\operatorname{Ad}(iX)$, where $Z$ is the two by two sign matrix and $X$ the exchange. With $I:Y\mapsto-Y$ acting trivially on the cover fibers, there is a smooth $I$-invariant anti-self-dual connection on $E\times\mathbb R^2$ with
$$
              k=-\tfrac14\int p_1=1/2 .
$$
The integral uses the curvature form with the product complex orientation. At infinity the connection tends exponentially to a flat connection in radial gauge. With the disk lift in each external plane the limiting angular parallel transport in $SU(2)$ is $-1$.

For context see [González-Arroyo on the twisted torus](https://arxiv.org/abs/1910.12565v1) and [Bergner, González-Arroyo and Soler on fractional instantons](https://arxiv.org/abs/2502.09463v1). We give the construction since a numerical profile would not supply the equivariance or the integral gluing class.

### Compact approximants

On the elliptic curve $E$ let $L=\mathcal O_E(0)$ and take the unique nonsplit extension up to isomorphism
$$
               0\longrightarrow\mathcal O_E\longrightarrow V_E
                    \longrightarrow L\longrightarrow0 .
$$
The extension space has dimension one by Serre duality. A line of degree at least one in $V_E$ would project isomorphically to $L$ and split the extension, so $V_E$ is stable. Linearize $L$ by **minus** its natural inversion action, with the subline trivial. The extension class is then invariant since $H^0(L\otimes K_E)$ has the two minus signs from the section and the differential. Thus inversion lifts, with square one by $\operatorname{Hom}(L,\mathcal O_E)=0$. At the origin it is scalar because the natural local pole generator has sign minus. A projectively flat unitary metric on $V_E$ gives the flat projective model just specified. Indeed the two $SU(2)$ lifts of the holonomies anticommute and hence are orthogonal imaginary unit quaternions up to signs. Inversion fixing the fiber at zero acts as the identity matrix on the flat cover.

Use a second elliptic curve $C_T$ given by a square of side $T$, let $i$ include the fiber at $0\in C_T$, and take the locally free elementary modification
$$
 0\longrightarrow\mathcal F_T\longrightarrow p_E^*V_E
                \longrightarrow i_*L\longrightarrow0 .
$$
In a local splitting the quotient coordinate is multiplied by the local defining equation of the fiber. With $\alpha,\beta$ the two point classes pulled back to the product, the resolution of $i_*L$ gives
$$
 c_1=\alpha-\beta,\qquad \operatorname{ch}_2=-\alpha\beta,\qquad
 c_2=0,\qquad c_2-c_1^2/4=\alpha\beta/2 .
$$
Every rank-one subsheaf has degree at most zero on either generic factor, by stability on $E$ and inclusion into a trivial bundle on a generic $C_T$. These tests suffice for the product Kähler form. The slope of $\mathcal F_T$ is $(T^2-\operatorname{area}(E))/2>0$ for large $T$, proving stability.

Apply the [Hermitian Yang–Mills theorem](https://doi.org/10.1002/cpa.3160390714), with its [supplement](https://doi.org/10.1002/cpa.3160420505), to obtain projectively anti-self-dual connections of energy $1/2$ in instanton units. On a Kähler surface the trace-free primitive $(1,1)$ curvature is anti-self-dual. Uniqueness makes the projective connection invariant under the internal inversion. The projective action at $Y=0$ is trivial along the whole external torus by continuity and the order-two condition. Over each external disk the equivariant bundle is the product model, by parallel transport from an ordinary external slice where it is the projectivization of $V_E$.

### The plane limit

We spell out why energy neither bubbles away nor disappears. Curvature is bounded independently of large $T$. Otherwise rescale about curvature maxima to unit curvature. The injectivity radius in those units goes to infinity. Local gauge compactness and elliptic estimates yield a nonflat anti-self-dual limit on $\mathbb R^4$ of energy at most $1/2$. By conformal inversion and [removability](https://doi.org/10.1007/BF01947068) it extends on $S^4$. There the bundle lifts to $SU(2)$, contradicting integral energy. We use [Uhlenbeck gauges](https://doi.org/10.1007/BF01947069) on balls of uniformly small curvature norm. In these gauges the Yang–Mills equation is elliptic and gives smooth interior bounds under the pointwise curvature bound.

On every $E$ slice of sufficiently small curvature there is a uniform estimate
$$
           \lambda_0\|f\|_2^2\le\|\nabla_{A,E}f\|_2^2
$$
for adjoint sections, with $\lambda_0>0$. Indeed a countersequence with curvature tending to zero in sup norm converges in local gauges to a flat connection on the same bundle. In dimension two one can use any fixed exponent greater than two in the gauge bound, giving continuous compactness of the connections. Normalized violating sections would have a nonzero parallel limit by Rellich compactness. The two half turns have no common fixed Lie algebra vector. The estimate also applies componentwise to curvature in a parallel coframe. If the maximum curvature tended to zero, the integrated flat Yang–Mills Weitzenböck identity would give
$$
 \lambda_0\|F\|_2^2\le\|\nabla_A F\|_2^2
        \le C\|F\|_\infty\|F\|_2^2 ,
$$
a contradiction.

Translate an external maximum to zero. A subsequence now has a smooth nonflat limit on $E\times\mathbb R^2$ with energy at most $1/2$. Inversion acts on the internal coordinates only. Its bundle maps in the convergent gauges have bounded derivatives by parallelism and converge after subselection. To see that the limit has the specified equivariant type, restrict to the central slice. The limit action is close there to the transported involutions. Average the identity isomorphism of the adjoint three-plane bundles over the two actions, and take the orthogonal polar factor. This gives an equivariant isomorphism for close actions. Extend over the plane by radial transport.

### Decay and the angular sign

Finite energy and the uniform derivative bounds imply uniform decay of curvature by the disjoint balls test. On a sufficiently distant end the slice gap holds again. Apply the Weitzenböck identity to $F$ paired with $\chi^2F$, for a cutoff rising from zero to one in $r<|s|<r+1$. Absorb the cubic term by the gap and the mixed derivative term by Cauchy's inequality. A second outer cutoff can be removed by finite energy. This gives
$$
       \int_{|s|>r+1}|F|^2\le C\int_{r<|s|<r+1}|F|^2 .
$$
Iteration gives exponential decay, and interior estimates on fixed balls give the same for all covariant derivatives. In external radial gauge $\partial_r A_j=F_{rj}$. In circle coordinates the angular vector costs a factor $r$, so the tangential connection coefficients converge uniformly on the fixed cross section. Differentiating this identity inductively, all lower connection derivatives are bounded, and angular derivatives cost at most polynomial factors against the exponential. Thus the limiting connection on $E\times S^1$ is flat with smooth exponential convergence.

There is no mixed $w_2$ on either torus involving the external angle, since the circle bounds a disk. A lift of the angular holonomy must commute with **both** anticommuting internal lifts. It is therefore $\pm1$. In $SO(3)$ the holonomy is trivial, and the angular parallel frame gives a loop with class $l\in\mathbb Z/2$ at each internal point. Interpolate to the limiting flat connection on an annulus of width one far out. The energy error tends to zero by the decay. Glue a flat cap in the angular parallel frame. The resulting bundle over $E\times S^2$ has $w_2=\alpha+l\beta$ modulo two, with $\beta$ now the sphere generator. This class lifts integrally, hence the bundle lifts to $U(2)$ by the central extension obstruction $\beta_{\mathbb Z}w_2$. For any such lift $k=c_2-c_1^2/4$ in integral pairings, so $k=l/2$ modulo one. Taking the annuli to infinity gives the same congruence for the limit. Its energy lies in $(0,1/2]$, forcing $l=1$ and $k=1/2$.

We can arrange that the limiting internal flat connection at angle zero is exactly the original flat model. The identifying gauge transformation is inversion-equivariant since both lifts are trivial at the origin and preserve the flat connection. The four parallel automorphisms of the model realize all four lift signs along the two cycles by conjugation of the anticommuting matrices. Thus the identification can be taken liftable with the specified twists. In the cover description, angular transport from the identity lifts to $L_\theta(Y)\in SU(2)$ ending at $-I$, with exactly the conjugation transition laws on translations and the inversion symmetry. The lift of the path is unique. This establishes the block used below.

## 3. Reflection and embedding

Work in one complex row $W_{\mathbb C}$, using the complex structure from the chosen real plane in $\mathbb R^8$. For (1) split by the eigenvalues of $Z_1$. In the first block put the connection of §2 and in the second its pullback by $(Y_1,Y_2)\mapsto(Y_1,-Y_2)$. This is anti-self-dual in one block and self-dual in the other for a common orientation. The translations act as required. Both $G$ and $H$ exchange blocks, and the product which inverts both internal coordinates preserves them. The extra scalar signs on the blocks do not affect the connection. This gives a smooth field downstairs.

Here is the general form. In $P$ use lowercase $a,c$ for the components of $G,H$ orthogonal to $T=\langle U,V\rangle$ under $b$, with $G_T,H_T$ their projections to $T$. The vectors $a,c$ form a basis of the complementary symplectic plane. The matrix representing $a+c$ has two eigenspaces of dimension two over $\mathbb C$. It commutes with $U,V$ and anticommutes with $G,H$. In either block the two translation matrices are the Pauli pair up to scalars and unitary equivalence. The product $GH$ acts in either block by $G_T+H_T$ up to scalar. If this last vector is $dU+eV$, translate the first instanton by $(d/2,e/2)$ in period-one coordinates. Its inversion now acts by the specified conjugation, because the two translates differ by a full period vector $(d,e)$ under inversion. Define the second block using reflection and the transporting map $G$. The square $G^2$ is scalar, and invariance under $GH$ then gives invariance under $H$. All equivariance statements use the action by conjugation, so projective commutation is enough.

Set the curvature in the remaining rows to zero. Each block solves Yang–Mills on the four active coordinates, with no dependence on the spectators in flat local frames. The full field thus solves ordinary Yang–Mills on $\mathbb R^2\times M$ and extends statically along the string world volume. Its energy per unit length is positive and finite. The free part of the mixed instanton charge vanishes. On the torus cover its only possible internal component involves $dY_1\wedge dY_2$ and the opposite signed integrals cancel. Equivalently this component is odd under either reflection. Pullback to a finite cover is injective over the reals.

At infinity the two lifted angular holonomies on the row are both $-I_2$. This gives precisely the unbroken half rotation also in the semispin group. To check the sign in Spin compare the transport path in $SU(2)\times SU(2)$ with $e^{i\theta/2}I_4$, $0\le\theta\le2\pi$. Their difference loop in $U(4)$ has determinant winding $-2$, hence lifts as a closed loop to Spin. This check matters for the spinor weights.

## 4. The relative bundle

Glue the tube to a disk with the scalar unbroken path $e^{i\theta/2}I_4$ on the chosen row, with identity on the rest. One can taper the scalar angular connection smoothly to zero near the center of its disk. At infinity use the angle-zero identification in §2 on both blocks. Denote by $L^\pm_\theta$ the lifted parallel paths, including the shifts and changes of frame in §3. The gluing loop in the gauge group of the vacuum is
$$
       K_\theta=e^{-i\theta/2}\operatorname{diag}(L^+_\theta,L^-_\theta)       \tag{2}
$$
on the row. The other rows are unchanged. Its conjugation laws follow by uniqueness of angular transport. Its endpoints agree. It has zero sphere obstruction in $\pi_1(D)$ as just checked. The base field and the loop pull back from the five-manifold $N$ obtained by dropping $Y_3$. This projection has a section at $Y_3=0$.

We use the integral class $\lambda\in H^4(BD,\mathbb Z)$ pulling back to $p_1/2$ on $B\operatorname{Spin}(32)$. For the global form, low homotopy and normalization compare [Kaidi, Tachikawa and Yonekura, (2.2)–(2.4)](https://arxiv.org/pdf/2411.04344v1#page=7). The following points ensure the torsion calculation does not divide an integral class by two ambiguously.

* To see integrality, use the fibration $B\operatorname{Spin}(32)\to BD\to K(\mathbb Z/2,2)$. The only possible differential out of $p_1/2$ is $d_5$. Compare with the analogous fibration of maximal tori over the same base. The quadratic polynomial $\sum x_j^2/2$ extends to the quotient torus because its cocharacter lattice $D_{16}^+$ is even and integral. Thus the torus differential vanishes. Its target in bidegree $(5,0)$ has no earlier incoming differential since the torus fiber has no odd cohomology and $H^2(K(\mathbb Z/2,2),\mathbb Z)=0$. Naturality gives vanishing in the first fibration. The extension is unique since $H^4(K(\mathbb Z/2,2),\mathbb Z)=0$ by $H_3=0$ and rational acyclicity in positive degrees.
* On a spin lift of an underlying complex bundle with $c_1=2d$, the formula is $\lambda=2d^2-c_2$ integrally. This follows on the double cover of the unitary group with a determinant square root, whose classifying space has torsion-free $H^4$ by the fibration with fiber $BSU$ over $BU(1)$. It is independent of the choice of spin structure. For the latter assertion, the possible difference under a central spin twist lies in $H^4(B\mathbb Z/2,\mathbb Z)$ by the low connectivity of $B\operatorname{Spin}$. Its reduction mod two vanishes since $\lambda\bmod 2=w_4$ and the vector bundle on this central subgroup is trivial. Reduction is injective in this degree.
* For a clutched bundle $\mathcal P$ put
  $$
                   \eta=\int_{S^2}\lambda(\mathcal P)\in H^2(M,\mathbb Z).
  $$
  This class is additive in products of based loops by pinching the two-sphere. An ordinary unbroken loop contributes zero to $\eta$, even one with a spinor coweight. Its bundle is induced from the vacuum $PSO(W)$ on $M$ and the $PSO(8)$ bundle on the sphere via the commuting homomorphism. There is no mixed integral degree-four term on the product of their classifying spaces. Both have $H^1=H^2=0$ over $\mathbb Z$, so the Künneth tensor and torsion terms in mixed degrees vanish.

For (2), $\eta=0$ is necessary and sufficient for extension as a gauge bundle over the ball times $M$. Necessity follows by restriction. For sufficiency work first over $S^2\times N$, of dimension seven. The obstruction to lifting to Spin and the class $\lambda$ give a map
$$
        BD\longrightarrow K(\mathbb Z/2,2)\times K(\mathbb Z,4)
$$
inducing isomorphisms on homotopy through degree seven and a surjection in degree eight. Here $p_1/2$ is primitive on the spin cover, as seen on a unit $SU(2)$ instanton, and $\pi_j(\operatorname{Spin}(32))=0$ for $4\le j\le6$. Thus these two classes classify bundles in this dimension by obstruction theory. Relative to the vacuum at one pole the two possible differences are precisely the sphere bit and $\eta$ on $N$, since the sphere cohomology is free. Vanishing on $M$ suffices by the section. Pull back the resulting vacuum extension to $M$. This supplies a smooth bundle and an extension of any smooth boundary connection by a collar and interpolation. It does not solve a static boundary value problem. An added ordinary loop must separately have zero total sphere bit to invoke sufficiency.

## 5. Detection on sections and the exact obstruction

Let $t_j$ be the unit $x_j$ translations on the universal cover. Then
$$
 g^2=t_1,\qquad h^2=t_2,\qquad(gh)^2=t_3^{-1},\qquad
 [g,h]=t_1t_2^{-1}t_3^{-1}.
$$
The remaining relations are commutation of translations and conjugation by the indicated signs. These relations suffice, by reduction to a translation and one of $1,g,h,gh$ with distinct linear parts. Thus
$$
 H_1(B,\mathbb Z)=(\mathbb Z/4)^2,\qquad
 H_1(M,\mathbb Z)=(\mathbb Z/4)^2\oplus(\mathbb Z/2)^3 .
$$
Indeed each translation is inverted by some screw, the displayed squares eliminate the $x$ translations, and the abelian relations allow arbitrary order-four values on $g,h$. The three further summands are the unit $Y$ translations with the split action by signs. Use the exponential sequence to identify torsion in $H^2$ with characters of $H_1$, since $H^1$ over the reals vanishes. We write a sign character by its bits on $g,h,u,v$, omitting $Y_3$ on which the value is trivial by pullback. With these conventions **the answer is**
$$
 \boxed{\quad \eta=
 \big(1+Q(G),\ 1+Q(H),\ Q(HU)+Q(H),\ Q(GV)+Q(G)\big)\quad} .       \tag{3}
$$
A bit one on $g$ or $h$ denotes a sign, of order two in the group of order four. Merely reducing this class modulo two would lose information.

To prove (3), restrict to each section $Y_1=A/2,Y_2=B'/2,Y_3=0$ for bits $A,B'$. The screws lift at the fixed point to $G'=GV^{B'}$ and $H'=HU^A$ up to signs. They give an actual flat $SO(4)$ bundle on the section by assigning to $t_1,t_2,t_3$ the matrices $G'^2,H'^2,(G'H')^{-2}$. The commutator relation holds because the squares are signs and $Q$ polarizes to $b$. Its eight repetitions lift to Spin and give exactly the original semispin bundle there. The gluing loop on this section lifts as well by its even determinant winding and equivariance. The lift of the conjugation identity follows continuously from angle zero.

In the positive block decompose into eigenlines of $G'H'$ and pair each with its image under $G'$ in the other block. Each pair is a flat complex rank-two bundle on the section. Both $G',H'$ exchange the lines in a pair, so its determinant character is
$$
      \big(-(-1)^{Q(G')},\ -(-1)^{Q(H')}\big).
$$
Indeed the determinant of an exchange is minus its scalar square. On the positive block the loop in (2) commutes with $G'H'$ and has determinant winding $-1$. If the eigenvalue is repeated, deform this loop in the full unitary multiplicity space to diagonal winding loops. In either case the paired lines have common windings $r_j$ in each pair, with $\sum r_j=-1$. The second block follows by conjugation. Thus on this section the complex bundle changes by tensoring each pair $E_j$ by a sphere line of degree $r_j$. The four unmodified complex rows of the vacuum have trivial determinants. After the change the total first Chern class is $-2\beta$. The integral formula of §4 and the Chern class product rule give
$$
               \int_{S^2}\lambda=\sum_j r_j c_1(E_j).
$$
For example the change of $c_2$ in the individual rank-two summand is $r_j\beta c_1(E_j)$, and the products with the other summands add $-2r_j\beta c_1(E_j)$ since the old total $c_1$ vanishes. Hence the restriction is exactly the common sign character. These restrictions determine all four bits. Changing $A$ adds the $u$ value on $h$, and changing $B'$ adds the $v$ value on $g$. This proves (3).

## 6. Why reassignment does not remove it

Assume the last two bits of (3) vanish. Write $G_T=xU+yV$, $H_T=x'U+y'V$ in the symplectic plane of §3. Then $x=Q(V)$ and $y'=Q(U)$. Substitution gives
$$
                 Q(G_T)=Q(H_T)=Q(U)Q(V).
$$
If the translation plane is hyperbolic, so is its complement since $P$ is split. The two independent vectors $a,c$ cannot both be the unique nonsingular vector in a hyperbolic plane over $\mathbb F_2$. Thus $Q(G),Q(H)$ cannot both be one. If the translation plane is anisotropic, its complement is anisotropic as well and $Q(a)=Q(c)=1$. Now $Q(G)=Q(H)=0$. In both cases at least one of the first two bits survives. For (1) the character is $(1,0,0,0)$.

There are $15\cdot8\cdot12\cdot8=11{,}520$ assignments. In a **fixed** one of them the class (3) is independent of the chosen external row. Its sign is unchanged by reversing the tube. Precisely the even products of the displayed clutches therefore admit the bare topological filling. Distinct rows can be superposed as commuting Yang–Mills blocks. The readings of the even products form a group of order four modulo $D_4^*$. They test equality of the parities of all four electric coordinates. The charge $(1,1,1,1)$ passes every such magnetic test while failing the single-string bound.

The [finite checks](checks/pauli_flux.py) verify the group relations, section lift signs, winding and residue tests, and enumerate every assignment. They do not verify the analytic compactness argument or address new gauge configurations, extra brane sources, changes of the filling manifold or the coupled field equations. In particular no exclusion of all noncentral readings follows.
