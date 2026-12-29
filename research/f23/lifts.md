# Two further charge exclusions for mixed sextic flux

**Result pending independent review.** Use the two remaining
non-Fermat disks of the [three-value bound](mixed.md). Write
$AG=k b(p)/2$ for the projection there. The following conditions
are necessary throughout those disks, with no new comparison
assumption.

| Row | Centre in $a=m^6$ | Previous $|k|$ | Now | Additional required Hodge components |
|---|---:|---|---|---|
| 12 | $1000000$ | 3, 9, 15 | 3, 9 | every order-two character |
| 13 | $-23887872000$ | 1, 3, 5 | 1, 3 | some character of type $000222$ |

For row 13 at $|k|=1$ every character of type $000222$ and
$000024$ must occur. In particular an invariant period equality
would leave further Hodge conditions to decide.

Use the [character basis and quantization argument](blocks.md).
Write $\zeta=e^{\pi i/3}$, $\mathcal O=\mathbb Z[\zeta]$,
$\operatorname{Tr}(x)=2\Re x$. Measure costs by $1296 Q$ on each
real summand. Thus the total allowance is $281880$. A pair of
nonreal conjugate characters counts **once**, using both components
in its cost.

## 1. The remaining character tests

A character is a tuple $l=(0,l_1,\ldots,l_5)$ modulo 6 with
$\sum l_i=0$ modulo 6. A type is the sorted tuple minimized over
simultaneous translations. For a type representative $l$ define

$$
 h_j=[t^j]\prod_{i=0}^5(1-\zeta^{l_i}t)\pmod{t^6-1}.
$$

Given $y=(y_i)_{0\le i<d}$ in the character basis, write
$w_j=\sum_i y_i h_{j-i}$ with cyclic indices. Then $w_j$ is
$1296 Q(G_\chi,T^j e)$ and $\sum_i\bar y_i w_i$ gives the
single-character Hermitian cost. Use twice this number for a
nonreal pair. Under a common shift of labels by $s$, the new
$h_j$ and $w_j$ acquire $\zeta^{sj}$, and $y_i$ acquires
$\zeta^{si}$. Indeed the phase of an exponent lift in the period
formula changes from $b$ to $b-s$. Permutations change only
the order of the gamma factors. These transformations also
describe the change of marked bases upon relabelling the
distinguished coordinate. Multiplication by a common unit has
no effect on the coefficient lattice or cost.

The following table exhausts the types. A digit string is a
type, so multiplicities count characters before pairing. The
grades are $\sum_i\alpha_i/6-1$ over the lifts
$\alpha_i\equiv b+l_i\bmod6$ taking values in $1,\ldots,5$.

| Type | Number | Grades | Allowed in row 12 | Allowed in row 13 |
|---|---:|---|---|---|
| 000000 | 1 | 0,1,2,3,4 | projection | projection |
| 000033 | 15 | 1,2,2,3 | $c(5,4,1,2)$ | 0 |
| 000222 | 20 | 1,2,3,2 | 0 | $u(2,4\zeta,3\zeta^2,\zeta^3)$ |
| 000024 | 30 | 1,2,3 | 0 | $v(21,19,21)$ |
| 002244 | 30 | 2,2,2 | free | free |
| 000015 | 30 | 1,2,3 | 0 | 0 |
| 000114, 000255 | 60 each | 1,2,3 | 0 | 0 |
| 001122 | 90 | 1,2,3 | $z(13,6\zeta,2\zeta^2)$ | 0 |
| 000123, 000345 | 120 each | 1,2 or 2,3 | 0 | 0 |
| 001335, 001344 | 180 each | 2,2 | free | free |
| 001245 | 360 | 2 | free | free |

Here $c$ is integral, $u,v,z\in\mathcal O$ and free means any
Eisenstein coefficient vector as far as these period tests are
concerned. Conjugate characters must always agree by conjugation.
The respective costs for $c,u,v,z$ are $42c^2,28|u|^2,
688|v|^2,228|z|^2$. For either free rank-two type, $|h_1|=1$
and the cost of $(x,y)$ is

$$
 4\big(|x|^2+|y|^2+\Re(h_1 x\bar y)\big).                 \tag{1}
$$

This is at least 4 for nonzero integral coefficients. If both
are nonzero use $|x|^2+|y|^2-|x||y|\ge1$.

