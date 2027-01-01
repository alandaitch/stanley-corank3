"""Control exacto de TOCX1-3 con distancias directas y cofactores."""
from collections import Counter,defaultdict
from itertools import product
from math import gcd
from pathlib import Path
from functools import lru_cache

name="piezas_tiras_hasta_ocho_caidas.txt"
root=Path(__file__).resolve().parent.parent
file=root/name
if not file.exists():
    file=root.parent/"siete30"/name

changes=defaultdict(list)
total=0
for text in file.read_text().splitlines():
    b,u,g,*rows=text.split()
    b,u,g=int(b),int(u),int(g)
    B=b+2
    a=min(4,u)
    K=u+b
    H=len(rows)
    assert H and H%4==0
    S={(u-1,H+3),(K-1,H+3)}
    S.update((K+g-1,j+3) for j in range(0,H+1,4))
    for y,bits in enumerate(rows):
        mask=int(bits,16)
        assert 0<=mask<2**K
        S.update((x,y) for x in range(K) if mask&(1<<x))
    delta=Counter()
    for x in range(K):
        candidates=[(p-x+q,q) for p,q in S if p>=x]
        for y in range(H):
            cost=min(s for s,q in candidates if q>=y)-y
            before=(u if x<u else K)-1-x+3-y%4
            assert 0<=cost<=B
            if y==0:
                assert cost==before
            delta[cost]+=1
            delta[before]-=1
    assert sum(delta.values())==0
    assert all(delta[t]==(t+1)*delta[0] for t in range(a))
    changes[b,u,g].append((delta[0],*(delta[j] for j in range(a,B))))
    total+=K*H
print("Celdas",total,"piezas",sum(map(len,changes.values())))

@lru_cache(maxsize=None)
def det(rows):
    if not rows:
        return 1
    j=len(rows)-1
    return sum((-1)**(j+i)*row[j]*det(rows[:i]+rows[i+1:])
               for i,row in enumerate(rows) if row[j])

assert set(changes)=={(b,u,g) for b in [5,6] for u in range(1,b+1)
                     for g in range(max(u,5),b+1)}
for key,L in sorted(changes.items()):
    n=len(L)
    assert all(len(v)==n-1 for v in L)
    h=[(-1)**i*det(tuple(L[:i]+L[i+1:])) for i in range(n)]
    assert gcd(*h)==1 and (min(h)>0 or max(h)<0)
    assert all(sum(x*y for x,y in zip(h,col))==0 for col in zip(*L))
    print(key,"relación",[abs(v) for v in h])

def shape(w,h,S,a,expect):
    q=Counter(min(i+j-x-y for i,j in S if i>=x and j>=y)
              for x in range(w) for y in range(h))
    assert max(q)<=2*a-1
    assert all(q[0]*(t+1)-q[t]==height for t,height in enumerate(expect))
fill=deficit=0
for a in range(1,24):
    for s in range(a):
        for b in (0,1):
            h=(2*a-s if s else a)+b
            S={(a+s-1,h-1)}
            if s:
                S.add((a-1,a-1))
            shape(a+s,h,S,a,[0]*a)
            fill+=1
    for d in range(1,a):
        shape(a+d,a,{(a-1,a-1),(a+d-1,a-1)},a,
              [max(0,t+1-d) for t in range(a)])
        deficit+=1
print("Rellenos",fill,"déficits",deficit)
