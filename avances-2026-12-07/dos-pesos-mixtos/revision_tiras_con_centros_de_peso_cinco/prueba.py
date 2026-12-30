from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from math import gcd
from functools import cache

def grid(w,h,M):
    return [[min(X+Y-x-y for X,Y in M if X>=x and Y>=y)
             for x in range(1,w+1)] for y in range(1,h+1)]

@cache
def det(M):
    if not M:return 1
    return sum((-1)**i*z*det(tuple(r[:i]+r[i+1:] for r in M[1:]))
               for i,z in enumerate(M[0]) if z)

def pair():
    V=defaultdict(list)
    n=area=0
    for linea in Path('piezas_tiras_con_centros_de_peso_cinco.txt').read_text().splitlines():
        s,t,*rows=linea.split()
        g,b=int(s),int(t)
        H,w=len(rows),g+b
        assert H%5==0
        M=[]
        for y,r in enumerate(rows,1):
            v=int(r,16)
            assert v<2**w and not v&15
            M.extend((x+1,y+5) for x in range(w) if v>>x&1)
        ideal=[(x,y) for y in range(5,H+11,5) for x in (g,w)]
        base=[(x,y) for x,y in ideal if y==5 or y==H+10]+M
        test=grid(w,H+10,base)
        std=grid(w,H+10,ideal)
        assert test[:6]==std[:6] and test[-5:]==std[-5:]
        diff=Counter(x for r in test for x in r)
        B=b+3
        assert max(diff)<=B
        diff.subtract(x for r in std for x in r)
        assert sum(diff.values())==0 and all(diff[j]==(j+1)*diff[0] for j in range(5))
        V[g,b].append((diff[0],*(diff[j] for j in range(5,B))))
        n+=1;area+=w*H
    assert set(V)=={(6,6),(6,7),(7,7)}
    for key,L in V.items():
        d=len(L[0])
        values=[det(m) for m in combinations(L,d)]
        assert gcd(*values)==1
        hits=0
        for m in combinations(L,d-1):
            a=[det(m+(r,)) for r in L]
            if any(a):
                assert min(a)<0<max(a)
                hits+=1
        print(key,len(L),'bandas',len(values),'menores',hits,'hiperplanos con ambos signos')
    print(n,'bandas',area,'celdas')

def deficits():
    n=0
    for c in range(2,37):
        def verify(w,h,M,I):
            nonlocal n
            assert all(min(x,y)>=c for x,y in M)
            q=Counter(x for row in grid(w,h,M) for x in row)
            assert max(q)<=max(2*c-1,c+w-2 if len(M)==2 else 0)
            for j in range(c):
                assert (j+1)*q[0]-q[j]==sum(coef*max(j+1-i,0) for coef,i in I)
            n+=1
        for p in range(2,c-1):
            verify(c+p,2*c+1,[(c,c+p),(c+1,c),(c+p,c+1),(c+p,2*c+1)],
                   [(3,p),(-1,p+1)])
        for t in range(1,c):
            verify(c+3,c+t,[(c+3,c),(c+3,c+t)],[(1,t)])
            for j in range(2*t,c):
                verify(c+t,c+j-t,[(x,y) for x in [c,c+t] for y in [c,c+j-t]],
                       [(2,t),(2,j-t),(-1,j)])
    print(n,'piezas de déficit')

pair()
deficits()
