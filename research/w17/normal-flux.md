# Exterior readings at a fixed primitive D6 normal

**29 December 2026.** Use the [extended cyclic link](total-clutch.md) with the full flux $c=m$ modulo $\Lambda=5E$ and the initial reduced odd label $[b]$ in $L^1/(1-S_-)L^1$. Allow any primitive integral **one-form** representative $h$. We determine all possible exterior characters in the affine model. At one normal the set is finite. Across primitive normals with this very same label, the denominators are unbounded.

Write $Jt=(t,\beta(t))$ for $t\in A=A_4$ in simple coordinates, so $\beta(t)=-B^t t$ in the [Clifford frame](rr-link.md#2-a-parent-flux-and-one-unfluxed-sheet). This is a unimodular map onto one-forms. In this note $t$ specifies the normal, with $h=\beta(t)$, and
$$
                  N_t=\tfrac12 t^2,\qquad
                  \xi_t=e_1+\frac{t}{N_t}.
$$
Here $e_i$ are the simple coordinate columns. Put
$$
 \mathcal B=\{a\in A:Da=0\bmod5\},\qquad
 D=\begin{pmatrix}1&4&1&2\\1&1&0&3\end{pmatrix}.
$$
For $v\in A_{\mathbb R}$ write $[v]$ for its magnetic character in $A_{\mathbb R}/\Lambda$.

## 1. Exact set at one normal

The possible readings are
$$
          \boxed{\quad [m]+\{[a+j\xi_t]:a\in\mathcal B,\ j\in\mathbb Z\}.\quad}       \tag{1}
$$
The group in braces is cyclic of order $5N_t$. The denominators of the real NS periods $y$ in $A$ are precisely the positive divisors of $N_t$. Every choice in (1) can be realized by the [single cyclic braid](braided-orbits.md#1-a-closed-configuration-without-a-raw-interchange) with the specified total flux. There is no physical realization assertion in this count.

**Proof.** Write $Z=(1-S_-)^{-1}$ on odd forms and use $Z$ also for its even analogue. Clifford action by $Ja$ intertwines the two. By [the total flux formula](total-clutch.md#2-the-relative-class-of-the-two-disks), since $[h]=[b]$ as odd labels, we need exactly
$$
                              c(Jy)Zh\in L^0 .                       \tag{2}
$$
Indeed the shift by $\rho$ already contributes $[m]$. Condition (2) implies closure $c(Jy)h\in L^0$ by applying $1-S_+$. In the other direction any $y$ satisfying (2) admits the local displacement $\widehat z=Jy/5$ and the return flux $v=m+y$, with zero local RR displacement if desired.

The degree-two part of closure is $\beta(y)\wedge h$ integral. Complete the primitive $h$ to an integral basis of one-forms. Every coefficient of $\beta(y)$ except that of $h$ is integral, so $y=a+\lambda t$ with $a\in A$. As
$$
                           c(Jt)h=-N_t\,1
$$
for the scalar even form $1$, the degree-zero part says $\lambda N_t=j\in\mathbb Z$. Then (2) is the vanishing modulo integral forms of $c(Ja)Zh-j Z1$. The pure RR class of $Z1$ has coordinates $(1,1)^t=De_1$ by the [matrix check](checks/normal_flux.py). Thus $a-je_1\in\mathcal B$. This proves (1) and the denominator claim since $t$ is primitive.

Use $\pi(a)=(\rho\cdot a,m\cdot a)^t\bmod5$. Modulo five, $\mathcal B$ is spanned by
$$
                    u=(0,1,0,3)^t,\qquad \delta=(1,2,3,4)^t,
$$
with $\pi(u)=(2,1)^t$, $\pi(\delta)=0$. Hence its image among magnetic characters has order five. Also $N_t\xi_t=t+N_t e_1\in\mathcal B$ by applying the scalar Clifford identity to the integral vector $t$. The order of $\xi_t$ modulo $A$ is exactly $N_t$, proving the claimed cardinality. For cyclicity, if $5\nmid N_t$, the two coprime factors suffice. If $5\mid N_t$, use the residue identities
$$
 [\beta(t)]_{\rm odd}=
 (4t_1+2t_2+3t_4)[b]+(2t_2+4t_3+t_4)[k],\qquad
 \pi(t)=(2-N_t,1-N_t)^t\quad\text{when }[\beta(t)]_{\rm odd}=[b].
$$
The first follows on the four basis vectors and the second by the 25 residues in that class. Thus for $5\mid N_t$, $[N_t\xi_t]$ generates the order-five image of $\mathcal B$.

## 2. One electric probe for all dressings, with a sharp growth rate

There is a charge $q_t\in\Gamma$ of norm $O(\sqrt{N_t})$ with
$$
                        q_t\cdot P=4/5\bmod1
$$
for **every** reading (1). Pairing with $P$ means pairing with any lift. Start with $Q_0=(m-3\rho)/5$, which kills $\mathcal B$ modulo one and has the stated pairing with $m$. We can add any $\lambda\in A^*$ without changing those properties. Put
$$
                      L=N_t Q_0\cdot\xi_t\in\mathbb Z .
$$
Since $t$ is primitive, choose $\lambda\cdot t=-L$ with $\lambda\in A^*$. Then $q_t=Q_0+\lambda$ also kills $\xi_t$ modulo one.

For the size bound take the real solution $-Lt/t^2$ of norm $O(\sqrt{N_t})$. The difference from any integral-dual solution is orthogonal to $t$. For fixed $i$ with $t_i\ne0$, the three vectors $t_i e_j^*-t_j e_i^*$, $j\ne i$, span that hyperplane, using the dual basis. Round the three coefficients of the difference and subtract the resulting integral combination from the integral-dual solution. The remaining error is $O(\sqrt{N_t})$.

For sharpness take
$$
       x_j+i y_j=(-1)^j i(2+i)^j,\qquad
       t_j=(0,x_j,0,y_j)^t,\qquad j\ge1 .
$$
Then $N_{t_j}=5^j$ and $(x_j,y_j)=(1,3)\bmod5$ by the recurrence. They are coprime since a common prime would have to divide $5^j$. Thus these are primitive normals with the required label and achieve the maximum denominator $N_{t_j}$.

For these normals, even asking only for **nonzero** phase on every member of (1) requires norm at least $\sqrt{2N_{t_j}}/5$. Indeed the group in braces has five-power order. If a probe $q\in\Gamma$ is nontrivial on it, its image includes all fifth roots, so some member of the translate has zero phase. Thus the probe must kill this group and be nontrivial on $[m]$. The dual of $A/\Lambda$ is $\Gamma/A^*$ and has order 25. Annihilating the order-five image of $\mathcal B$ leaves five classes, generated by $Q_0$. As $Q_0\cdot e_1=-12/5$, we get $\operatorname{dist}(q\cdot e_1,\mathbb Z)\ge1/5$. Killing $\xi_{t_j}$ then gives $|q\cdot t_j|\ge N_{t_j}/5$, proving the bound by Cauchy–Schwarz. This concerns one probe working against all the choices at a specified normal. It does not assert that one dressing evades every small probe.

## 3. Varying the normal with a prescribed denominator

Fix $d=5^j$, $j\ge1$, and ask which readings arise with $d$ the least denominator of $y$. Write $P=[m+s/d]$, so $s\in A$ is defined modulo $d\Lambda$. The answer is
$$
              Ds=0\bmod5,\qquad \pi(s)\ne0,\qquad
                       N_s=0\bmod d .                              \tag{3}
$$
All three conditions are independent of the representative. The number of readings is
$$
                            500\cdot 125^{j-1},
$$
each of order $5d$.

Indeed the first condition follows from the [total class equation](total-clutch.md#3-the-obstruction), and the second follows from its denominator check. For the third apply $c(Js)$ twice to $h$ using $c(Js)h\in dL^0$. Then $N_sh\in dL^1$, and $h$ is primitive.

Conversely $\pi(s)$ is a nonzero multiple of $(2,1)^t$. Since $\rho\in\Lambda$, replacing $s$ by $s+d l\rho$ lets us impose $N_s=0\bmod5d$ by choosing $l$ modulo five. Indeed $s\cdot\rho$ is a unit at five. Also $[\beta(s)]_{\rm odd}=(m\cdot s)[b]$ by the two basis vectors of $\mathcal B$ modulo five. Choose $a$ inverse to $m\cdot s$ modulo five and a primitive one-form
$$
                              h\equiv a\beta(s)\pmod{5d}.
$$
To obtain a primitive lift, keep a coefficient prime to five and adjust another by multiples of $5d$ to be coprime to it, using the Chinese remainder theorem. The reduced label is $[b]$. Since $5Z$ is integral, the scalar Clifford identity gives
$$
                      c(Js)Zh\equiv -aN_s Z1=0\bmod d L^0 .
$$
Thus $y=s/d$ satisfies (2), proving sufficiency.

There are twenty starting residues in $\mathcal B$ modulo five off the line of $\delta$. All have $N_s=0\bmod5$. Their fourth partial derivative for $N_s$ is nonzero modulo five since it is $1$ at $u$ and zero at $\delta$. Thus each step from $5^k$ to $5^{k+1}$ has $5^3$ lifts preserving divisibility of the norm, solving linearly for the last digit. Finally the passage from $A/dA$ to $A/d\Lambda$ gives 25 choices per residue. The order follows from $\pi(s)\ne0$.

## 4. Four explicit normals generate the entire allowed subgroup

The group generated at this denominator is exactly
$$
                     \frac{(1/d)\mathcal B}{\Lambda},
       \qquad \text{of order }d^4 .                                \tag{4}
$$
It contains $[m]$, since $dA\subset\mathcal B$. Necessity follows from (3). For sufficiency start with four columns
$$
                      u,\quad u+\delta,\quad u-\delta,\quad u+5e_1 .
$$
For each column $s$ change only coordinate four by successive digits from $5^1$ to $5^j$, obtaining $N_s=0\bmod5d$. Use digits $0,\ldots,4$. Each resulting column is primitive by the first three entries. Each has $[\beta(s)]_{\rm odd}=[b]$, so we can use $h=\beta(s)$ itself and $y=s/d$.

Let $M_j$ be the four columns $s+dm$ of the actual readings multiplied by $d$. Their reductions span the two-dimensional space $\mathcal B\bmod5$. At $j=1$ the fourth entries of the lifted $s$ are $18,22,19,23$, giving $\det M_1=-325$. For $j\ge2$ the columns of $M_j$ are unchanged modulo 25 from those four lifted $s$ at $j=1$, whose determinant is $-75$. The determinants agree modulo 125 because each first-order change has a factor 25 and every three-row minor vanishes modulo five. Thus the determinant always has five-adic valuation two. This is exactly the five-part of the index of $\mathcal B$ in $A$. The column span therefore has prime-to-five index in $\mathcal B$ and surjects to $\mathcal B/d\Lambda$, a five-group. This proves (4).

As $j$ grows the union contains every character of five-power order, since $\mathcal B\supset 5\Lambda$. Hence even without a rotation assumption these groups have trivial common electric kernel. This last observation requires access to the specified **different** link data. The existence of one physical sheet in a reduced class would not realize every algebraically allowed choice.

The [script](checks/normal_flux.py) checks the Clifford and lattice identities, the finite representatives, the Gaussian sequence through $j=25$ and the four-column calculation through $j=12$. The arguments above give the statements for all $j$.
