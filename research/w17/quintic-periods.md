# Primitive D3 thresholds at algebraic quintics

**29 December 2026.** Consider the smooth quintic threefold with coefficient 1 on $x_0^5$ and coefficients $a_j+i b_j$ on the other 125 monomials. Let $a,b$ be rational and measure height on $[1:a:b]\in\mathbb P^{250}(\mathbb Q)$. The assertions below hold on a density-one set in this count, subject to the period input in §1. In particular such examples occur in every Euclidean open set of smooth quintics in this chart.

Choose an algebraic de Rham generator $\Omega_0$ of $F^3$ and a basis of the integral middle homology. Write $p$ for the vector of its 204 periods. Then

* the **408** numbers $p_j,\overline{p_j}$ are jointly algebraically independent over $\overline{\mathbb Q}$,
* no independent pair of rational charges has collinear central charges, and no nonzero rational charge has zero central charge,
* the absolute central charges of representatives of the unoriented primitive lattice directions are linearly independent over $\overline{\mathbb Q}(p,\bar p)$.

Consequently an arbitrary nonzero primitive total charge admits no exact split at its supersymmetry bound into two or more nonzero charged constituents. This works for any choice of electric frame and allows dyonic constituents. Yet even the mutually local two-body central bounds come arbitrarily close to equality. These assertions concern the bounds, without any assumption of particle existence.

## 1. Inputs and the paired family

