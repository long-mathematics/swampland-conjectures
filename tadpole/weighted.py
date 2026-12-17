import numpy as np
def mon(d):
 for t in range(2):
  for i in range(min(22,d-8*t)+1):
   for j in range(min(22,d-8*t-i)+1):
    s=d-8*t-i-j
    for k in range(max(0,s-22),min(22,s)+1):
     yield i,j,k,s-k,t
def good(b):
 a=[x+1 for x in b[:4]]+[8*(1+b[4]),12]
 return all(sum(x*t%24 for x in a)==72 for t in [5,7,11])
B=np.array(list(mon(24)),dtype='int32')
M=[x for x in mon(48) if good(x)]
print(len(B),len(list(mon(48))),len(M))
assert (len(B),len(list(mon(48))),len(M))==(3878,15562,5008)
def enc(a):return a@np.array([1,45,45**2,45**3,45**4])
b=enc(B)
val=np.zeros(45**4*3,dtype='int16')
import random
rng=random.Random(4242)
val[enc(np.array(M))]=[rng.randrange(1009) for _ in M]
val[b[:,None]+b[None,:]].astype('int32').tofile("weightmat")
