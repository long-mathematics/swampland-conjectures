# F12 · BPS black-hole cone

27 December 2026 · Christopher D. Long · [PDF](../../papers/black-hole-cone.pdf) · [TeX](../../papers/black-hole-cone.tex) · [Program](verify_f12.py) · [Output](output.txt)

**Status.** Draft, not submitted. The argument, program and text were produced by Claude (Anthropic). No human has independently checked the proof. An [independent AI review](https://github.com/long-mathematics/swampland-conjectures/issues/36) found that an earlier version of Theorem 3(b) was false. The corrected version is below. No human has reviewed the proof.

## What is settled

[Alim, Heidenreich and Rudelius](https://arxiv.org/abs/2108.08309v1) argued on physical grounds that the image of the extended Kähler cone under D ↦ D² is the dual of the effective cone. [Gendler et al.](https://arxiv.org/abs/2212.10573v2), footnote 7, noted that a mathematical proof would be interesting.

- **Geometry (Theorem 1).** This is Theorem 1.8 of [Lehmann and Xiao](https://arxiv.org/abs/1607.05337), who prove it in all dimensions. The note gives a short proof for threefolds.
- **Regularity (Proposition 2).** The map is a C¹ diffeomorphism of the interiors. The moduli metric stays nondegenerate on flop walls.
- **Black holes (Theorem 3).** From every vacuum, a charge has a static spherical BPS flow that stays inside the moduli space and ends on a horizon of positive area if and only if it lies in the interior of the dual cone. Such a flow passes through finitely many Kähler cones. For charges outside the cone there are three cases: the scalars reach a wall where a divisor shrinks, or they are unbounded, or they do not move and only the metric degenerates (q a negative multiple of h).
- **Entropy (Corollary 4).** The entropy to the power 2/3 is strictly superadditive for charges that are not proportional.

## Limits

- The core theorem is not new. New, as far as we know, are its link to the physics question, the proof in terms of flops, Proposition 2 and the complete statement of Theorem 3.
- At walls with SU(2) enhancement a flow can continue on a Weyl reflection of the moduli space. The set of black-hole charges is then larger than the dual cone, as both physics papers found. The equality holds for flows that stay in the moduli space.
- Nothing is claimed about flows that meet a strongly coupled boundary, about rotating or non-spherical solutions with charge outside the cone, or about BPS particles (F13 and F14).

## Points to check first

1. **Surjectivity in Theorem 1.** The minimum over movable classes is also a minimum over all big classes, by the divisorial Zariski decomposition. This makes the derivative vanish in every direction.
2. **Nondegeneracy on flop walls (Proposition 2).** The restriction from the threefold to a surface that avoids the flopped curves must be injective on H². The proof uses the vanishing of H⁴ of an affine threefold.
3. **Birational input.** Kawamata, [alg-geom/9701006](https://arxiv.org/abs/alg-geom/9701006), Theorems 1.9, 2.3, 2.6 and Corollary 2.7.

## Checks

`verify_f12.py` uses published intersection numbers from the two physics papers. It is exact on the walls and uses double precision elsewhere. It solves the attractor equation for 7000 charges in two examples with two Kähler parameters, one of them with a flop. It also follows 1500 flows in an example with three. These checks illustrate the theorem and are not part of the proof.

Searches on alphaXiv, OpenAlex (42 works citing Gendler et al. and 20 citing Lehmann and Xiao) and the web on 27 December 2026 found no earlier link between the two. [Vafa, Wu and Xu](https://arxiv.org/abs/2606.09996) state the identification of the cones but do not show that every charge has an attractor. The searches were not exhaustive.