Use the period orbit inclusion of [OpenAI, Theorem 7.3, p. 41](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf#page=41). The stronger equality is [Zhang–Yang, Theorem 6.4](https://hexagonmath.org/pdf/2612.01726v1#page=16) under their (A1)–(A3). We take these recent inputs conditionally, including the geometric realizations needed here. We have no independent verification of those papers. The system in this application is simply the direct sum of two smooth projective cohomologies over a number field.

Over $K=\mathbb Q(i)$ use both quintics
$$
                      X=X_{a+i b},\qquad X'=X_{a-i b}.
$$
The open where both are smooth is defined over $\mathbb Q$. Over $K$ the change to the two coefficient lists is invertible, so geometrically this is a product of two independent parameter spaces. This step precedes specialization to rational $a,b$.

For one factor let $V=H^3(X,\mathbb Q)$. Weak Lefschetz, duality and the coefficient of $h^3$ in $(1+h)^5/(1+5h)$ give $\chi=-200$ and $\dim V=204$. The middle lattice is torsion free and symplectic. The connected geometric algebraic monodromy is the full $\operatorname{Sp}(V)$. Indeed apply the odd-dimensional hyperplane section theorem to the degree-five Veronese embedding of $\mathbb P^4$, whose ambient third cohomology vanishes. See [Deligne, Weil II, (4.4.1)–(4.4.2)](https://www.numdam.org/item/PMIHES_1980__52__137_0.pdf#page=91) and [Katz, pp. 521–522](https://web.math.princeton.edu/~nmk/LAMMLF.pdf#page=3). Passing to a dense open of a smooth base retains the monodromy since connected finite étale covers stay connected. One can equivalently compare the topological and dyadic monodromies via finite coefficients.

Thus the geometric image supplies both symplectic factors independently. The arithmetic dyadic algebraic monodromy over $K$ is
$$
 H=\operatorname{GSp}_{204}
           \times_{\mathbb G_m}\operatorname{GSp}_{204} .
$$
Indeed the cup products have the same Tate target $\mathbb Q_2(-3)$, with Zariski dense multiplier. Its kernel in $H$ is the product of the two symplectic groups and $H$ is connected. The dimension is $2\cdot102\cdot205+1=41821$.

## 2. Keeping the image after specialization

We give details because the two special fibers will be complex conjugates. Also the argument works for the relative systems arising from finite covers of the same base.

**Finite detection.** Let $M$ be any closed subgroup of $\operatorname{GL}_d(\mathbb Z_2)$ and $M_j$ its kernel modulo $2^j$. For $j\ge2$ the image
$$
           L_j=\{(g-I)/2^j\bmod 2:g\in M_j\}
                  \subseteq \operatorname{Mat}_d(\mathbb F_2)
$$
is a vector space. Squaring gives $L_j\subseteq L_{j+1}$ since the quadratic error vanishes at the next level. Hence these spaces are constant for all $j\ge j_0$ for some $j_0\ge2$. If a closed subgroup has the same image as $M$ modulo $2^{j_0+1}$ it gives all of $L_{j_0}$. Repeated squaring gives all the higher layers. Lifting one layer at a time and using closedness proves equality with $M$. This argument requires no effective bound for $j_0$.

Apply this to the arithmetic image over the open over $K$, taking integral bases. Form one finite Galois extension of $\mathbb Q(a,b)$ containing $K(a,b)$ and the finite cover detecting this image, taking the normal closure. Shrink by a proper algebraic subset so it is finite étale there. In the variant with a preliminary connected finite étale marking cover include its function field too and take the detecting cover **over the marked base**.

By [quantitative Hilbert irreducibility, Zywina, Theorems 1.1–1.2](https://pi.math.cornell.edu/~zywina/papers/Quantitative-HIT.pdf#page=1), at rational tuples outside $O(B^{250+1/2}\log B)$ exceptions up to height $B$, the specialized finite image is the whole Galois group. One can apply the polynomial statement to a primitive element after shrinking once more. The deleted closed sets cost $O(B^{250})$ by clearing denominators and counting integer zeros. The total count is asymptotic to a positive constant times $B^{251}$. Every open box contains a positive proportion in the limit inferior by counting primitive lattice points in a bounded open cone sector with positive last denominator coordinate.

Restricting the specialized Galois group to the subgroup fixing $K$ gives exactly the original finite image over $K$. In the marked case choose a lift of the point and restrict to its stabilizer in the Galois group, which likewise gives the whole finite image over the marking. This follows by taking inverse images of the corresponding subgroups under a surjection. The specialized compact image sits in the original compact image up to choice of paths. Finite detection proves equality, in particular equality of the connected algebraic groups. This is a density statement, with no assertion that a particular small tuple passes the test.

## 3. Moving the periods independently

Mark the second Betti lattice by the complex conjugates of the cycles in the first. This is an integral identification reversing the intersection pairing, which does not change the symplectic group. Use the conjugate algebraic form on the second model. In these markings the two vectors are exactly $p,\bar p$.

Write $C$ for Betti to de Rham comparison. By the orbit input every algebraic-coefficient polynomial vanishing on $C^{-1}$ vanishes on $H(\mathbb C)C^{-1}$ in these bases. The description of the descended group follows already from its dyadic equations, given by the two rational alternating forms with common multiplier. Zhang–Yang give transcendence degree $41821$ for the combined comparison matrices. For the smaller assertion on vectors, apply the inverse comparison to the two chosen algebraic forms. Each symplectic factor acts transitively on nonzero vectors, by extending a vector to a symplectic basis. The pair of vectors thus sweeps a Zariski dense subset of $\mathbb A^{408}$. Any algebraic relation at the original pair would vanish identically. This argument uses **unnormalized** periods.

There is also a purely analytic generic version. On a small parameter ball use the residue generator and flat cycles. A polynomial relation holding identically between the periods and their conjugates extends by complexification to independent holomorphic parameters of the two families. This follows by uniqueness of the power series in $z,\bar z$. Continue in both parameters independently around loops. Zariski density of geometric monodromy gives the same contradiction. Thus the result holds unconditionally off countably many proper real analytic zero sets in coordinate balls. This argument alone would not say anything about algebraic coefficients of the defining quintic.

A separate consequence at the arithmetic points uses [Goel, Theorem 1.2](https://hexagonmath.org/pdf/2612.01812v2#page=4), also conditionally. Every rational weight-zero Hodge tensor built from the two third cohomologies has finite dyadic Galois orbit over $K$. In fact each conjugate, via an extension of the field automorphism to $\mathbb C$, is again a rational Betti tensor under comparison. The continuous orbit is countable. Its stabilizer is closed and has countable index in a compact profinite group, so is open by Baire's theorem. Hence the connected group fixes the tensor. In particular the two Hodge structures have no nonzero rational Hodge maps between them and have only scalar endomorphisms, by the two independent symplectic actions. Each is simple by polarization and projection to a summand. This check uses only the stated dyadic compatibility.

## 4. Mass equalities and near equalities

In the IIB D3 convention of [Denef, (2.5)–(2.10)](https://arxiv.org/pdf/hep-th/0005049v2#page=4), $Z_q$ is $q^t p$ times the same nonzero factor for every charge. A real phase alignment of $q,r$ implies
$$
                 (q^t p)(r^t\bar p)-(r^t p)(q^t\bar p)=0 .
$$
Its coefficient matrix is $qr^t-rq^t$, forcing dependence. The triangle inequality at equality forces positive proportionality, excluding every charged split of a primitive total at its bound. If the total is nonprimitive the only possible equality partitions are the positive partitions along its ray.

For a finite set of distinct primitive directions modulo sign, consider
$$
      d_q=(q^t p)(q^t\bar p)\in F=\overline{\mathbb Q}(p,\bar p).
$$
By §3 this is a rational function field in independent variables. The valuation at the linear factor $q^t p$ sees just $d_q$, with value 1. Thus the $d_q$ are independent in $F^\times/(F^\times)^2$. Adjoining their square roots gives all independent sign changes by elementary quadratic Kummer theory. Subtracting the transform under one sign change isolates each term of a linear relation. Multiplication of every square root by the common positive normalization preserves the assertion. In particular equal finite sums of central masses agree in the total absolute multiplicity on each ray modulo sign.

For the opposite test take the lattice in any rational Lagrangian containing $q$. Its image under $r\mapsto r^tp$ is dense in $\mathbb C$. Otherwise a nonzero real linear functional on $\mathbb C$ takes integer values on this image, by the classification of closed subgroups of the plane. Its kernel on the lattice has rank at least 101. Two independent members have collinear images, a contradiction. This argument applies to every rational subspace of rank at least three. Take lattice points approaching a strictly intermediate irrational multiple of $q^tp$ in the plane. They give pairs $r,q-r$ with vanishing Dirac pairing, unbounded lattice norms and
$$
          |Z_r|+|Z_{q-r}|\ \longrightarrow\ |Z_q|.
$$
For primitive $q$ each inequality is strict. Thus minimization over formal constituents still fails to yield a positive gap.

**Control.** For real coefficients use a real algebraic generator. Complex conjugation now acts on the same middle lattice as an anti-symplectic involution. The rational eigenspaces are isotropic of rank 102 each. Their periods lie on the real and imaginary axes respectively. This explains why the two-parameter argument cannot be replaced by a specialization over the real locus.

The [checks](checks/quintic_periods.py) test the dimensions, congruence calculation, period coefficients, real control and sign separation. They do not test transcendence numerically. The mass test needs independent physical support information to imply a gap to actual thresholds.
