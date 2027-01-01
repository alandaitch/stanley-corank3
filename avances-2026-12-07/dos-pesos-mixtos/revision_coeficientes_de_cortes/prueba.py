"""Comprobación exacta de CFCT1, §3."""
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
from sys import argv

if not __debug__:
    raise RuntimeError("Activar aserciones.")

esperados = {(u,t) for u in range(8,21,2) for t in range(1,u,2)}
esperados |= {(u,t) for u in (19,21) for t in range(2,u+1)}
comparaciones = filas = pendientes = 0
for linea in Path(argv[1]).read_text().splitlines():
    u,t,d,*nums=map(int,linea.split())
    assert d>0
    a1,a2,a3,a4,a5=[Fraction(r,d) for r in nums]
    assert a5>=0
    esperados.remove((u,t))
    filas+=1
    pi=u%2
    z=u-t
    b=Fraction(2,z) if z%2 else 0
    for a,i in product(range(3),range(z+1)):
        n=i+(a==1)
        if pi and n>t:
            continue

        def margen(j):
            w=i+2*j+a
            C=max(0,w-6)
            p=n//2+2*(w in (3,5))
            g=p+pi*(C%2)*(C-1)
            q=a3*comb(i,2)+a4*i*j-a5*C
            if a==1:
                q+=a1*i+a2*j
            if a==2:
                q+=b*i
            return g-q

        for j in range(max(0,2-i-(a>0)),9):
            assert margen(j)>=0
            comparaciones+=1
        assert margen(8)>=margen(7)
        assert margen(30)-margen(7)==23*(margen(8)-margen(7))
        pendientes+=1
    U=a1*t*z+a3*comb(z,2)-a5*z
    V=a2*t+a4*z-2*a5
    y0=max(0,(9-z)//2)
    if not pi:
        meta=t-7+(z+1)//2
    elif z%2:
        meta=u-7+z//2
    else:
        meta=z+z//2
    assert V>=2*pi
    assert U+(V-2*pi)*y0>meta-1
assert not esperados
print("Certificados",filas,"comparaciones",comparaciones,"pendientes",pendientes)
