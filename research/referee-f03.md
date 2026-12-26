# Referee report on projected self-duality and the arithmetic comparisons

This is an independent mathematical check of the supplied drafts `projected-flux.tex` and `comparison.md`. It includes a strengthening with a proof, now incorporated into the article. It is an AI review. No human or proof-assistant certification is implied. The arithmetic announcements below have been checked at the level of their statements, with the dependencies indicated. The priority review is a targeted search and cannot exclude unpublished or unindexed work.

## Findings

| Claim | Assessment |
|---|---|
| F03, exact real slice with the full primitive lattice | Pass. The triangle and determinant calculations exclude every competing sector. |
| F03, global exponential | Pass. The limit works with arbitrary real-field expansions. Miller's theorem already gives existence once the slice is known. |
| F03, stronger obstruction proposed below | No nonempty open subarc of the cubic graph is definable in the real exponential field, even with parameters. This uses mixed Ax–Schanuel and implicit definability. |
| F21, four free Legendre factors | Pass. The product is determined uniquely on the indicated slice, although there are two complementary pairs up to overall sign. |
| F03, semialgebraic subsets of the marked locus | Pass. A short independent derivation uses Adamus–Randriambololona and Schmid. |
| F15, F17, F18, F20, F24 | The implications hold under the stated geometric and transport inputs, with qualifications below. Priority for the inputs belongs to earlier work. |
| F02, F09, F11 | The component estimate is already a theorem in the project. The local error tests are classical. The general threefold announcement needs its own audit. |

## 1. Full integral lattice and real slice

The family uses the smooth projective completions of the Legendre cubics. Fix the product polarization with coefficients all one and take the **kernel** of cup product with its class on integral cohomology. A rational orthogonal projection of the entire lattice onto that kernel could give a different lattice.

