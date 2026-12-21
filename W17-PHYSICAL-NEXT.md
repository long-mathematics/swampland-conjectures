# W17 — local differential data and a classical virial test

21 December 2026. Internal research note, **not a physical resolution**. Builds on [singularity](W17-SINGULARITY.md), [inflow](W17-INFLOW.md), [endpoints](W17-ENDPOINTS.md), and [stability](W17-STABILITY.md). The electric spectrum manuscript does not depend on these results.

## 1. The local differential character is discrete in complex dimension three

For the isolated scalar Z3 action on C³ the punctured local quotient retracts onto the oriented five-dimensional lens space L=S⁵/Z3. Its integral cohomology has H²=H⁴=Z/3 and H⁰=H⁵=Z, with the other positive degrees zero. The standard degree-two character has square generating H⁴; this follows from the finite lens-space cellular complex, or the circle bundle over CP² of Chern number three.

The exact sequence of coefficients Z→R→R/Z therefore identifies H³(L;R/Z) isomorphically by Bockstein with H⁴(L;Z). Flat degree-four differential characters on L form this group. **Once the torsion characteristic class is specified, there is precisely one corresponding flat character on the link** (up to the convention for the characteristic-class map). Continuous variation of a flat character cannot cancel a nonzero class.

For W24 the candidate class in the previous inflow note has residue i−1 mod 3 at fixed point (i,j,k). The result strengthens the bare local test: if this is the actual effective flat obstruction, there is no continuous flat choice of the same class that removes it. It does not determine whether localized twisted sectors, shifted quantization or membrane sources change that class in the first place. The full differential cocycle can also have curvature. The statement is about the flat restriction only.

By contrast the link of C²/Z3 is S³/Z3. H⁴ of the link vanishes, whereas H³(L;R/Z)=R/Z, so one cannot read the local flat degree-four character solely from its characteristic class on this link. The equivariant class on the orbifold and its transgression do retain fractional holonomy information.

## 2. Fractional instanton number does not exclude all mobile fivebranes

In the six-dimensional RR embedding, the local E8 order-three numerators are w_n=(1,−1,0,0,0,0,0,0)+n(0,0,1,1,2,0,0,0) with n mod 3; the other E8 is trivial. They obey w_n²/2=1+3n². Thus the gauge half-norm residue is always 1 mod 3, and the candidate imbalance (a₁−a₂)/2 has residue 2 mod 3, nonzero at all nine fixed points.

See [Mekareeya–Ohmori–Tachikawa–Zafrir, arXiv:1707.04370, Eq. (2.6)](https://arxiv.org/abs/1707.04370) for the fractional ALE instanton number with fixed asymptotic E8 holonomy (orientation signs depend on convention). For k=3 the fractional part in their convention is −w_n²/(2k)=−1/3 mod Z. This calculation fixes the fractional background invariant, not the integer instanton number. Adding or removing an ordinary unit instanton changes the integer number without changing the boundary holonomy or fractional Chern–Simons invariant. In particular, a nonzero fractional background invariant alone cannot prove that **no** integer-charge small instanton can leave the wall as a fivebrane. Nor does it show a particular required charge can leave.

The missing microscopic statement is which localized integer and fractional charge sectors, including any bound M2 ends and their inflow, are present for the *specific* flux-tube clutching data. A smooth resolution satisfying integrated Bianchi equality and rational anomalies does not determine that spectrum.

## 3. An analytic necessary condition for a classical stationary flux tube

Consider smooth equivariant Yang–Mills fields on R² (external transverse coordinates x) times a compact flat two-torus with the given Z3 equivariance. Fix the asymptotic clutching and Wilson data. Write the energy per length, suppressing the common positive coupling constant, as E_ext+E_mixed+E_int, the squared-curvature integrals for two external, one external and one internal, and two internal indices, respectively. These are nonnegative.

For λ>0 pull back the connection under (x,y)↦(x/λ,y). This preserves orbifold equivariance, bundle and asymptotic angular holonomy; the external flux integral is unchanged. The exact scaled energy is

    E(λ)=λ^(-2) E_ext + E_mixed + λ² E_int.

Proof: each external curvature index supplies a factor λ^(-1), and integration over the two external coordinates supplies λ². Consequently any smooth finite-energy stationary field for which dilation is an admissible variation obeys

    E_ext = E_int.

This includes sufficiently localized fields for which compact cutoff dilations converge in the energy first variation; alternatively take stationarity under the displayed finite-energy family as the hypothesis. On the branch with identically flat internal curvature (E_int=0), stationary external curvature must vanish. A nonzero external curvature tube therefore cannot be stationary on that branch. This analytic result does not depend on a lattice-discretized gradient flow.

The argument does **not** exclude nonflat-internal stationary tubes: when E_ext=E_int>0 the second derivative along scaling is 8 E_ext>0. It does not include the higher derivative string action, tensor branch, gravity, or localized orbifold terms. The numerical spreading evidence remains separate from a proof of absence of all local minima. For the related compact-domain Yang–Mills stability literature see [Stern, arXiv:0808.0667](https://arxiv.org/abs/0808.0667); its general compact homogeneous space hypotheses do not prove the required equivariant noncompact assertion here.

## 4. What Paper II settles and what remains

[Paper II](papers/heterotic-fivebranes.pdf) constructs a bounded-action family approaching the gauge small-instanton limit. Its [audit](W17-II-AUDIT.md) distinguishes the smooth transition anomaly from the interacting theory at the singularities.

1. **Wall insertions.** For a single balanced W24 fibre with the unmodified wall imbalance, six signed unit intervals to a wall are necessary and sufficient for the cohomological boundary equation in the ordinary equivariant network model. Determine which ends the order-three gauge background admits and compute their local anomaly. Check the effective differential C-field, including any shifts that depend on gauge holonomy.
2. **Tensor branch.** Determine whether the concentrating gauge configuration can release a mobile fivebrane. Track each wall separately through the transition and check charge conservation at the fixed loci.
3. **Tension and stability.** Establish finite excess energy relative to the backreacted vacuum for a string and its monopole endpoint. Apply the virial constraint to nonflat internal fields and test stability against spreading and string-scale corrections.
4. **Magnetic lattice.** Classify the allowed defects in both duality frames and compare their charges with the electric bounds.

**Status.** Physical W17 remains open.
