# Which Wilsonian matching conditions determine the charge?

**29 December 2026.** At the [sixteen-node transition](conifold-limit.md), the charge projected onto the surviving abelian fields is already determined by the **restriction of the full period section to the nodal locus** as a function on that locus. No normal derivatives are needed. This gives a test for replacing the singular Coulomb description by a regular vector sector with light matter. We describe precisely which data the logarithmic thresholds leave invariant, and an ambiguity if one assumes only their monodromies.

## 1. A criterion using only tangential derivatives

Keep the lattices $\Lambda,W,V,M$ of [the limit calculation](conifold-limit.md#2-the-integral-maps-at-the-transition) locally marked along the stratum, with $K=\operatorname{Ann}(W)=M_\mathbb C^\vee$. Use the family of small resolutions $X_s$ with marked exceptional curves $C_s$. Work at a smooth transverse parameter of that family. Let
$$
            \mathcal L_s=F^2 H^3(X_s,C_s),\qquad
            \mathbb C\Omega_s= F^3 H^3(X_s,C_s).
$$
The holomorphic generator is taken locally nonvanishing. In particular $\Omega_s$ **includes** the periods on the relative chains, evaluated via $M$. In the marking above it is the limiting period line of the smoothed quintic. The choice of a smoothing direction does not affect the line by [the invariant filtration calculation](conifold-limit.md#3-the-invariant-part-of-the-limiting-filtration).

We have
$$
           \mathcal L_s=\operatorname{span}\{\Omega_s,\partial_{s_i}\Omega_s\}.
                                                                         \tag{1}
$$
One inclusion follows from Griffiths transversality for the smooth pairs (use the blowup with smooth exceptional divisor if desired). For the other, restriction to $V$ identifies $\mathcal L_s$ with $F^2 H^3(X_s)$. Infinitesimal variation of the absolute form modulo its line is contraction with the Kodaira–Spencer class. Contraction with a volume form identifies $H^1(T_X)$ with $H^1(\Omega_X^2)$. Thus it suffices that the given family supplies all complex structure directions.

Here this last assertion can be checked on the fixed fourfold $W_4\subset A=\mathbb P^1\times\mathbb P^4$ of bidegree $(1,1)$. First $H^1(T_{W_4})=0$. Indeed $H^1(T_A|_{W_4})=0$ by restriction, since $T_A(-1,-1)$ is acyclic by the product decomposition and $H^1(T_A)=0$. Ambient vector fields generate the embedded first-order deformations of $W_4$ because rank-two bilinear forms constitute a single open orbit in the projective linear system and all normal sections are obtained by varying the equation. The normal sequence gives the vanishing. Next $H^2(T_{W_4}\otimes K_{W_4})=0$ by Serre duality and $H^3(W_4)=0$. Since $X$ is anticanonical, restriction gives $H^1(T_{W_4}|_X)=0$. All normal sections of $X$ in $W_4$ come from varying the $(1,4)$ section since $H^1(\mathcal O_{W_4})=0$. The normal sequence for $X$ gives the desired surjectivity.

Suppose a regular two-derivative vector sector uses the same symplectic charge marking and has the following properties.

1. Its holomorphic period section restricted to this stratum spans $\mathbb C\Omega_s$ at every nearby $s$.
2. Its positive Maxwell complex structure $J$ obeys the special-geometry relation that the section and the **conjugates** of its Kähler-covariant derivatives belong to the same eigenspace on complex functionals. For the conjugate choice of sign interchange the two eigenspaces. It is enough that the covariant derivatives equal ordinary derivatives up to common nonzero normalization and addition of the section line.

The second condition is the period-matrix construction in [Andrianopoli et al., (4.29), (4.35)–(4.37)](https://arxiv.org/pdf/hep-th/9605032v1#page=19), interpreting the period section as the central charge functional with the symplectic identification. It is important to distinguish the normalized section, which may carry a phase, from the holomorphic line. We impose the condition on the regular action being tested.

**Conclusion.** The surviving projection in that regular theory on the stratum equals the harmonic relative-chain map. Indeed $\Omega_s$ and all its tangential derivatives annihilate the fixed $W$. The covariant derivatives also do, and each is a star eigenvector, in the opposite eigenspace from the section. Therefore they all kill $JW$ as well. By (1) both $\mathcal L_s$ and its conjugate lie in the annihilator of $W+JW$. Their sum has dimension $174$ by restriction to $V$. This is the full annihilator since $W+JW$ has dimension $30$. The characterization by evaluation in [§5 of the limit calculation](conifold-limit.md#5-identification-of-the-real-limit) now proves the assertion at the regular coupling itself. No small nonzero smoothing parameter has been kept.

## 2. Application to the universal logarithms

The single-state singularity is described in [Strominger, §4](https://arxiv.org/pdf/hep-th/9504090v1). The sixteen-state version is [Greene–Morrison–Strominger, §§4–5, especially (4.5) and (4.9)–(4.13)](https://arxiv.org/pdf/hep-th/9504145v2#page=9). The mutually local charges are fifteen basis vectors $q_a$ and their negative sum. In an electric frame write $y_a=q_a^t Z$ for the vanishing periods, with $Z$ the fifteen independent electric coordinates in the broken sector. Each $q_a$ belongs to $W$. The universal extra terms in the dual periods are proportional to
$$
                      q_a\, y_a\log y_a .
$$
One can use a local nonzero homogeneous scale in the logarithm. For instance a homogeneous term in a prepotential proportional to
$$
                     y_a^2\log(y_a/S)
$$
with $S$ holomorphic homogeneous of degree one and nonzero has differential
$$
          (2\log(y_a/S)+1)y_a\,dy_a-y_a^2\,dS/S.
$$
On a fixed sector this tends to zero as $y_a\to0$. The restriction to the stratum of the period difference is zero as a function of $s$. So is the restriction for any further holomorphic prepotential difference in the square of the ideal $(Z^1,\ldots,Z^{15})$. The sum of sixteen logarithms has the same property, independent of their relative rates on fixed branches. Their Hessians can be singular.

Thus a regular action matched by subtracting these thresholds, up to such further terms and a consistent integral re-marking of charges, satisfies the first condition of §1. This is a sufficient matching prescription. In a two-derivative model where the vector couplings at fixed vector moduli are independent of the Higgs vacuum coordinates, the same projection applies on moving out along that branch. [Greene–Morrison–Strominger, (5.1)–(5.4)](https://arxiv.org/pdf/hep-th/9504145v2#page=11) give the charged fields, moment map potential and flat direction. The energy and [round cut](higgs-circle.md) statements additionally require the rigid kinetic and source conditions specified there.

## 3. A local ambiguity and a global obstruction

Agreement of the singular monodromies alone leaves a finite freedom. For example in a local prepotential frame add a real homogeneous quadratic
$$
                         Z^t R\, X_s
$$
where $X_s$ are the surviving electric coordinates and $R$ is constant real. This is a symplectic shear of the dual periods, commuting with all the nodal shifts. It leaves the holomorphic vanishing periods unchanged but shifts the dual broken entries on the stratum by $R X_s$. In coupling coordinates (1) of [the limit calculation](conifold-limit.md#1-which-entries-of-the-coupling-matter), a real theta shear with mixed block $R^t$ shifts $D'_s$ by $-R^t B_b$ at fixed source marking. The surviving electric-electric kinetic block and all logarithmic terms can be unchanged. A nonintegral shear can change the phase on a surviving **magnetic** test charge. This example alone leaves pairings with purely electric tests unchanged. It is a test of possible local data, without an assertion that the term is generated in the string compactification.

There is also a local ambiguity for **electric** tests, even fixing the value of the period line at one point. Take three homogeneous coordinates and
$$
             F=-\tfrac i2\big((X^0)^2-(X^1)^2-(X^2)^2\big)
                                      +i\lambda X^1 X^2
$$
with real $|\lambda|<1$. Use $X^1$ as the vanishing coordinate. At $(1,0,0)$ all period vectors agree as $\lambda$ varies. The two transverse derivative vectors already have zero pairing with the conjugate section there. The kinetic matrix defined by the section and conjugate derivative columns is $-i$ times the real matrix with unit diagonal and entries $\lambda$ in positions $(1,2),(2,1)$, zero elsewhere off the diagonal. This has negative definite imaginary part, in the convention of (4.35) cited above. The positive coupling $Y$ of the limit calculation is its negative imaginary part. In (2) there a unit broken magnetic charge adds $\lambda$ to the second surviving magnetic component (index 2). Thus even an electric test sees a change. Adding a common logarithmic threshold in $X^1$ would give identical local monodromy. The missing datum at the point is visible along the stratum since $F_1|_{X^1=0}=i\lambda X^2$. The example illustrates why §1 matches a line as a function.

There is an important restriction on such a change over the **whole** family. If two real charge maps $M_\mathbb R\to V_\mathbb R$ agree on $V$ and their difference is flat, that difference factors through a flat morphism $D_0\to V$. The source has finite permutation monodromy, and even on its marking cover the target has full symplectic connected monodromy. There is no such nonzero morphism. Thus a locally constant shift of the charge map cannot be globally transported with the prescribed charge representation unless it vanishes. More generally the [analytic continuation test](conifold-ends.md#4-a-test-independent-of-the-harmonic-formula) applies to nonconstant corrections with that global transformation law. This does not exclude a change on an individual patch.

## 4. Consequence for the confinement proposal

In the stated matching and fixed-core model, the charge tested by the round cut is the real Abel–Jacobi lift. For almost every resolved complex parameter, and conditionally for the density-one arithmetic set of [the relative calculation](conifold-ends.md#3-period-consequences), any nonzero boundary gives an irrational pairing on every nonzero surviving integral test class. Hence the proposed duality inclusion for these tests has trivial left side **if** a corresponding end is physically realized with these couplings. The fixed source problem does not prove existence of a dynamical monopole at a prescribed charge.

Dense projected magnetic groups are already contemplated by [Etheredge et al., §7.1, especially the discussion following (7.11)](https://arxiv.org/pdf/2502.14951v1#page=59). Density would rule out requiring a discrete full-rank superlattice in this test. It does not refute their implication from lattice WGC failure. Their electric argument in that section uses extra mass assumptions, and we make no inference from density alone to failure of an electric sublattice.

The [checks](checks/conifold_matching.py) cover the embedded parameter count, the charge matrix, threshold orders, theta ambiguity and its commutation with all sixteen local monodromies.
