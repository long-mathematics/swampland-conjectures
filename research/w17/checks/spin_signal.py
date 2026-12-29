"""Spacetime chord and flight margins for successive causal readings."""
import math
import sympy as sp


def identities():
    dt, v, a, R0, h, t = sp.symbols("dt v a R0 h t", real=True)
    R1 = R0+v*dt
    # a = cos(pi/n), spatial endpoints lie on two outward lab rays.
    dr2 = R0**2+R1**2-2*R0*R1*a
    assert sp.expand(dt**2-dr2-(1-v**2)*dt**2+2*R0*R1*(1-a)) == 0
    # Squared space-radius along an affine chord, parameter t in [0,1].
    r2 = (1-t)**2*R0**2+t**2*R1**2+2*t*(1-t)*R0*R1*a
    f = r2-(h+dt*t)**2
    assert sp.expand(f.diff(t, 2)-2*(dr2-dt**2)) == 0
    assert sp.expand(f-(1-t)*f.subs(t, 0)-t*f.subs(t, 1)
                     -t*(1-t)*(dt**2-dr2)) == 0
    # Keep the potentially boosted launch energy in the frame of the lab.
    gamma, step = sp.symbols("gamma step", positive=True)
    energy = gamma*(dt-v*(a*R1-R0))
    reduced = (energy-step-gamma*v*R1*(1-a)).subs(dt,gamma*step)
    assert sp.expand(reduced).subs(v**2,1-1/gamma**2).simplify() == 0


def samples():
    # Test the two choices without subtracting near-equal squared times.
    d, X, step = 10., .67, 2*math.pi*(1+.67)
    for count in (1, 4, 17, 63, 200):
        for moving in (False, True):
            gamma = 10*(count+1)**2 if moving else 1
            v = math.sqrt(1-1/gamma**2)
            loss = 1/(gamma**2*(1+v))
            n = (count+10)**6
            y0 = d if moving else 3*(count+1)*step
            for j in range(count):
                t = j*gamma*step
                t1 = (j+1)*gamma*step
                assert y0-t1*loss > 1.
                xi = X+(y0+v*t)/n
                xf = X+(y0+v*t1)/n
                assert X <= xi <= xf < X+1
                cost = 4*xi*xf*(n*math.sin(math.pi/(2*n)))**2
                assert 0 < cost < step**2/4
                assert step**2-cost > .74*step**2


if __name__ == "__main__":
    identities()
    samples()
    print("Reflected timelike chords, strict null margins and repeated flight schedules passed.")
