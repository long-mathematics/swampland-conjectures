# Which order-five string states can recombine?

**28 December 2026.** Consider the free fundamental string on the six-dimensional order-five island, with the [charge conventions and short multiplet test](electric.md). At each nonzero perturbative charge $q$ there is a single-string state saturating the supersymmetry bound. Put $n=5q^2/2$. Then

* For $n=0,1,4\pmod5$, the ordinary signed count after removing the short multiplet factor is nonzero.
* For $n=2,3\pmod5$, **the entire spin character is a nonnegative sum of long multiplets at threshold**. In particular retaining the full angular information in the reduced test still gives zero.

These statements count polarizations at one sign of charge. They concern the little group and fermion parity, without extra symmetries. A possible recombination need never happen. The [magnetic consequence](#5-what-the-index-can-certify) is that the least index in the full lattice for a uniform nonvanishing count is 125, compared with five for existence in the free spectrum.

## 1. The free spectrum and the trace

Take the twist and shift of [Baykara, Parra De Freitas and Tarazi, (2.21)–(2.22)](https://arxiv.org/pdf/2502.19468v2). Use diagonal gluing of the two $A_4$ lattices up to an overall sign. Write $A=A_4$, $E=A^*+\mathbb Z\rho/5$, $\Gamma=E^*/5$. The nonzero theta angle is assumed to leave this free string calculation unchanged. For the magnetic application we use the same embedding in $\Gamma$ as in [the electric note](electric.md). All statements about $E$ itself are independent of that last assumption.

In light-cone gauge the right ground contributes the universal graded factor $D=3+\mathbf5-2\mathbf4$. Under the transverse $\operatorname{Spin}(4)$ write $X=u+u^{-1}$ and $Y=v+v^{-1}$ for the two doublets, so $D=(2-X)(2-Y)$. The two groups $\operatorname{Spin}(4)$ and $\operatorname{Spin}(5)$ share a maximal torus, so restriction detects the full character. Write $F$ for the remaining graded left character at the level fixed by the right ground. The test modulo a second Clifford factor sets $X=2$. Its further specialization $X=Y=2$ is the signed count. At $X=Y=-2$ the graded character counts all polarizations positively.

**Untwisted.** Here $q\in A^*$. The left momentum $p$ belongs to the corresponding coset of $A$ and the oscillator number is $(q^2-p^2)/2$. Every $p\ne0$ has an orbit of length five. Invariants on the orbit have exactly the polarization content at one momentum, including its $D$ factor. This also proves existence by taking $p=q$ up to gluing sign. The unprojected graded left oscillator product $B(t)$ is a Fock character built at every positive integer mode from bosons $\mathbf5+3\mathbf1$ and fermions $2\mathbf4$. Indeed on restriction these give $XY+4$ and $2X+2Y$. In particular every coefficient is a genuine spin content with the indicated statistics.

Only $q\in A$ permits $p=0$. At $X=Y=2$ the identity term of the projector vanishes. In any of its four nonidentity terms the ground trace is 5. The eight bosons have four invariant directions and each nontrivial fifth root once, while the fermions have each nontrivial root twice. This follows from the internal angles $2/5,4/5$ and their spin half-sums and half-differences. Thus, writing $P(t)=\prod_{j\ge1}(1-t^j)$, the answer at $q\in A$ is
$$
 \left(\sum_{j=1}^4 e^{2\pi i j\rho\cdot q/5}\right)
 [t^{q^2/2}]\frac{P(t^5)}{P(t)^5}.
$$
The sum is 4 or $-1$ and the coefficient is positive. Cancel one denominator factor at each multiple of five to see this. On the other four cosets of $A$ in $A^*$ one has $n=2,3\pmod5$ by the fundamental weight norms, and every orbit already has the second Clifford factor.

**Nontrivial twist.** Here $q\in A^*+k\rho/5$ for $1\le k\le4$. The integer $n$ follows from $\rho\in A$, $\rho^2=40$ and $5a^2/2\in\mathbb Z$ for $a\in A^*$. In the standard asymmetric orbifold quantization the twisted degeneracy is one since the moving determinant and the invariant lattice discriminant both equal five. For the determinant and shifted momenta rule see [Chaudhuri and Polchinski, (9)–(12)](https://arxiv.org/pdf/hep-th/9506048v2). We use the anomaly-free cyclic lift in which worldsheet translation in sector $k$ implements $g^k$. Thus level matching suffices for projection since $k$ is a unit. No extra projection phases are included.

Use Green–Schwarz light-cone fields. At positive frequencies $j/5$ with $5\nmid j$ there is one boson and a fermionic doublet. One pair of opposite residues gives $X$ and the other $Y$. At integer frequencies only the four transverse bosons occur. The unique twisted left ground is a transverse scalar. The left ground energy is $-1/5$ since the complex boson shifts sum to $(1\cdot4+2\cdot3)/50=1/5$ and the fermions contribute twice the opposite shift. The coefficients below use the bosonic ground sign. Changing an overall grading sign does not affect the vanishing test. Write $t=x^5$, $L(z,a)=(1-za)(1-a/z)$ and
$$
 V(t)=\prod_{j\ge1}\prod_{\epsilon,\delta=\pm1}
 (1-u^\epsilon v^\delta t^j)^{-1}.
$$
Up to interchanging $u,v$, the left generating function is
$$
 F(x)=x^{-1} V(t)
 \prod_{j\equiv\pm1\ (5)}\frac{L(u,x^j)}{1-x^j}
 \prod_{j\equiv\pm2\ (5)}\frac{L(v,x^j)}{1-x^j},             \tag{1}
$$
over positive $j$. The desired coefficient is $[x^n]F$. The boson at frequency $1/5$ alone can supply the required excitation $n+1$ in fifths.

## 2. The scalar count

At $X=Y=2$, (1) becomes
$$
 f=x^{-1}P(x)/P(t)^5.
$$
For $T_i=(t^i,t^{5-i};t^5)_\infty$, the five-dissection reads
$$
 P(x)=P(t^5)(T_2/T_1-x-x^2T_1/T_2).
$$
Here $(a,b;c)_\infty=\prod_{j\ge0}(1-ac^j)(1-bc^j)$. To verify it split the Euler sum with exponents $j(3j+1)/2$ into the classes $\{0,-2\}$, $\{-1\}$, $\{1,2\}$ of $j$ modulo five. The middle class is Euler's identity again. For the outer two use the [quintuple product identity in Guo and Zeng (8.1), shifting the first summand](https://arxiv.org/abs/math/0512571)
$$
 \sum_{l\in\mathbb Z} a^{l(3l-1)/2}z^{3l}(1-za^l)
 =P(a)(z,a/z;a)_\infty(az^2,a/z^2;a^2)_\infty
$$
at $a=t^5$ and $z=-t,-t^2$, respectively, with prefactors $1,-x^2$. Cancel $1+w=(1-w^2)/(1-w)$. After division by $P(t)^5$ all three unsigned products consist of reciprocal factors with strictly positive coefficients in every degree, since $P(t)=P(t^5)T_1T_2$. Thus the count is positive at residue 4, negative at 0 and 1 and zero at 2 and 3 in the nontrivial twists.

## 3. Retaining both spins

For positive levels in residues $n=2,3\pmod5$, the stronger identity is
$$
 [x^n]F(x)= D\sum_{0\le j<n/5} h(n-5j)[t^j]B(t),
 \qquad h(l)=\sum_{d\mid l}\chi(d)\, l/d,                    \tag{2}
$$
where $\chi$ is the quadratic character modulo five. Every $h(l)>0$ by multiplicativity and the finite geometric sum at each prime. Restoring the right factor gives $D^2$ times a genuine graded multiplicity space. For instance the first two such left dimensions are 16 and 32. The complete counts are 256 and 512. No subtraction of threshold representations is needed.

Here is a derivation. Assume $0<|x|<1$ and generic fugacities, then take coefficients by continuation. Set
$$
 \theta(z)=(z,t/z;t)_\infty,\quad
 p(z)=\sum_{j\in\mathbb Z}\frac{zt^j}{(1-zt^j)^2},\quad
 b(z)=\prod_{j\ge1}\frac{L(z,t^j)}{(1-t^j)^2}.
$$
The elliptic identity
$$
 \frac{\theta(za)\theta(z/a)}{\theta(z)^2}
 =(2-a-a^{-1}) b(a)^2\big(p(z)-p(a)\big)
$$
follows by comparing the double poles at $z=1$ modulo $t^\mathbb Z$. Both sides are invariant under inversion so the simple term in $\log z$ vanishes. The constant is fixed at $z=a$. Taking $z=x$, $a=x^2$ and using $\theta(x^{-1})=-\theta(x)/x$ gives
$$
 p_1-p_2=1/f,\qquad p_i=p(x^i).
$$
Also $p_1+p_2=-x\partial_x\log P(x)+t\partial_t\log P(t)$, by interchanging the two Lambert series indices in the unrestricted sums. Therefore $f$, $fp_1$, $fp_2$ have no terms of residues 2 and 3. In particular this proves the reduced vanishing even before the next modular calculation.

Apply the elliptic identity twice to (1), using $B(t)=V(t)P(t)^4 b(u)^2b(v)^2$. This yields
$$
 F(x)=D B(t) f\,(p_1-p(u))(p_2-p(v)).
$$
Only $f p_1p_2$ contributes in the two residues. Interchanging the doublets has no effect there.

## 4. A weight-two identity

Put $x=e^{2\pi i\tau}$, and write
$$
 W(z;\tau)=\sum_{j\in\mathbb Z}\frac{zx^j}{(1-zx^j)^2}
     +\frac{1}{12}-2\sum_{j\ge1}\frac{x^j}{(1-x^j)^2}.
$$
For $z=e^{2\pi i w}$ this is $\wp(w;\tau)/(2\pi i)^2$ by the principal part and zero constant Laurent coefficient at $w=0$. Let $W_i=W(x^i;5\tau)$, $\zeta=e^{2\pi i/5}$ and
$$
 H=W_1-W_2=1/f,\qquad
 K=-\sqrt5\left(W(\zeta;\tau)-W(\zeta^2;\tau)\right).
$$
Expansion gives
$$
 H=\sum_{l\ge1} h(l)x^l,\qquad
 K=1-5\sum_{l\ge1}\sum_{d\mid l}\chi(d)d\,x^l.
$$
For $K$ use $\zeta^d+\zeta^{-d}-\zeta^{2d}-\zeta^{-2d}=\sqrt5\chi(d)$ and $\zeta/(1-\zeta)^2-\zeta^2/(1-\zeta^2)^2=-1/\sqrt5$.

Both differences are weight two for $\Gamma_0(5)$ with character $\chi$. Indeed for a matrix with entries $a,b,c,d$ and $5\mid c$ the lattice of periods at $5\gamma\tau$ rescales to that at $5\tau$ using the matrix with entries $a,5b,c/5,d$. The two arguments $i\tau$ then permute up to sign by $a$ modulo five. For the constant arguments $i/5$ the multiplier is $d$. Thus $W_1W_2$ has weight four and trivial character. These forms are regular at infinity and at the other cusp zero, since $\tau\mapsto-1/(5\tau)$ exchanges the two pairs of torsion evaluations up to weight factors. For example $W_i(-1/(5\tau))=\tau^2 W(\zeta^i;\tau)$ where the left side denotes $W_i$ evaluated at the transformed modular parameter. In particular $H$ has a simple zero at infinity, is nonzero at the other cusp in its local frame and has no interior zeros by its product.

For normalized weight-four Eisenstein series $E_4$, one has
$$
 f\left(W_1W_2-\frac{E_4(5\tau)}{144}\right)
       =\frac{K+7H}{12}.                                       \tag{3}
$$
The left side is holomorphic, since the subtraction removes the constant before division by $H$. To see equality, $W_1=1/12+x+2x^2+O(x^3)$ and $W_2=1/12+x^2+O(x^3)$, so both sides start with $1/12+x/6$. Divide their difference by $H$. The resulting function on the compact modular curve is holomorphic everywhere and vanishes at infinity.

The difference between $W_i$ and $p_i$ involves only powers of $t$. By §3 we may replace $fp_1p_2$ with the left side of (3) in the two residues of interest. When $\chi(l)=-1$ the coefficient of $K$ is $5h(l)$ by interchanging complementary divisors. This proves (2).

## 5. What the index can certify

Define $S_I$ to contain zero and the nonzero sites with nonvanishing free reduced spin character. Use the conventional one-particle charge test, so charges outside $E$ receive zero in this count. Then
$$
 S_I=\{q\in E: 5q^2/2\equiv0,1,4\pmod5\}.
$$
Every full lattice in $S_I$ has index at least **125** in $\Gamma$. To see this, $5E\subset A$ and $5E\subset E^*$, by pairing the generators of $E$. The quadratic space $E/5\Gamma=E/E^*$ over $\mathbb F_5$ has dimension three. The polar form $5q\cdot q'$ has radical exactly $E^*$ before quotienting. The line $A/E^*$ is isotropic with perpendicular $A^*/E^*$. On the perpendicular modulo the line the nonzero norms are 2 and 3. This describes a hyperbolic plane plus a line of nonsquare norm. Every nondegenerate plane represents every nonzero field element by the split product or the quadratic extension norm. Every degenerate plane is perpendicular to an isotropic line, with the same nonsquare type on the quotient by its radical by the determinant of a hyperbolic plane. So no plane passes. The inverse image of any passing line has index $5\cdot5^2$, attained in particular by $A$.

Now impose the [right rotation](symmetry.md) on a group $T\subset\operatorname{Hom}(\Gamma,\mathbb R/\mathbb Z)$ of magnetic readings. Write $L$ for the common kernel. Then
$$
 L\subseteq S_I\quad\Longleftrightarrow\quad
 T\text{ is infinite or }125\mid |T|.                             \tag{4}
$$
For infinite $T$, rational irreducibility gives $L=0$. For finite $T$, $[\Gamma:L]=|T|$ by finite duality. Modulo $5\Gamma$, the rotation $\sigma$ has a single unipotent block, since $\det(1-\sigma)=5$ and $\sigma^5=1$. Its unique invariant flag is
$$
 \Gamma\supset E\supset A^*\supset A\supset E^*=5\Gamma
$$
with all steps of index five. Passing the test forces the image of $L$ to have dimension at most one, so $L\subseteq A$. Conversely, if $125\mid |T|$ and the image had dimension at least two, we can argue as follows. For the finite five-primary part $T_5$, its subgroup killed by five is nontrivial. The torus kernel of $1-\sigma$ has order five, so on every nonzero invariant subgroup of five-power order the map $1-\sigma$ has kernel of order five by nilpotence on five-torsion. Apply it repeatedly to $T_5$ until the image has order 125. This image is killed by $(1-\sigma)^3$ and is all of that kernel by the determinant. It is killed by five as well, since $(1-\sigma)^4/5$ is an integral automorphism by $\Phi_5(\sigma)=0$ and determinants. Its annihilator is therefore the unique invariant line modulo $5\Gamma$, a contradiction. This proves (4).

Even in the range where the [free existence criterion](symmetry.md) passes, the index can fail. If $5\mid |T|$ but $125\nmid |T|$, the five-primary part is killed by five by the same argument. Its annihilator contains $A^*$. Multiply a fundamental weight of norm $4/5$ by the prime-to-five part of $|T|$ to get an explicit invisible site with vanishing test. Its free string exists and its spin spectrum permits complete recombination.

An element giving a class $y\in A^*\setminus A$ modulo $5E$ would be enough for (4) with its orbit, since the annihilator of $A$ is $A^*/5E$ of order 125, and $A/5E$ is its unique invariant plane. The [unfluxed orbit calculation](rr-link.md) only gives a candidate for the first line, of order five. Even if its physical realization were established, it would leave open whether the zero-count sectors persist. Conversely, even if (4) holds, applying it to physical W17 needs a reason that the nonzero counts give actual particles at the coupling in question. The calculation makes no assertion that an interacting pole cannot escape into a continuum.

## Reproduction and checks

[The character check](checks/characters.py) expands (1) in two independent indeterminates through $n=100$ for both choices of doublet, checks (2) and independently enumerates the first two nonzero untwisted cosets up to sign. [The lattice check](checks/flag.py) works in ambient five-coordinate arithmetic. Of 31 projective lines 16 pass and one of those is invariant. Of the 31 planes, 15 fail at eight vectors, ten at twelve and six at twenty. Run both with Python 3.10 or newer. Neither finite check replaces the all-level argument.
