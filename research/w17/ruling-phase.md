# A flat three-form can lift the entire degree-one ruling sector

**29 December 2026.** Take the very general [Gross–Popescu resolution $X$ with the exceptional sections](scroll.md), without a quotient. At free degree $(1,0)$ one can classify the smooth curve families, their first-order motions and the restrictions of **every** flat shift in $H^3(X,\mathbb R/\mathbb Z)$ to the loops of those families.

The result is a candidate for testing the opposite direction of W17. The [translated-pair magnetic character](translated-pair.md) vanishes on this degree. Yet a flat shift with any nonzero torsion characteristic class changes the untwisted cohomology of **all eight** families to zero. Even if the reference coefficients are unknown flat lines, at least 56 of the 64 discrete shifts give zero on all eight, assuming the coefficients change only by the membrane holonomy. This is a result for the specified quantization of the smooth curves. Below we distinguish it from a counterexample in a vacuum of quantum gravity.

## 1. The complete list of degree-one supports

Here $H,A$ are the hyperplane and fiber divisors. Every effective cycle of degree $(1,0)$ is one ruling of one of the eight translation scrolls. In fact $A$ is nef and forces all components to be vertical. There is no vertical component contracted by $H$. Thus a single reduced projective line is required, impossible on a smooth abelian fiber. For the singular fibers use the [ruled normalization](scroll-index.md#1-the-possible-supports). A line lifts to a rational curve on the ruled surface and maps constantly to the base elliptic curve $D$, so it is a ruling. The double locus is itself elliptic. Each ruling embeds as a smooth $\mathbb P^1$ in $X$, meeting the double locus at its two ends. Each scroll gives a compact family with parameter $D$.

The normal space of a ruling $L$ in $X$ has exactly one global direction. A global normal section projects by the fibration differential to a constant vector along $L$ in the tangent line of the base. At the endpoints on the critical locus this vector must vanish. Thus the motion lies in the fiber to first order. Locally at such an endpoint the map is $xy$ in smooth coordinates with an extra coordinate along the double curve. Indeed the two local branches of the scroll are smooth with transverse tangent planes. They arise from the two sections in the normalization, and their tangent planes are spanned by the elliptic tangent and the respective secants to the two neighboring points. Independence follows from separation of a length-four scheme on the elliptic normal curve. The fiber is reduced and the threefold smooth, giving the displayed local equation after absorbing a unit. If the ruling lies on $y=0$, the infinitesimal condition $x\,\delta y=0$ along it forces $\delta y=0$ everywhere near that endpoint. Consequently the normal section lifts to a regular normal section in the ruled normalization. That normal line is trivial, and moving the ruling supplies the one direction.

In particular the Hilbert components are smooth elliptic curves. For pure sheaves of Euler characteristic one the only sheaf at each such cycle is $\mathcal O_L$ since the multiplicity is one, purity kills any residual thickening and $L$ is smooth rational. The same normal calculation and $H^1(L,\mathcal O_L)=0$ prove smoothness of these eight components in the sheaf space. This charge is indecomposable in effective degrees and admits no multiple cover. There is no genus-one Jacobian on the individual rational curves.

## 2. Restricting a flat shift to a smooth fiber

Let $R$ be a chosen origin section, identified with the marked point on each smooth fiber, and $\delta(g)=[gR]-[R]$ for $g\in G=(\mathbb Z/8)^2$. We identify $\operatorname{Tor}H^4(X,\mathbb Z)$ with $G$ by Poincaré duality and [Gross and Pavanelli, Theorem 1.4](https://arxiv.org/pdf/math/0512182v1). For a flat shift $\chi\in H^3(X,\mathbb R/\mathbb Z)$ write
$$
                        \beta\chi=\operatorname{PD}(\delta(g))
$$
with $\beta$ the integral Bockstein. Every $g$ occurs by exactness of the real coefficient sequence. All choices for fixed $g$ differ by a real lift.

On a smooth fiber $T$ the restriction of $\chi$ corresponds to the point $g$ of $T$ up to a uniform orientation sign, under
$$
           H^3(T,\mathbb R/\mathbb Z)
              \simeq H_1(T,\mathbb R)/H_1(T,\mathbb Z)\simeq T .      \tag{1}
$$
To see this, set $\Lambda=H_1(T,\mathbb Z)$ as a local system on the punctured base of smooth values. The restriction is a flat section of $\Lambda_{\mathbb R}/\Lambda$. Its connecting class in $H^1(\text{base},\Lambda)$ is the edge component of $\beta\chi$. One way to verify compatibility is to take lifts on contractible patches as real cohomology classes. Their differences on overlaps are integral fiber classes and give the edge cocycle of the Bockstein. Equivalently use a graph spine, lift the fiber classes at the vertices and take the transported differences across the edges. Higher base degrees vanish. The section difference has this same edge cocycle for the torsion point $g$ by [the path calculation](section-torsion.md#2-an-integral-detection-argument-on-the-smooth-locus). Since the real local system has no invariant vector, the connecting map is injective. This proves (1) with the stated sign convention freedom, including independence of the real lift.

## 3. The loop of rulings

Fix one singular fiber with ruled normalization $p:\widetilde T\to D$ and map $\nu:\widetilde T\to X$. The transgressed character on the parameter elliptic curve is
$$
       \theta_D(\chi)=p_!\nu^*\chi\in H^1(D,\mathbb R/\mathbb Z).
$$
On a loop it evaluates $\chi$ on the three-cycle swept out by the corresponding rulings, using the continuous family in the normalization. We show that under elliptic Poincaré duality this character is the translation of $D$ by $g$, up to sign.

Let $w\in H^1(D,\mathbb Z)$. The class $p^*w$ extends from the normalization in the sense that it is the pullback of a class $W$ on a small disk neighborhood of the singular fiber in the threefold. Indeed the scroll identifies two sections by translation, which acts as the identity on $H^1(D)$, so the equalizer sequence for this gluing gives a class on the singular fiber. It extends over a small neighborhood by the local topology of the degeneration. See also [Gross and Pavanelli, proof of Theorem 1.4, p. 6](https://arxiv.org/pdf/math/0512182v1) for the product with a pinched torus. Alternatively a triangulated regular neighborhood retracts to the fiber and contains the inverse image of a sufficiently small disk by properness.

In that neighborhood the normalized fundamental cycle and a nearby smooth fiber $T$ are homologous. This is specialization of the fundamental cycle of a reduced fiber over an arc, with the normalization of degree one. Thus
$$
  \int_D\theta_D(\chi)\smile w
      =\int_{\widetilde T}\nu^*(\chi\smile W)
      =\int_T\chi|_T\smile W|_T.                                    \tag{2}
$$
By (1) the last expression is the value of $W|_T$ on the torsion point $g$ modulo one, up to sign.

This value specializes to the corresponding value on $D$. Here are details that avoid identifying arbitrary origins on a pinched torus. Use the group scheme on the smooth locus of the fibration from [Gross and Pavanelli, Lemma 1.2](https://arxiv.org/pdf/math/0512182v1). On the central smooth locus the projection to $D$ becomes a homomorphism after placing the origin at the section point. Indeed a translation maps the punctured rational fibers into such fibers, since a map from a punctured rational curve to $D$ is constant. It induces an automorphism of $D$, necessarily a translation as the acting group is connected. This proves the homomorphism claim. The action of $G$ on $D$ identifies it with $D[8]$, as in [Hosono and Takagi, §2.2.a](https://arxiv.org/pdf/2103.08150v2).

Choose a path from the origin to $g$ in the central smooth locus. It deforms to paths in nearby fibers with endpoints on the two sections, using submersion along the compact path. Composing the paths with multiplication by eight gives closed loops varying continuously, since both sections are killed by eight. On the smooth fiber, evaluating $W$ on that loop and dividing by eight modulo one gives exactly its value on the torsion point. On the central smooth locus it gives the analogous value of $w$ on the translation point of $D$ by the homomorphism just proved. This proves the specialization in (2).

Consequently **on each of the eight families separately** the map
$$
                G\longrightarrow H^1(D,\mathbb R/\mathbb Z)[8],
              \qquad g\longmapsto\theta_D(\chi)
$$
is an isomorphism. Equivalently the swept three-cycles induce an isomorphism $H_1(D,\mathbb Z)/8\to\operatorname{Tor}H_3(X,\mathbb Z)$. Indeed real lifts vanish on them by the computation, and the induced pairing with the 64 Bockstein classes is perfect.

## 4. The ground-state test

In the smooth compact single-wrapping model of [Dedushenko and Witten, §3.4, pp. 62–63](https://arxiv.org/pdf/1411.7108v2), the internal supersymmetric states are computed by cohomology on the family with the coefficient system from the curve. All the members here are smooth rational curves and the parameter spaces are smooth compact curves of the expected tangent dimension. The individual Jacobian factors are trivial. For a change of flat background use the ratio of membrane holonomies, as in [Diaconescu, Freed and Moore, §2, (2.9)–(2.12)](https://arxiv.org/pdf/hep-th/0312069v2). The **difference** of the shifted three-form fields is an ordinary differential character. Around a parameter loop the extra factor is the exponential of $2\pi i$ times precisely the value of $\theta_D(\chi)$ in §3. This avoids choosing an absolute sign for the fermion determinant.

In that quantum mechanics tensoring the wavefunctions by this unitary flat line replaces the differential by the coupled flat differential. The supersymmetric kernel is twisted cohomology, by Hodge theory with unitary coefficients. For any rank-one local system on a two-torus with multipliers $z_1,z_2$ the cellular cochain complex over $\mathbb C$ is
$$
    \mathbb C\xrightarrow{(z_1-1,z_2-1)^t}
    \mathbb C^2\xrightarrow{(1-z_2,z_1-1)}\mathbb C .
$$
It is exact unless both multipliers are one. Thus starting with ordinary coefficients the total dimension over the eight families changes from 32 to zero for every $g\ne0$. More generally start with **any fixed** flat line on each family and suppose that varying the background has the tensoring effect just described. At most one $g$ per family gives nonzero cohomology, by injectivity. At least 56 choices annihilate all eight, including at least 40 choices of exact order eight. In particular an ambiguity by signs alone cannot restore a sector for a primitive shift. See the [finite checks](checks/ruling_phase.py).

## 5. What is still required for W17

The free degree $(1,0)$ is primitive and on the vertical edge of the [two-chamber cone](elliptic-degrees.md#1-the-degrees). The five-dimensional supergravity extremality test on this ray involves a vanishing-area limit. See [Alim et al., §3, especially (3.7) and the following discussion](https://arxiv.org/pdf/2108.08309v1). The electric inference requires the black-hole comparison to give the [BPS bound](ruling-bound.md) in the same theory and regime, the actual discrete backgrounds and their supersymmetric quantum mechanics, and exclusion of additional qualifying states invisible to that description. It also requires the sublattice hypothesis of W17. No inference from an index zero by itself is being made here.

On the magnetic side, a translation changes the integral class of a ruling by zero, so the relative periods of the [symmetry-related torsion pairs](translated-pair.md) all vanish on this charge. Other preparations, particularly in the shifted background, require separate analysis. A counterexample would need an upper bound on **all** physical readings, with integer pairing on this site.
