# A massive core with arbitrary soft radiation

**A sufficient model for the neutral threshold test.** Consider a finite-dimensional charged core and any number of massless bosons in the six-dimensional light-front mass-squared operator below. With a regular soft vertex and small coupling, its bottom is an eigenvalue, every normalized ground state has vacuum weight $1-O(g^2)$ or larger, and its momentum-weighted squared radius from relative motion is $O(g^2)$. The estimate includes recoil and requires no spectral gap above the eigenvalue.

The application to [the shortest ambiguous charge](aligned.md#1-where-the-threshold-can-occur) is conditional. If a charged sector with this description has the [supersymmetric graviton matching](lightfront.md) and uniformly bounded extra traceless contributions, a lowest mass tending to the bound in string units must saturate it on a weak-coupling interval. This model does not derive those hypotheses from a string compactification.

The proof uses an annihilation operator identity of the kind in [Hasler, Hinrichs and Siebert, Lemma 5.15](https://arxiv.org/pdf/2302.06998v2). The dimension, momentum domain and Hamiltonian here are different. We give the estimates directly.

## 1. Operator and assumptions

Use fixed mass units. Write $k=(x,p)$, $0<x<1$, $p\in\mathbb R^4$, $dk=dx\,d^4p$ and
$$
                              h(k)=x+|p|^2/x .
$$
Take the symmetric Fock space over these variables, tensored with a finite-dimensional core, and restrict all sectors to $X=\sum_i x_i<1$. Let $A=1-X$, $P=\sum_i p_i$. The core has momentum fraction $A$ and transverse momentum $-P$. Its Hermitian bare mass-squared matrix satisfies $0<m_*^2 I\le L\le m^{*2}I$. Take
$$
 K=\frac{L+|P|^2}{A}+\sum_i\frac{|p_i|^2}{x_i},\qquad
 H=K+g\,\mathcal V,\qquad
 \mathcal V=\int [a^\dagger(k)v(k)+v(k)^\dagger a(k)]\,dk,             \tag{1}
$$
where the field is compressed to the allowed sectors. A finite species sum is harmless. For a fixed cutoff $\Lambda$ take the core matrices $v$ supported at $h\le\Lambda$ with
$$
 \|v\|\le C/\sqrt x,\qquad
 \|\partial_p v\|\le C/(\sqrt x\sqrt{xh})
$$
as weak bounds, including across the cutoff. The operator conserves total momentum in the relative coordinates of (1). The assumptions allow a smooth cutoff depending on $h$. They do not cover arbitrary gauge soft factors, energy-dependent interactions or boson self-interactions.

For nonnegative functions $f$, extending $x$ to all positive values gives the useful bound
$$
       \int f(h)\,\frac{dk}{x}\ \le\ \frac{\pi^2}{6}
                                      \int_0^\infty h^3 f(h)\,dh.      \tag{2}
$$
Indeed set $|p|^2=x(h-x)$ in four-dimensional polar coordinates, and integrate $x(h-x)$ from zero to $h$. There is equality for support $h\le1$. Also $\sum h(k_i)\le C K$. The field in (1) is bounded relative to $(K+1)^{1/2}$, by Cauchy–Schwarz using $\int \|v\|^2/h$ for annihilation and the additional $\int\|v\|^2$ term for creation. This follows componentwise for matrix coefficients by extending each sector by zero before compression. Thus $H$ is self-adjoint on $D(K)$, with $H\ge K/2-C$ for bounded $g$. Its bottom $E$ is bounded above by the vacuum trial and below uniformly. The same bounds hold with the further restriction $h(k_i)\ge\epsilon$ on every quantum. Denote this compression by $H_\epsilon$ and its bottom by $E_\epsilon$.

## 2. A lower bound when one boson is fixed

With one specified boson $k$ use the remaining space restricted to $A>x$ and let $P_x$ be its projector. Replace $K$ by
$$
 K_k=\frac{L+|P+p|^2}{A-x}+\sum_i\frac{|p_i|^2}{x_i}+\frac{|p|^2}x
$$
and compress the same field to obtain $H_k$. Use the corresponding versions if an infrared restriction is present. The exact difference is
$$
 K_k-K=\frac{x L}{A(A-x)}
               +\frac{A}{x(A-x)}\,|p+xP/A|^2 .                        \tag{3}
$$
We claim $H_k-E\ge c\min(h(k),1)$ uniformly, also with both operators restricted. At the level of forms extend a normalized test vector by zero to $X<1$. Its expectation of $H-E$ is nonnegative. If this expectation is at least one, (3) suffices. Otherwise the expectation of $K$ is bounded by a common constant. The region $A\ge a_0, |P|\le C_0$ then carries at least half the probability, for fixed small $a_0>0$ and large $C_0$, by the two core terms of $K$. There
$$
 |p|^2/x\le 2|p+xP/A|^2/x+2x C_0^2/a_0^2 .
$$
Equation (3) bounds $c' h$ from below on this region and is nonnegative elsewhere. This proves the claim.

Write $R_k=(H_k-E)^{-1}$. For a vector $\Psi$ with residual $\xi=(H-E)\Psi$ the annihilation identity is
$$
                   a(k)\Psi=R_k\,[a(k)\xi-g P_x v(k)\Psi] .           \tag{4}
$$
Use (4) for eigenvectors or bounded spectral packets, and analogously with the infrared restriction. To justify it, test first against finite-sector functions away from $h(k)=0$ and the boundary $A=x$. Removing the boson from the kinetic term gives $K_k$. In the field the removed boson either was already present, giving the field compressed to $A>x$, or was just created, giving $P_x v(k)$. This proves the weak equation sector by sector. Both annihilated vectors are locally square integrable away from $h=0$ by the bound on $\sum h$, since the residual also has finite form norm. For almost every fixed $k$ the identity extends on a graph core of $H_k$ using countably many tests on compact boxes in $A>x$. Finite sectors cut off away from the boundary and large kinetic energy are such a core by truncation for $K_k$ and the relative field bound. Self-adjointness and the lower bound now give (4). No total number bound at zero was assumed.

## 3. Existence at the bottom without a gap

Take a normalized spectral packet $\Psi_\epsilon$ of $H_\epsilon$ in $[E_\epsilon,E_\epsilon+\epsilon^3]$, for $0<\epsilon<1$. Its residual has norm and $(K+1)^{1/2}$ norm $O(\epsilon^3)$ by the form estimates. With $\mathscr N$ the number operator, (4) gives
$$
 \begin{aligned}
 \|\mathscr N^{1/2}\Psi_\epsilon\|
 &\le C\epsilon^{-1}
       \|\mathscr N^{1/2}(H_\epsilon-E_\epsilon)\Psi_\epsilon\|
    + C |g|\left(\int_{h\le\Lambda}\frac{dk}{x\min(h,1)^2}\right)^{1/2}\\
 &\le C'(\epsilon^{3/2}+|g|).
 \end{aligned}
$$
Indeed on the restricted space $\epsilon\mathscr N\le\sum h\le C K$. The integral is finite by (2).

Extend by zero. The infima $E_\epsilon$ decrease to $E$ as $\epsilon\downarrow0$, since the restricted spaces exhaust a form core by dominated convergence in the kinetic norm. Consequently $\|(H-E)^{1/2}\Psi_\epsilon\|\to0$ in the full space. The projection onto the vacuum sector has norm squared at least $1-C(\epsilon^{3/2}+|g|)^2$. This sector is finite dimensional. For sufficiently small $|g|$ a weakly convergent subsequence therefore has nonzero limit. Testing against the range of $(H-E)^{1/2}$ shows that this limit lies in $\ker(H-E)$.

For **every** normalized ground vector $\Psi$, (4) with zero residual and (2) give $\langle\mathscr N\rangle\le C g^2$. In particular vacuum projection is injective on the ground space for small $|g|$. Its dimension cannot exceed that of the core.

## 4. Uniform transverse size

On $h\le\Lambda$ one has $\|R_k\|\le C_\Lambda/h$. At fixed $x$ the domain in the remaining momenta is independent of $p$. The form derivative of $H_k$ is multiplication by
$$
                     2(P+p)/(A-x)+2p/x .
$$
The first term is bounded in absolute value by a constant times $K_k$ by $m_*>0$. The field estimate gives $K_k\le C(H_k-E+1)$ as forms. The resolvent identity, or differentiation of the forms on this common domain, gives
$$
          \|\partial_p R_k\|\le C_\Lambda(1+|p|/x)/h^2 .               \tag{5}
$$
For example the sandwich of the first term between two resolvents is bounded by a constant times $\|R_k\|+\|R_k\|^2$. Locally at fixed $x,p$ the shifted kinetic forms are equivalent by the positive core mass, justifying the difference quotient.

For a normalized ground state use (4) and the bounds on $v$. Since $x\le h$ and $|p|/x\le\sqrt{h/x}$,
$$
              \|\partial_p a(k)\Psi\|\le
                    \frac{C_\Lambda |g|}{\sqrt x\,h\sqrt{xh}} .
$$
The derivative vanishes away from the support, with the weak derivative convention of §1. Hence
$$
 \int x\|\partial_p a(k)\Psi\|^2\,dk\le
        C_\Lambda g^2\int_{h\le\Lambda}\frac{dk}{x h^3}
                         \le C'_\Lambda g^2 .                          \tag{6}
$$
This integral equals the sum of weighted derivative norms in all Fock sectors. The weight matters. The same majorant without $x$ has a logarithmic divergence from $h\downarrow0$.

To identify the radius, Fourier transform each independent $p_i$ to a transverse position $b_i$ relative to the core. The core is at zero and the momentum center at $\bar b=\sum_i x_i b_i$. The ordinary momentum-weighted overlap has constituents at $b_i-\bar b$ with weights $x_i$ and a core at $-\bar b$ with weight $A$. Its pointwise second moment is
$$
       A|\bar b|^2+\sum_i x_i|b_i-\bar b|^2
         =\sum_i x_i|b_i|^2-|\bar b|^2\le\sum_i x_i|b_i|^2 .
$$
Plancherel and (6) prove the bound. It holds uniformly on the entire ground space, so averaging over spin or polarizing gives the same order for all entries of the signed moment. This controls relative motion. A nonpointlike core, interaction currents and gravity contributions beyond the overlap are separate terms.

## 5. Conditional application to lifting

In string units let $Z_{\rm str}>0$ be fixed and $\Delta(g)=E(g)-Z_{\rm str}^2\ge0$. Suppose $\Delta\to0$ at zero coupling and $\Delta$ is locally absolutely continuous for $0<g<g_0$. The latter follows for example if the forms vary locally Lipschitzly relative to a fixed common kinetic form, by the uniform expectation bound on minimizing packets. Suppose a positive gap has the long-pole [Ward relation](lightfront.md#5-consequences-in-string-units) almost everywhere and its signed coefficient is given by the overlap above plus uniformly bounded terms. In particular we require the soft derivative at the bottom, even in the presence of neutral radiation.

On each positive component,
$$
                \frac{d}{dg}\left(\frac1{g^2\Delta}\right)
                                  =\frac{h_{\rm str}}{g^3} .
$$
The coefficient is bounded by §4 and the assumed residual bound. The left endpoint cannot be positive, since the integral there would be finite and continuity would force $\Delta\to0$. At a zero left endpoint, integration from any fixed interior point gives $1/\Delta=O(1)$, again impossible. Thus $\Delta=0$ throughout the interval of these hypotheses. This works with level crossings satisfying the almost everywhere relation.

The [checks](checks/soft_cloud.py) verify the recoil identity, soft integral powers, arbitrary-occupation momentum center formula in sample sectors and the inverse-gap estimate. The argument leaves open the derivation of (1) or suitable replacements for (3)–(6) in quantum gravity. In particular the assumptions about soft source regularity and bounded residual moments cannot be inferred from the free string degeneracy.
