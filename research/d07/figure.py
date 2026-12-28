#!/usr/bin/env python3
"""Figure for papers/tower-alignment.pdf: d = 9, cos(theta) = 0.3, shape of T^2 on the closed geodesic of [[2,1],[1,1]]."""
import sys, numpy as np, matplotlib
matplotlib.use('pdf'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 10, 'pdf.fonttype': 42})
c = 0.3; sn = np.sqrt(1-c*c); s = np.linspace(0, 12, 1200); phi = (1+5**.5)/2; ps = 1-phi  # phi'
l = np.sqrt(2)*sn*s
# charges with p + q phi = phi^-k have norm +-1; p + q phi' = +- phi^k
def lm(k): return -3*c*s/np.sqrt(14)+0.5*np.log((phi**(-2*k)*np.exp(l)+phi**(2*k)*np.exp(-l))/5**.5)
K = list(range(-8, 26)); M = np.array([lm(k) for k in K]); y0 = M[:, 0].min(); M -= y0; env = M.min(0)
fig, ax = plt.subplots(figsize=(5.6, 3.1))
for m in M: ax.plot(s, m, color='#c3ccd0', lw=.8)
ax.plot(s, M[K.index(4)], color='#154C61', lw=2)
ax.plot(s, -s/np.sqrt(7), color='#b5462f', lw=1.8, ls=(0, (5, 2)))
ax.plot(s, env, color='black', lw=1.8)
box = dict(facecolor='white', edgecolor='none', pad=1.5)
ax.set_xlim(0, 9); ax.set_ylim(-3.6, 2); ax.set_xlabel('length $s$ along the geodesic'); ax.set_ylabel(r'$\log(m/m_0)$')
ax.text(6.9, 1.4, 'one fixed charge', color='#154C61', ha='right', va='center', bbox=box)
ax.text(8.9, -1.35, 'lightest charge', color='black', ha='right', va='bottom', bbox=box)
ax.text(5.6, -2.75, r'required slope $-1/\sqrt{7}$', color='#b5462f', ha='right', va='center')
for k in ('top', 'right'): ax.spines[k].set_visible(False)
fig.tight_layout(); fig.savefig(sys.argv[1]); fig.savefig('/tmp/d07/f.png', dpi=130) if len(sys.argv) > 2 else None
