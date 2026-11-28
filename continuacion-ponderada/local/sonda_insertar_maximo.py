"""Usa los rayos exactos del arreglo de sumas de parejas para acotar el sitio de inserción."""
from seis_dos_ordenes import *
from itertools import combinations,accumulate
from functools import reduce
from math import gcd

def det(A):
 if not A:return 1
 if len(A)==1:return A[0][0]
 return sum((1 if j%2==0 else -1)*x*det([r[:j]+r[j+1:] for r in A[1:]]) for j,x in enumerate(A[0]) if x)
def rays():
 eq={tuple(int(j==k) for j in range(5)) for k in range(5)}
 for i,j,k,l in combinations(range(6),4):
  eq.add(tuple(int(i>r)+int(l>r)-int(j>r)-int(k>r) for r in range(5)))
 out=set()
 for A in combinations(eq,4):
  v=tuple((-1)**j*det([z[:j]+z[j+1:] for z in A]) for j in range(5))
  if min(v)<0:v=tuple(-z for z in v)
  if sum(v)<=0 or min(v)<0:continue
  h=reduce(gcd,v);out.add(tuple(accumulate((z//h for z in v),initial=0)))
 return sorted(out)
RAY=rays()
def memb(w,mask):return sum(v for i,v in enumerate(w) if mask>>i&1)
chamber=[sum(1<<j for j,w in enumerate(RAY) if all(memb(w,u)<=memb(w,v) for u,v in zip(r,list(r)[1:]))) for r in R]
def vector(mask,i):return tuple((mask>>j&1)+(i==j) for j in range(6))
@lru_cache(None)
def cmp(a,b):
 fail=sum(1<<j for j,w in enumerate(RAY) if sum((x-y)*z for x,y,z in zip(a,b,w))>0)
 return sum(1<<i for i,e in enumerate(chamber) if not e&fail)
@lru_cache(None)
def extra_wall(g,tests,pos,S,ext,goal,bc):
 out=0
 for p in permutations(g):
  ds=(p[0],p[0]|p[1]);K=FULL
  for (lo,hi),k in zip(tests,ds):K&=leq(lo,k)&leq(k,hi)
  if not K:continue
  if bc=='B':K&=cmp(vector(ds[pos],goal),vector(S,ext))
  else:K&=cmp(vector(S,goal),vector(ds[pos],ext))
  out|=K
 return out
def scan(target=3):
 dis=[g for g in combinations(range(15),3) if len(set(sum((ALL[t] for t in g),())))==9 or (len(sys.argv)>1 and sys.argv[1]=="cuatro" and all(3 in ALL[t] for t in g))]
 rem=dict.fromkeys(dis,FULL)
 for pi in permutations(range(6)):
  if pi[0] not in (4,5):continue
  P=[sum(1<<i for i in pi[:j]) for j in range(7)]
  for v in admissible():
   tau=tuple(pi[i] for i in v)
   if {pi[0],tau[-1]}!={4,5}:continue
   T=[sum(1<<i for i in tau[:j]) for j in range(7)]
   X=tuple((P[k],T[k]) for k in (2,4))
   Y=tuple((P[k],P[k-1]|(1<<tau[-1])) for k in (2,4))
   Z=tuple((T[k+1]^(1<<pi[0]),T[k]) for k in (2,4))
   a=[wall(g,X) for g in ALL]
   for pos in range(2):
    if P[2+2*pos]!=T[2+2*pos]:continue
    b=[extra_wall(g,Y,pos,P[2+2*pos],tau[-1],target,'B') for g in ALL]
    c=[extra_wall(g,Z,pos,T[2+2*pos],pi[0],target,'C') for g in ALL]
    for g,mask in list(rem.items()):
     for i,j,k in permutations(g): mask&=~(a[i]&b[j]&c[k])
     if mask:rem[g]=mask
     else:del rem[g]
 print('rayos',len(RAY),'R=w'+str(target)+'; tipos residuales',sum(x.bit_count() for x in rem.values()),'ternas',len(rem))
 return rem
if __name__=='__main__':scan()
