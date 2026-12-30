# Detecting cohomology from a torus-fixed orbit

**30 December 2026.** A stable sheaf can lie at a singular point of its moduli space. Constructing the sheaf does not in itself show that the vanishing-cycle complex has nonzero global cohomology. Here is a sufficient test using a compact family of sheaves fixed by two commuting scalings. We state it for arbitrary torus dimension. The [application to conics attached to a quintic](conic-chains.md) uses a fixed family of dimension two.

## 1. Criterion

Let $M\to B$ be projective over a smooth complex curve, of finite type, with oriented algebraic d-critical structure $s$ and perverse sheaf $\mathcal P$ of vanishing cycles. Let $\mathcal A\to B$ be a smooth commutative algebraic group scheme of finite type acting on $M$ over $B$, with only constant regular functions on each fiber. Write $\mathcal L$ for any rank-one complex local system and $P=\mathcal P\otimes\mathcal L$.

Take a connected open and closed subscheme $Z$ of $M$, set-theoretically over a single point $b$. Thus $Z$ is proper and can be nonreduced. Suppose that $A=\mathcal A_b$ acts on $Z_{\rm red}$ with an orbit $O$ satisfying the following conditions.

1. The stabilizer is a torus $T=(\mathbb C^*)^a$, $a\ge1$, and $O=A/T$ is an abelian variety of dimension $d$. The orbit map is written $h:A\to O$ for a point $z\in O$.
2. The pullback by $h$ of the orientation **line** on $Z_{\rm red}$ is algebraically trivial. The pullback of $\mathcal L$ along $h$ is trivial as a local system.
3. For the lift of $T$ over the infinitesimal base of $Z$ described below, the invariant subspace of the Zariski tangent space $T_z Z$ has dimension exactly $d$.

Then
$$
                    \dim_{\mathbb C}\mathbb H^*(Z,P)\ \ge\ 2^{2d} .   \tag{1}
$$
All dimensions in this note sum over degrees. One can work with the connected acting group, as in the application. In the stated assumptions $A$ is connected since $T$ and $O$ are. The proper orbit is closed and is a connected component of the torus fixed space. We prove this as part of the argument.

## 2. A genuine action on the thickening

The map from $Z$ factors through a finite infinitesimal neighborhood $D$ of $b$ by quasi-compactness and nilpotence. It is important to use the tangent space of $Z$, not just the tangent of its fiber. Lift the inclusion $T\to A$ to a homomorphism $T_D\to\mathcal A_D$. To see the lifting assertion, pass through successive small extensions with square-zero kernel $I$ killed by the maximal ideal. Lift as a morphism by smoothness and affineness of the source, normalizing the identity. The failure of multiplicativity is a regular two-cocycle
$$
      c(x,y)\in\operatorname{Lie}(A)\otimes I,\qquad
      c(x,y)+c(xy,w)=c(y,w)+c(x,yw).
$$
Here the infinitesimal kernel is additive and the group commutes. Taking the constant Laurent coefficient in $w$ gives $c(x,y)=u(x)+u(y)-u(xy)$ where $u(x)$ is the constant term of $c(x,w)$. Subtract $u$ from the lift. Two homomorphic lifts differ by a regular additive homomorphism from the torus, hence coincide at this step.

