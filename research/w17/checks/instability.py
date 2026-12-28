"""Flat regulated Gaussian tachyon estimate in string units. Python standard library."""
from math import sqrt, exp, pi
mu = 1 / sqrt(5)

# Smear in momentum by the indicator of the unstable band.
# Rescale by exp(-2 mu t) for variance, exp(-mu t) for commutator.
def integrands(k, t):
    a = sqrt(max(0.,mu*mu-k*k))
    omega = sqrt(1+k*k)
    sh = (exp((a-mu)*t)-exp(-(a+mu)*t))/(2*a) if a else t*exp(-mu*t)
    ch = (exp((a-mu)*t)+exp(-(a+mu)*t))/2
    weight = k*k/(2*pi*pi)
    return weight*(ch*ch/omega+omega*sh*sh)/2, weight*sh

def normalized(t, n=12000):
    sums = [0.,0.]
    for i in range(n):
        val=integrands(mu*(i+.5)/n,t)
        for j in range(2):
            sums[j]+=val[j]
    return [x*mu/n*t**1.5 for x in sums]

var_limit = (1+1/mu**2)/8*(mu/(4*pi))**1.5
comm_limit = 1/(2*mu)*(mu/(2*pi))**1.5
for t in (50,200,800,3200):
    v,c=normalized(t)
    print(f't={t}  scaled variance / asymptotic={v/var_limit:.6f}  scaled commutator / asymptotic={c/comm_limit:.6f}')
assert max(abs(v/var_limit-1),abs(c/comm_limit-1))<.005
