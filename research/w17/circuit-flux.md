# Two winding numbers determine the exterior formula

**29 December 2026.** On a single cyclic braid we can dispense with any prescribed geometric cut system if the winding numbers are known. This gives a test for analytic resolutions through a common collision. A different consequence extends the [five-sphere argument](fermat-link.md) to twenty normal residues.

Use the [extended NS bundle, real lift and total flux](total-clutch.md#1-real-periods-around-the-strands). Give the boundary longitude holonomy $g$, with the five meridians cycled in the corresponding direction. Start with one meridian having odd shear $h$ and NS translation $z$ with a real lift denoted by the same letter. Thus at label $i$ the shear and NS component are $S_-^i h$ and $R^i z$. Allow arbitrary RR translations subject to the mapping torus relations. Write
$$
              Nz=Jy,\qquad P=\iota(Jv),\qquad c=v-y,
              \qquad N=\sum_{i=0}^4 R^i
$$
with $P$ a torus reading and $c$ the oriented full magnetic flux. Here $c(\cdot)$ with an argument still denotes Clifford action.

## 1. Reduction of the braid

Let $\beta$ denote the circuit braid. The pure braid $\beta^5$ has two pair windings $n_1,n_2$, one for each cyclic distance $1,2$. Indeed conjugating the fifth power by $\beta$ permutes its pair windings and preserves that braid. Use the [Artin convention](zero-winding.md#1-two-bases-and-one-boundary-word) in which the fifth power of $\beta_0$ has both windings $+1$.

Define
$$
\begin{aligned}
 C_j &= c(R^jz)h-c(z)S_-^j h, & S&=S_+,\\
 U z &=-S^{-1}C_1, & V z&=-(S^{-1}+S^{-2})C_2 .
\end{aligned}
$$
The $C_j$ are real lifts of the central commutators of label zero with the other labels. In particular $C_{5-j}=-S^{-j}C_j$. With $Z_\pm=(1-S_\pm)^{-1}$ we have
$$
             (U+V)z=Z_+\sum_{j=1}^4C_j=c(Nz)Z_-h .
$$

**Formula.** In the parent vector torus,
$$
            \boxed{P=\iota(Nz)+(0,c(w)Z_- h+n_1 Uz+n_2 Vz).}          \tag{1}
$$
The closing test is integrality of $(1-S)(n_1 U+n_2 V)z$. For the standard cyclic braid (1) reproduces the [ordered product](total-clutch.md#2-the-relative-class-of-the-two-disks). For zero windings it gives the [screened example](zero-winding.md).

To prove (1), after a pure change of geometric cuts we may use the action of
$$
               A_{01}^{n_1-1}A_{02}^{n_2-1}\beta_0 .
$$
Indeed writing $\beta=\alpha\beta_0$, the winding vector of the pure $\alpha$ has orbit sums $n_j-1$. Two integral vectors with the same orbit sums differ by a cyclic difference, which can be implemented by pure conjugation. The residual pure braid with zero pair winding acts trivially on every meridian representation of nilpotency class at most two. None of these changes affects the boundary product.

Let $H$ now be the value at zero, and write the geometric values as $g^i H g^{-i}$ times central corrections $a_i$, with $a_0=0$. A unit full twist on $0,j$ corrects their values by $C_j,-C_j$ respectively. Thus on the first four steps the required corrections are
$$
          a_i=\sum_{j=1,2\,:\,j\le i}(n_j-1)S^{i-j}C_j .
$$
On summing over $i$, the zero orbit sum of $S$ gives $(n_1-1)Uz+(n_2-1)Vz$. Adding to the ordered product proves (1). The boundary word is fixed by the braid, so after the first four steps the last relation is equivalent to $[P,g]=1$, giving the stated closing test. This also proves sufficiency for the mapping torus construction.

## 2. Common winding and a local complex parameter

Suppose $c\in E^*\setminus\Lambda$ and $h$ has nonzero induced label, so $[h]=r[b]+l[k]$ in the odd coinvariants with $5\nmid r$. If
$$
                        n_1=n_2=n,\qquad 5\nmid n,
$$
then $P$ has finite order divisible by five. Indeed closure makes $n c(Jy)h$ integral. This implies rational $y$ by injectivity of the Clifford map on that plane. If the order $d$ of $P$ were prime to five, then $s=dy\in A$ with $\pi(s)=-d\pi(c)=(0,f)^t$, $f\ne0$. Multiplying (1) by $d$ and using the [two residue matrices](total-clutch.md#3-the-obstruction) gives
$$
                 d\pi(c)=dr\pi(m)+n(rD+l\pi)s .
$$
Its first coordinate reads $0=2nrf$ modulo five. This contradiction proves the test.

Every common winding divisible by five instead permits screening at the chosen $h=b$, $z=-Jm/5$. Then $\iota(Nz)$ cancels $[m]$ and $n(U+V)z$ is integral. The normal braid in §1 realizes those windings. The total flux with zero return is $m$. In particular even a nonzero common winding can be insufficient.

Here is a situation in which the positive hypothesis follows from the positions. Write $p_i(s)=p_0(\zeta^i s)$ on a complex parameter ball centered at zero. Suppose $p_0$ is holomorphic and not invariant. On a generic complex line through zero its Taylor series has a first nonzero term of degree $q$ not divisible by five, after removing the invariant terms. For a pair $i,j$ the leading difference has coefficient proportional to $\zeta^{iq}-\zeta^{jq}\ne0$. On sufficiently small circles all five positions are distinct, and each difference winds $q$ times by dominance of the leading term. A fifth of the circle gives the circuit, up to orientation. Thus the test applies on this one link if it has the stated magnetic data. The family can have a common collision at zero.

A smooth real germ also suffices when the real derivative of $p_0$ at the origin has rank two. Write the derivative as $L(s)+\overline{M(s)}$ for complex linear forms $L,M$. There is a vector $a$ with $|L(a)|\ne|M(a)|$, since equality for all vectors forces unit proportionality or both forms zero, giving real rank at most one. On the line $s=t a$, every leading pair difference traces a nondegenerate ellipse with the same orientation, so both windings are $1$ or both are $-1$ in the chosen convention.

This rank condition cannot just be dropped. On one complex parameter take
$$
               p_0(s)=\operatorname{Re}s+
                           \mathrm i\operatorname{Im}(s^2) .
$$
For two arguments of the same small radius, their angular separation is $2\delta=2\pi(i-j)/5$ and their mean angle is $t$. The difference has components $-2|s|\sin t\sin\delta$ and $2|s|^2\cos(2t)\sin(2\delta)$. At both real ties the imaginary difference has the same nonzero sign. Thus each difference avoids one ray, giving $n_1=n_2=0$. This is a real analytic harmonic example. Replacing the two real components by $|s|^2\operatorname{Re}(s^2)$ and $\operatorname{Im}(s^4)$ gives the same argument with doubled angles and a homogeneous real polynomial of degree four.

## 3. A congruence for two unequal windings

Now take a [primitive one-form normal](normal-flux.md) $h=\beta(t)$ with reduced class $[b]$ and $5\nmid N_t=t^2/2$. There are twenty such residue classes of $t$ modulo five. If the exterior order is finite and prime to five, and the total class is still in $E^*\setminus\Lambda$, then
$$
                             n_1=n_2\bmod5 .                         \tag{2}
$$
To see this, put $s=dy$ as in §2 and $\eta=dz$. The RR vector $(U+V)\eta=c(Js)Z_-h$ represents a pure fixed translation. By (1) so does $(n_1-n_2)U\eta$. If $n_1-n_2$ is a unit modulo five, then after localizing at five, $5U\eta$ has integral coordinates with residue in the span of the columns of
$$
             T=\big(c(Je_i)\,5\theta\big)_{i=1}^4
$$
in even form coordinates. These span all pure fixed order-five translations upon division by five. In every one of the twenty cases $U$ is invertible modulo five and
$$
                \operatorname{im}(L U^{-1}T)\subset
                \langle(2,1)^t\rangle\bmod5,\qquad
                L=\tfrac15\binom{\rho^t C}{m^t C}N_{\rm top}.
$$
Here $C$ is the Cartan matrix. Thus $\pi(s)=L(5\eta)$ cannot be $(0,f)^t$ with $f\ne0$, proving (2).

For instance, if a leading real homogeneous cubic separates every pair on a parameter circle, each difference has odd winding of absolute value at most three. Indeed its angular frequencies are $\pm1,\pm3$, and multiplication by $e^{3\mathrm i t}$ gives a nonvanishing polynomial on the circle in $e^{2\mathrm i t}$ of degree at most three. Congruence (2) would force equality of the windings and then §2 rules out the proposed exterior order.

## 4. Extension of the five-sphere proof

The [Fermat link theorem](fermat-link.md) remains true for every $h$ in §3 under its other hypotheses. Only the row test needs to be changed. Suppose again that the exterior order $d$ is prime to five. Use $\eta=dz$ and $s=dy$, so that $(U+V)\eta$ is fixed on the even-form torus. On a pure loop, choose any row of pair winding, express its entries relative to the chosen strand, and subtract the fourth entry from all four. Rotation of the indices just applies a power of $S$ to the equation. Write $(a_1,a_2,a_3,0)$ for this row. Subtraction is legitimate on $\eta$ since the all-one row is $c(Js)h$ integral.

Use $C_j$ as linear operators on the displacement. The equation is integrality of $\sum_{j=1}^3 a_j C_j(\eta)$. Multiplication by $1+S$ gives the identity
$$
  (1+S)\sum_{j=1}^3 a_j C_j(\eta)
       = F(S)U\eta+(a_3-a_2 S^2)(U+V)\eta,\qquad
  F(X)=-a_3-a_1X+(a_2-a_1)X^2 .
$$
Hence $(1-S)F(S)U\eta$ is integral.

A row nonconstant modulo five makes $F\bmod5$ nonzero. The display implies rationality of $U\eta$ with denominator at five at most five, even for arbitrarily large integer windings. Indeed $S$ has minimal polynomial $\Phi_5$. In $\mathbb Z_{(5)}[\zeta]$ the element $1-\zeta$ generates the maximal ideal and five is a unit times $(1-\zeta)^4$, by the cyclotomic product. If $j$ is the multiplicity of the root one in $F\bmod5$, then $j\le2$ and $F(\zeta)$ is a unit times $(1-\zeta)^j$ by expanding at one. Thus $5/((1-\zeta)F(\zeta))$ is in this ring. Evaluating at $S$ proves the bound. Since $U$ is invertible at five, $5\eta$ is integral at five as well.

Reduce $5\eta$ modulo five. It belongs to the kernel of the two blocks $\sum_{j=1}^3 a_j C_j$ and $\sum_{j=1}^4 C_j$. For the twenty normals and 31 projective row directions the [script](checks/circuit_flux.py) gives the following table.

| Multiplicity at one | Cases | Kernel dimension | Consequence |
|---:|---:|---:|---|
| 0 | 500 | 0 | $\pi(s)=0$ |
| 1 | 100 | 2 | $\pi(s)$ on the line of $(2,1)^t$ |
| 2 | 20 | 4 | Row proportional to $(1,4,2,0)$ after subtraction |

As $\pi(s)=(0,f)^t$ with $f\ne0$, only the last possibility survives for a nonconstant row. It is affine in the label. Thus the [missing index and fifth-root construction](fermat-link.md#3-separating-the-branch-regions) applies unchanged, giving the contradiction.

When $5\mid N_t$ the matrix $U$ is singular modulo five. In fact at $t=(0,1,0,3)^t$ the same kernel test allows **all 31** nonconstant row directions for some vector with projected residue $(0,1)^t$. This is a failure of the row criterion. It does not produce a simultaneous solution for all rows or a screened five-sphere family. The common-winding theorem of §2 has no such exception.
