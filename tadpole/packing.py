"""Exact Poisson certificates. Requires only the Python standard library."""
from fractions import Fraction as F
from math import factorial,comb,prod
from pathlib import Path
p=F(314159265358979323846,10**20)
def atan_bounds(n):
 t=sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(24))
 return t,t+F(1,49*n**49)
a,b=atan_bounds(5);c,d=atan_bounds(239)
assert p<16*a-4*d<16*b-4*c<p+F(1,10**20)
def choose(a,k): return prod(a-i for i in range(k))/factorial(k)
def shift(P,x):
 return [sum(c*comb(k,j)*x**(k-j) for k,c in enumerate(P) if k>=j) for j in range(len(P))]
def positive(P,L,depth=0):
 if min(P)>=0 and P[0]>0:return
 assert depth<30
 if P[0]+sum(min(0,w)*L**j for j,w in enumerate(P[1:],1))>0:return
 positive(P,L/2,depth+1)
 positive(shift(P,L/2),L/2,depth+1)
def proof(d):
 t,*c=map(F,Path('cut'+str(d)).read_text().split())
 a=F(d,2)-1
 def poly(s):
  return [sum(c[j]*s**j*choose(a+j,j-k)/choose(a+j,j) for j in range(k,len(c)))*(-1)**k/factorial(k) for k in range(len(c))]
 P=poly(1);R=poly(-1)
 assert P[0]>0 and R[0]>0
 for i in range(2,101):
  l=4*t*i*p;u=4*t*i*(p+F(1,10**20))
  assert sum(x*(l if x<0 else u)**k for k,x in enumerate(P))<0
 assert max(shift(P,400*t*p))<0
 assert min(shift(R,F(200)))>0
 positive(R,F(200))
 bound=(R[0]/P[0])**2/t**d
 print(d,int(bound),float(bound),flush=True)
 assert bound>{10:363,11:366,12:343,13:320,14:282,15:235}[d]
for d in [10,11,12,13,14,15]:proof(d)
