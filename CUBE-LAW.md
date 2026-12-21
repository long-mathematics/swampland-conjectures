# The general cube law for CM rank-two attractors

Research note, 20 December 2026. AI-generated; internal audit only, no independent human review. Companion to [Integral charge descent](papers/charge-descent.pdf) (Hexagon 2612.04662, F18) and [Paper II](https://github.com/long-mathematics/moore-attractor-conjectures/tree/5f2dc75bfe1fbcf82c12adc9d2790f51b294df89), Theorem 4.1.

**Summary.** The §Remarks paragraph "The cube in general" of the charge-descent paper predicted that every CM rank-two attractor satisfying the hypotheses of its Proposition 4 obeys the cube law of Paper II. We prove the cube law under one extra hypothesis (AT). (AT) says the rank-two motive is of abelian type: the Hodge isomorphism with the cube of a CM elliptic curve is absolute Hodge. (AT) holds unconditionally in the product and quotient cases, holds for Fermat-dominated examples, and follows from the Hodge conjecture or the absolute Hodge conjecture. We also show that (AT) is exactly what the proof needs: the hypotheses of Proposition 4 alone do not visibly control the class, so the original remark overstated what Deligne's theorem gives. Three consequences follow:

1. A Galois-orbit lower bound $[k(z):k]\ge|\mathrm{Pic}(\mathcal O)^3|/[k_0:\mathbb Q]$ at CM rank-two points. This generalizes Schütt's exponent theorem for weight-four CM newforms.
2. On families of level at least three, $|D_{\mathcal O}|\ll_\varepsilon d^\varepsilon$ at CM rank-two points outside special subvarieties, under the absolute Hodge hypotheses. As a result, **counting by the shortest charge is controlled by counting by discriminant at those points**, which was listed as open in F17 and in the charge-descent remarks.
3. A sharpened CM test for the graviphoton problem (G21).

## 1. Setup and normalization

Let $X$ be a smooth projective complex threefold with $h^{3,0}=1$. Write $H=H^3(X,\mathbb Z)_{\rm tf}$ with cup-product form $Q$, $P=(H^{3,0}\oplus H^{0,3})\cap H_{\mathbb Q}$, and $\Gamma=H\cap P_{\mathbb C}$, of rank two. Assume $\mathrm{End}_{\rm Hdg}(P)=K$ is imaginary quadratic, and fix an embedding $\iota:K\hookrightarrow\mathbb C$.

*Normalized action.* $K$ acts on the line $H^{3,0}$ through one of its two embeddings. Composing with the nontrivial automorphism of $K$ if necessary, we let $K$ act so that $H^{3,0}$ is the $\iota$-eigenline. This makes the action canonical. Then $P_{\mathbb C}=P_\iota\oplus P_{\bar\iota}$ with $P_\iota=H^{3,0}$, and $\Gamma$ is a proper module over its multiplier order $\mathcal O\subset K$. Since $\Gamma\otimes\mathbb Q\cong K$, the isomorphism class
$$[\Gamma]\in\mathrm{Pic}(\mathcal O)$$
is an invariant of $X$. It coincides with the class $[\mathfrak a]$ of charge-descent Proposition 4, with $\Omega$ taken in the $\iota$-eigenline. Extending each $\alpha\in K$ by zero on $P^\perp$ gives Hodge classes on $X\times X$.

*Artin classes.* For $\sigma\in\mathrm{Aut}(\mathbb C/\iota K)$ choose a finite idèle $t\in\mathbb A_{K,f}^\times$ with $\mathrm{art}_K(t)=\sigma|_{K^{\rm ab}}$, in the convention of Paper II (Milne, *Complex Multiplication*, §§9–10). Put $c(\sigma)=[t\widehat{\mathcal O}\cap K]\in\mathrm{Pic}(\mathcal O)$. This is the image of $\sigma$ under $\mathrm{Gal}(K^{\rm ab}/K)\to\mathrm{Gal}(H_{\mathcal O}/K)\cong\mathrm{Pic}(\mathcal O)$, where $H_{\mathcal O}$ is the ring class field. Two choices of $t$ differ by a principal factor (Paper II §5, via Milne Prop. 9.9), so $c(\sigma)$ is well defined. It is the class by which $\sigma$ multiplies elliptic *homology* period lattices.

*Hypotheses.*
- **(H)** (as in charge-descent Prop. 4). The projector $\pi_P$ and the normalized $K$-action on $P$ are absolute Hodge.
- **(AT)** (abelian type). Let $F$ be an elliptic curve over $\overline{\mathbb Q}$ with CM by an order of $K$, and let $N\subset H^3(F^3,\mathbb Q)$ be the rational subspace on which the three factor actions of $K$ on $H^1(F)^{\otimes3}$ agree, normalized through $\iota$ on $H^{1,0}$. The $K$-linear Hodge maps $N\to P$ are absolute Hodge classes on $F^3\times X$.

$N$ is defined by rational linear equations and $N_{\mathbb C}=(H^{1,0})^{\otimes3}\oplus(H^{0,1})^{\otimes3}$. So $N$ is a rank-one $K$-Hodge structure of type $(3,0)+(0,3)$. Its projector is a rational polynomial in algebraic endomorphisms of $F^3$, exactly as in charge-descent §6, so it is algebraic. Two such curves are isogenous over $\overline{\mathbb Q}$, so (AT) does not depend on $F$.

**Lemma 1.** Every $K$-linear $\mathbb Q$-map $\varphi:N\to P$ is a morphism of Hodge structures, and $\mathrm{Hom}_K(N,P)\cong K$.

*Proof.* $\varphi_{\mathbb C}$ preserves the $\iota$- and $\bar\iota$-eigenspaces, which are $N^{3,0},P^{3,0}$ and $N^{0,3},P^{0,3}$. Both sides are one-dimensional over $K$. ∎

So (AT) is a condition on a single $K$-line of Hodge classes. It holds:
- under the absolute Hodge conjecture for $F^3\times X$, in particular under the Hodge conjecture;
- whenever $P$ is identified with a summand of the cohomology of an abelian variety $A$ by an absolute Hodge class, because Hodge classes on $F^3\times A$ are absolute Hodge (Deligne, DMOS I, Thm. 2.11);
- in particular for products $S\times E$ with $S$ singular K3 and their free quotients. There Shioda–Inose gives an algebraic correspondence to $F_1\times F_2\times E$ (charge-descent §6, Paper II §5). It also holds for rank-two pieces cut out algebraically from Fermat-type varieties, whose Hodge classes are absolute Hodge (DMOS I, §7).

## 2. The theorem

**Theorem 2 (cube law).** Assume $X$ is defined over $\overline{\mathbb Q}$, is rank two with CM by $K$, and satisfies (H) and (AT). Then for every $\sigma\in\mathrm{Aut}(\mathbb C/\iota K)$, $X^\sigma$ is rank two with CM by the same order $\mathcal O$, the same $d$, and
$$[\Gamma(X^\sigma)]=c(\sigma)^{-3}\,[\Gamma(X)]\quad\text{in }\mathrm{Pic}(\mathcal O).$$
Equivalently, the class of the period lattice $\{\ell(\Omega):\ell\in\Gamma^*\}$ is multiplied by $c(\sigma)^3$. This is the convention of Paper II, Theorem 4.1, where $\Gamma\cong P^{-1}$. If $\sigma$ acts on $K$ by complex conjugation, the classes are inverted as well (charge-descent Prop. 4).

More precisely, there is a $K$-linear isomorphism $\beta:P_{\mathbb Q}\to P(X^\sigma)_{\mathbb Q}$ with
$$\tau_\sigma=\beta\circ t^{-3}\quad\text{on }P\otimes\mathbb A_f,$$
where $\tau_\sigma$ is integral étale transport. In other words, the idèlic discrepancy is $t^{-3}$ modulo $K^\times$, not just its class.

### Proof

*Step 1: the discrepancy idèle.* By charge-descent Theorem 1 and Proposition 4, (H) implies three things. $X^\sigma$ is rank two. Étale transport $\tau_\sigma:P\otimes\mathbb A_f\to P'\otimes\mathbb A_f$ carries $\Gamma\otimes\widehat{\mathbb Z}$ onto $\Gamma'\otimes\widehat{\mathbb Z}$, where $P'=P(X^\sigma)$ and $\Gamma'=\Gamma(X^\sigma)$. And the transported $K$-action $\tau_\sigma\alpha\tau_\sigma^{-1}$ is a rational Hodge action on $P'$. By the de Rham part of the same argument, $\sigma_{\rm dR}$ carries $H^{3,0}(X)$ onto $H^{3,0}(X^\sigma)$ and $\sigma$ fixes $\iota(K)$, so the transported action is again normalized through $\iota$. So $\tau_\sigma$ is $K\otimes\mathbb A_f$-linear for normalized actions on both sides. For any $K$-linear $\mathbb Q$-isomorphism $\beta:P_{\mathbb Q}\to P'_{\mathbb Q}$, the composite
$$e_P(\sigma):=\beta^{-1}\tau_\sigma\in\mathrm{Aut}_{K\otimes\mathbb A_f}(P\otimes\mathbb A_f)=\mathbb A_{K,f}^\times$$
is well defined modulo $K^\times$. Because $\Gamma'$ is the lattice whose completions are $\tau_\sigma(\Gamma\otimes\widehat{\mathbb Z})$, we get $\Gamma'=\beta(e_P(\sigma)\Gamma)$ as $\mathcal O$-modules. Hence
$$[\Gamma']=[e_P(\sigma)]\,[\Gamma].$$
The same construction applies to $N$ with $e_N(\sigma)$, since its projector and $K$-action are algebraic.

*Step 2: the elliptic computation, $e_N(\sigma)\equiv t^{-3}$.* Write $F=\mathbb C/\Lambda$ with $\Lambda\subset K$. By the main theorem of complex multiplication, in the form used in Paper II §5.1 (Milne, Thms. 9.10, 9.17, including nonmaximal orders and the prime 2), transport on $H_1(F,\widehat{\mathbb Z})=\widehat\Lambda$ is multiplication by $t$ in a $K$-linear rational coordinate system. Identify $H^1(F,\mathbb Z)=\mathrm{Hom}(\Lambda,\mathbb Z)$ with the trace dual $\Lambda^\vee$ via $u\mapsto\mathrm{Tr}_{K/\mathbb Q}(u\,\cdot)$. Then pullback by $\alpha\in\mathcal O$ is multiplication by $\alpha$. This action is normalized, because $dz$ is the functional $\lambda\mapsto\iota(\lambda)$, so $\alpha^*dz=\iota(\alpha)dz$. Forward cohomological transport $\ell\mapsto\ell\circ g^{-1}$ sends $\mathrm{Tr}(u\,\cdot)$ to $\mathrm{Tr}(t^{-1}u\,\cdot)$. So $e_{H^1(F)}(\sigma)\equiv t^{-1}$, which is dual to the homology statement exactly as in Paper II §5.1. Transport is compatible with Künneth. The map $N\hookrightarrow H^1(F)^{\otimes_{\mathbb Q}3}\to H^1(F)^{\otimes_K3}$ is a nonzero $K$-linear map between one-dimensional $K$-spaces, hence an isomorphism. On the target transport acts by $t^{-1}\cdot t^{-1}\cdot t^{-1}$. Therefore $e_N(\sigma)\equiv t^{-3}\pmod{K^\times}$.

*Step 3: transfer by the abelian-type class.* Let $0\ne\varphi\in\mathrm{Hom}_K(N,P)$, an isomorphism by Lemma 1. By (AT) it is absolute Hodge. Its étale transport $\varphi^\sigma=\tau^P_\sigma\varphi(\tau^N_\sigma)^{-1}$ is therefore the realization of a rational class $N^\sigma_{\mathbb Q}\to P'_{\mathbb Q}$. That class is $K$-linear for the transported normalized actions, since it intertwines the transported actions. Now
$$\tau^P_\sigma=\varphi^\sigma\,\tau^N_\sigma\,\varphi^{-1}=\varphi^\sigma\beta_N\,e_N(\sigma)\,\varphi^{-1}=(\varphi^\sigma\beta_N\varphi^{-1})\circ e_N(\sigma),$$
using that $e_N(\sigma)\in\mathbb A_{K,f}^\times$ commutes with the $K$-linear $\varphi$. Here $\beta:=\varphi^\sigma\beta_N\varphi^{-1}$ is a rational $K$-linear isomorphism $P_{\mathbb Q}\to P'_{\mathbb Q}$. Hence $e_P(\sigma)\equiv e_N(\sigma)\equiv t^{-3}\pmod{K^\times}$, and Step 1 gives $[\Gamma']=c(\sigma)^{-3}[\Gamma]$. The order and $d$ are unchanged by charge-descent Prop. 4 and Thm. 1. ∎

**Remark 3 (why (AT) is needed, and a correction).** Without (AT), Steps 1–2 still produce a continuous homomorphism $\varepsilon=e_P\,t^{3}:\mathrm{Aut}(\mathbb C/\iota K)\to\mathbb A_{K,f}^\times/K^\times$. The same computation as Step 3, run backwards, shows two things. Triviality of $\varepsilon$ modulo $K^\times$ is exactly the statement that the étale transports of $\varphi$ are rational. The cube law is the weaker statement that $\varepsilon$ is trivial in $\mathrm{Pic}(\mathcal O)$. The hypotheses (H) of Proposition 4 make $P$ an absolute Hodge CM motive. But Deligne's main theorem of CM (DMOS IV) applies to the Tannakian category *generated by CM abelian varieties and Artin motives*. Whether every absolute Hodge motive with CM Hodge realization lies in that category is itself an absolute-Hodge-type question, which (AT) addresses. So the sentence in charge-descent §Remarks, that Deligne's extension "should give the same cube law for every CM rank-two attractor satisfying the hypotheses of Proposition 4," should be amended to require (AT), or (H) together with the absolute Hodge conjecture for $X\times F^3$. Galois representations over a field of definition do not close the gap. They determine $\varepsilon$ only on $\mathrm{Gal}(\overline{\mathbb Q}/k)$, where $X^\sigma=X$, and the class is then trivially invariant. The content of the cube law lies in comparing $X$ with its distinct conjugates.

## 3. Consistency checks

- **Products and quotients.** For $S\times E$ and its free quotients, (AT) holds (§1). Theorem 2 reduces to Paper II, Theorem 4.1, which was verified there exactly, including the conductor bookkeeping at 2.
- **Paper II table.** At $D=-23$, $\mathrm{Pic}=C_3$, so $c^3=1$ and the charge class is fixed. This matches "Both factors: 23 → 23", while changing the elliptic factor alone gives 92. At $D=-20$ ($C_2$) and $D=-47$ ($C_5$), $c\mapsto c^3$ is a bijection, so the class moves whenever $c\ne1$. This matches 20 → 80 and 47 → 423.
- **Schütt's exponent theorem.** Suppose $X$ is defined over $\mathbb Q$ and satisfies (H) and (AT). Then $X^\sigma=X$ for all $\sigma$, so Theorem 2 forces $c^3=1$ on all of $\mathrm{Pic}(\mathcal O)$. Hence the exponent of $\mathrm{Pic}(\mathcal O)$, and so of $\mathrm{Cl}(K)$, divides 3. For rigid CM Calabi–Yau threefolds over $\mathbb Q$, the weight-4 CM newform has rational coefficients. Schütt (Ramanujan J. 2009) proved that such forms correspond to $K$ with class-group exponent dividing $k-1=3$. Theorem 2 recovers the geometric side of this independently and extends it to arbitrary fields of definition (Corollary 4).

## 4. Consequences

**Corollary 4 (field of moduli).** Under the hypotheses of Theorem 2, let $k\supseteq K$ be a field of definition of $X$. Then $k\supseteq H_{\mathcal O}^{(3)}$, the subfield of the ring class field fixed by the kernel of $c\mapsto c^3$. Equivalently, the conjugates of $X$ over $K$ realize the full coset $[\Gamma]\,\mathrm{Pic}(\mathcal O)^3$, so
$$[k:K]\ge|\mathrm{Pic}(\mathcal O)^3|=h(\mathcal O)/|\mathrm{Pic}(\mathcal O)[3]|.$$

*Proof.* For $\sigma\in\mathrm{Gal}(\overline{\mathbb Q}/k)$ we have $X^\sigma\cong X$, so $c(\sigma)^3=1$. As $\sigma$ ranges over $\mathrm{Gal}(\overline{\mathbb Q}/K)$, $c(\sigma)$ ranges over all of $\mathrm{Pic}(\mathcal O)$. ∎

**Corollary 5 (discriminant of the order, and shortest charges).** Let $\mathcal X\to S$, $k_0$, (L3), $\mathcal R$ and $E$ be as in charge-descent Corollary 5. Let $z\in\mathcal R\setminus E$ be a CM rank-two point with order $\mathcal O_z$, and assume every Hodge class on $X_z^n\times A$ is absolute Hodge for all $n$ and all abelian varieties $A$ over $\overline{\mathbb Q}$ (true under the Hodge conjecture). Then
$$|\mathrm{Pic}(\mathcal O_z)^3|\le[k_0:\mathbb Q]\cdot\#\{s\in\mathcal R\setminus E:d(s)=d(z)\}\ll_{V,\varepsilon}d(z)^\varepsilon,$$
and hence, ineffectively,
$$|D_{\mathcal O_z}|\ll_{V,\varepsilon}d(z)^{\varepsilon},\qquad d(z)\ll_{V,\varepsilon}S_{\min}(z)^{1+\varepsilon}.$$
Consequently, the number of such CM points with shortest-charge entropy $S_{\min}\le Y$ is $O_{V,\varepsilon}(Y^\varepsilon)$.

*Proof.*
1. Put $k_1=k_0K$. For $\sigma\in\mathrm{Gal}(\overline{\mathbb Q}/k_1)$, charge-descent Cor. 5(1) gives $\sigma z\in\mathcal R\setminus E$, $X_{\sigma z}=X_z^\sigma$ and $d(\sigma z)=d(z)$. Theorem 2 gives $[\Gamma(X_{\sigma z})]=c(\sigma)^{-3}[\Gamma(X_z)]$. The class is intrinsic to the fibre, so conjugates with different classes are different points.
2. The image $U$ of $\mathrm{Gal}(\overline{\mathbb Q}/k_1)$ in $\mathrm{Pic}(\mathcal O_z)$ has index $[H_{\mathcal O}\cap k_1:K]\le[k_0:\mathbb Q]$. The cube map is a surjective homomorphism onto $\mathrm{Pic}^3$, so $|U^3|\ge|\mathrm{Pic}^3|/[k_0:\mathbb Q]$. Combined with RT2 Theorem 2, this gives the first display.
3. For the second display, write $\mathcal O=\mathbb Z+f\mathcal O_K$. Siegel and the class-number formula for orders give $h(\mathcal O)\gg_\varepsilon|D_{\mathcal O}|^{1/2-\varepsilon}$. For 3-torsion, the exact sequence $1\to W\to\mathrm{Pic}(\mathcal O)\to\mathrm{Cl}(K)\to1$ (Cox, Thm. 7.24) has $W$ a quotient of $(\mathcal O_K/f)^\times$, whose 3-rank is at most $2\omega(f)+2$. With Ellenberg–Venkatesh (IMRN 2007, Prop. 2), $|\mathrm{Cl}(K)[3]|\ll_\varepsilon|D_K|^{1/3+\varepsilon}$, this gives $|\mathrm{Pic}(\mathcal O)[3]|\ll_\varepsilon|D_{\mathcal O}|^{1/3+\varepsilon}$. Hence $|\mathrm{Pic}(\mathcal O)^3|\gg_\varepsilon|D_{\mathcal O}|^{1/6-\varepsilon}$, and $|D_{\mathcal O}|\ll d^{\varepsilon}$.
4. Finally, charge-descent Prop. 4 gives $S_{\min}=\pi d\,a/\sqrt{|D_{\mathcal O}|}\ge\pi d/\sqrt{|D_{\mathcal O}|}$, so $d\le S_{\min}\sqrt{|D_{\mathcal O}|}/\pi\ll S_{\min}d^{\varepsilon}$. The count follows from RT2 Theorem 2. ∎

This answers, at CM points and under the stated hypotheses, the "Shortest charges" paragraph of charge-descent §Remarks. That paragraph said a polynomial bound for $|D_{\mathcal O}|$ in terms of $S_{\min}$ was an André–Oort-type height statement beyond the method of RT2. The bound comes instead from Galois orbits (Theorem 2) plus the RT2 count at fixed $d$, with Siegel's theorem supplying the only ineffectivity. It does not give finiteness. For that, Cor. 5(3) of charge-descent still needs $[k(z):k]\ge d^\delta$, while we only get $[k(z):k]\gg|D_{\mathcal O}|^{1/6-\varepsilon}$. Non-CM rank-two points are untouched.

**Corollary 6 (graviphoton CM test, G21).** Let $X$ be a rigid Calabi–Yau threefold over $\overline{\mathbb Q}$, so $\Gamma=H$, $d=1$ and $\pi_P=\mathrm{id}$. Suppose $X$ has CM by $\mathcal O$ and satisfies (AT). Its graviphoton modular invariant is $j([H])$, which is real iff $[H]^2=1$. If $\mathrm{Pic}(\mathcal O)^3\not\subseteq\mathrm{Pic}(\mathcal O)[2]$, some Galois conjugate $X^\sigma$ over $K$ has class of order $>2$, so it is a rigid Calabi–Yau threefold with **non-real** graviphoton invariant. For example, this happens whenever $\mathrm{Pic}(\mathcal O)$ has an element of order 4 or of order prime to 6 greater than 1.

So a counterexample to the Cecotti–Vafa reality conjecture reduces to *existence* of a rigid CY of abelian type with such a CM order. Our torus-quotient class theorem shows that every conjugate of an abelian-linear-image quotient has real $j$. Together with Corollary 6, this forces $c^6=1$ for every $c\in\mathrm{Pic}(\mathcal O)$, i.e. the exponent of $\mathrm{Pic}(\mathcal O)$ divides 6 for every CM order arising there. This is consistent with their conductors being supported at 2 and 3, and it is a checkable constraint on the eight lattices of the class-theorem certificate.

## 5. Limits

- (AT) is essential to this proof (Remark 3). For the hypergeometric one-parameter families it is open, together with (H) itself.
- Corollary 5 is ineffective (Siegel) and conditional on absolute Hodge hypotheses on $X_z^n\times A$. It controls only CM rank-two points.
- Corollary 6 is a test, not a counterexample: no rigid CY of abelian type with $\mathrm{Pic}(\mathcal O)^3\not\subseteq\mathrm{Pic}[2]$ is known to us.
- Priority: the cube law for products is Paper II, Theorem 4.1, and Narbonne's Steinitz-class computation gives $c^r$ for products of $r$ CM elliptic curves. We found no prior statement of Theorem 2 or Corollary 5 for rank-two attractors; this search was not exhaustive.

## References

- P. Deligne, J. S. Milne, A. Ogus, K.-Y. Shih, *Hodge Cycles, Motives, and Shimura Varieties*, LNM 900: I (Thm. 2.11; §7 Fermat), IV (Taniyama group, main theorem of CM for CM motives).
- J. S. Milne, *Complex Multiplication* (2006 notes), Thms. 9.10, 9.17, Prop. 9.9.
- C. D. Long, *Integral charge descent for rank-two attractors*, Hexagon 2612.04662v1, Thm. 1, Prop. 4, Cor. 5, §Remarks.
- C. D. Long, *Counting rank-two attractors*, Hexagon 2612.04034v1 (RT2), Thm. 2.
- C. D. Long, Paper II, *Galois conjugation and charge discriminants of Calabi–Yau attractors*, Thm. 4.1 and §5.
- M. Schütt, *CM newforms with rational coefficients*, Ramanujan J. 19 (2009); arXiv:math/0511228.
- J. Ellenberg, A. Venkatesh, *Reflection principles and bounds for class group torsion*, IMRN 2007, Prop. 2.
- D. A. Cox, *Primes of the Form x²+ny²*, 2nd ed., Thm. 7.24.
- S. Cecotti, C. Vafa, *Theta-problem and the string swampland*, arXiv:1808.03483.
