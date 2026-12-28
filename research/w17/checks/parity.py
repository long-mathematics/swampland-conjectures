"""Left Ramond sign in the order-five parent frame."""
import sympy as sy
from frame import G, H, M, R, S, Sp, integral, k, theta, trans, tt

sign = sy.diag(sy.eye(8), -sy.eye(8))
bare = sy.diag(R, Sp)
assert sign * G * sign == trans(-theta) * bare * trans(theta)
assert sign * G * sign * G.inv() == trans(-2*k)
assert integral(trans(-2*k)) and trans(-2*k) != sy.eye(16)

compensated = trans(theta) * sign * trans(-theta)
assert compensated == trans(2*theta) * sign
assert compensated * G == G * compensated
assert not integral(compensated)

normal = M[:, [0, 1, 2, 4]] * sy.Matrix([-1, -1, 2, -1])
readings = [(tt.T * H * S**j * normal)[0] for j in range(5)]
assert all(n % 5 == 4 for n in readings)
print("RR sign and compensation checked. Pairings with 5 theta:", readings)

