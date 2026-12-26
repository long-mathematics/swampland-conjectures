# W17: uniform spectral bounds in Abelian heterotic orbifolds

Research note, 21 December 2026. AI-generated; internal mathematical/computational checks, not independent expert review. [Original Z3 note (corrected)](W17-HETEROTIC.md) · [Two-vacuum magnetic reduction](W17-MAGNETIC.md) · [Exact checks](check_w17_extensions.py).

**Paper I update:** [Sublattice Weak Gravity Bounds in Abelian Heterotic Orbifolds](papers/heterotic-sublattice-v2.pdf) ([Hexagon 2612.05687](https://hexagonmath.org/2612.05687), [revision record](research/hexagon-bibliographies.md)) extends the strict primitive-sector construction to all nine cyclic types, including small charges. See the [audit](W17-PAPER-AUDIT.md) and [remaining physical questions](W17-PHYSICAL-NEXT.md).

**Scope.** This note proves perturbative one-string mass inequalities, not the existence of confined monopoles. The comparison with physical black-hole extremality is conditional on the inherited tree-level Heidenreich–Reece–Rudelius (HRR) criterion [1606.08437, §3.2](https://arxiv.org/abs/1606.08437). We work with conventional symmetric geometric orbifolds with commuting gauge shifts, compatible discrete Wilson lines and no additional projection beyond the conventional GSO and space-group projections. The preserved gauge directions are the full rank-16 perturbative Cartan; the common fixed space in the toroidal internal directions is zero. Moduli are compatible toroidal orbifold metric and B-field moduli, not blow-ups or arbitrary deformations. Gauge enhancement, anomalous U(1) masses, Higgsing, loop corrections, infrared running, and possible scalar tadpoles must be dealt with before making a physical WGC assertion.

## 1. Narain duality and compensation

Let Lambda be the even unimodular E8 x E8 or D16+ gauge lattice, W_a the Wilson lines, M = Lambda + sum_a Z W_a the projected parent Narain lattice, and L = M^vee = {P in Lambda : P.W_a integral for every a}. This identity is Euclidean duality on the invariant gauge directions; on the full Narain lattice use its Lorentzian pairing. With winding zero the internal momentum is n_a - P.W_a, so L is exactly the sublattice admitting zero internal momentum and winding. This statement does not identify M with a physically realized magnetic lattice.

Let H be the finite Abelian geometric point group, with coordinate characters chi_i in its character group X = Hom(H,U(1)). For a state at P in L, denote its residual gauge-phase character by phi(P). Define S = {0, +/-chi_1, +/-chi_2, +/-chi_3} and d(x) the least k with x in kS (0S = {0}). The action of H is faithful, so S generates X. At fixed nonzero P, h = P^2/2 is a positive integer.

**Compensation theorem.** If d(phi(P)) <= h, a physical untwisted state has alpha' m^2/4 = h-1. If d(phi(P)) <= h+2, a physical untwisted state has alpha' m^2/4 <= h.

Proof. In light-cone conventions the untwisted mass condition at zero internal momentum and winding, with a GSO-allowed NS vector weight r of norm one, is
$$
\frac{\alpha'm^2}{4}=h+N_L-1=N_R.
$$
With N_L=0, N_R=h-1. One transverse vector polarization supplies any character in S, and each right-moving internal bosonic level-one oscillator supplies any nonzero character in S; use noncompact transverse bosonic oscillators for zero characters and repeat modes as needed. The sign convention of a character is immaterial because S=-S. A sum of h characters can therefore cancel the gauge phase simultaneously for all generators. In the second construction set N_L=1, N_R=h: the left oscillator adds one more character and the right adds h+1, for h+2 in total. The second construction has mass exactly h in these units and does not establish strict superextremality. Untwisted toroidal translations are already accounted for by the Narain momentum quantization; shifts in affine generators act trivially on zero physical internal momentum apart from the residual gauge character. Transverse bosonic excitations preserve the right-moving GSO class. This proves the claims, including h=1; P=0 is not a charged WGC site.

## 2. All seventeen Abelian point-group types

The twist vectors are from [Fischer–Ratz–Torrado–Vaudrevange, 1209.3906](https://arxiv.org/abs/1209.3906) and [Olguin-Trejo–Perez-Martinez–Ramos-Sanchez, 1808.06622, Table I](https://arxiv.org/abs/1808.06622). The character diameter D = max d is computed by integer sumsets in the accompanying check. Oscillator compensation guarantees the strict bound for P^2 >= 2D and the non-strict bound for P^2 >= 2 max(1,D-2).

| Point group | D | Strict bound for P^2 at least | All nonzero L sites weakly bounded by oscillators? |
| --- | ---: | ---: | --- |
| Z3 | 1 | 2 | yes |
| Z4 | 1 | 2 | yes |
| Z6-I | 2 | 4 | yes |
| Z6-II | 1 | 2 | yes |
| Z7 | 1 | 2 | yes |
| Z8-I | 2 | 4 | yes |
| Z8-II | 2 | 4 | yes |
| Z12-I | 2 | 4 | yes |
| Z12-II | 3 | 6 | yes |
| Z2 x Z2 | 1 | 2 | yes |
| Z2 x Z4 | 2 | 4 | yes |
| Z2 x Z6-I | 3 | 6 | yes |
| Z2 x Z6-II | 2 | 4 | yes |
| Z3 x Z3 | 2 | 4 | yes |
| Z3 x Z6 | 3 | 6 | yes |
| Z4 x Z4 | 2 | 4 | yes |
| Z6 x Z6 | 4 | 8 | except possibly roots |

For D=1 the vector weight alone suffices, including roots, which are massless. In particular Z4, Z6-II, Z7 and Z2 x Z2 extend the original Z3 theorem without any cost in strictness. The table is a sufficient bound, not a classification of all lightest states. It does not assert strictness at the remaining small-charge sites.

## 3. The exceptional Z6 x Z6 geometry

In additive coordinates mod 6 the characters are 0, +/- (1,0), +/- (0,1), +/- (1,1). The sumsets have cardinalities 7,19,34,36; the two classes missing from 3S are (2,4),(4,2). They genuinely occur in modular-invariant gauge embeddings: in E8 x E8 set a=(1,-1,0,0,0,0,0,0), b=(3,1,1,1,0,0,0,0), c=(1,0,0,0,3,1,1,0) and V1=(a,b)/6, V2=(-a,c)/6. The Gram matrix of the shift numerators has diagonal 14 and off-diagonal 1, whereas the twist numerators have diagonal 2 and off-diagonal 1. For every element (k,j) of order o, o[(k V1+j V2)^2-(k v1+j v2)^2] = o(k^2+j^2)/3 is even integral (checked exactly for all elements); the mixed shift congruence is zero. The root (a,0) has phase (2,4). This is an obstruction to the oscillator-only construction, not a W17 counterexample.

There is a momentum-winding remedy. The classification has a single lattice and affine class for this point group: the product of three hexagonal planes with pure rotational generators (1209.3906, Tables 1, C.1; A2^3 is a representative). The distinct coordinate characters force the metric and B-field to be block diagonal. Each plane has a 60-degree rotation R, so det(1-R)=1: the Wilson-line homomorphism of its translation lattice into the gauge torus is invariant under R and hence trivial modulo Lambda. We choose representatives with W=0.

**Two-torus lemma.** For any hexagonal two-torus metric and B-field there is a nonzero Narain momentum-winding vector with p_L^2=p_R^2 <= 2/3. In dimensionless units take G=t[[1,1/2],[1/2,1]] and T=B_12+i sqrt(det G). Choose a shortest dual integer covector u (e.g. (1,0)), n=d u, w=c J u where J is integral 90-degree rotation, and coprime integers c,d. Then n.w=0 and the standard p_L,R=(1/sqrt(2)) e^{-T}(n-Bw +/- Gw), e^T e=G, gives
$$
p_L^2=p_R^2=\frac{|cT+d|^2}{\sqrt3\,\mathrm{Im}\,T}
$$
(up to changing the sign of c). Choose a modular transformation whose bottom row is (c,d) taking T into the SL2(Z) fundamental domain. Its imaginary part is >= sqrt(3)/2, giving the claim. This uses the elementary reduction of T, not a physical duality action on the orbifold.

Choose these nonzero vectors independently in the first two planes (the generator characters restricted to these planes detect both generators). Their combined orbit has trivial stabilizer, so the orbit space is a regular representation even with consistent phase conventions. Project onto an invariant linear combination after multiplying by the gauge-phase character and a right-moving noncompact polarization. Level matching with N_L=0 and N_R=h-1 holds since p_L^2=p_R^2, and
$$
\frac{\alpha'm^2}{4}\le h-1+\frac{4/3}{2}=h-\frac13.
$$
The result covers roots and all higher charges. No winding charge is added to the conserved gauge momentum because the Wilson lines are trivial.

**Combined spectral theorem.** In the conventional class and under the geometry hypotheses above, all seventeen point-group types admit the weak tree-level mass bound at every nonzero L site for all compatible toroidal moduli; at least six types admit the strict bound everywhere (the five D=1 types and Z6 x Z6). All types have the strict bound at P^2 >= 6 by the combined constructions. Extra enhancement points and projections of the physical charge space require a separate HRR analysis.

## 4. Scope and priority

The broad perturbative sublattice WGC is already established by HRR; the narrower contribution is uniform population of this specified invariant Narain lattice, including small charges, by a character-distance test, the exact diameter table, and the exceptional hexagonal estimate. The monopole interpretation is not implied by any spectral inequality. See [W17-MAGNETIC.md](W17-MAGNETIC.md) for a stronger electric lattice and a conditional two-vacuum magnetic reduction for prime cyclic groups. Preliminary searches of HRR, [2502.14951](https://arxiv.org/abs/2502.14951), [2603.04494](https://arxiv.org/abs/2603.04494), and the orbifold classification found no equivalent combined assertion; this is not an exhaustive priority claim.
