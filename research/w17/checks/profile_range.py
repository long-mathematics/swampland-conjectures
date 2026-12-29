"""Fixed-level rotated modes and simultaneous tests for noncommuting moments."""
from math import comb, sqrt
import numpy as np


for n in (48, 120, 200, 384):
    k = np.arange(n+1)
    m = int(.53*sqrt(n)/2)
    theta = np.pi/4+2*np.arange(-m, m+1)/sqrt(n)
    v = np.array([sqrt(comb(n, i))*(np.cos(theta)**(n-i))*(np.sin(theta)**i)
                  for i in k])
    g = v.T@v
    assert np.max(abs(g-np.cos(theta[:, None]-theta)**n)) < 1e-12
    assert np.linalg.norm(g-np.eye(len(theta)), 1) < .31
    eig, vec = np.linalg.eigh(g)
    ortho = v@(vec@np.diag(eig**(-.5))@vec.T)
    assert np.linalg.norm(ortho.T@ortho-np.eye(len(theta))) < 1e-11
    z = (1-2*k/n)[:, None]
    plus = np.sqrt((k[1:])*(n-k[:-1]))[:, None]/n

    def x(a):
        xv = np.zeros_like(a)
        xv[1:] += plus*a[:-1]
        xv[:-1] += plus*a[1:]
        return xv

    assert np.linalg.norm(x(z*v)-z*x(v)) > 1e-8
    for w in (v, ortho):
        for residual in ((z-np.cos(2*theta))*w, x(w)-np.sin(2*theta)*w):
            assert np.max(np.linalg.norm(residual, axis=0))*sqrt(n) < 1.5
print("Rotations, Gram matrices and simultaneous fixed-level readouts passed.")
