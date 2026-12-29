# A second integral class in degrees twice an odd number

**29 December 2026.** Work in the [commutator of order two family](four-by-four.md#2-commutator-of-order-two) for $G=(\mathbb Z/4)^2$. Record a curve by its primitive degree $d$ and $\rho\in\mathbb Z/4$, the image of its class in group homology with the fixed generators. The two labels at each $d$ are the residues congruent to $d$ modulo two.

There are **eight** elliptic curves of type $(2,0)$ from quartics with stabilizer $K=2G$ on the cover, for general coefficients. All eight are super-rigid for very general coefficients. In the [stable sheaf model](projective-quadrics.md#4-the-all-degree-electric-test) with Calabi–Yau orientation this supplies at least 32 internal dimensions at $(2n,0)$ for every positive $n$. Together with the [primitive octics](four-by-four.md#4-integral-degree-and-torsion), we get both integral labels except for the still untested $(4n,2)$. W17 on the free lattice does not require that refinement.

## 1. Count by the span

An elliptic quartic on $X$ is embedded by its complete system in a three-space, as in [the first quartic calculation](projective-quadrics.md#2-two-determinants-give-all-the-primitive-curves). For a $K$-invariant quartic the corresponding vector space splits into the four characters of $K$ acting on the blocks $w_a$ with $a\in B=(\mathbb Z/2)^2$. Each character appears once. Indeed the linearization descends the hyperplane bundle to degree one for the free action on the quartic, and each character twist has one section. Thus
$$
                    w_a=z_a v_a,\qquad [v_a]\in\mathbb P^1.
$$
Write $j=\chi+11$ for the row of the quadrics missing block $j$. The restrictions give $M(z_a^2)_a=0$ where
$$
        M_{ja}=b_{\chi a} f_{\chi+a}(v_a)\quad (a\ne j),
           \qquad M_{jj}=0.                                         \tag{1}
$$
We use the three binary forms $f_{00}=x^2+y^2$, $f_{01}=x^2-y^2$, $f_{10}=2xy$. Work on the nonempty smooth free open of coefficients and take all twelve entries $b$ nonzero.

The rank must be at most two by the quadratic ideal of the quartic. No pair of columns can be dependent, since that would give a point of $X$ on two or fewer blocks, fixed by a nontrivial element of $K$. Thus the rank is exactly two. Conversely a rank-two solution gives a smooth elliptic quartic. This follows from the Jacobian of the two independent diagonal quadrics since at least three coordinates must be nonzero, together with connectedness and adjunction. The span recovers the four lines.

### Exceptional entries and multiplicity

Let $U=\operatorname{im} M$ be the two-plane in $\mathbb C^4$, and write $\ell_j$ for the coordinate functionals on $U$. Two nonzero $\ell_j$ cannot be proportional, since their respective columns would then lie on the same kernel line. At most one can vanish identically, since the vanishing of two rows would require two different forms on any remaining column to vanish simultaneously. The latter is impossible since the three forms have disjoint zeros.

In fact even one zero row is absent generically. Use the affine space of twelve coefficients. A plane in the corresponding coordinate hyperplane has two parameters. Each of the three columns other than the missing index lies on a prescribed line of that plane, while the last column can use two parameters. This gives seven parameters for $M$. Three $v_a$ are restricted to the finite zero sets of the corresponding forms, one line remains free, and three coefficients in the zero row remain free. All other coefficients are determined in local trivializations. This gives dimension at most eleven.

With all functionals nonzero their kernels are distinct. Every off-diagonal entry of $M$ is therefore nonzero, so no $v_a$ is a zero of any of the three forms. This incidence is smooth and irreducible. Choose the plane in the open of $\operatorname{Gr}(2,4)$ just described, the four nonzero columns on the four kernel lines and the four block lines avoiding the zeros. Equation (1) recovers the coefficients. The total dimension is twelve.

To count, include the plane $U$ among the variables on the compact space
$$
                  \operatorname{Gr}(2,4)\times(\mathbb P^1)^4 .
$$
Write $Q$ for the rank-two universal quotient, $h_a$ for the four line hyperplane classes. The four columns projected to $Q$ give a section of the direct sum of the four bundles $Q\otimes\mathcal O(2h_a)$. The top Chern number is
$$
 \int\prod_a(c_2(Q)+2h_a c_1(Q))
     =16\int_{\operatorname{Gr}(2,4)}c_1(Q)^4=32,                    \tag{2}
$$
since the Plücker image is a quadric. Hence the incidence dominates, and the dimension and smoothness just proved give a finite reduced general fiber. The section equations also give this scheme structure, because projection of each allowed column hyperplane to the quotient is surjective when $\ell_a\ne0$. Each plane is unique over its four lines. This proves the count upstairs.

A nonidentity coset in $G/K$ acts in each block projective line by the sign change, the swap or their product. All their fixed lines are zeros of one of the three forms. Hence the three-space is disjoint from each of its three translates. The stabilizer is exactly $K$, and each orbit of four quartics descends to one embedded elliptic curve $C$. Its degree is $2\cdot4/4=2$ and the monodromy image is $K$. Its fundamental class maps to zero since the inclusion $\bigwedge^2 K\to\bigwedge^2G$ sends the generator to $4g\wedge h$.

## 2. All four normal directions vary

Fix an allowed plane and four columns with chosen scales. Vary $[v_a]$ independently and adjust $b$ by (1), keeping $M$ fixed. The abstract diagonal quartic $E$ is fixed in the $z$ coordinates. Let $L:\mathbb C^4\to\mathbb C^2$ be a quotient map with kernel $U$. Exactly as for [the first normal calculation](projective-quadrics.md#3-the-normal-bundles-on-every-finite-cover), eliminate the normals of $E$ inside its span using the two independent restrictions. The remaining map is
$$
      \mathcal O_E(1)^4\xrightarrow{\,R\operatorname{diag}(z)\,}
                             \mathcal O_E(2)^2 .
$$
Its column $R_a$ is obtained by applying $L$ to the column with entries
$$
 M_{ja}\frac{\partial_t f_{\chi+a}(1,t)}{f_{\chi+a}(1,t)}
                  \quad (j\ne a),\qquad 0\quad(j=a),
$$
at $v_a=(1,t)$. These are precisely the transverse derivatives of the combinations with zero restriction. Whenever the map is surjective, $X$ is smooth along $E$ and this kernel is its normal bundle there.

The map from the $a$-th coordinate hyperplane to $\mathbb C^2$ given by $L$ has kernel exactly the line of column $M_a$. After rescaling the three entries by that column, the induced isomorphism identifies the target with triples modulo constants. The three logarithmic derivatives $l_s$ of the binary forms satisfy
$$
          \frac{l_{00}-l_{10}}{l_{01}-l_{10}}
                     =\frac{(1-t^2)^2}{(1+t^2)^2}.
$$
Thus the projective direction of $R_a$ ranges over a dense open of a line independently for each $a$. Its nonzero scale does not affect the kernel up to isomorphism.

For the trivial twist take all four directions distinct, with their ordered cross-ratio different from that of the defining columns of the two diagonal quadrics. The coefficient comparison of [the earlier calculation](projective-quadrics.md#3-the-normal-bundles-on-every-finite-cover) excludes sections. For every nontrivial torsion twist, take two pairs of equal directions with the directions of the pairs distinct. This can be done since four cofinite opens have nonempty intersection. The map stays surjective because at least three $z_a$ are nonzero at every point. The two relations within the pairs give a trivial rank-two kernel. Indeed for proportional nonzero columns use the two corresponding $z$ coordinates interchanged with opposite sign and the matching constant rescalings. Each relation is nowhere zero and they have disjoint supports as vectors of sections. The twisted kernel has no sections.

This takes place upstairs, which suffices even for a downstairs twist that becomes trivial upstairs. Semicontinuity on the smooth incidence along the curve, followed by the countable exclusion over torsion orders as in the linked proof, gives a super-rigid normal bundle upstairs for very general coefficients. Any finite cover of $C$ admits a further cover factoring through $E$, so $C$ is super-rigid too.

## 3. What remains

The primitive octics give $(d,\pm d\bmod4)$ and these quartics give $(2n,0)$. The degree-two supports do not coincide with the multiple cycles on an octic quotient. For a remaining $(4n,2)$ represented by a smooth elliptic, the two monodromy generators must have determinant two modulo four. Their subgroup has index two, by the elementary divisors over $\mathbb Z/4$. Hence the inverse-image components must have degree $16n$ upstairs. This condition only constrains that representation by a smooth elliptic. A sheaf may also have other supports.

The [checks](checks/even_quartics.py) verify (2), the projected derivatives and the homology arithmetic. The optional **--singular** calculation uses the same example in characteristic 32003 as [the preceding quotient](four-by-four.md#reproduction). In the affine chart the ideal of three-row minors has length 32, with no singular point and no zero of a block form.
