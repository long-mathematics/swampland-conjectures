# E07 · One and two ranks below the maximum

29 December 2026. Research draft, independent audit pending.
[Fan hypotheses](README.md) · [Exact word list](rank3.md) · [Local checks](deficit.py)

Write $r$ for rank and $h=11-d-r$ for the deficit, where $d\ge3$.
The dimension caps mean $\sum_{K}(n_i-1)\le h$ in **both** pure
and mixed chambers. As usual a pure chamber has only KK marks, and
a mixed chamber has one oscillator. In each row of the theorem all
unwritten KK labels are one.

**Theorem.** With the fixed complete frame hypotheses the following
list is exhaustive up to isometry.

| $h$ | Range | Number | Equal-radius partitions realizing the answers |
|---:|---|---:|---|
|1|$r\ge3$|1|one block of size two and the rest singletons|
|2|$r\ge4$|2|one block of size three, or two blocks of size two, with the rest singletons|

The isometry classes in the last row are distinguished by whether a
label three occurs. All particularly small ranks omitted from the
table with $r\ge2$ are in the [rank-two and rank-three lists](rank3.md).
The proof uses only the words for dimensions seven through nine.

## Local rules

Call an oscillator sign choice pure-colored when the chamber on
the other side of its all-KK wall is pure. Call it mixed-colored
otherwise. At a fixed oscillator $S$ its adjacent KK marks have the
form $S+u_i/\sqrt{n_i}$ for orthonormal directions $u_i$. Changing
one sign across a wall containing $S$ gives the opposite direction,
with length initially unknown. The orthants fill the link as in the
[maximal proof](README.md).

Projecting away $r-2$ common KK rays leaves a rank-two fan in
dimension $D=d+\sum n_i$ over the rays removed. This follows by
iterating the link formula. The needed words are cyclic. Here $S$
denotes an oscillator.

| $D$ | Words |
|---:|---|
|9|$1,1,S,1,S$|
|8|$2,S,2,S,2,S$ and $1,1,2,S,2$|
|7|$1,3,S,3,S,3$ and $1,2,2,1,S$|

Reading the two sides of $S$ shows that the label stays fixed
under a sign flip. Reading one step farther on each side gives
the rule for colors. At $D=9$ the color changes. At $D=8$ it
stays the same, even though the word can be ambiguous. At $D=7$
the color changes for label three, while both signs are pure-colored
for label one. There are no other cases. In particular, given
one mixed chamber and its incoming color the complete oscillator
star is determined. In the applications below the label of a missing
KK mark on a pure-colored wall is also forced.

## One below

Denote by $P_0$ a pure chamber of ones and by $P_2,M_2$ the pure
and mixed chambers with one two. There is no mixed chamber solely
with ones besides the oscillator, because a remaining $S,1$ would
be forbidden at $D=8$. Here and below an all-one pure chamber
can be tested by keeping any two labels and removing the others.

* Across each wall of $P_0$ the new label is two, by the $1,1$
  edge at $D=8$.
* In $P_2$, deleting the two gives one, by the $2,1$ edge at
  $D=8$. Deleting a one gives $S$, by keeping two ones with the
  two removed in the projection, hence $D=9$. There are at least
  two ones in the chamber.
* In $M_2$, changing a singleton sign changes the color by $D=9$.
  Such a singleton exists, so some pure neighbor occurs. Its missing
  label is necessarily one.

Thus a $P_2$ exists. Fix it by its Gram matrix. The pure rules and
the sign propagation from each incoming mixed chamber uniquely
determine the rest by connectedness. When the next chamber across
an all-KK wall is mixed, its incoming color is known from the
chamber just left. Existence comes from the corresponding fixed
subspace of the maximal fan by [orbit averaging](circles.md).

## Two below with a three

A chamber containing a three has all other KK labels one. Crossing
a wall that retains the three preserves this property. Crossing a
wall that omits it also retains the type of the KK block. For a
pure chamber project away $r-2$ ones and use the two neighbors of
one in $1,3,S,3,S,3$. For a mixed chamber project away all the
ones and read both neighbors of $S$ in the same word. In either case
three replaces three. Thus by connectedness every chamber has
one three.

In a pure chamber deleting a one gives $S$ by the $D=9$ pentagon.
In a mixed chamber every sign flip changes color, by $D=9$ or
$D=7$, and a pure-colored choice requires a missing one. Therefore
a pure chamber exists and fixes the rest. The triple block of
equal radii proves existence.

## Two below without a three

The only possibilities are pure chambers $P_2,P_{22}$ and mixed
chambers $M_0,M_{22}$, where the subscript lists the twos or
indicates none. The all-one pure case would require consecutive
ones in $D=7$. A mixed chamber with a single two would require a
pair $S,2$ there.

| Chamber | Delete one | Delete two | Delete $S$ |
|---|---|---|---|
|$P_2$|two|$S$|—|
|$P_{22}$|$S$|one|—|
|$M_0$|one|—|two|
|$M_{22}$|one|two|one if pure-colored, otherwise $S$|

For $P_2$ keep one singleton and the two at $D=7$ and read the
other neighbors of these marks. In $P_{22}$ keep both singletons
at $D=9$ to delete a singleton, or keep both twos at $D=7$ to
delete a two. There are at least two singletons in $P_{22}$.
For $M_0$ keep $S,1$ at $D=7$. In $M_{22}$ the singleton axes
change color at $D=9$ and the two axes of weight two preserve
color at $D=8$. There is at least one singleton since $r\ge4$.
Consequently a pure neighbor occurs and the table forces a
$P_{22}$ somewhere. The same propagation proves uniqueness.

The two double blocks give a pure $P_{22}$ in the fixed subspace,
so they realize this second class. Indeed a fan containing a three
has a three in every chamber by the preceding argument. This
distinguishes the two realizations without assuming the symmetry
group of an arbitrary candidate.
