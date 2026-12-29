# A cyclic braid and two ways of combining the same sheet charge

**29 December 2026.** Work in the affine parent model of the [order-five island](rr-link.md) and use the magnetic conventions of [the right rotation calculation](symmetry.md). The forward product of five images can have trivial holonomy even for the proposed generator of sheet charge. Simply exchanging two cuts need not be an available operation. Here we keep the cyclic order throughout.

* If the rank-one configuration closes, repeating the same local monodromy at each position gives a closed braid for every rank. At least one of ranks one and two has a magnetic character of order divisible by five. If rank one has order prime to five, the rank-two character detects $Q=m/5$ directly.
* We construct a competing, associative composition using a change of frame of order five. It gives the same rank labels in the reduced Ramond–Ramond (RR) charge group, while **all** the exterior readings vanish. Even prescribing the exact integral shear separately at each rank does not suffice if the translation may change.

These statements concern flat transport with an auxiliary circle, together with a smooth return flux. They do not assert that either rule describes physical junctions in the six-dimensional vacuum. For the distinction between local products, closing conditions and physical junctions see [Dierigl–Ruiz, §3.2, especially (3.7)–(3.8)](https://arxiv.org/pdf/2605.18952v2#page=16). Their paper motivates the network test. We use an affine group with continuous translations here.

## 1. A closed configuration without a raw interchange

Use $g=(\iota(w/5),G)$ on the parent vector torus, with
$$
    \iota(v)=(v,c(v)\theta),\qquad
    G=T_\theta(R\oplus S_+)T_{-\theta},\qquad
    T_b(v,a)=(v,a+c(v)b).
$$
All symbols and lattices are as in [the link test, §2](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet). In particular $w=J\rho$, $x=Jm$, $b=-dy^1-dy^2+2dy^3-dy^4$ and $g^5=1$ on the torus. Use $Z=(1-S_-)^{-1}$ on odd forms. Let $H$ have linear part $T_b$ and arbitrary translation $(z,u)$. For a positive integer $r$ take
$$
        X_j=g^j H^r g^{-j},\qquad
        P_r=X_0 X_1 X_2 X_3 X_4=(H^r g)^5g^{-5}.                    \tag{1}
$$
The linear part of $P_r$ is trivial since the orbit of $b$ sums to zero.

Take a disk with five punctures. With basepoint on the boundary, a cyclic braid acts on its free generators by
$$
    x_j\mapsto x_{j+1}\quad(j<4),\qquad x_4\mapsto p^{-1}x_0p,\qquad
                    p=x_0x_1x_2x_3x_4 .
$$
This follows by four successive elementary Artin operations in the convention checked [here](checks/braided_orbits.py). The boundary word is fixed and the fifth power is conjugation by $p^{-1}$. Suspend this braid around an auxiliary circle, using the convention that conjugation by the longitude implements the displayed action. The punctures trace a single closed curve. Set the longitude holonomy to $g$ and the meridians to $X_j$. The closing relation at the last puncture is exactly
$$
                       [P_r,H^r]=1
               \quad\Longleftrightarrow\quad [P_r,g]=1 .            \tag{2}
$$
Indeed cyclic rotation conjugates the product by $X_0^{-1}$. This checks all relations of the mapping torus. No permutation at fixed meridian labels has been imposed.

Write $\sum_{j=0}^4 R^j z=Jy$ with $y\in A_{\mathbb R}$, $A=A_4$. The translation of $H^r$ has Neveu–Schwarz (NS) part $rz$ and RR part $ru+\binom r2c(z)b$. By the [ordered product formula](symmetry.md#3-what-a-pair-of-ordered-readings-would-imply) the latter drops out. In additive notation,
$$
       P_r=r\iota(Jy)+(0,r c(w)Zb+r^2 c(Jy)Zb).                    \tag{3}
$$
Thus the result even allows an arbitrary RR translation at each rank, with the same $rz$ and shear $rb$. In particular it is unchanged by conjugating the local representative by a translation. Conjugation by the shear $T_{rb}$ now gives the closing condition
$$
                         r^2 c(Jy)b\in L^0,                          \tag{4}
$$
where $L^0$ is the integral even-form lattice. Closure for $r=1$ implies it for all $r$. We impose that first closure below.

## 2. A return flux in the original outer frame

Recall that the fixed graph $\iota(JA_{\mathbb R})$ has period lattice $\Lambda=5E$, where $E=A^*+\mathbb Z\rho/5$. Its elements with zero NS part on the torus are indexed by $A/\Lambda$, of order 25. They exhaust the pure RR fixed translations since $1-S_+$ has Smith factors six ones and two fives. Hence (2)–(3) put $P_r$ in the graph. In fact the $c(w)Zb$ term represents $[m]$ and (4) makes the last term fixed because $c(Jy)$ intertwines the two spin actions.

In this affine structure group each of these flat configurations admits a southern disk with the original longitude $g$. Choose $v_r$ with $\iota(Jv_r)=P_r$ modulo periods. On the product of the southern disk with the auxiliary circle use transition $g$ around the circle and translation-valued connection
$$
                 \iota(Jv_r)\,f(s)\frac{d\phi}{2\pi}.
$$
Here $s$ is radial distance, $f$ equals one near the boundary and is proportional to $s^2$ near zero. Use the angular orientation of the northern boundary word and the sign convention in which integration gives translation holonomy. The connection is smooth at the center and compatible with the longitude because the vector is fixed linearly by $G$. Its collar is flat with exactly the prescribed commuting boundary pair. Flat bundles with connection with the same based holonomy are identified there by parallel transport. Gluing gives a sphere family punctured along the closed braid, with integrated return flux $v_r$ up to the orientation of the southern disk. The ambiguity in the lift of that flux is an ordinary period.

This is a construction over a circle with infinite cyclic fundamental group, even though its longitude acts by an element of order five. Filling a representation disk or imposing a finite action on a core is extra information. In particular if one were to require $H^r g$ itself to have order dividing five, (1) would impose $P_r=0$. The mapping torus alone does not impose this relation.

## 3. The rank-one and rank-two test

The matrix of $y\mapsto c(Jy)b$ has nonzero Smith factors $1,1,1,4$. By (4) at rank one, $s=4y\in A$. In particular $20P_r=0$. For the order-five part identify the pure RR fixed subgroup by
$$
 \pi(a)=(\rho\cdot a,m\cdot a)^t\bmod5,\qquad a\in A,
$$
where the pairing uses the Cartan matrix. This gives coordinates on $A/\Lambda$, with $\pi(m)=(0,4)^t$. In the same coordinates the map $a\mapsto(0,c(Ja)Zb)$ has matrix
$$
 D=\begin{pmatrix}1&4&1&2\\1&1&0&3\end{pmatrix}
    \qquad\text{modulo five}.
$$
For example identify $5c(Ja)Zb\bmod5$ with $c(Ja')t\bmod5$, where $\theta=t/5$. Each solution $a'$ has $\pi(a')=Da$ by the four column checks. Write $\pi(s)=(a,f)^t$, so the first coordinate of $Ds$ is $-a+2f$.

Let $p_r$ be the two coordinates of $4P_r$. Equation (3) becomes
$$
          p_r=r\,U+r^2 V,\qquad U=\pi(s)+4\pi(m),\qquad V=Ds .
$$
Then $(p_1)_1=2f$ while $4p_1-p_2=2U$, giving the dressing-independent identity
$$
                  \boxed{4(p_1)_2-(p_2)_2-(p_1)_1=2\bmod5.}         \tag{5}
$$
The two readings cannot both have order prime to five. If $p_1=0$ then $(p_2)_2=3$, so $4P_2$ pairs with $Q$ by $3/5$ in the positive pairing convention. More generally at most one nonzero rank modulo five can have $p_r=0$, since otherwise $U=V=0$. Among the 625 residues of $s$, 525 have no such rank and 100 have one.

These consequences use different physical hypotheses.

* If both readings are physically realized and the magnetic subgroup is preserved by the [right rotation](symmetry.md#2-no-bounded-denominator-hypothesis), it contains $[m]$. In fact $(a,f)\mapsto(a,f+3a)$ generates the fixed line from any nonzero vector by taking differences when needed. Thus the common kernel is contained in $E$.
* If both annihilate the perturbative lattice $E$ one needs no rotation. They then belong to $\langle[m]\rangle$, and at least one generates it. If in addition $P_2=2P_1$, (5) forces $P_1=[m]$. Indeed $(p_1)_1=0$ and $(p_1)_2=1$.

A deduction of W17 from this test needs the corresponding physical magnetic premise and qualifying particles on $E$ at the same coupling.

## 4. Screening at all ranks with a different product

There is an integral frame giving a less artificial single-rank cancellation than a freely chosen displacement. Let $e_i$ be the four simple coordinate vectors. Multiply in the order $2,3,1,4$ the right reflections and their Clifford factors
$$
       V_i=1+(Je_i)(Je_i)^t L,\qquad W_i=c(Je_i)
$$
with $L$ the split NS pairing. Denote the products by $V,W$. They have order five, commute with $R,S$ respectively, and $Wc(v)=c(Vv)W$. Put $u_b=5Zb$. In odd mask order the finite checks give
$$
   Wu_b\equiv u_b\bmod5,\qquad
   \delta=\frac{t+u_b-Wt}{5}=(-1,1,1,0,-1,0,-1,0)^t.
$$
Take the integral linear map $B=T_\delta(V\oplus W_+)$ with zero translation. It satisfies $B^5=1$. Set
$$
                       F_r=B^r g B^{-r}g^{-1}.
$$
Then $F_1$ has linear part $T_b$. Indeed conjugation changes $\theta$ to $W\theta+\delta=\theta+Zb$, and $(1-S_-)Zb=b$. The NS displacement is $(V-1)w/5$, nonintegral. By construction
$$
         (F_r g)^5g^{-5}=1,\qquad
         F_{r+s}=B^r F_s B^{-r} F_r .                               \tag{6}
$$
The second identity is the associative rule for the pairs of rank and transition, with the next factor expressed in the changed frame. Here $F_5=1$ and the linear part of $F_r$ is the shear by
$$
        b_r=\sum_{j=0}^{r-1}W^j b,\qquad
        [b_r]=r[b]\ \text{in }L^1/(1-S_-)L^1 .
$$
Indeed $W$ commutes with $S_-$ and $Z(Wb-b)$ is integral. These are the same reduced RR labels as under ordinary stacking. But $F_2\ne F_1^2$. Inserting $F_1$ as $H$ in (1) gives zero at rank one and order five at ranks two, three and four. Inserting $F_r$ as the single local factor at rank $r$ gives zero at every rank by (6). Both choices obey the cyclic closing equations.

One can even prescribe the integral shear $rb$ separately at every rank. Replace $B^r$ in the conjugation defining $F_r$ by
$$
        B_r=T_{\delta_r}(V^r\oplus W_+^r),\qquad
                \delta_r=(t+r u_b-W^r t)/5 .
$$
This is integral by the two residue identities. It changes $\theta$ to $\theta+r Zb$, giving the desired linear part. The NS displacement is now $(V^r-1)w/5$, which already at rank two differs modulo periods from $r(V-1)w/5$. These separately framed representatives need not obey the exact twisted rule (6).

The change of frame $B$ does **not** normalize the fixed cyclic orbifold action. Its conjugate of $g$ changes the RR shear. The twisted construction is a control on what follows from a reduced charge and closure alone. Establishing such a frame change as a dynamical operation would need an interface or another physical realization. Conversely the ordinary composition test needs a physical way to repeat the local factor with its NS translation fixed additively. Neither input follows from a formal braid.

### Checks

The [script](checks/braided_orbits.py) verifies the free-group braid, (3) on an affine basis for ranks one and two, the Smith test, the finite residue maps, (5), and both frame changes including their integral lifts. It uses exact integer and rational arithmetic throughout.