Only the order-six exclusions remain to explain after
[the tests on the whole disks](mixed.md#5-uniqueness-reality-and-the-character-restrictions).
Use one representative of each pair of inverse types. Write
$y=r+\zeta s$ with $r,s$ integral. For each exponent lift of
sum 12 on $l$, take the real and imaginary parts of its period
on $y$. For lifts of sum 12 on $-l$ take them on $\bar y$.
The character cost on $(r,s)$ is the integral real Gram matrix
obtained using $\operatorname{Tr}(\zeta^{e-f} h_{j-i})$
between slots $(e,i),(f,j)$, where $e,f=0,1$ label the two
coefficient lists. [order6.py](order6.py) applies
[the bounded short-relation check](blocks.md#3-integer-tests-with-verified-inequalities)
to this matrix at cap $10^6$ and scale $10^{22}$, using the same
whole-disk variation bounds. Only type $001122$ at row 12
retains any rows. Both retained rows are multiples over
$\mathcal O$ of the vector shown in the table. They need not
actually be Hodge.

## 2. Congruences from the integral pairing

Let $J=J[2]\times J[3]$ with factors of order 16 and 81.
Use $e_i=u_i u_0^{-1}$, $1\le i\le4$, for coordinates on $J$,
where $u_i$ are the coordinate scalings. These four generators
give $J\simeq(\mathbb Z/6)^4$. An element of their span equal
to a diagonal scaling has exponent zero in position 5 and is
therefore trivial. The character $l$ takes values $\zeta^{l_i}$
on $e_i$. Write $l=\alpha+\beta$ with $\alpha=3l,\ \beta=4l$.
For the trivial character take $w_{0,j}$ from
[the projection table](periods.md) times $k$, including the
factor $1/2$ in the projection.

The numbers $Q(G,gT^je)$ are integers by the shift. Their
finite Fourier sums over $g\in J$ are $w_{\alpha+\beta,j}$,
since projecting to a character in the first argument is
equivalent to projecting to its inverse in the second.
Inverting in just one factor at a time gives

$$
 \begin{aligned}
 \sum_{\beta}\chi_\beta(g)\,w_{\alpha+\beta,j}
     &\equiv 0\pmod {81\mathcal O}
     &&(\alpha\text{ fixed},\ g\in J[3]),\\
 \sum_{\alpha}\chi_\alpha(g)\,w_{\alpha+\beta,j}
     &\equiv 0\pmod {16\mathcal O}
     &&(\beta\text{ fixed},\ g\in J[2]).
 \end{aligned}                                                \tag{2}
$$

Changing $g$ to its inverse covers either Fourier sign convention.
The first sum is rational, using conjugation, so pair its terms
by trace except at $\beta=0$. Split the second into coefficients
of $1,\zeta$. Use all $j=0,\ldots,5$.

Here are the particular consequences checked by [lifts.py](lifts.py).
The notation for a type refers to every character in that type,
using the coefficients of §1.

* At row 12 fix a nonzero $\alpha$. In the first test every
  coefficient, including $c$, is divisible by 3. There are three
  conjugate pairs of type $001122$ and six of type $001335$ in
  this group. If all three of the former vanish, then $9\mid c$.
  If any five of the latter vanish, again $9\mid c$.
  In the second test at $\beta$ of type $000024$ every coefficient
  of type $001335$ is divisible by 4.
* At row 13 and nonzero $\alpha$ the first test again gives
  divisibility by 3 of every coefficient. At $\alpha=0$, if
  every $u$ vanishes then $9\mid k$, which is impossible.
  In the second test at $\beta$ of type $000024$ one has
  $2\mid v$. At $\beta$ of type $000222$ all coefficients,
  including $u$ and the type $001344$ entries, are divisible by 4.

For completeness, it suffices to test the displayed canonical
representatives for the fixed parts. Permutations act on $J$
and take $T$ to $g_0 T$ with $g_0\in J$. At fixed $j$ this
multiplies each Fourier coefficient by a character value on
$g_0^j$, translating the variable in (2) and contributing a
common unit from the fixed part. The type data transform as
in §1. Thus these divisibilities apply to all the required
parts. The extra vanishing tests at row 12 try every five-element
subset of the six pairs.

The matrix check for $Mx=0\bmod m$ starts with $D=mI$.
Adjoin at most 32 rows of $M$ at a time. From the stack $X$,
take a full square block $D$ of integer row combinations by
Hermite form, checking the product $TX$ exactly with integral
$T$. Hence $Dx$ is divisible by $m$ throughout. Check a final
integer matrix $Y$ satisfies $DY=mI$. Every solution has
$x=Yz$ for integral $z=Dx/m$. Row divisibilities of $Y$ are
therefore necessary, even without any assertion about the
optimality of the chosen row operations. To impose vanishing
of slots one may impose only vanishing modulo 81 on those
rows of $Yz$ and repeat the test.

## 3. Positive centre, row 12

For each nonzero $\alpha$ the scalar $c$ is odd. Indeed modulo
2 the signs disappear in the Fourier sum for $w_{\alpha,0}$,
so $9c\equiv63k\pmod2$. By §2 it is an odd multiple of 3.
The cost of the group with this fixed $\alpha$ is strictly
greater than 3402.

* If $|c|>9$, the order-two component suffices for strictness.
  At $|c|=9$ it costs $42\cdot81=3402$. There must be a
  correction from another component since otherwise (2)
  would require $81\mid -6c$, up to sign.
* If $|c|=3$, at least one $001122$ pair and at least two
  $001335$ pairs are nonzero. The former coefficient is divisible
  by 3 and the latter entries by 12. The minimum cost is at least
  $42\cdot9+228\cdot9+2\cdot4\cdot12^2=3582$ by (1).

These 15 groups are disjoint. For $|k|=15$ the remaining
allowance is $281880-1026\cdot15^2=15\cdot3402$, a contradiction.

## 4. Negative centre, row 13

Suppose $|k|=1$ or 5. For every $\beta$ the Fourier sum
$w_{\beta,1}$ is congruent to $-2240k$ modulo $1-\zeta^2$
since all cube roots of unity become 1. This residue is
nonzero in $\mathbb F_3$. Thus every $u$ and $v$ occurs.
Each of the 15 pairs of type $000024$ costs at least
$688\cdot4$ by §2.

We claim that each of the ten conjugate pairs of fixed parts
$\{\beta,-\beta\}$ of type $000222$, including all characters
over that pair, costs **more than 2560**. Take $\beta=000222$.
The table leaves the coefficient $u=4t\ne0$ at $\alpha=0$,
and nine possible type $001344$ pairs with coefficients
$12(a,b)$ by §2. They correspond to the nine edges crossing
between the two triples of positions in $\beta$. Indeed a
nonzero $\alpha$ is described by two positions marked with 3,
allowing a common translation to make the first entry zero.
Only crossing edges have the allowed type here.

Assume the cost is at most 2560. Then $448|t|^2\le2560$ and
every active edge costs at least 576. Divide the second test
in (2) by 4 to get congruences modulo 4. For any $j$, denote
the divided coefficient at $\alpha$ by $r_\alpha$. A comparison
of the sign sums at $g$ and the identity gives, modulo 2,

$$
 \sum_\alpha r_\alpha=0,\qquad
 \sum_{\alpha:\chi_\alpha(g)=-1}r_\alpha=0
 \quad\text{for every } g\in J[2].                              \tag{3}
$$

At $j=0,1$ an edge has divided entries $3(2a+\bar h_1 b)$
and $3(h_1 a+2b)$ with $h_1=\pm\zeta$. They determine
$(a,b)$ modulo 2.

* If $2\mid t$, then $|t|^2\ge4$ and at most one edge can
  occur. By (3) both of its coefficients would be even,
  costing at least $4\cdot576$, which is too much. With no edge
  the $j=0$ test modulo 4 gives $4\mid 3t$, also impossible.
* Otherwise $r_0=3t$ at $j=0$ is nonzero modulo 2.
  Equations (3) require at least three active edges. Indeed
  any one or two distinct nonzero binary characters are
  independent and the sign tests would force zero residues.
  At most three fit, so there are exactly three, their sum as
  characters is zero, and all four residues in (3) are equal
  for each $j$. For three distinct binary labels the only
  possible dependence uses all three. In edge language they
  form a perfect matching. A zero sum means all six vertex
  degrees have the same parity. All even degrees would require
  a triangle, impossible across the two triples.

Now $448|t|^2\le2560-3\cdot576$, so $t$ is a unit and one
can divide by it. Normalize $t=1$. Each edge costs at most
$2560-448-2\cdot576=960$. By completing the square in (1)
its cost is at least $432\max(|a|^2,|b|^2)$. The two residues
at $j=0,1$ are nonzero, so both $a,b$ must be units, since an
Eisenstein norm cannot be 2. For an edge avoiding position zero
we have $h_1=-\zeta$, and for one containing zero $h_1=\zeta$.
In either case (3) gives $a\equiv1$, $b\equiv\zeta\bmod2$.
Thus $a=\pm1$ and $b=\pm\zeta$. The cost forces $b=-h_1a$.
The resulting divided entries at $j=0,1$ are $3a$ and
$-3h_1a$.

In the matching, number the edge through zero last. At the
identity the two tests modulo 4 now say

$$
 1+a_1+a_2+a_3=0,\qquad
 1+a_1+a_2-a_3=0 \pmod4.
$$

For the second, use $r_0=-\zeta$ and divide by $3\zeta$.
The difference contradicts $a_3=\pm1$. The script also checks
all six matchings directly. This proves the claim.

For $|k|=5$ the remaining allowance is
$281880-8600\cdot25=15\cdot688\cdot4+10\cdot2560$.
The counted sets are disjoint and exceed it, proving the second
exclusion.

## 5. Checks and limits

Run [order6.py](order6.py) and [lifts.py](lifts.py) with
python-flint 0.8.0 and assertions enabled, along with the
[earlier checks](mixed.md#7-reproduction-and-audit-boundary).
The order-six test used 780 bits and order 260. A second run
at 1024 bits and order 313 passed through $4+3i,8+3i$ on
the way to 10 and used scale $10^{24}$. It retained the same
two rows in reverse order. These are necessary tests on honest
integral pairings and Hodge classes. No remaining scalar has
yet been shown to give a quantized Hodge flux.
