# The additional integral contribution at the four cusps

This is the boundary calculation for [the global theorem](threefold.md).
We work on a single full modular region per variable. A cusp
pattern has one distinguished variable, called slot 0, and
three other slots $1,2,3$. There are four choices of slot 0.
Each contributes
$$
 \frac{\pi^8}{10368\cdot8!}\,L^8
          +O(R^{15}\log^4(2R)),\qquad R=8\sqrt L.         \tag{1}
$$

## 1. Four forced zeros

In the case $m=4$ of [the region separation](threefold.md#4-where-a-second-leading-term-is-possible),
take slot 0 to be the one with the largest $\ell_j$. Index
words by the subset of plus letters. The empty word and the
three singletons other than slot 0 have width below one, so
their integral entries vanish. Their normalized entries
vanish too, as do the complementary normalized entries by
self-duality. The four remaining opposite word pairs must all
be nonzero by spanning.

Write $u=a_y h$ for the tensor **before** the upper unipotent
translation. The eight nonzero entries are
$$
 u_{\{0\}}=A,\quad u_{\{j,k\}}=C_i,\quad
 u_{\{0,i\}}=B_i,\quad u_{\{1,2,3\}}=D,
 \qquad \{i,j,k\}=\{1,2,3\}.
$$
The entries $A,C_i$ are unchanged by translation, since their
proper subsets have zero entries. Thus they are nonzero
integers. For fixed values put $P=|A C_1 C_2 C_3|$.

The product of their four natural widths is $R^4/Y_0$.
This follows since the sum of the four signed weights is
$(-2,0,0,0)$ in central-first order. Hence
$$
 P\ll R^4/Y_0,\qquad R^{F(\ell)}=Y_0/R^4\ll 1/P.
$$
By the per-region estimate (8) of the global theorem,
all $m=4$ regions containing any such label with $P>R$
give $O(R^{15})$ per region. It suffices to count $P\le R$.

## 2. The fixed-integer calculation

We now enlarge the parameter range, keeping these zeros
and $P\le R$ but dropping the $m=4$ condition temporarily.
At a solution set
$$
 t_0'=-AD,\qquad t_i'=C_i B_i\quad(1\le i\le3).
$$
All four are positive, and $Q=2\sum t_i'$. Conversely take
any such four numbers with $\sum t_i'\le L/2$, so $D$ and
the $B_i$ are determined. The complementary equations give
unique positive imaginary parts
$$
 y_i=\frac{\sqrt{t_0't_i'}}{|A C_i|}\quad(1\le i\le3),
 \qquad y_0=\frac{\sqrt{t_0't_1't_2't_3'}}{P}.             \tag{2}
$$
Indeed $y_0/(y_1 y_2 y_3)=|A/D|$ and multiplying this
ratio by $y_i^2$ gives $|B_i/C_i|$.

Let $x_i$ range independently in $(-1/2,1/2)$, including
$i=0$. We count integer points in the remaining **eight**
output coordinates of $v=n_x u$. These are the translated
$B_i,D$, the three triples containing 0, and the full word.
The Jacobian in $(B_1,B_2,B_3,D,x_0,x_1,x_2,x_3)$ has absolute
value
$$
 2|D B_1 B_2 B_3|.                                        \tag{3}
$$
To verify this, act on the differential by $n_{-x}$,
which is triangular of determinant one on the eight possible
output differences and removes the common $n_x$.
At $x=0$ the first four input columns give the identity in
the first four rows and vanish in the last four rows. The
last four rows on the $x$ columns are
$$
 \begin{pmatrix}
 C_1&0&B_3&B_2\\ C_2&B_3&0&B_1\\ C_3&B_2&B_1&0\\
 D&0&0&0
 \end{pmatrix}.
$$
This proves (3), also checked [symbolically](flux_volume.py).

Every such solution is isolated. For fixed $v$ the four
zeros force the same pattern at **every** solution by
downward closure and self-duality. The entries $A,C_i$ stay
fixed, so all solutions are parametrized as above locally,
allowing $x$ in an open neighborhood and omitting reduction
and the square cutoff. The Jacobian (3) excludes any variation
at fixed $v$, and (2) determines all heights. Connectedness
of the solution set upstairs now gives uniqueness, so there
is no multiplicity factor in the volume calculation. Distinct
choices of slot 0 are disjoint since precisely one singleton
is nonzero.

All eight output coordinates are $O(R^2)$ since
$|A|,|C_i|\le R$, $|D|,|B_i|\le L/2$ and $x$ is bounded.
The fixed-format lattice estimate of the main proof gives
volume with error $O(R^{14})$ for each fixed integer tuple.
Substituting $t'$ in (3), the volume is
$$
 \int_{\sum t_i'\le L/2,\ t_i'>0}
     \frac{2}{P^2}\prod_{i=0}^3 t_i'\,dt_0'\cdots dt_3'
       =\frac{2(L/2)^8}{8!\,P^2}.                          \tag{4}
$$
The integral equality follows by successive one-dimensional
beta integrals. The $x$ box has volume one.

## 3. Restoring the cutoffs

For upper bounds one can use the closed $x$ box in §2 with
the same volume and error. For lower bounds restrict also
to $t_i'>2R^{3/2}$ for each $i$. The volume lost from (4)
is $O(R^{15}/P^2)$, since integrating one factor $t_i'$
up to $2R^{3/2}$ costs $O(R^3)$ while a full such integral
has size $O(R^4)$. The lattice error stays $O(R^{14})$.
These lower points satisfy $y_i>1$ for all $i$ by (2),
and $y_0>4R^2$ since $P\le R$. They are reduced and outside
the $m=0$ regions, where $\prod Y_i\le R^2$ forces
$y_0<2R^2$. Any included points with $1\le m\le3$ cost
only the already bounded error. This sandwiches the $m=4$
count without adding the ordinary-volume contribution twice.

There are $O(R\log^3(2R))$ signed nonzero tuples with $P\le R$
by three harmonic sums. Dyadic summation thus gives
$\sum_{P>R} P^{-2}=O(R^{-1}\log^3(2R))$, with each tuple
counted. Summing (4) and its errors, the main coefficient is
$$
 \frac{2}{2^8\,8!}(2\zeta(2))^4
 =\frac{\pi^8}{10368\cdot8!}.
$$
This proves (1).

Finally the limit distribution of the logarithmic heights
on this part follows from (2). First restrict to any fixed
finite collection of the signed integer tuples and require
$t_i'\ge\epsilon L$ for all four entries. Then $y_0$ is of
order $L^2$ and the other three are of order $L$. The same
volume estimate shows that the discarded leading proportion
tends to zero as the tuple range grows and $\epsilon$
decreases to zero. This proves concentration at the indicated
permutation of $(2,1,1,1)$.
