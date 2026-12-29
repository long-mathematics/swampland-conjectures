# Obstructions to probe-string improvements of six-dimensional anomaly bounds

**29 December 2026 update.** The [local model with mixed attachments](research/l04/attachments.md), extending the [section case](research/l04/sections.md), has sharp maximum $T=193$, with a finite recurrence proof and the known extremal lattice. For mixed counts the [decomposition and neighbor test](research/l04/probe.md) gives a conditional $T\le1939$ with an [exact certificate](research/l04/cap.py). The [sharp ruled-surface bound](research/l04/README.md) gives $n\le2$ and an [explicit example](research/l04/example.md) at $T=22$.

**25 December 2026 update.** See the [ruled-surface constraints](research/vertical.md) and [discriminant bound](research/referee-l04.md) for a geometric restriction on this repeated family. These require assumptions beyond the numerical probe tests below.

**L04 · Partial.** Research note, 20 December 2026. AI-generated; internal arithmetic and proof checks, no independent specialist review. [Exact certificate](check_l04.py) · [Catalog](README.md#l04).

## Scope

Hamada–Loges [arXiv:2507.20949v1](https://arxiv.org/abs/2507.20949v1), §§3–4, report the non-Abelian tensor bound 3003 in their anomaly relaxation (including restrictions on lattice embeddings justified by lens-space tests). Kim–Vafa–Xu [arXiv:2411.19155v3](https://arxiv.org/abs/2411.19155v3), §§2–4, obtain 193 using extra assumptions about the BPS cone and completeness of SCFT/LST classification. We work with the former algebraic relaxation and the numerical anomaly-inflow constraints on candidate null strings; existence of an admissible lattice charge does not imply existence of a physical BPS string.

**Source audit.** The [multi-charged matter estimate](research/l04/matter.md) needs additional counting for two frozen clusters. The note shows how to account for their missing columns on isolated chains. The explicit examples below do not require a universal upper bound.

## 1. An explicit extremal block

Use signature (1,T) with gravitational vector b0=(3;1^T). Set the six spatial gauge rows in order E8,F4,G2,SU2,G2,SU2 to

    B =
      2  1  1  1  1  1  1  1  1  0  0
     -1  1  1  0  0  0  0  0  0  1  1
      0 -1  0  1  0  0  0  0  0  1  0
      0  0  0 -1  1  0  0  0  0  0  0
      0  0 -1  0  0  1  0  0  0  0  1
      0  0  0  0  0 -1  1  0  0  0  0

The Euclidean row Gram is diag(12,5, [[3,-1],[-1,2]], [[3,-1],[-1,2]]); the Lorentzian gauge Gram is its negative. The row sums are (10,3,1,0,1,0). These are precisely the non-Higgsable cluster anomaly data used in Hamada–Loges (table 2 and equation 14; note the SU(3) typo in equations 74–75 of v1, compared with the abstract and (32) type). Each G2 x SU2 cluster has charged hyper dimension 8, so V=334 and H_ch=16 per block; Δ=-318. With n orthogonal blocks T=11n and H_neutral=273-n. The bound is saturated at n=273. The gravitational vector is characteristic. Positivity of all gauge kinetic pairings is witnessed by a future timelike J proportional to (A; -B^t 1, ..., -B^t 1) for sufficiently large A: BB^t 1=(12,5,2,1,2,1). Also J·b0>0. This is an embedding of the anomaly data, not certification of every global anomaly or of physical consistency.

A candidate H-string f=(m;x) has m>0, f²=0, b0·f=2 and levels k_i=f·b_i>=0. These mean ||x||²=m², sum x=3m-2, and blockwise Bx<=0. Its c_L=20, c_R=6, k_l=0. A necessary worldsheet bound *if it is a BPS string of the appropriate kind* is sum k_i dim(G_i)/(k_i+h_i^vee)<=20.

## 2. Sharp neutral-probe threshold

Let
    u=(-2,-1,-1,-1,-1,-1,-1,5,5,0,0),
    v=(-1,0,-1,0,0,-1,-1,2,3,0,0),
    z=(0,0,0,0,0,0,0,1,-1,0,0).
These are in ker B; their (sum,norm²) are (2,60), (1,17), (0,2), and u+z has (2,62). Take 126 u, 5 (u+z), 3 v and zero blocks as needed. The resulting x has sum 265, norm² 7921, so f=(89;x) is primitive, future null, has b0·f=2 and all levels zero. It exists for n>=134.

**Theorem.** For this particular repeated-block embedding, a gauge-neutral primitive candidate H-string exists iff n>=134.

Proof of necessity. The projection of the all-ones vector onto ker B is u/30: Bu=0 and 1-u/30 belongs to the row span (its coefficients in the row basis are (5/6,3/5,2/5,1/5,2/5,1/5)). For integral y in ker B with s=sum y the real minimizer of ||y||² is su/2. Its squared norm is 15s². If s is odd, eight coordinates are half-integral; any integral y costs at least another 2 by orthogonality. The bounds are attained by (s/2)u for even s, ((s-1)/2)u+v for odd s, including negative s, because v-u/2 has norm² 2 and is perpendicular to u. Thus M(s)=15s²+2(s mod 2).

If n<=133 and f=(m;x) is neutral, write s_i for its block sums. For 1<=m<=50, M(s)>=17|s| gives m²>=17(3m-2), impossible (m²-51m+34 is negative at both endpoints and convex). For 51<=m<=89, the integer supporting line M(s)>=43s-26 gives m²>=129m-3544, likewise impossible by endpoint convexity. For m>=90, Cauchy–Schwarz gives n>=15(3-2/m)²>133. The explicit construction proves sufficiency. QED.

## 3. Individual gauge-factor coverage is also insufficient

Let e_i denote standard coordinate vectors (indices start at 1). The six w_j below have B w_j=-e_j in gauge-row coordinates:

    -e8
    e1-e8-e9
    -e1+e8+e9-e10
    -e5+e8
    -e1+e8+e9-e11
    -e7+e8

Write k=-sum w_j (0 or 1) and r=(8100-8040-17k-||w_j||²)/2. Use r blocks u+z, 134-r blocks u, k blocks v, one block w_j and pad with zeros. The resulting x has sum 268 and squared norm 8100; f=(90;x) is primitive and future null, with the sole level 1 at the selected gauge factor. Any block can be placed at the relevant position by permutation. Each candidate satisfies the numerical budget: E8=8, F4=26/5, G2=14/5, SU2=1. In particular the extremizer satisfies even the existential requirement that each factor separately be intersected by an admissible H-string candidate.

These facts do not establish that the strings are BPS. They show that imposing only these existential *numerical* conditions on the anomaly optimization yields no improvement of 3003.

## 4. An obstructing candidate

Put w=-e8. Use 127 blocks u, 5 u+z, one v, three u+w, and zero padding. Since u+w has sum 1, norm² 51 and level 1 on E8 only, x has sum 268, norm² 8100. The primitive candidate f=(90;x) has three level-one E8 factors. Its current algebra would require c_L>=24>20 if it were a BPS string with the stated worldsheet constraints. The construction works for n>=136. Therefore the explicit stronger hypothesis that this charge must be realized as such a BPS string excludes this entire range in this embedding, yielding n<=135 and T<=1485 **only for this repeated-block family, conditional on realization**. It is not a universal bound. More generally the hypothesis that every numerically admissible primitive null charge is such a string would imply the same exclusion; that hypothesis is not established and should not be conflated with completeness of the charge lattice.

## 5. Remaining work

The central obstacle is global BPS-cone information: forcing realization of an obstructing charge or deriving LST completion constraints on the level-zero sectors. The 193 bound does not follow from numerical null probes alone. No new physical compactification is asserted. The precise neutral threshold concerns the displayed embedding, not every lattice realization of the anomaly Gram. Exact integers and fractions in the companion script reproduce the certificates and check the supporting-line inequalities; the proof supplies the infinite-range argument. Targeted priority screening found no matching explicit probes or threshold, but originality is not exhaustively established.
