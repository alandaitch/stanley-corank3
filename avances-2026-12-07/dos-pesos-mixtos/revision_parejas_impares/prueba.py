"""Comparaciones de incidencia para PIQ1. Python 3.10 o posterior."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from sys import argv
from collections import Counter

if not __debug__:
    raise RuntimeError("Activar aserciones.")

metas={(15,6,5):0}
metas.update({(17,t,0):-2 for t in range(8,18)})
metas.update({(15,t,0):{8:-16,9:-6,10:-12}.get(t,0) for t in range(8,16)})
metas.update({(15,t,22):-4 for t in range(8,11)})
metas.update({(15,t,10):{5:-4,6:-6}.get(t,0) for t in range(2,11)})
metas.update({(15,t,7):(-4 if t==6 else -2) for t in range(2,11)})

def datos(i,j):
    w=i+2*j
    c=max(0,w-6)
    return i//2+2*(w in (3,5))+(c%2)*(c-1),c

def margen_menor(i,j):
    g,c=datos(i,j)
    return 9*g-comb(i,2)-2*i*j+6*c,29*g-5*comb(i,2)-6*i*j+22*c
for i in range(8):
    for j in range(8):
        if i+j<2: continue
        assert min(margen_menor(i,j))>=0
        if i+2*j in (3,5): assert margen_menor(i,j)[1]>26
    assert all(x>=y for x,y in zip(margen_menor(i,8),margen_menor(i,7)))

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
    print("Pieza",tipo+1,"histograma",list(q[j] for j in range(max(q)+1)))
