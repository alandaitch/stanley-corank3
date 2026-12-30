"""Revisión de URPP1 por celdas y conteos de diagonales."""
from collections import Counter

def R(x,y):
    return Counter({j:min(j+1,x,y,x+y-1-j) for j in range(x+y-1)})

def control(a,q,r,orden):
    m=4
    l=a*q+r
    altos=[a]*(q-2-r)+[a+1]*r
    if orden:
        altos.reverse()
    marcas={(a+r,2*a)} | {(x*a,l) for x in range(2,m+1)}
    y=2*a
    for h in altos:
        y+=h
        marcas.add((a,y))
    assert y==l
    d=Counter()
    p=Counter()
    top=[10*l]*(m*a+2)
    for y in range(l,0,-1):
        for x in range(m*a,0,-1):
            j=0 if (x,y) in marcas else 1+min(top[x+1],top[x])
            assert j<=a+l-2
            assert y<l or j<a
            top[x]=j
            d[j]+=1
            if a<x<=2*a and (x>a+r or y>2*a):
                assert j==2*a+l-x-y
                p[j]+=1
            if x<=a+r and y<=2*a:
                assert j==3*a+r-x-y
    assert all(d[j]==len(marcas)*(j+1) for j in range(a))
    assert p+R(a,l-a)==R(a,q*a)+R(a,(q-1)*a)
    t=p+R(a+r,2*a)
    for h in [l]*(m-2)+altos:
        t.update(R(a,h))
    assert t==d
    return a*m*l

n=s=0
for a in range(2,16):
    for r in range(1,a):
        for q in (10*a,10*a+5):
            for orden in (False,True):
                s+=control(a,q,r,orden)
                n+=1
print('Bloques',n,'celdas',s)
