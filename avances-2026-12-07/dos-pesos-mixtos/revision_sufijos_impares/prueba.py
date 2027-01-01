"""Comparaciones de incidencia para SFIM1 adaptadas de PIQ1. Python 3.10 o posterior."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from sys import argv
from collections import Counter

if not __debug__:
    raise RuntimeError("Activar aserciones.")

metas={(u,t,0):0 for u in (11,13)for t in (u-1,u)}
metas.update({(11,t,1):-2 for t in range(2,10)})
metas.update({(11,t,2):-6 for t in range(2,10)})
metas.update({(13,t,2):-2 for t in range(2,12)})

for u in (11,13):
    for t in range(2,u+1):
        z=u-t
        L=max((comb(u,2)+t-1)//t,t//2+t*((z+1)//2),t//2+t*z-comb(z,2))-u//2
        assert L>=(0 if not z else t if z==1 else 16 if u==13 or t>=6 else 12)
    for t in range(0,u-2,2):
        z=u-t
        C=t//2+max(t*((z+1)//2),t*z-comb(z,2))-u//2
        assert z*18+C+z*(6-t)-3*comb(z,2)>=3*18+2
        if z>=5:
            assert (z-4)*12+t*(z+2)-6*z+2-22>-2*z
        else:
            assert z==3 and C>=3*t-4
            for k in range(3,12):
                assert 2*t-12-F(2*k,3)>(-2 if k<=8 else -4)

def datos(i,j):
    w=i+2*j
    c=max(0,w-6)
    return i//2+2*(w in (3,5))+(c%2)*(c-1),c

comparaciones=pendientes=count=0
for linea in Path(argv[1]).read_text(encoding="ascii").splitlines():
    u,t,K,d,*a=map(int,linea.split())
    meta=metas.pop((u,t,K))
    assert d>0
    count+=1
    p,q,r,s,h,b,l,m,o=[F(x,d)for x in a]
    assert min(h,l,m,o)>=0 and (K or not o)
    z=u-t
    for a,i in product(range(3),range(z+1)):
        n=i+(a==1)
        if n>t: continue
        def margen(j):
            g,c=datos(n,j+(a==2))
            rhs=r*comb(i,2)+s*i*j-h*c+m*j*(n%2)-o*(c%2)
            if a==1:rhs+=p*i+q*j
            if a==2:rhs+=b*i+l*(n%2)
            return g-rhs
        for j in range(max(0,2-i-(a!=0)),9):
            assert margen(j)>=0
            comparaciones+=1
        assert margen(8)>=margen(7)
        assert margen(14)-margen(7)==7*(margen(8)-margen(7))
        pendientes+=1
    U=p*t*z+r*comb(z,2)-h*z-o*(K-int(t>=7 and t%2))
    V=q*t+s*z-2*h+m
    y0=max(0,(9-z)//2)
    assert b*z+l*(z%2)>=2*(z%2) and V>=2
    assert U+(V-2)*y0-(u-7+z//2 if z%2 else z+z//2)>meta
assert not metas
print("Racionales",count,"comparaciones",comparaciones,"pendientes",pendientes)

for tipo,filas in enumerate((
    ("","7","5","136","47","","7","","1357"),
    ("","147","25","36","147","","1357","","1357"))):
    marcas={(int(x),y)for y,L in enumerate(filas)for x in L}
    assert not any(x==0 for x,y in marcas)
    def edad(x,y):
        return min(i+j-x-y for i,j in marcas if i>=x and j>=y)
    assert all(edad(x,8)<=1 for x in range(8))
    assert all(edad(7,y)<=1+(y==2) for y in range(9))
    q=Counter(edad(x,y) for x,y in product(range(8),range(9)))
    previsto=Counter(i+j for t in ([4,2]*6 if tipo==0 else [2]*18)
                     for i,j in product(range(t),range(2)))
    assert q==previsto
    if tipo==0:
        assert all(edad(0,y)>=2-y%2 for y in [2,3,6,7])
    print("Pieza",tipo+1,"histograma",list(q[j] for j in range(max(q)+1)))
