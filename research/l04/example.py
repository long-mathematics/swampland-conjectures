"""Audit the 21 blowups of the explicit j=0 Weierstrass example."""
from collections import Counter
from fractions import Fraction
from itertools import pairwise

# g = z (z^3-t^16)^2 - t^22 z^3 + t^84. Keys are exponents of t,z.
terms = {(0, 7): 1, (16, 4): -2, (32, 1): 1, (22, 3): -1, (84, 0): 1}
assert all(i + 12 * j <= 84 for i, j in terms)
assert {k for k in terms if k[0] + 12*k[1] == 84} == {(0, 7), (84, 0)}
# Smoothness away from t=0 and infinity. A singularity would require
# u=z^3/t^16, v=z^2/t^10, w=t^52/z with the following values.
u = Fraction(-47, 91)
v, w = 140*u*(u-1)/47, 2*u*(u-1)/47
assert (u-1)**2 - v + w == 6*u*(u-1) - 2*v - w == -32*u*(u-1) + 10*v + 52*w == 0
assert w*w != (u*u/v**3)**47/v

# O is the old fiber, Z is the zero section in this chart, H is at infinity.
chain = ["O", "Z"]
ray = {"O": (1, 0), "Z": (0, 1)}
square = {"O": 0, "Z": 12, "H": -12}
coeff = {"O": 0, "Z": 0, "H": 5}
steps = []


def insert(left, right, name, desired):
    assert name not in square
    j = chain.index(right)
    assert chain[j-1] == left
    chain.insert(j, name)
    a, b = ray[name] = tuple(i + k for i, k in zip(ray[left], ray[right]))
    order = min(i*a + k*b for i, k in terms) - 6*(a + b - 1)
    assert order == desired
    coeff[name] = order
    square[name] = -1
    square[left] -= 1
    square[right] -= 1
    steps.append((left, right, name, order))


for left, name, order in zip(["O", "B", "A1", "G1", "F1", "E"],
                             ["B", "A1", "G1", "F1", "E", "A4"],
                             [1, 2, 3, 4, 5, 2]):
    insert(left, "Z", name, order)
insert("F1", "E", "G2", 3)
insert("G2", "E", "A2", 2)
insert("E", "A4", "G4", 3)
insert("E", "G4", "F2", 4)
insert("E", "F2", "G3", 3)
insert("E", "G3", "A3", 2)
for i, (a, b) in enumerate([("G1", "F1"), ("F1", "G2"), ("A2", "E"),
                            ("E", "A3"), ("G3", "F2"), ("F2", "G4")], 1):
    insert(a, b, f"U{i}", 1)
insert("U3", "E", "U7", 0)
insert("E", "U4", "U8", 0)
assert len(steps) == 20
assert ray["F2"] == (3, 16) and ray["A4"] == (1, 6)

# Test all toric charts and boundary roots of the strict horizontal part.
# In adjacent coordinates X,Y, t=X^a Y^c and z=X^b Y^d.
roots = {}
for left, right in pairwise(chain):
    (a, b), (c, d) = ray[left], ray[right]
    assert a*d - b*c == 1
    exps = {(a*i+b*j-6*(a+b-1)-coeff[left],
             c*i+d*j-6*(c+d-1)-coeff[right]): n for (i,j), n in terms.items()}
    assert len(exps) == len(terms) and all(min(k) >= 0 for k in exps)
    if (0, 0) not in exps:
        assert (left, right) == ("A4", "Z") and exps[0, 1] == 1
    if left != "O":
        poly = {j: n for (i, j), n in exps.items() if i == 0}
        if len(poly) > 1:
            roots[left] = poly
assert roots == {"F2": {0: 1, 1: -2, 2: 1}}
# At F2, y=z/t^5, c=t/y^3. Divide out the common toric monomial.
strict = {(i+5*j-35, 3*i+16*j-112): n for (i,j),n in terms.items()}
assert strict == {(0,0):1, (1,0):-2, (2,0):1, (2,2):-1, (49,140):1}
# (1-c)^2-c^2*y^2+c^49*y^140 has distinct tangents at c=1, y=0.
# Blow up this point of F2. The node contributes multiplicity 2.
square["F2"] -= 1
square["V"] = -1
coeff["V"] = coeff["F2"] + 2 - 6
assert coeff["V"] == 0
assert len(steps) + 1 == 21

vertical = chain[:-1] + ["V"]
edges = list(pairwise(["H"] + chain[:-1])) + [("F2", "V")]
neighbors = {name: [] for name in ["H"] + vertical}
for a, b in edges:
    neighbors[a].append(b)
    neighbors[b].append(a)
    assert coeff[a] + coeff[b] <= 5
# Horizontal divisor hits A4 once, and V twice in distinct points.
extra = Counter({"A4": 1, "V": 2})
marks = {name for name in neighbors if coeff[name] >= 2}
assert Counter((square[m], coeff[m]) for m in marks) == {
    (-12,5): 2, (-5,4): 2, (-3,3): 4, (-2,2): 4}
assert {frozenset({a,b}) for a,b in edges if a in marks and b in marks} == {
    frozenset({f"G{i}",f"A{i}"}) for i in range(1,5)}
for m, adj in neighbors.items():
    zeros = sorted([coeff[j] for j in adj if coeff[j]] + [1]*extra[m])
    assert sum(zeros) == 6*(2+square[m])-coeff[m]*square[m]
    assert all(k + coeff[m] <= 5 for k in zeros)
    if m in marks:
        assert zeros == {5: [], 4: [1,1], 3: [1,2], 2: [1,3]}[coeff[m]]
assert sum(ray[m][0]*extra[m] for m in chain[:-1]) + 3*extra["V"] == 7
print("21 blowups, T=22, vertical multiplicities, residual orders and marked graph verified")
print("g orders:", " ".join(f"{m}:{coeff[m]}" for m in ["H"] + chain[:-1]), "and V:0 off F2")
