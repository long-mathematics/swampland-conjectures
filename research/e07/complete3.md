# E07 · All rank-three fixed fans

29 December 2026. Research draft, independent audit pending.
[Upper bound and sphere argument](rank3.md) · [Refinement](refine.py) · [Additional certificates](spheres-low.json)

Use the complete fixed frame hypotheses in [the maximal note](README.md),
now in rank three. No pair conditions are imposed in the first count.

**Theorem.** There are 87 marked geometries, up to isometry. Of these,
23 occur as good sections of the maximal torus hull. In the table,
equal opposites means equal KK labels across each oscillator, and
records count the surviving oriented local data after refinement.

| $d$ | Records | All fans | Equal opposites | Good torus sections |
|---:|---:|---:|---:|---:|
|8|7|1|1|1|
|7|16|1|1|1|
|6|30|3|3|3|
|5|188|5|3|3|
|4|932|22|9|7|
|3|3901|55|19|8|

## Completing the upper bound

Use the [full polygon list](polygons.md) as input to the
[oriented-edge procedure](rank3.md). In the lower dimensions some
surviving records still permit different successors. Add one more
ring of data. For a central record $s$ let $v_i$ be the record at
neighbor $i$ with the center first. Require each $(R_i s,v_i)$ to
be a surviving pair. At the edge joining successive neighbors the
pair $(R_{-1}v_i,R_1v_{i+1})$ must also survive. Enumerate **all**
cycles satisfying these tests.

Rotation of a refined record rotates $s$ and cyclically shifts $v$.
Reversal reverses $s$, reverses the cyclic order starting at the
same neighbor and reverses every neighbor record. Across the initial
edge the new center is $v_0$ with neighbor records at positions
$0,1,-1$ equal to $s,R_{-1}v_{-1},R_1 v_1$. Reapply the reversed-edge,
triangle and rotation conditions of the previous procedure to these
refined records. These tests are necessary by the same incidence
argument. [refine.py](refine.py) verifies that the successor is now
unique in every dimension. Hence each connected component under
rotation, reversal and transition gives at most one geometry.

## Existence and checks

For each component, [the original lists](spheres.json) or
[the additional lists](spheres-low.json) give a connected marked
sphere with the required link angles. The script verifies the
oriented incidences, caps, Euler characteristic, allowed links and
every refined transition directly from those lists. It checks that
each component has exactly one such representative. The development
argument in [rank3.md](rank3.md) then yields actual Euclidean marked
rays, and convexity follows there as well. Numerical development was
used in finding the lists. In one case rounding caused a mismatch
during that exploration. The final certificates involve only the
discrete incidence data and exact polygon tests.

In rank three the transverse polygons at individual KK marks are the
complete collection required by the [section criterion](section-theorem.md).
Checking them gives the last column. Run python3 research/e07/refine.py
from the project root with assertions enabled.

## Circle reduction does not in general recover the lattice list

Take a polygon in spacetime dimension $D$ and ask if it can be the
link of a distinguished label-one circle in a fan one dimension
lower. Require, in a second test, that all circles reached by passing
through incident oscillators remain label one for **arbitrarily many**
steps, using the [continuation rule](circles.md). The check starts
with all label-one vertices of the certified sphere, then repeatedly
removes vertices whose opposite at some incident oscillator is absent
from the current set. This finite decreasing sequence gives exactly
the largest allowed set. Counts below are for distinct polygon words
across all spheres.

| $D$ | All polygon words | Extend by a circle | Continue indefinitely | Good torus sections |
|---:|---:|---:|---:|---:|
|9|1|1|1|1|
|8|2|2|2|2|
|7|2|2|2|2|
|6|11|8|4|4|
|5|25|18|12|5|
|4|93|52|42|9|

The success in six dimensions therefore cannot be extrapolated.
For instance 024115 in five dimensions is a continued link despite
having unequal labels two and five on opposite sides of an oscillator.
This is an obstruction to an argument from the continuation rule
alone. It supplies no physical compactification of the asymmetric
polygon.
