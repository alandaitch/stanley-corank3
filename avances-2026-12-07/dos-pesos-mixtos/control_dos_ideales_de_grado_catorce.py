"""Dos realizaciones de la misma serie, solo una M-shellable."""
from collections import Counter
from itertools import product
from math import comb

primera=[
 ((0,0,0),(7,5,5)),
 ((7,0,0),(10,1,6)),((7,1,0),(9,5,3)),
 ((0,5,0),(8,8,1)),((0,5,1),(5,7,5)),
 ((0,0,5),(2,6,9)),((2,0,5),(7,3,7))]
segunda=[]
for x,X,q in [(0,5,12),(5,8,9)]:
    a=0
    for b in (4,6,8,9):
        if b<q:
            segunda.append(((x,a,0),(X,b,q-b)))
        a=b


def calc(t):
    w=[a*t for a in (4,2,2,1,5,3)]
    n=sum(w)
    cuenta=Counter()
    # Contar generadores agrupados por soporte de clases paralelas.
    for mask in range(64):
        support=[i for i in range(6) if mask&(1<<i)]
        if len(support)<3 or not set(support).intersection((4,5)):
            continue
        pol=[1]
        for i in support:
            nuevo=[0]*(len(pol)+w[i])
            for j,v in enumerate(pol):
                for k in range(1,w[i]+1):
                    nuevo[j+k]+=v*comb(w[i],k)
            pol=nuevo
        cuenta.update({j:z for j,z in enumerate(pol) if z})
    h=[0]*(n-2)
    for j,v in cuenta.items():
        for b in range(j-2):
            h[n-j+b]+=v*comb(j-3,b)*(-1)**b
    return h


def monomios(b,p,t):
    return set(product(*(range(i*t,j*t) for i,j in zip(b,p))))


def comprobar(t):
    h=calc(t)
    for cajas in (primera,segunda):
        union=set()
        sitios=[monomios((0,0,0),p,t) for b,p in cajas]
        for j,(b,p) in enumerate(cajas):
            assert sum(p)==17
            vals=monomios(b,p,t)
            assert union.isdisjoint(vals)
            union.update(vals)
            if cajas is segunda:
                assert union==set().union(*sitios[:j+1])
        assert union==set().union(*sitios)
        hist=Counter(map(sum,union))
        assert h==[hist[i] for i in range(len(h))]
        if cajas is primera:
            for ini in (0,1):
                aptos=[]
                for i,s in enumerate(sitios):
                    if i<ini:
                        continue
                    solo=s-set().union(*(r for j,r in enumerate(sitios) if j>=ini and i!=j))
                    minimo=tuple(map(min,zip(*solo)))
                    if minimo in solo:
                        aptos.append(i)
                assert aptos==([0] if not ini else [])
    print('Escala',t,'grado',len(h)-1,'monomios',sum(h),'coeficientes',len(h))
    if t==1:
        print('h',*h)


for a in (1,2,3,5):
    comprobar(a)
