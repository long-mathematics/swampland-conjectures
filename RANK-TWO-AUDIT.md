# Proof audit | Counting Rank-Two Attractors

**18 December 2026 · 8-page research draft · AI audit, pending independent review**

[Paper](papers/rank-two-attractors.pdf) · [TeX](papers/rank-two-attractors.tex) · [Checks](check_rank_two.py) · [Rank theorem](papers/hodge-rank.pdf) · [Catalog entry F17](README.md#f17)

[26 December bibliography revision](research/hexagon-bibliographies.md) · [Revised PDF, 7 pages](papers/rank-two-attractors-v2.pdf)

## Assessment

The paper answers the counting form of F17. In a polarized integral variation of odd weight $w$ with $h^{w,0}=1$, it counts rank-two points by the charge discriminant $d=|Q(e,f)|$. The bound is $O_\varepsilon(X^\varepsilon)$ in three settings:

- at points isolated in the rank-two locus, with no further hypothesis (Theorem 1);
- at every rank-two point outside positive-dimensional strict special subvarieties, if the monodromy has level at least three (Theorem 2);
- at every rank-two point of a curve with Zariski-dense symplectic monodromy (Corollary 3), including all fourteen hypergeometric families.

Finiteness itself is not proved. Corollary 9 reduces it to a polynomial lower bound for Galois orbits.

All geometric input comes from the [rank theorem](papers/hodge-rank.pdf), itself an unreviewed draft. The new mathematics is Lemma 5(b) and its use in Proposition 8. Rational translates of $e\wedge f$ stay decomposable, and a decomposable class of middle type whose plane is near the extreme plane must equal it. This moves the strict dimension inequality from isolation in the tensor locus to isolation in the rank-two locus. I found no gap under the stated hypotheses. The status is a research draft.

## Step-by-step checks

| Step | Finding |
|---|---|
| Lemma 5(a), the class $e\wedge f$ | $\bigwedge^2$ of the extreme plane is the single line $V^{w,0}\wedge V^{0,w}$ of type $(w,w)$. A saturated rank-two sublattice extends to a basis, so $e\wedge f$ is indivisible. $Q_2(e\wedge f,e\wedge f)=Q(e,f)^2$ is checked on 900 random integral pairs in ranks 4, 6 and 8. |
| Lemma 5(b), the type criterion | $L\wedge M\cong L\otimes M$ has types $(w+p,q)$ and $(p,w+q)$ with $0<p,q<w$, so it has no $(w,w)$ part. Its component $a_L\otimes b_M-b_L\otimes a_M$ vanishes with $a_L,b_L$ independent only if $a_M=b_M=0$. The condition $P_\mathbb C\cap M_s=0$ is open, which gives Lemma 6 uniformly near $(1,z)$. |
| Lemma 5(c), covolume | On the real extreme plane $C^2=-1$, so $\det C=1$. The Gram determinant of $Q(Cx,y)$ is then $Q(e,f)^2$. This is checked numerically for 500 random compatible complex structures. The central charges form a lattice of covolume $d/2$ under $\lvert Z\rvert^2=\tfrac12Q(C\gamma,\gamma)$. |
| Lemma 6, newness | A class that stays Hodge on an open set stays Hodge everywhere by analytic continuation. Upper semicontinuity of $\dim(P\cap F^w)$ and $\dim(P\cap F^1)$ with conjugation symmetry keeps the plane extreme, so $\mathcal R=S$. |
| Proposition 7, the counting engine | In the proof of Theorem 1 of the rank paper the counted inputs need only two properties: isolation in the Hodge locus of their own class, for the definable isolated-solution set, and $m<c$ on every branch, for Lemma 6 there. That proof states that it never uses definability of the counted set. Lemma 7 there gives polynomial height in $q(v)$, and $q(w_z)=d^2$. |
| Proposition 8, strict inequality | The rank paper's Proposition 5 argues in a representation-agnostic way: its Lemma 4 is the condition $Xv=0$ in exponential coordinates. Use $H\subset GL(V)$ acting on $\bigwedge^2V$ instead of its image in $GL(\bigwedge^2V)$. Rational points of the image need not lift through the isogeny, while $H(\mathbb Q)$ is dense in $H(\mathbb R)$ and keeps translates decomposable. The Lie algebra and grading are unchanged. The point $s\neq z$ produced by the finite incidence projection is rank two by Lemma 6. |
| Theorem 2 | (P1) uses CDK algebraicity and the special closure of a positive-dimensional component. That closure is strict because $w_z$ is new, so it is excluded by $z\notin E$. (P2) is the rank paper's Proposition 8. Its hypotheses are newness, own isolation, a generic Mumford–Tate group on each $Y$ through $z$, and (L3). The last hypothesis holds for $\mathrm{Sp}$ through the grade-$w$ endomorphism $y\mapsto Q(\omega,y)\omega$. |
| Corollary 3 | A curve has no positive-dimensional strict subvariety, so $E=\emptyset$. Irreducibility of $\mathrm{Sp}$ gives $\mathcal R\neq S$. [Brav–Thomas, p. 2](https://arxiv.org/abs/1210.0523v1) records Zariski density in $\mathrm{Sp}_4$ for all fourteen hypergeometric groups by the Beukers–Heckman criterion. Their table includes $(1/5,2/5,3/5,4/5)$ and $(1/3,1/3,2/3,2/3)$. |
| Proposition 4, symmetric cube | The Plücker ratios $p_{02}/p_{01}=\tau+\bar\tau$ and $p_{12}/p_{01}=3\tau\bar\tau$ show that rank two forces CM. The identities $a^2\omega^3=A+\tau B$, $Q_3(A,B)=3a^2D$, the Plücker vector and its content $a^2\gcd(3,D)$ are verified exactly on 19,432 primitive forms. An independent enumeration of the saturation confirms $d=3\lvert D\rvert/\gcd(3,D)$ on a subrange. The induced form is recomputed from $Q^{\otimes3}$ by symmetrization. Counts at $X=750,\dots,6000$ have ratio to $X^{3/2}$ within a factor 1.25. |
| Corollary 9 | This is the standard Pila–Zannier comparison. It needs conjugates inside the counted set with discriminant polynomially bounded, which is stated as a hypothesis. |

## What the paper does not claim

- **Finiteness.** Unconditional finiteness on curves with full symplectic monodromy remains open, as a special case of Hodge-theoretic Zilber–Pink for atypical points of period dimension zero. The conditional finiteness of [Paper I, Theorem 4.1](https://hexagonmath.org/2612.01933v1) is untouched.
- **Shortest charge.** Lemma 5(c) bounds the shortest charge by the discriminant but not conversely. A single rational charge gives no Hodge class in $\bigwedge^2V$. Counting by the entropy of the shortest charge, or counting pairs $(z,\gamma)$ by $Q(C\gamma,\gamma)$, needs control of long thin charge lattices and is left open.
- **Urbanik's theorem.** The remark after Theorem 2 notes that the stabilizer of $e\wedge f$ is $\mathrm{Sp}(U)\times\mathrm{Sp}(U^\perp)$. Equality with the generic group of the subdomain is not verified, and the proof does not use it.
- **Physics.** Charges are integral Betti classes. Microscopic states, stability walls and the physical normalization of the discriminant are not addressed.

## Reproduce

```sh
python3 check_rank_two.py
cd papers && for i in 1 2; do pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error rank-two-attractors.tex || exit 1; done
```
