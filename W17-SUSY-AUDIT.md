# W17 · Audit of the localized supersymmetry calculation

27 December 2026 · [Earlier calculation](W17-MINIMUM-AUDIT.md) · [New checks](check_w17_susy.py)

**Verdict.** There is a conditional analytic result about contact with the wall and a partial supersymmetric completion. The physical confined-monopole conjecture remains open. The calculation distinguishes the magnetic contact in the interior, the supersymmetric current response at the end, and the intrinsic tensor on the wrapped fivebrane. A single effective action for all three has not been obtained.

## What has been derived

| Calculation | Result | Essential restriction |
|---|---|---|
| [Eliminating the closed magnetic field](W17-SUSY-COMPLETION.md) | Unique local kinetic density under the specified inverse matching, with the seven-dimensional coset matrix. It cancels the leading inverse-volume coefficient site by site. | Frozen principal normal operator, smooth data, fixed coordinates, differentiation in the plane coupling first. |
| [Tests on the other fields](W17-SUSY-COMPLETION.md) | The symmetric quartic contraction vanishes on the primitive slab curvature. Its first variation can be nonzero. A bare scalar coset term fails the flat Cartan test if uncanceled. | A four-point Ward identity cannot fix terms with extra background legs or boundary supports. |
| [Boundary current and wall tensor](W17-BOUNDARY-WARD.md) | The proposed parent has $\tau=162$. A rigid supersymmetric representative gives the logarithmic kernel. Its value cancels on a BPS plane, but its auxiliary derivative remains. The two local tensor sources vanish on the same slice. | Parent before gauging and Higgsing. Only the invariant response and specified tensor equations are computed. |
| [Nonlinear slab and wall contact](W17-SCREENED-SLAB.md) | A positive responding wall keeps its total flux at bounded density. The interior regular image is $+P/(4\ell)+O(1)$. The limiting source has a $P/R$ scalar singularity and charge $2\pi P$ on a hemisphere. | The magnetic source and winding are prescribed. The constitutive law on this Higgs background is an assumption. |
| [Probe of the intrinsic phase](W17-TENSOR-LINK.md) | The angular self-square has no mandatory pure residue. A mixed smooth spin-bordism character is detected by one lens product. It must vanish if it extends with zero mixed contribution across a specified quotient filling. | The extension of the singular M5 theory and its intrinsic state are unknown. |
| [Global group test](W17-TENSOR-LINK.md) | An extra stabilizer lift with the prescribed scalar nine-block cannot preserve the principal pole. | A separate stabilizer action on the wall fields is stronger than correlation of their projective bundles. |

## Attempts to falsify the inference

1. **Vary the subtraction.** The old projection calculation gives a negative power divergence when the leading action is iterated. The orthogonal matrix supplies a compensating contact in a specified prescription. Dropping the terms containing a bulk field can leave a nonzero pair-minus-isolated derivative even after matching the flat four-field amplitude. The scalar curvature test independently prevents declaring the entire bare seven-dimensional action the answer. No finite two-column interaction follows from the cancellation.
2. **Move the regulator through the expansion.** The exact inverse magnetic formula has a matrix-ball condition. At fixed positive coupling this condition fails on sufficiently narrow profiles and at the principal pole. The zero magnetic coefficient at the indicated order cannot be extrapolated to those limits.
3. **Set the BPS sources equal too early.** Vary the auxiliary field independently. Completing its square in the static model gives a positive boundary contribution with the correct sign only after stationary elimination. In the linear problem the resulting Robin denominator follows independently from the Wronskian. Treating the incident profile as the final flux instead produces the much stronger singular one-point response of the test profile.
4. **Remove the infrared modification.** The proof includes the exact logarithm plus a local kinetic term above a sharp positivity threshold. With the pure signed logarithm a sufficient trace bound still gives existence of the equations. In that case the positive-energy conclusion has been withdrawn. The current anomaly does not fix the finite kinetic term.
5. **Drop the dimensionally divergent part alone.** The image term changes sign compared to the earlier moment-only wall. It does not produce a physical repulsive force in the free-regular-scalar prescription. The finite scalar surface work cancels that term at every interior height. A different microscopic boundary action could constrain the variation and change this conclusion.
6. **Identify smooth wall density with absorption.** Passing to the limit after subtracting a common Poisson lift gives a unique limiting density. The limiting field still has a nonzero small-hemisphere flux. The surface divergence is twice the interior coefficient. The hemisphere comparison uses the limit field, while the interior comparison first removes the excision at fixed height. These are different orders of limits. Neither gives the microscopic energy to change the source.
7. **Infer the intrinsic shift from the wall tensor.** In the parent, the correlated unit circle passes integrality and has a nonzero mixed source on turning on an external probe. This is a different tensor from the M5 tensor. The lens-product character and the quotient filling isolate what a proposed matching must reproduce. A vanishing ordinary anomaly polynomial cannot substitute for that calculation.
8. **Promote the extra-action obstruction to a no-go theorem.** The normalizer test uses an actual order-three action on the joint group. A description directly on the reduced plane can avoid this hypothesis. Even an obstruction for this fivebrane would still leave other candidate carriers of the magnetic characters to be tested.

