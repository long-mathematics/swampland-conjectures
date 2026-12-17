import math
def forms(b,even=False):
 for a in range(1,math.isqrt(b*4//3)+1):
  for h in range(a//2+1):
   for c in range(a,(b+h*h)//a+1):
    if even and ((a|c|h)%2):continue
    yield (a,h,c,a*c-h*h)
def norm(A,x,y):
 a,h,c,_=A
 return a*x*x+2*h*x*y+c*y*y
def vec(A,n):
 a,b,c,d=A
 for y in range(-math.isqrt(n*a//d),math.isqrt(n*a//d)+1):
  t=n*a-d*y*y
  for z in set([math.isqrt(t),-math.isqrt(t)]):
   if z*z==t and (z-b*y)%a==0:yield ((z-b*y)//a,y)
def test(n,Q):
 out=set()
 for A in forms(Q*Q,True):
  a,h,c,d=A
  for B in forms(4*Q*Q//d):
   e,f,g,k=B
   if k<4 or (4*Q*g)%k or (4*Q*e)%k:continue
   for x,y in vec(A,4*Q*g//k):
    for z,w in vec(A,4*Q*e//k):
     if k*(a*x*z+h*(x*w+y*z)+c*y*w)!=-4*Q*f:continue
     if (x*w-y*z)%2 or not (x|y|z|w)%2:continue
     r,s=(x,y) if (x|y)%2 else (z,w)
     u,v=(x,z) if (x|z)%2 else (y,w)
     if (norm(A,r,s)+18-2*n)%8 or norm(B,u,v)%4!=2:continue
     out.add((A,B))
 return out
for q in range(1,7):print(q,test(5,q))
assert all(not test(5,q) for q in (1,2,3,5))
assert test(5,4)=={((2,0,8,16),(2,0,2,4))}
assert test(5,6)=={((4,0,4,16),(3,0,3,9))}
