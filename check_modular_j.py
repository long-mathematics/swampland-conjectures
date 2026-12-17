"""Verify the differential identities in the modular j paper using SymPy.

These identities are formal. They do not test the analytic continuation,
algebraic independence or definability arguments.
"""

from sympy import Function, Matrix, Rational, diff, simplify, sqrt, symbols


def check_zero(expr):
    value = simplify(expr)
    if value != 0:
        raise AssertionError(value)


def main():
    t = symbols("t")
    tau = Function("tau")(t)
    dt = diff(tau, t)
    u = 1 / sqrt(dt)
    v = tau * u
    schwarzian = diff(tau, t, 3) / dt - Rational(3, 2) * (diff(tau, t, 2) / dt)**2

    def frame(f, h):
        return Matrix([[f, h], [diff(f, t), diff(h, t)]])

    Y = frame(u, v)
    check_zero(Y.det() - 1)
    for solution in (u, v):
        check_zero(diff(solution, t, 2) + schwarzian * solution / 2)

    a, b, c, d = symbols("a b c d")
    g = (a * tau + b) / (c * tau + d)
    check_zero(diff(g, t) * (c * tau + d)**2 - (a * d - b * c) * dt)

    # For determinant one, the new inverse square root is w up to sign.
    w = u * (c * tau + d)
    for entry in frame(w, w * g) - Y * Matrix([[d, b], [c, a]]):
        check_zero(entry)
    print("Wronskian, both Schwarzian equations and fractional linear action verified")


if __name__ == "__main__":
    main()