## Reproducibility

Run from the repository root with Python 3, NumPy, SciPy, SymPy and mpmath.

```sh
python3 check_w17_susy.py
python3 check_w17_core.py
python3 check_w17_boundary.py
python3 check_w17_defect.py
python3 check_w17_minimum.py
python3 check_w17_conversion.py
```

All six ran successfully. The new script checks the orthogonal block against 160 direct matrix minimizations, the closed-form projection by exterior contraction, the quartic polynomial on noncommuting input matrices, its first derivative, the parent anomaly by a second weight sum, the auxiliary Fourier integral, the wall trace variation, the Robin solution and the image limit. It enumerates 81 ordered pairs for each of three possible scalar lifts and evaluates the normalized cyclic bar pairing. In each set just six pairs kill both gauge coefficients and none of the six fixes the required rank-one link without compensation.

For the linear example $H=1$, $R(k)=0.03+0.1 k^2\log(k^2+2)$, the charge is $2\pi P$. Entries are scalar coefficients along $P$.

| $\ell$ | Wall field at the origin | $\ell\Phi(H,0)$ | $\ell\Phi_{\mathrm{reg}}(0,a)$ |
|---:|---:|---:|---:|
| 0.01 | 2.79255085 | 0.98030129 | 0.23057627 |
| 0.001 | 2.87976877 | 0.99800462 | 0.24800750 |
| 0.0001 | 2.89039805 | 0.99980020 | 0.24980023 |

After subtracting the leading terms the last row gives $-1.997972$ and $-1.997683$ for the two scalar values, consistent with the independently integrated limiting finite part $-1.998261$. The nonlinear estimates are analytical. These numbers refer to the linear check only. No code here computes a strongly coupled path integral or tests the microscopic identification.

## Literature and priority

This is a targeted comparison with primary sources, with no claim to have established priority.

- [Reece and Rudelius, JHEP 11 (2026) 222](https://doi.org/10.1007/JHEP11(2026)222), especially [§§4–6 near (68)](https://arxiv.org/pdf/2603.04494), address magnetic lattices and the interpretation by wrapped twist vortices. The [earlier confinement proposal](https://arxiv.org/abs/2502.14951) and their heterotic tests precede this work. Here W17 asks for a microscopic tube and finite-energy dynamical endpoints stable in the relevant regime.
- [Anderson, Barrett and Lukas](https://arxiv.org/pdf/hep-th/0602055) give the leading localized interaction, the scalar coset construction and the higher-order variation problem. [Chester, Pufu, Wang and Yin](https://arxiv.org/pdf/2312.13112) give the supervertex and exchange analysis for the infinite orbifold. These precede the inverse matching and constrain its interpretation. The local amplitude problem has no dynamical Wilson end.
- [Mekareeya et al.](https://arxiv.org/abs/1707.04370), [Ohmori, Tachikawa and Zafrir](https://arxiv.org/abs/1812.04637) and [Córdova, Dumitrescu and Intriligator](https://arxiv.org/pdf/1912.13475) supply the parent-theory, quotient and anomaly inputs. [Bergshoeff, Sezgin and Sokatchev](https://arxiv.org/pdf/hep-th/9605087), [Ivanov, Smilga and Zupnik](https://arxiv.org/pdf/hep-th/0505082) and [Buchbinder et al.](https://arxiv.org/pdf/2007.02843) give the local tensor source, higher-derivative vector action and analytic box used for the formal representative.
- [He and Mazzeo](https://arxiv.org/abs/1806.06314) and [He and Walpuski](https://arxiv.org/abs/1812.08994) are precedents for the nonlinear boundary and singular monopole equations. The new calculation within this project concerns a finite slab carrying a dynamical two-link moment and a nonlocal response at the same end, including convergence at contact.
- [Monnier on the single M5](https://arxiv.org/pdf/1310.2250) and [on anomaly field theories](https://arxiv.org/pdf/1706.01903) supply smooth, shifted-tensor inputs. [Zhang on orbifold inflow](https://doi.org/10.1007/JHEP12(2026)194) addresses local perturbative inflow for transverse orbi-instantons. The mixed rotation and tensor-background probe here has different field and geometric data.

## What could decide the physical question

A microscopic candidate must specify the allowed endpoint bundle and tensor state, including its mixed phase on a background it actually admits. It must supply the nonlinear gauged current and the supersymmetry transformations coupling the fixed plane to the wall and the defect. Finally it must match the finite defect work and wall instanton work with a common regulator in the presence of the other column. The nonzero hemisphere charge identifies exactly what the absorbed branch would have to remove. There is no conclusion yet about the sign of that conversion energy, the lifetime of a pair, or all other possible confined monopoles.

AI-generated research note. Internal audit only.
