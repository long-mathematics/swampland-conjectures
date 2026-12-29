# Using the point sector to test signs on elliptic curves

**29 December 2026.** There is a sign ambiguity even if the orientations in the [projective four-quadric example](projective-quadrics.md) must come from one orientation datum on the stack of coherent sheaves. We determine its effect in all eight elliptic families at once.

| Sign on moving skyscraper sheaves | Internal dimension from the eight elliptic components at each positive degree | Highest spin from the point sector, including the universal factor | Ordinary point Euler characteristic with these coefficients |
|---|---:|---:|---:|
| Trivial | 32 | 2 | $-16$ |
| Any of the three nontrivial signs | 0 | $1/2$ | $-16$ |

All four possibilities occur algebraically. The elliptic column is the **entire** sheaf answer at degree one. The spin column uses the cohomological prescription in §3. It makes the spin-two state of a circle reduction a consistency test on the proposed electric spectrum, under hypotheses about a common model.

## 1. A sign determined by the points

Let $Y$ be a smooth projective Calabi–Yau threefold. Use orientation data on the stack of coherent sheaves as in [Joyce–Upmeier, Definition 4.2 and Proposition 4.3](https://arxiv.org/pdf/2001.00113v2). Thus we use a square root of the determinant of derived self-Hom with the compatibility there for exact sequences. We use their orientation data without an additional higher coherence requirement. Write $\mathcal A$ for the orientation line. Its restriction along $p\mapsto\mathcal O_p$ is a square root of a trivial line, since the Ext bundles there are the exterior powers of $T_Y$ with alternating determinant trivial. Thus it gives a sign local system $\sigma$ on $Y$. Trivialization up to scalar suffices since nonzero complex constants have square roots.

Let $i:C\hookrightarrow Y$ be any smooth super-rigid elliptic curve. On the family
$$
      p\in C\longmapsto i_*U_{m,p},
                  \qquad \det U_{m,p}=\mathcal O_C(p),\quad
                  \operatorname{rk} U_{m,p}=m                       \tag{1}
$$
of stable bundles, the sign of the vanishing-cycle sheaf relative to the constant sheaf is exactly
$$
                                 i^*\sigma .                         \tag{2}
$$
Here is the determinant argument. For two families $F,G$ on the fixed curve the relative derived Hom between their pushforwards on the threefold has trivial determinant on the parameter curve. Indeed the regular embedding gives the alternating $K$-class of derived Hom on $C$ with the extra factor
$$
          [\mathcal O_C]-[N_{C/Y}]+[\det N_{C/Y}]=0
                                     \quad\text{in }K_0(C).
$$
The equality follows from rank and determinant on a smooth curve. This formula also follows by filtering the derived self-intersection by its exterior conormal powers and using adjunction. It applies to the moving point as well as bundle families. Hence the cross determinant in the exact-sequence rule contributes a trivial line. All families below are on the connected projective curve $C$, so isomorphic square root lines of the trivial determinant have the same sign. Tensoring a family by a line from its parameter space has no effect since scalar automorphisms have weight zero on the squared orientation line and thus on its root.

For $m=1$ apply the rule to the pushforward of
$$
               0\to\mathcal O_C\to\mathcal O_C(p)
                    \to \mathcal O_C(p)|_p\to0 .
$$
The constant family contributes no sign, proving (2) here. For $m>1$ take the nonsplit extension of $U_{m-1,p}$ by $\mathcal O_C$. Its extension space is a line by Serre duality, stability and Riemann–Roch. These extensions form a family after a line twist on the subobject, by using the identity section of the relative extension line tensored by its dual. Equivalently the obstruction from the base in the relative Ext sequence vanishes in degree two. The middle bundle is stable. A proper subbundle of degree at least one must project onto the entire quotient since all smaller-rank subsheaves of the quotient have degree at most zero. A full-rank proper image also has degree at most zero, and the kernel contributes no positive degree. Surjectivity at proper rank would split the extension. This proves the assertion by induction, using the determinant description of (1). The canonical bundle of each Picard curve is trivial, so these are precisely the vanishing-cycle signs as in [Maulik–Toda, §7.3](https://arxiv.org/pdf/1610.07303v4#page=43).

For every primitive curve in the [eight-curve calculation](projective-quadrics.md#2-two-determinants-give-all-the-primitive-curves) its inverse image in $X$ is connected. Hence $\pi_1(C)\to\pi_1(Y)=G$ is onto. Every nontrivial $\sigma$ is nontrivial on each of the eight components for all $m$. Cohomology with a nontrivial sign on a two-torus vanishes by the cellular complex, proving the elliptic column.

## 2. Realizing the four choices simultaneously on the stack

In this quotient $H_2(Y,\mathbb Z)$ has no torsion. Indeed the Hopf exact sequence gives
$$
 \pi_2(Y)\longrightarrow H_2(Y,\mathbb Z)
                \longrightarrow H_2(G,\mathbb Z)\longrightarrow0 .
$$
The first image is generated by the projection of a generator of $H_2(X,\mathbb Z)$ by covering theory and Hurewicz. It has $P$-degree two. The group on the right is $\mathbb Z/2$, by the product formula for the two cyclic groups. The primitive curves have degree one, so the first image is exactly the kernel of degree modulo two. This forces the torsion to vanish. In particular $H^3(Y,\mathbb Z)$ is free.

Use the topological $K$-theory filtration
$$
             0\to H^5(Y,\mathbb Z)\to K^1_{\rm top}(Y)
                         \to H^3(Y,\mathbb Z)\to0                    \tag{3}
$$
of [Addington, proof of (1)](https://arxiv.org/pdf/1306.6538v4#page=2). In these degrees this can also be seen immediately in the Atiyah–Hirzebruch spectral sequence. The unit and the degree-two line bundle classes survive, the target in degree six is torsion-free, the differentials vanish rationally and $H^1=0$. By duality the left term is $H_1(Y,\mathbb Z)=G$. Since the right term is free every sign character of $G$ extends to $K^1_{\rm top}(Y)$.

To spell out how this produces an algebraic twist, any loop of coherent sheaves has a class in $K^1_{\rm top}(Y)$ given by its family on $S^1\times Y$ modulo classes constant along the circle. This is additive on direct sums and exact sequences. One construction is to realize the universal perfect complex topologically and take the loop of its classifying map to $\operatorname{Map}(Y,\mathbb Z\times BU)$. Equivalently use finite locally free resolutions on parameter charts with alternating classes. Quasi-isomorphisms give the same topological class, by the exact-complex relation, compatibly with pullback. The stack version uses the realization of perfect complexes, restricting to coherent sheaves on the smooth projective $Y$. For the group-completion description see [Joyce–Upmeier, §§5–6](https://arxiv.org/pdf/2001.00113v2#page=36).

For a loop of points the image is its class in the left term of (3). Indeed the family is the pullback of the diagonal structure sheaf. Along the graph of a smooth loop its topological class is the complex Thom class in the six real normal directions by the local Koszul resolution. Its filtration-six term is the integral dual of the graph, with unit coefficient. Subtraction of a constant point removes the term from $H^6(Y)$, and integration over the circle gives the degree-five class dual to the loop. This calculation is integral, which matters here. In the product spectral sequence this mixed term cannot be removed by differentials, equivalently by the split circle suspension of (3).

Compose the loop assignment with an extending character. It defines a principal two-element bundle on the realized stack, multiplicative under direct sum since the first cohomology classes add. It gives an algebraic sign bundle by [Joyce–Upmeier, (5.8), Proposition 5.12](https://arxiv.org/pdf/2001.00113v2#page=36), including the direct sum isomorphism. Tensor an existing orientation datum, whose existence is [their Theorem 4.4](https://arxiv.org/pdf/2001.00113v2), with this sign. The direct sum rule gives the exact-sequence compatibility by their Proposition 4.3. By the graph calculation this changes the restriction to points by the prescribed character. Varying the character gives all four possibilities. The construction does not identify which sign belongs to a particular canonical orientation.

## 3. The first Kaluza–Klein level

Use the following physical check as a conditional statement. Suppose the same orientation data give the internal point-particle space at unit D0 charge by cohomology of the length-one sheaves, with no additional compensating sign. Suppose the Lefschetz action gives the reduced spatial spin, tensored with the universal factor $W=2(0)\oplus(1/2)$. Require this description to include the Kaluza–Klein reduction of the five-dimensional gravity multiplet. Compare [Dedushenko–Witten, (4.1) and the following spectrum discussion](https://arxiv.org/pdf/1411.7108v2#page=64) for the universal factor and massless multiplets. A massless five-dimensional spin-two mode at nonzero circle momentum has massive four-dimensional spin two, with the same transverse rotation group.

The point moduli are $Y$ itself. Since $K_Y$ is trivial the reduced prescription gives $H^*(Y,\sigma)$, with the uniform vanishing-cycle shift understood. The untwisted Betti numbers are $(1,0,1,20,1,0,1)$. The four even groups give one spin $3/2$ under Lefschetz. This is precisely the reduced spin producing the gravity multiplet after tensoring with $W$. For any nontrivial sign only degree three survives. Indeed take the corresponding isotypical summand on $X$, whose cohomology outside degree three is trivial as a $G$-representation by Lefschetz, invariance of $H$ and duality. The twisted Euler characteristic still equals $\chi_{\rm top}(Y)$ by the cellular formula. Thus there are sixteen reduced spin-zero contributions and no way to obtain spin two.

This forces the trivial point sign **if** the common model satisfies the spin test. Neither the Euler characteristic nor exact-sequence compatibility alone would force that choice. By (2) the test fixes all eight tower contributions at once. This argument does not establish the point-to-particle dictionary, or rule out a separate physical sign absent from the prescription.

The [checks](checks/point_orientation.py) test the four characters, the Euler counts, the highest spin and the elliptic cochain ranks.
