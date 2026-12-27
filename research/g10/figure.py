"""Figure for papers/conifold-geodesics.tex: python3 research/g10/figure.py papers/conifold-geodesics-figure.pdf"""
import sys, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from verify_g10 import quintic, shoot
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9,'pdf.fonttype':42})
B,O,INK,MUT='#257de0','#e8662a','#222222','#8a8a8a'
rho=.01; al=np.logspace(-9,np.log10(.12),70)
fig,(a,b)=plt.subplots(1,2,figsize=(6.6,2.65))
a.semilogx(al,[shoot(quintic,rho,x)[0]-np.pi for x in al],color=INK,lw=1.6)
pair=(7.681999450e-05,3.010735200e-02)
a.axhline(0,color=MUT,lw=.6); a.axhline(.1,color=MUT,lw=.6,ls=(0,(4,3)))
for x,c,n in zip(pair,(O,B),('1','2')):
    a.plot(x,.1,'o',color=c,ms=6,mec='white',mew=1)
a.annotate('$\\gamma_1$',(pair[0],.1),(-12,6),textcoords='offset points',color=INK)
a.annotate('$\\gamma_2$',(pair[1],.1),(5,4),textcoords='offset points',color=INK)
a.set_xlabel('starting angle $\\alpha$ from the inward radius'); a.set_ylabel('sweep $-\\,\\pi$'); a.set_ylim(-.08,.15)
for x,c,n in zip(pair,(O,B),('$\\gamma_1$','$\\gamma_2$')):
    r=shoot(quintic,rho,x,True)[3]; t=np.linspace(0,r.t_events[0][0],3000); z=r.sol(t)
    b.plot(z[1],z[0]/np.log(10),color=c,lw=1.8)
    b.annotate(n,(np.pi/2+.05,z[0].min()/np.log(10)),(0,-11),textcoords='offset points',color=INK,ha='center')
b.plot([0,np.pi+.1],[-2,-2],'o',color=INK,ms=5,zorder=5)
b.annotate('$p$',(0,-2),(-4,6),textcoords='offset points'); b.annotate('$q$',(np.pi+.1,-2),(-2,6),textcoords='offset points')
b.set_xticks([0,np.pi/2,np.pi],['0','$\\pi/2$','$\\pi$']); b.set_xlabel('angle $\\theta$ on the infinite cover'); b.set_ylabel('$\\log_{10}|y|$'); b.set_ylim(-7.1,-1.4); b.set_xlim(-.2,3.5)
for x in (a,b):
    x.spines[['top','right']].set_visible(False); x.tick_params(length=3,color=MUT)
fig.tight_layout(w_pad=2.2); fig.savefig(sys.argv[1]); fig.savefig('/tmp/fig.png',dpi=170)