The action on $Z$ follows by base change. Its d-critical structure is invariant. In fact for action and projection from $\mathcal A\times_B M$ the equality $a^\star s=p^\star s$ follows from [the argument on the second infinitesimal neighborhood](translation-vanishing.md#1-an-action-lemma). Compose this identity with the lift. Since $A$ is commutative and $T$ stabilizes $z$, every point of $O$ is fixed. The tangent to the fixed scheme is the invariant tangent, so the smooth $d$-dimensional orbit fills its germ at $z$ by condition 3. On the reduction the action of $A$ commutes with $T$ and transports the germ along $O$. Thus $O$ is open and closed in the reduced fixed space.

## 3. Euler characteristic of the stalk

We claim
$$
                        |\chi(P_z)|=1 .                              \tag{2}
$$
Here $P_z$ is the derived stalk, including all its cohomological degrees. We give the analytic chart argument to avoid requiring invariant affine neighborhoods on a possibly nonnormal algebraic scheme.

Let $K=(S^1)^a\subset T$. Choose a $K$-equivariant local analytic embedding of $(Z,z)$ into its tangent representation at zero. For clarity, start with functions lifting a basis of the cotangent space and average the vector map with inverse target action over $K$. This preserves the differential and gives the embedding by the local analytic embedding criterion. One can work on an invariant open germ by compactness. Integration of analytic functions on a nonreduced germ here can also be done by taking local holomorphic lifts on a finite cover of the compact group, shrinking the source and using a partition of unity in the group variable only. The resulting germ is independent of lifts modulo the ideal, as tested on all finite jets.

Use [Joyce, Propositions 2.7 and 2.9](https://arxiv.org/pdf/1304.4508v3#page=12) on this minimal-dimensional embedding. Choose a holomorphic representative $f$ of $s$ in the ambient space, zero on the reduced critical set. Averaging $f$ over $K$ preserves its class modulo the square of the ideal by invariance and the linear ambient action. One can again test this on all jets, using closedness of ideals for the maximal-ideal topology. By the minimal-dimension clause of Proposition 2.7 the average is still a critical chart after shrinking. Use an invariant Hermitian ball.

The orbit fills the germ of the fixed vector space, since both have dimension $d$ and the orbit embeds in it. Thus the averaged function vanishes identically there. Its nearby nonzero Milnor fiber in the ball has no $K$-fixed points and Euler characteristic zero. For example a dense one-parameter subgroup gives a nowhere-zero vector field tangent to the boundary, so doubling the compact Milnor fiber gives Euler characteristic zero, as does its odd-dimensional boundary. The empty Milnor fiber poses no problem. The stalk of the oriented vanishing cycles computes reduced Milnor cohomology up to shift and a rank-one factor, proving (2). Equivalently use the local description in [Ben-Bassat, Brav, Bussi and Joyce, Theorem 4.4](https://arxiv.org/pdf/1312.0090v3). Passing to the analytic chart is also harmless for this Euler calculation by the intrinsic Behrend function, or by the chart independence of analytic vanishing cycles.

## 4. Equivariance and the full orbit

The smooth maps $a,p$ have equal relative dimension and induce the same d-critical structure on the source. By [the smooth pullback formula, Proposition 4.5](https://arxiv.org/pdf/1312.0090v3) their pullbacks of $\mathcal P$ differ by the sign system of the two induced orientations. Restrict this comparison to the reduction $A\times Z_{\rm red}$. On the identity slice the sign is trivial. The two underlying lines there agree, including the relative canonical factors, since action is projection after $(u,x)\mapsto(u,ux)$ and the relative factors at identity are the constant top cotangent lines of $A$. A possible ratio of the square identifications is a constant by proper connectedness on the reduction. On $A\times\{z\}$ the relative canonical lines are again trivial by the same change of variables and translation-invariant frames. The two orientation lines agree by condition 2. Any algebraic unit on $A$ is constant, so this sign is also trivial. The two slices detect all signs by the product fundamental group. They likewise detect the difference of the two pullbacks of $\mathcal L$. Thus on $A\times Z_{\rm red}$ we have an isomorphism
$$
                            a^*P\simeq p^*P .                       \tag{3}
$$

Here $P$ on $Z$ is perverse since $Z$ is open and closed, which need not hold on an arbitrary special fiber. Normalize (3) at the identity using a constant automorphism of $P$. It then satisfies the cocycle condition. Indeed any two comparisons on $A^2\times Z_{\rm red}$ differ by an automorphism of the pullback from $Z_{\rm red}$, and such an automorphism is constant in $A^2$. To see this, by adjunction and the product formula its endomorphisms in degree zero are the sums of $H^i(A^2,\mathbb C)\otimes\operatorname{Hom}(P,P[-i])$. The negative morphism groups of perverse sheaves vanish and $H^0(A^2)=\mathbb C$. Equality at the identity therefore suffices.

In particular we may form the $T$-equivariant object for Borel cohomology and keep the commuting $A$ comparison. Concretely, at each finite approximation use
$$
       V_n=(\mathbb C^{n+1}\setminus0)^a,\qquad
                   V_n/T=(\mathbb P^n)^a .
$$
On $(V_n\times Z_{\rm red})/T$ glue the pullbacks of $P$ in local bundle trivializations by (3) for the transition functions, after shifting by $\dim(V_n/T)$ to glue in the category of perverse sheaves. Undo that shift for cohomology. These complexes are compatible under the approximation inclusions. The $A$ comparison descends in the same way because $A$ commutes with $T$ and the cocycle holds. This construction avoids assuming that an arbitrary weakly invariant derived complex has an equivariant lift.

Over the fixed component $O$ the mixed space is $(V_n/T)\times O$. Its restricted complex is pulled back from the restriction to $(V_n/T)\times\{z\}$. Indeed the exact sequence of commutative Lie groups $T\to A\to O$ admits a continuous section. On fundamental groups the map to the free lattice $\pi_1 O$ is onto by connectedness of $T$. Lift a lattice basis to the period lattice of $A$ and extend real-linearly on the universal cover of $O$, using the exponential description of a connected commutative Lie group. This gives the required section. Pull the descended comparison back along that section and the constant point $z$. Passing to cohomology in the stable degrees gives an isomorphism of modules over $S=H^*(BK;\mathbb C)$,
$$
                \mathbb H_K^*(O,P|_O)
                  \simeq H^*(O,\mathbb C)\otimes
                                   \mathbb H_K^*(\{z\},P_z).        \tag{4}
$$
The use of the full orbit matters. Trivial action on a space alone would not yield a product formula for arbitrary equivariant coefficients.

## 5. Localization with possible differentials

Use [Goresky, Kottwitz and MacPherson, (5.5.4), §5.6 and Theorem 6.2](https://www.math.ias.edu/~goresky/knew2.pdf#page=16). The equivariant cohomology spectral sequence starts with the free $S$-module $S\otimes\mathbb H^*(Z,P)$. Its abutment has rank at most the dimension on the left of (1). For the point it starts with $S\otimes H^*(P_z)$. The difference of the even and odd ranks there is $\chi(P_z)$. That difference is preserved by every differential after passing to the fraction field since the variables of $S$ have even degree. Only finitely many rows occur. More explicitly one may filter the derived pushforward to $BK$ by its finitely many cohomology sheaves, which are constant by simple connectivity. This gives the finite filtration interpretation of the same rank argument on the abutment. By (2) the point thus has equivariant rank at least one, without assuming degeneration of this spectral sequence.

The torus action has compact underlying space and finitely many stabilizer types, as also follows from its algebraicity and compactness by restricting to a compact real torus and using local slices. The fixed spaces for $K$ and $T$ agree by Zariski density. Localization identifies the equivariant cohomology after passing to the fraction field with that on the entire fixed locus. The summand (4) alone has rank at least $\dim H^*(O)=2^{2d}$. Comparing with the upper bound proves (1).

The [checks](checks/fixed_orbit.py) test the Laurent coefficient splitting and the rank argument, including an example of a differential that kills an even and an odd generator. The hypotheses about the orbit, signs and tangent representation must be verified for each application.
