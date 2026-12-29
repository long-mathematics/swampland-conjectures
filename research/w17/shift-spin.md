# Spin traces for momentum and winding in geometric CHL models

**29 December 2026.** A zero in an ordinary helicity trace could conceal a whole charge plane of particles which can recombine into long multiplets. We test this possibility for the type IIA momentum and winding sector on a symplectic K3 quotient. We obtain the following results in the perturbative one-string character.

* In **five dimensions**, every nonzero site on the two-charge plane has an obstruction to complete recombination. This includes every multiple, all seven nontrivial geometric cyclic orders and the parent theory of order one.
* With one more circle the **four-dimensional** trace of order six in helicity can vanish. For orders $2,3,4,5,7$ of the symmetry it is nonzero at every positive excitation level compatible with the four torus charges. For orders 6 and 8 we determine **all** the exceptional charges in [the arithmetic calculation](shift-helicity.md). For the parent it vanishes at every positive level, recovering the cancellation of [Dabholkar and Gomes, §§2–5](https://arxiv.org/pdf/0911.0586v1) on their charges.

A nonzero trace tests a finite isolated spectrum. In particular it constrains a continuation preserving that spectrum and supersymmetry. The free particle mass bound on this charge plane is automatic from saturation of supersymmetry. A physical W17 conclusion requires control of the interacting threshold and of other charges in the vacuum.

## 1. Conventions and physical input

Let $g$ be a symplectic automorphism of a K3 surface of order $N\in\{1,\ldots,8\}$, and divide by $g$ combined with translation by $1/N$ on a circle. Use an invariant K3 sigma model, the supersymmetric lift preserving spectral flow, standard cyclic projection and no extra phases. Take the ordinary torus momentum and winding sector with no other charges. Write $w/N$ for the winding measured on the covering circle, momentum $-h$ in covering units, $h,w\in\mathbb Z$. A second spectator circle in four dimensions can contribute momentum $-a$ and winding $b$. In a convention with the right movers in their supersymmetric ground state the left excitation level and the projection on the internal symmetry are
$$
          M=hw/N+ab\ge0,\qquad k=w\bmod N,\qquad
                      g=\exp(2\pi i h/N)\ \text{on the state}.        \tag{1}
$$
Take $a=b=0$ in five dimensions. Equivalently $e^{2\pi i M}$ is the action of $g^k$ from worldsheet translation. With the other chirality excited, use the reflected convention for level and projection, exchanging left and right and conjugating phases. All zero tests below are unchanged under this exchange. Equation (1) uses the lattice norm, so it also applies to mixing the two flat circles when the shift and labels are kept in a marked torus lattice.

Use $q=e^{2\pi i\tau}$ and spin fugacities $x=e^{2\pi i X}, y=e^{2\pi i Y}$ for twice the two Cartan generators of the massive five-dimensional little group $\operatorname{Spin}(4)$. Use the signed trace with spacetime fermion parity. Put
$$
 D(y)=y+y^{-1}-2,\qquad
 C(q,y)=\prod_{n\ge1}\frac{(1-q^n)^4}{(1-yq^n)^2(1-y^{-1}q^n)^2}.
$$
Let $F_{k,s}(q,y)$ denote the $g^k$-twisted elliptic genus of K3 with insertion $g^s$, **without** a factor $1/N$. Set
$$
 \mathcal I_{h,w}(M;y)=
    \frac1{D(y)}[q^M]\frac1N\sum_{s=0}^{N-1}
                      e^{-2\pi i hs/N} C(q,y) F_{k,s}(q,y),
               \qquad M>0 .                                       \tag{2}
$$
Individual Fourier powers can be fractional. This formula is a Laurent polynomial since the genus at $y=1$ is constant in $q$ and it is even in $Y$.

Here are the precise character inputs behind (2). In a signed massive multiplet a pair of fermion creation operators forming one doublet gives $2-y-y^{-1}=-D(y)$ or the corresponding $x$ factor. In five dimensions with sixteen real supercharges a long multiplet has factor $D(x)^2D(y)^2$. There are two doublets of each chirality from quantizing the sixteen nondegenerate real generators. With the stated right ground state and positive level one doublet of $x$ type is absent, leaving $D(x)D(y)^2$ up to an overall sign. Thus the signed trace divided by $D(x)D(y)^2$ and evaluated at $x=1$ kills long multiplets. In four dimensions the little group is diagonal, with both variables set equal. Dividing by $D(y)^3$ and taking $y\to1$ gives the sixth helicity trace up to a fixed nonzero normalization. The sign choice here is fixed by (2).

For detail, use the transverse GSO character with four external bosons in $(2,2)$, four external fermions and the internal $(4,4)$ theory of central charges $(6,6)$. The chiral projections in IIA are opposite. After taking the right ground term and stripping $D(x)D(y)$ from the trace, the external oscillator factor on the excited side is
$$
       \prod_{n\ge1}
          \frac{(1-x q^n)^2(1-x^{-1}q^n)^2}
          {\prod_{\epsilon,\delta=\pm1}(1-x^\epsilon y^\delta q^n)}. \tag{3}
$$
The remaining internal signed Ramond trace has left elliptic variable $Y$ and right variable $X$. In particular at $x=1$ it gives $F_{k,s}$, and (3) gives $C$. This is the two-spin version of [Persson and Volpato, (5.4)–(5.10)](https://arxiv.org/pdf/1504.07260v3#page=31). We use the free string prescription with the transverse directions taken orthogonal to the wound circle. No spacetime spin fugacity for a continuous symmetry of the whole compactification beyond the little group is needed.

One can check the chiral spin assignment by the Riemann theta identity. At fixed opposite-moving data, the signed internal Ramond character as a function of the left variable $U$ obeys the index-one elliptic law by integral spectral flow. For fixed $\tau$ it belongs to the two-dimensional space of such holomorphic theta sections. This dimension also follows by using the elliptic law to reduce all Fourier coefficients to residues zero and one modulo two. It is enough to test sections $\theta_1(U+v)\theta_1(U-v)$ for arbitrary $v$, which span by their different zeros. The other spin structures come by half-period shifts with the spectral-flow prefactors. For
$$
        T_i=\theta_i(X+Y)\theta_i(X-Y)\theta_i(v)\theta_i(-v)
$$
the signed chiral sum $(T_3-T_4-T_2+T_1)/2$ equals $\theta_1(X)^2\theta_1(Y+v)\theta_1(Y-v)$. Reversing the last sign exchanges $X,Y$. This proves the assignment by linearity, with the usual common eta denominators. The first squared theta supplies the zero-mode factor and numerator in (3). At positive level the left supersymmetric ground projection vanishes, consistently with the extra broken doublet on the excited side.
For the four-dimensional trace one can check (2) directly on the diagonal, including nonzero spectator charges. Let $t=\log y$. The change of the internal trace from setting the right variable equal to $Y$ instead of zero cannot contribute through order $t^2$ at positive level after removing the two universal factors. The mixed derivative vanishes by the separate Weyl symmetries. With the left variable zero the internal left supersymmetry kills all positive left levels, even with a right insertion. At this order the right derivative would multiply the constant external oscillator series at $t=0$. Finally the ratio of (3) at $x=y$ and $x=1$ has logarithm of order $t^4$, since the quadratic terms in both log products are $2t^2\sum_{n,r\ge1}r q^{nr}$. This proves that the diagonal answer is $\mathcal I_{h,w}(M;1)$ in our convention. The same argument applies to the four-dimensional partition function with the two torus charges in (1), without a physical fifth rotation.

## 2. Evaluating the genus by fixed points

The geometric input is [Creutzig and Höhn, Table 1 and Lemma 4.2](https://arxiv.org/pdf/1309.2671v2) and the modular covariance in [Bryan and Oberdieck, Appendix A](https://arxiv.org/pdf/1811.06102v1#page=57). See also [Chattopadhyaya and David, §2](https://arxiv.org/pdf/1704.00434v2) for the individual genera with their $1/N$ included. We use only the genera, independently of the interpretation of multiplicative lifts as dyon degeneracies.

Write $\chi_d$ for the fixed point count for an element of order $d>1$, and $\chi_1=24$ for the identity trace. Introduce $X_l$ for $l\mid N$ by
$$
        \sum_{l\mid r} l X_l =\chi_{N/r},\quad r\mid N.
$$
For $l<N$ these count orbits of length $l$ under $g$ with stabilizer of order $d=N/l$. The final $X_N$ is the residual Euler weight divided by $N$. The values in increasing divisor order are

| $N$ | $\chi_N$ | $X_l$ |
|---|---:|---|
| 1 | 24 | 24 |
| 2 | 8 | 8, 8 |
| 3 | 6 | 6, 6 |
| 4 | 4 | 4, 2, 4 |
| 5 | 4 | 4, 4 |
| 6 | 2 | 2, 2, 2, 2 |
| 7 | 3 | 3, 3 |
| 8 | 2 | 2, 1, 1, 2 |

At a point of length $l<N$ the tangent eigenvalues of $g^l$ have exponents $\pm u/d$ with $u$ a unit modulo $d$. For a function invariant under sign, the sum over such orbits is $X_l$ times the uniform unit average. Indeed for $d=2,3,4,6$ there is only one pair up to sign, and for $d=5,7,8$ only $l=1$ occurs, with the equal multiplicities in the cited table.

For a nonidentity pair $(k,s)$, sum over the common fixed points. A length $l$ contributes only for $l\mid k,s$. With $v=u(k\tau+s)/N$, the summand at each point is
$$
        \frac{\theta_1(Y+v)\theta_1(Y-v)}
                  {\theta_1(v)\theta_1(-v)} .                       \tag{4}
$$
This follows first for an untwisted insertion by the holomorphic Lefschetz formula. For the other pairs use modular covariance, carrying $(0,\gcd(k,s,N))$ to $(k,s)$ modulo $N$. Transitivity follows by completing a primitive row modulo $N/\gcd(k,s,N)$ to determinant one and lifting by elementary matrices. The theta transformation gives the common index-one factor, with the phases in $v$ cancelling because the arguments have both signs. The common fixed set is unchanged, and the exponent for the subgroup generator is obtained by restriction of $g^l$. This also explains why the composite orders require shorter orbits.

To evaluate (4), put
$$
  P(y)=\frac{y}{(1-y)^2}+
       \sum_{n,r\ge1} r q^{nr}(y^r+y^{-r}),\qquad
  \phi(Y)=-\theta_1(Y)^2/\eta^6=D(y)/C(q,y).
$$
The function $P$ is elliptic in $Y$ by writing it as a sum of $q^ny/(1-q^ny)^2$ for all integer $n$. The series displayed is valid in $|q|<|y|<|q|^{-1}$ away from 1. Dividing (4) by $\phi(Y)$ gives exactly
$$
                             P(y)-P(e^{2\pi i v}).                   \tag{5}
$$
Both sides are elliptic with the same double pole and even in $Y$, and both vanish at $Y=v$.
For the identity genus the analogous formula is
$$
             \frac{F_{0,0}}{\phi(Y)}
                =24P(y)+2-48\sum_{n,r\ge1} r q^{nr} .                \tag{6}
$$
In fact this ratio is a weight-two elliptic function, with leading term $24/t^2$ for $t=\log y$. Its constant Laurent term is a holomorphic weight-two modular form of level one, hence zero. Subtract the Laurent constant of $24P$ to get (6). In particular for **positive levels** identity insertions can be computed in (5) by using $e^{2\pi i v}=1$ in the positive Fourier coefficients of the second term, dropping the singular constant. All 24 units of Euler weight are then treated uniformly.

## 3. A positive divisor sum and the nonvanishing test

Let $T=NM>0$. It satisfies $T\equiv hw\bmod N$. Use $\sigma_1$ for the sum of positive divisors, set to zero on nonintegers. Define
$$
 \begin{aligned}
 A&=\sum_{\substack{l\mid N,\ l\mid w\\N/l\mid h}}X_l,\\
 B&=\sum_{\substack{l\mid N\\l\mid w}}
      \frac{X_l}{\varphi(d)}
        \sum_{u\in(\mathbb Z/d)^\times}
         \sum_{\substack{r m=T/l\\ r u\equiv h\bmod d\\ m\equiv u w/l\bmod d}}r,
          \qquad d=N/l .
 \end{aligned}                                                        \tag{7}
$$
In this expression $r,m$ are positive, units modulo one have one choice, and $\varphi$ is Euler's totient. Then
$$
          \boxed{\displaystyle
          \mathcal I_{h,w}(M;y)=A\sum_{r\mid M} r (y^r+y^{-r})-2B .}   \tag{8}
$$
The first sum is empty for nonintegral $M$. For the first term in (5), summing over $s=l b'$ with $0\le b'<d$ enforces $d\mid h$. Each orbit gives a factor $l$ cancelling the corresponding denominator in the projection. For the second term the positive powers of $q$ come from the two signs with
$$
               q^{r m/d}e^{\pm 2\pi i r u b'/d},
                          \qquad m\equiv\pm u w/l\bmod d .
$$
One can first reduce the imaginary argument of $v$ modulo $\tau$ to $[0,1)$ in units of $\operatorname{Im}\tau$. This expansion includes the leading rational term of $P$ when the twist is nontrivial. Projecting the phase gives the other congruence. Averaging over units makes the two signs equal. For the identity pair use (6) as above. This proves (8).

All $X_l$ are positive. Let $l_*=\gcd(N,w)$, so $w/l_*$ is invertible modulo $d_*=N/l_*$. In $B$ take $m=1$, $r=T/l_*$ and $u=(w/l_*)^{-1}$ modulo $d_*$. Both congruences hold by $T\equiv hw\bmod N$. Thus $B>0$. In particular nonintegral $M$ gives a strictly negative constant in (8). For integral $M$, $d_*\mid h$ so $A>0$, and the coefficient of $y^M$ is $AM$. This proves the five-dimensional nonvanishing at every positive level, without guessing a bound on the number of strings that can recombine.

At $M=0$ one instead uses the fourth helicity trace, with only $D(x)D(y)$ stripped. It gives $A$ by the fixed point values at $y=1$, positive by the same divisibility. We exclude zero total charge from the massive-particle statement. In the parent at $M>0$ formula (8) reduces to
$$
                 24\sum_{r\mid M}r(y^r+y^{-r}-2),
$$
which shows explicitly how diagonal cancellation and nonzero spin information coexist. The [checks](checks/shift_spin.py) compare the formulas with independent character expansions.