The periods of the double cover obtained by lifting the adjacent intervals $[0,x]$ and $[x,1]$ have absolute values $4K(\sqrt x)$ and $4K(\sqrt{1-x})$ for the differential $du/v$. This follows by substituting $u=xr^2$ and $u=1-(1-x)r^2$, respectively. One period is real and the other imaginary, and the loops intersect once. The inverse nome formula gives $t=K(\sqrt{1-x})/K(\sqrt x)$ with $x=\lambda(it)$. The integral for $K$ gives strict monotonicity with nonzero derivative in the open interval. See [DLMF 22.2.1–2](https://dlmf.nist.gov/22.2), [23.15.1 and 23.15.6](https://dlmf.nist.gov/23.15). If $a,b$ are the basis dual to $1,it$, the holomorphic line is spanned by $a+itb$. For the convention $C|_{H^{1,0}}=i$ take $e=a$ and $f=-b$. Then $Ce=tf$, $Cf=-e/t$, and the same cup sign occurs on all four factors.

The factors have torsion-free cohomology. In the tensor decomposition of $H^4$, the set of degree-one positions is preserved by cup product with the polarization in the map to $H^6$. Distinct sets cannot pair under cup product on $H^4$, since each paired slot must sum to two. Thus the primitive kernels split **integrally**, and the Weil operator preserves that splitting. The ranks provide a check.

| Degree pattern | Ambient rank | Primitive rank | Smallest possible positive square relevant here |
|---|---:|---:|---|
| $2200$ and permutations | 6 | 2 | At least 4 |
| $2110$ and permutations | 48 | 24 | A multiple of 4 |
| $1111$ | 16 | 16 | An even integer |
| Total | 70 | 42 | At least 2 for a nonzero self-dual class |

In the first block the four triangle sums vanish. Subtracting the sums for two opposite pairs of faces yields twice the difference of two opposite coefficients. Thus opposite coefficients agree over the integers. The remaining equation is $a+b+c=0$ and the square is $2(a^2+b^2+c^2)$. In the second block, for each pair of degree-one slots the kernel is the difference of the two copies of their tensor product. The square has a factor $-2$ from $(\omega_i-\omega_j)^2$ and another factor of two from the signed determinant on the other slots. The sign of that determinant does not affect divisibility. The Hodge metric is positive on the self-dual part of each primitive block, so there can be no cancellation between blocks.

In $1111$ put $d=(-1)^{\# f(w)}$ and $h=\prod_i t_i^{\epsilon_i}$ with $\epsilon_i=1$ on $e$ and $-1$ on $f$. Then $Cw=dh\bar w$, $C\bar w=d h^{-1} w$ and $Q(w,\bar w)=d$. The last equality includes the even Künneth permutation and the fourth power of the common cup sign. For a self-dual pair $A w+B\bar w$ we have $B=dhA$, so the square is $2dAB=2|AB|$. At square two exactly one pair occurs, $|A|=|B|=1$ and $h=1$. This argument works at every point on the slice, including those with extra endomorphisms.

For heights $(t,t,t,s)$ with $s>t>1$, orient the last slot negatively. Only $s=t^3$ survives. The class is $eeef-fffe$ up to sign. For $(t,u,s,1)$ with $s>\max(t,u)>1$, orient the third slot negatively. Only $s=tu$ survives. The last slot is free, so there are two pairs up to sign. An independent exterior-algebra check gave primitive rank 42. Enumerating the possible two-word representatives up to sign at heights $(2,2,2,8),(2,2,2,4),(2,3,6,1),(2,3,7,1),(2,2,2,2)$ gave respectively $1,0,2,0,3$. These exact sample checks supplement the proof.

A useful clarification for a positive norm budget is that the entire primitive square is even by the same decomposition. Thus $0<Q(v,v)\le2$ gives the very same projection. If the zero class is allowed in a projected budget it projects onto the entire base. This distinction matters when comparing these examples with a cumulative count.

## 2. Exponential and lambda

Write $\ell(t)=\lambda(it)$, $f(x)=\ell((\ell^{-1}(x))^3)$ and $L=\log(16/x)$. [DLMF 23.17.4 and 23.17.7](https://dlmf.nist.gov/23.17) give $\ell(t)=16e^{-\pi t}(1+O(e^{-\pi t}))$ with a convergent nome expansion. Inverting at its simple zero gives $t=(L+O(x))/\pi$. Consequently

$$
\log f(x)=\log16-L^3/\pi^2+O(xL^2),\qquad
xf'(x)/f(x)=3t^2(1+O(x)).
$$

The second relation follows by the chain rule on the convergent series. For fixed real $z$ put $x_z=x+zf(x)/f'(x)$. Then $x_z/x=1+z\pi^2/(3L^2)+o(L^{-2})$ so $0<x_z<1/2$ eventually. Cubing $\log(16/x_z)=L-z\pi^2/(3L^2)+o(L^{-2})$ gives $\log(f(x_z)/f(x))\to z$. Both error terms $O(xL^2)$ tend to zero. Derivatives and limits of definable real functions are definable on their domains of existence by quantified formulas, with no o-minimality assumption. Neither $\pi$ nor a logarithm is used to define the limit. If the predicate defining the projection uses parameters, the construction uses at most those same parameters.

There is an independent short deduction of the existence of an exponential. By [Bakker–Grimm–Schnell–Tsimerman, Theorem 1.1](https://arxiv.org/pdf/2112.06995#page=3), the ordered field with just the projection named is an o-minimal reduct, up to parameters, of $\mathbb R_{\rm an,exp}$. The function $1/f(1/s)$ grows faster than every power of $s$. [Miller's growth dichotomy](https://doi.org/10.1090/S0002-9939-1994-1195484-5) then gives the exponential in that reduct and hence in any expansion defining the projection. The direct formula is useful, but the general growth-to-exponential principle is established theory.

For four independent factors, restricting the first three parameters to coincide recovers the two-parameter locus exactly by pullback. Fixing the fourth parameter at $1/2$ then gives $M(\ell(t),\ell(u))=\ell(tu)$ for $t,u>1$. At fixed $y=\ell(u)$, the ratio $\log M(x,y)/\log x$ tends to $u$ as $x\downarrow0$. Consequently one has $\ell^{-1}$ on $(0,1/2)$, then $\ell$ on $(1,\infty)$, and the rest follows from $\ell(1)=1/2$ and [the modular inversion identity](https://dlmf.nist.gov/23.18).

## 3. Stronger consequence proposed for the two-parameter family

**Proposition.** The restriction of $f$ to any nonempty open subinterval of $(0,1/2)$ is not definable in $\mathbb R_{\exp}$, even with real parameters. In particular, the expansion by this two-parameter projection strictly extends the definable sets of the real exponential field.

**Proof.** Assume definability on some interval. By [Jones–Wilkie, Definition 3.3 and Corollaries 3.4–3.5](https://arxiv.org/pdf/math/0701523#page=9), on a smaller open interval $f$ is one coordinate of a regular implicit system over the exponential function. Here one names the finitely many real parameters. The real exponential field is model complete by Wilkie, and restrictions of the exponential to bounded boxes are definable in the polynomially bounded restricted analytic structure. These are the locally polynomially bounded hypotheses used by Jones–Wilkie. Shrink to a continuous choice of auxiliary solutions, which is possible by o-minimality. The analytic implicit function theorem then gives analytic germs.

Introducing an extra variable and defining equation for each exponential argument, from innermost to outermost, puts the system in the form

$$
F(x,Y,Z)=0,\qquad Z_i=\exp(u_i)\quad (1\le i\le r).
$$

Here $Y$ has $m$ entries including $f$ and the argument coordinates $u_i$, and $F$ consists of $m$ polynomials. The dependent Jacobian after substituting $Z=\exp(u)$ is invertible. Indeed the auxiliary equations are triangular in the new variables with unit diagonal, and eliminating them recovers the original Jacobian. Work with complex analytic germs at a real interior point and set $K=\mathbb C(x,Y,Z)$. Let $k$ be the dimension of the $\mathbb Q$-span of the $u_i$ modulo constants.

We claim $\operatorname{trdeg}_{\mathbb C} K\le k+1$. In the free space of coordinate differentials over $K$ on $(x,Y,Z)$ the $m$ rows $dF$ remain independent on the subspace given by $dx=0$ and $dZ_i=Z_i\,du_i$, by the Jacobian condition. For each of $r-k$ independent integral relations $a\cdot u=c$ there is also the identity $Z^a=\exp(c)$. Both are algebraic identities in $K$ over $\mathbb C$, so the row

$$
\sum_i a_i\big(dZ_i/Z_i-du_i\big)
$$

vanishes in $\Omega_{K/\mathbb C}$. These additional rows are independent by their $dZ$ coordinates and annihilate the preceding subspace, hence are independent from the $dF$ rows. This proves the claim by subtracting $m+r-k$ from $1+m+r$ in characteristic zero. The independent relations are needed here since the exponential arguments can be redundant.

Put $\tau=i\ell^{-1}(x)$ and $\sigma=-\tau^3$. These germs take values in the upper half-plane near the chosen point. They satisfy $\lambda(\tau)=x$ and $\lambda(\sigma)=f(x)$. No Möbius transformation relates them, since a fractional linear function cannot coincide with $-T^3$ on an open set. Use $k$ arguments chosen from the $u_i$ forming a basis modulo constants, shifted by $i$ to put their centres in the upper half-plane. The shifts and their exponentials still belong to $K$. Apply [Blázquez-Sanz–Casale–Freitag–Nagloo, Theorem E, also Theorem 8.2](https://arxiv.org/pdf/2102.03384#page=4), to those arguments and the two modular arguments, with the uniformizer $\lambda$ for $\Gamma(2)$. Equivalently use the ordinary $j$-function, since

$$
j=256(1-\lambda+\lambda^2)^3/(\lambda^2(1-\lambda)^2).
$$

The one-variable Taylor germs have rank one. Neither exceptional dependence in that theorem can occur. Thus the transcendence degree of the arguments, the selected exponentials, the two modular values and their first two derivatives is at least $k+6+1$. For $k=0$ the same bound follows from Theorem D. But adjoining $\tau$ to $K$ already supplies $\sigma$ and both modular values. The four derivatives cost at most four further generators. The upper bound is $k+1+1+4=k+6$, a contradiction. This proves the proposition. The expansion by the projection defines the exponential by Section 2, while the reverse inclusion is impossible because its real slice would define $f$. $\square$

The same argument applies to other non-Möbius algebraic reparametrizations wherever both modular arguments are nonconstant and stay in the upper half-plane. For the reported result only the cubic is required. The proof does not claim that a short subarc alone defines an unrestricted exponential.

## 4. Marked closure in all base dimensions

The doubled-space proof works. For a connected Nash stratum $N$ of real dimension $d$, analytic continuation makes its complex vanishing ideal in the doubled coordinates prime. The real semialgebraic dimension theorem and complexification, or a local Nash parametrization with $d$ independent real coordinates, give complex dimension $d$ for the closure $W$. Density implies that $N$ meets $W_{\rm sm}$ densely in the Zariski topology. There its real tangent spans the complex tangent because it belongs to the totally real diagonal and has the correct dimension. The algebraic covariant derivative of the tautological pullback section thus vanishes on $W_{\rm sm}$. This variety is smooth, connected and quasi-projective, exactly the setting needed for the fixed-part argument.

An independent proof avoids doubling. In an affine embedding take a connected semialgebraic real-analytic stratum $N$ and its complex Zariski closure $Z$. [Adamus–Randriambololona, Lemma 2 and Proposition 5](https://arxiv.org/pdf/1105.2310#page=13) show that $Z$ is irreducible and that the holomorphic closure of the germ of $N$ at a smooth point of $Z$ in $N$ is the full germ of $Z$ there. Such a point exists by density. Locally the integral points near that marked point lie in the graph of a single flat section by lattice discreteness. This graph is holomorphic, so it contains the germ of $Z$. Consequently the covariant derivative of the tautological section on $Z_{\rm sm}$ vanishes on an open patch and therefore everywhere by connectedness. Integrality and square are transported. [Schmid, Theorem 7.22](https://doi.org/10.1007/BF01389674) makes each Hodge component of this global flat section flat. Self-duality at one point propagates throughout $Z_{\rm sm}$. The marked locus is closed, so it contains all of $Z$. Taking finitely many strata and affine charts proves the assertion. For several levels one can use constancy of the square on each stratum.

The finite-orbit statement is valid over a dense smooth open of the closure of the **image of each irreducible component**. There the generically finite morphism becomes finite étale after shrinking, and the horizontal class comes back to itself on the finite cover. This makes no assertion about finite orbit under all of $\pi_1(B)$. The characterization in this draft is equivalence of semialgebraicity and complex algebraicity in the bundle. It does not amount to a necessary and sufficient test in terms of ambient monodromy alone.

## 5. Priority and scope

* [BGST §1.4](https://arxiv.org/pdf/2112.06995#page=3) poses the semialgebraicity question following the statement in the bundle. [Long, Theorems 1–2 and scope paragraph](https://hexagonmath.org/pdf/2612.04655v1#page=4) gives a marked counterexample and a curve criterion, and explicitly excludes a conclusion on projection. That earlier example already uses full primitive fourth cohomology at square two. The distinctive step here is excluding all other labels to obtain the **exact projected graph** with unequal heights.
* The marked closure theorem is a direct application of established holomorphic-closure and fixed-part results. I found no earlier formulation for arbitrary semialgebraic subsets of these marked self-dual loci. The proof should cite the earlier closure theorem even if the elementary doubled-space proof is kept.
* [Kesting, Theorem B](https://arxiv.org/pdf/2311.06980#page=4) addresses the imaginary restriction of $j$ over the exponential field and Pfaffian chains. Together with the rational formula for $j$ it supplies a comparison for the four-factor consequence. The two-parameter cubic graph uses **two** modular arguments. [Long's modular paper](https://hexagonmath.org/pdf/2612.03174v1) concerns the graph on a complex open set in the restricted Pfaffian structure, a different question. The new proof above uses neither of these arguments as a black box.
* Targeted searches covered arXiv full text, indexed Hexagon preprints and public mathematical literature using the exact BGST question and combinations of self-dual integral classes, marked and projected loci, Legendre products, exponential definability, holomorphic closure, mixed Ax–Schanuel, and modular nondefinability. I found no earlier exact projected cubic graph or flux-based recovery of imaginary-axis lambda. The comparison with Miller, Jones–Wilkie and mixed Ax–Schanuel is essential to any priority claim. A search cannot establish first discovery.
* [Grimm–Monnee, Conjecture 2](https://arxiv.org/pdf/2311.09295#page=27) asks for a sharp structure with specified format and degree. Definability beyond $\mathbb R_{\exp}$ neither settles that question nor rules out larger sharp structures. Abelian fourfolds have nonzero $H^{1,0}$ and no claim about physically admissible flux in a strict Calabi–Yau family follows.

## 6. Arithmetic and counting implications

**F15, F17 and F24.** [Goel, geometric strong Zilber–Pink, Theorem 1.1(1)](https://hexagonmath.org/pdf/2612.05291v2#page=2) explicitly includes zero period dimension and claims algebraicity of the strict Hodge locus at [BKU level at least three](https://arxiv.org/pdf/2107.08838#page=16). The input is a polarizable pure integral variation over a smooth irreducible quasi-projective complex base, rationally a subquotient of the indicated tensor constructions of smooth projective cohomology. The paper uses its author's absolute-Hodge theorem. The two announcements are dependent. Its first-page note lists geometric interfaces left outside the Lean checks.

For the weight-three application specify that $H^{3,0}$ and $H^{0,3}$ are the one-dimensional extremes and the rank is at least four. The infinitesimal symplectic transformation $v\mapsto Q(\omega,v)\omega$ sends $H^{0,3}$ to $H^{3,0}$ and kills all other Hodge spaces. Simplicity and full connected symplectic monodromy give level three. A rational extreme plane has a rational Hodge projector by polarization. Such a projector cannot commute with the generic derived group since its standard representation is irreducible. The strict locus is countable on a curve by [Cattani–Deligne–Kaplan](https://arxiv.org/abs/alg-geom/9402009), hence proper. Its conditional algebraicity would force finiteness. In higher dimensions a finite algebraic union of strict special subvarieties has only finitely many zero-dimensional components. These are the only remaining candidates outside its positive-dimensional special components.

For the rank-five invariant Dwork variation, if connected monodromy is full $\mathrm{SO}_5$ and its Hodge numbers are $(1,1,1,1,1)$, the top nonzero Lie grade is three from $H^{4,0}\wedge H^{3,1}$ in the Tate-twisted exterior square. A rational middle line cannot be generic. The same conditional finiteness applies on the curve. No algebraic cycle is produced.

**F15 and F18.** For algebraic parameters alone, it suffices to transport projectors under $\operatorname{Aut}(\mathbb C/\overline{\mathbb Q})$ for a family and relevant summand defined over $\overline{\mathbb Q}$. A rank-two rational conjugate projector containing the top line contains its conjugate by complex conjugation and therefore has exactly the required image. The countability argument then works in any affine chart defined over the algebraic numbers. [Goel, Theorems 1.1–1.4](https://hexagonmath.org/pdf/2612.01812v2#page=3) claims the stronger transport, including dyadic compatibility. Its [final discussion](https://hexagonmath.org/pdf/2612.01812v2#page=18) separates odd primes.

For a single prime put $H=H^3(X,\mathbb Z)_{\rm tf}$ and $P$ equal to the rational image. Saturation and flatness of $\mathbb Z_p$ give $(P\cap H)\otimes\mathbb Z_p=(P\otimes\mathbb Q_p)\cap(H\otimes\mathbb Z_p)$. Cup product on an integral basis of this plane is $\pm d$, so its pairing ideal is $d\mathbb Z_p$. Compatibility of the rational projector and the integral ambient cohomology via étale comparison changes the pairing only by a Tate unit. This proves invariance of the valuation. For a proper geometric subquotient one must specify the compatible integral lattice separately.

[Long's charge descent](https://hexagonmath.org/pdf/2612.04662v2) already treats the all-primes case with the corresponding absolute-Hodge hypothesis. [Goel's mixed-motive paper, p. 5 and reference 6](https://hexagonmath.org/pdf/2612.04102v1#page=5) records a separate [all-primes proposal](https://hexagonmath.org/2612.01938v1), including an unverified odd-prime step. The latter file could not be retrieved directly for this review. The statement about missing odd-prime input applies to the particular dyadic theorem invoked. I draw no conclusion about the truth of the separate proposal.

**F20.** The space of sextic equations has dimension $\binom{11}{5}=462$ before projectivization. A direction can be made unique by killing the first coordinate via the Fermat vector, clearing denominators, dividing by the gcd and fixing the first nonzero sign. The reduced discriminant has degree $6\cdot5^5=18750$. A square-free restriction to the line rules out both singular points of the hypersurface and tangencies. Test the gcd of both homogeneous first partials, including the point at infinity. Projection of the discriminant from the smooth Fermat parameter is finite and generically étale, so the open set of good directions contains rational points. This proves termination without a practical running-time estimate.

The monodromy assertion already follows for **every** transverse direction from the incidence and section argument in [Long's original pencil proof, §3](https://hexagonmath.org/pdf/2612.02809v1). It does not need arithmetic comparison. The arithmetic step is to infer isolation for the selected rational line using the asserted strong theorem. The Fermat plane differences force a proper Hodge jump by full connected orthogonal monodromy. Under transport of all relevant tensors, the finite exceptional set is invariant over $\overline{\mathbb Q}$ by invariance of the Mumford–Tate dimension, hence algebraic over that field. Deleting a finite collection of algebraic points requires at most a number field. The procedure finds a transverse direction, not an explicit list of exceptional points. The earlier very-general complex construction already gives the counterexample for the count of pairs.

**F02 and F09.** [Long, Theorem 6](https://hexagonmath.org/pdf/2612.02826v1#page=8) already states exactly the displayed estimate for all connected components. Its proof counts flat labels and applies uniform definable finiteness. Mark this item as a recovered prior bound. For F09 specify holomorphy of the square system on a neighborhood of the compact closure and continuity of the first derivative on the closed ball for the contraction test. The strict tail inequality keeps the boundary away from zero throughout the homotopy. Compact analytic zero sets in an affine domain are finite and regular perturbation computes the positive holomorphic multiplicities. The degree argument and contraction argument are classical. The latter needs a single operator norm induced by the vector norm used for the ball. No uniform degeneration estimate follows.

**F11.** [Li, Theorem A](https://hexagonmath.org/pdf/2612.03531v1#page=1) concerns projective complex $\mathbb Q$-factorial klt threefold pairs with effective real boundary and numerically trivial log canonical class. The claimed domains are for automorphisms on the effective nef cone and pseudo-automorphisms on the effective movable and effective cones, preserving the boundary and comparing interiors through the numerical image. The effective cone is the cone of finite nonnegative real combinations of effective divisor classes. Replacing it by its closure requires a further argument. No proof audit of the 196-page manuscript was conducted.
