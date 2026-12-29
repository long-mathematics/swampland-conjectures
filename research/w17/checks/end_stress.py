"""Stress, stationary balances and disturbance speeds of a wound arm."""
import sympy as s

P, M, h, c, A, p, q, lam = s.symbols("P M h c A p q lam", positive=True)
v, x = s.symbols("v x", real=True)
energy = s.sqrt((1+p*p)*(lam*lam+1/p**2))
assert s.simplify(s.diff(energy, lam).subs(lam, 1)-p) == 0
boost = s.Matrix([[1, v], [v, 1]])/s.sqrt(1-v**2)
lab = s.simplify(boost*s.diag(P+M, -P)*boost.T)
assert s.simplify(lab-s.Matrix([[P, 0], [0, -P]])
                  -M/(1-v**2)*s.Matrix([[1, v], [v, v*v]])) == s.zeros(2)
assert s.simplify(lab[0, 1]+lab[0, 1].subs(v, -v)) == 0
assert s.simplify(lab[1, 1].subs(v**2, P/(P+M))) == 0
for i in (-1, 1):
    for j in (-1, 1):
        assert (i-j != 0 or i+j != 0)
        assert (i-j == 0) == (i*j > 0)
rest_sq = (1+p*p)*(1+q*q)
lab_sq = rest_sq/(1-x*x)
normal_sq = rest_sq*x*x/(1-x*x)
assert s.simplify(lab_sq-normal_sq-1-p*p-q*q-p*p*q*q) == 0
speed_sq = (P**2+(2*s.pi*A*h)**2)/(P+M)**2
special = speed_sq.subs({P: 2*s.pi*A*h*h/c, M: 2*s.pi*A*c})
assert s.simplify(special-h*h/(h*h+c*c)) == 0
print("Stress transform, both balance tests and simultaneous speed estimate passed.")
