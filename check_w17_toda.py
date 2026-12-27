"""Cylindrical finite-difference audit for W17-CORE.md, H=1 and P=P+.
Run python3 check_w17_toda.py. Requires NumPy and SciPy.
The cutoff cylinder and finite mesh give a numerical check, not error bounds.
"""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import spsolve


def solve(n, a, width=3):
    # Cell centres in rho, full nodes in s with the top included.
    # Subtract the uncut harmonic logarithm. Use h=0 at the outer radius.
    d = 1./n
    b = 1.-a
    j = round(a*n)
    assert abs(j*d-a) < 1e-10 and 0 < j < n-1
    m = n*width
    rho = (np.arange(m)+.5)*d
    s = np.arange(1, n+1)*d
    def singular(r, t):
        return .5*(np.arcsinh((a-t)/r)-np.arcsinh((2.-a-t)/r))
    # Simple-coroot basis for w, hence P=(2,1)/3 and D=(1,1).
    P = np.array([2., 1.])/3
    A = np.array([[2., -1.], [-1., 2.]])
    F = singular(rho[:, None], s)
    l = 1-d/(2*rho)
    r = 1+d/(2*rho)
    c = np.full(m, 2.)
    c[-1] += r[-1]
    Lr = sp.diags([-l[1:], c, -r[:-1]], [-1, 0, 1])
    Ls = sp.diags([-np.r_[np.ones(n-2), 2.], np.full(n, 2.), -np.ones(n-1)], [-1, 0, 1])
    L = sp.kron(sp.kronsum(Ls, Lr), sp.eye(2), format='csr')/d**2
    rhs = np.zeros((m, n, 2))
    rhs[:, 0] -= singular(rho, 0.)[:, None]*P/d**2
    rhs[-1] -= 2*r[-1]*singular(width, s)[:, None]*P/d**2
    w = np.zeros_like(rhs)
    # Interleaved local nonlinear Jacobian blocks.
    ptr = np.arange(m*n+1, dtype=np.int32)
    for iteration in range(14):
        u = w@A
        u[:, :, 0] += F
        exp2 = np.exp(2*u)
        f = (L@w.ravel()).reshape(w.shape)-rhs+(exp2-1)/s[None, :, None]**2
        z = np.exp(2*u[:, -1]/3)
        R = z*np.sqrt(z.sum(axis=1, keepdims=True)/2)
        f[:, -1] += (2/d)*(R-1)
        err = np.max(np.abs(f))
        if err < 2e-8:
            break
        J = 2*exp2[:, :, :, None]*A/s[None, :, None, None]**2
        G = (2*np.eye(2)+z[:, None, :]/z.sum(axis=1)[:, None, None])*R[:, :, None]/3
        J[:, -1] += (2/d)*(G@A)
        B = sp.bsr_matrix((J.reshape(-1, 2, 2), ptr[:-1], ptr), shape=L.shape)
        step = spsolve(L+B.tocsr(), f.ravel(), permc_spec='MMD_AT_PLUS_A')
        w -= step.reshape(w.shape)
    else:
        raise RuntimeError(err)
    # Independent evaluation of the dimensionless regular part in (10)
    # and of the wall energy by integration against ring flux.
    wa = (w[:, j]-w[:, j-2])/(2*d)
    reg = 1/a-(9*wa[0, 0]-wa[1, 0])/8
    face = np.arange(m+1)*d
    flux = (1-b/np.hypot(face, b))[:, None]*P
    flux[1:-1] -= face[1:-1, None]*np.diff(w[:, -1], axis=0)/d
    flux[-1] -= face[-1]*(-P*singular(width, 1.)-w[-1, -1])/(d/2)
    kinetic = (R*(np.diff(flux, axis=0)@A)).sum()
    return np.array([reg, kinetic, flux[-1]@A@P]), err


if __name__ == '__main__':
    for b in (.25, .125, .0625):
        for n in (32, 64, 128):
            y, err = solve(n, 1-b)
            assert abs(y[2]-2/3) < .0003
            print(f"b={b:.4f}  n={n:3d}  adjusted={y[0]:.7f}  "
                  f"wall={y[1]:.7f}  flux={y[2]:.7f}  residual={err:.1e}", flush=True)
    for b, n, width in [(1/16, 64, 4), (1/32, 128, 3), (1/64, 128, 3)]:
        y, err = solve(n, 1-b, width)
        assert abs(y[2]-2/3) < .0003
        print(f"width={width} b={b:.6f} n={n:3d} adjusted={y[0]:.7f} "
              f"wall={y[1]:.7f} flux={y[2]:.7f} residual={err:.1e}", flush=True)
