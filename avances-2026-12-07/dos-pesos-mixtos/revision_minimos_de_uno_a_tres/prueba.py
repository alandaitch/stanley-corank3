"""Control independiente de MUTR1. Python 3.10+, aserciones activas."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path
import sys

def catalog():
    out = Counter()
    for p in combinations_with_replacement(range(1,9),6):
        if min(p)>3 or sum(w>4 for w in p)<3 or sum(w%4!=0 for w in p)<3:
            continue
        opts=set()
        for n in range(1,7):
            for J in combinations(p,n):
                if sum(J)%4:continue
                if min(J)<4 and sum(J)>=8:opts.add(1)
                if n>=3 and min(J)>=4 and (not all(j%4 for j in J) or all(j%2==0 for j in J)):
                    opts.add(2)
        assert opts
        if 1 not in opts:assert sum(p)>=21
        out[min(opts)]+=1
    assert out=={1:782,2:33}
    print("Listas",sum(out.values()),"opciones",dict(out))

def ages(width,height,marks):
    # Minimizar la suma de coordenadas de todas las marcas alcanzables.
    byrow={}
    for i,j in marks:byrow.setdefault(j,[]).append(i)
    out={}
    inf=10**9
    col=[inf]*(width+1)
    for j in reversed(range(1,height+1)):
        for i in byrow.get(j,[]):col[i]=i+j
        z=inf
        for i in reversed(range(1,width+1)):
            z=min(z,col[i])
            assert z<inf
            out[i,j]=z-i-j
    return out

def rectangles(m,n):
    return Counter(i+j for i in range(m) for j in range(n))

def det(u,v,w):
    total=0
    for i in (0,1,2):
        j=(i+1)%3;k=(i+2)%3
        total+=u[i]*(v[j]*w[k]-w[j]*v[k])
    return total

def periods(path):
    vec={2:[],3:[]}
    area=0
    for line in Path(path).read_text().splitlines():
        t,*m=line.split()
        t=int(t)
        h=len(m);area+=8*h
        assert h%t==0 and h>0
        M={(x+1,y+1) for y,row in enumerate(m)
           for x in range(8) if int(row,16)&(1<<x)}
        assert min(i for i,j in M)>=t and min(j for i,j in M)>=t
        assert all(int(v,16)<256 for v in m)
        marks={(i,j+h*k+t) for i,j in M for k in range(3)}
        marks.update((i,j) for i in [4,8] for j in [t,2*t+3*h])
        d=ages(8,3*h+2*t,marks)
        Q=Counter(d[i,j] for i in range(1,9) for j in range(t+1,t+1+h))
        assert max(Q)<=t+2 and all(Q[j]==(j+1)*Q[0] for j in range(t))
        assert all(d[i,t+1]==(t-1)+(4-i)%4 for i in range(1,9))
        assert all(d[i,j]==d[i,j+h] for i in range(1,9) for j in range(t+1,t+1+2*h))
        full=Counter(d.values())
        assert full==Q+Q+Q+Counter({i:4*n for i,n in rectangles(4,t).items()})
        Q.subtract({i:2*(h//t)*n for i,n in rectangles(4,t).items()})
        assert sum(Q.values())==0 and all(Q[j]==(j+1)*Q[0] for j in range(t))
        vec[t].append(tuple(Q[i] for i in (0,t,t+1)))
    assert area==2336
    for t,v in vec.items():
        assert len(v)==6
        determinants=[abs(det(*r)) for r in combinations(v,3)]
        assert gcd(*determinants)==1
        for u,w in combinations(v,2):
            z=[det(u,w,x) for x in v]
            assert min(z)==max(z)==0 or min(z)<0<max(z)
        print("Parámetro",t,"vectores",v,"determinantes no nulos",sum(x>0 for x in determinants))
    print("Celdas de los períodos",area)

def cut(b):
    H=b+3
    M={(4,3),(7,4),(11,3),(11,H)}
    n=b-1
    m=n%3
    heights=[4]*m+[3]*((n-4*m)//3)
    assert sum(heights)==n
    y=4
    for t in heights:
        M.add((3,y+3));M.add((6,y+t));y+=t
    M.update((i,H+d) for i in (4,11) for d in (3,6,9,12,15))
    M.update((7,H+d) for d in (4,8,12,15))
    L=H+15
    D=ages(11,L*3,{(i,j+k*L) for i,j in M for k in range(3)})
    expect=rectangles(4,b)+rectangles(4,b)
    expect.subtract(rectangles(3,b))
    for k in range(3):
        q=Counter(D[i,j+k*L] for i in range(1,12) for j in range(1,L+1))
        assert q[1]==2*q[0] and q[2]==3*q[0] and max(q)<=b+2
        assert all(q[j]==expect[j] for j in range(6,b+3))
        for i in range(1,12):
            for j in range(1,L+1):
                if 7<=i<=11 and 4<=j<=H and (i,j)!=(7,4):
                    assert D[i,j+k*L]==11+H-i-j
                else:
                    assert D[i,j+k*L]<=5
    return len(D)

catalog()
periods(sys.argv[1])
print("Celdas de recortes apilados tres veces",sum(cut(b) for b in range(7,241)))
print("Sin discrepancias.")
