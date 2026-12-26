"""Prueba numérica del lema de mayorización y los parámetros de diseño."""
from itertools import accumulate,combinations
from math import comb
from collections import Counter,defaultdict


def bloque(h,b):
    d=max(i for i in range(h+1) if comb(i+1,2)<=b)
    if d==0:return [0]*h
    k,r=divmod(b-comb(d,2),d)
    return [k+d-1-i+(i<r) for i in range(d)]+[0]*(h-d)


def f(s):
    return list(accumulate((-x for x in s),initial=sum(s)))


def lema(h,H,n):
    por_masa=defaultdict(list)
    for d in range(min(h*H,n-1)+1):
        for c in combinations(range(n-1,0,-1),d):
            p=list(c)+[0]*(h*H-d)
            por_masa[sum(p)].append(f(p))
    casos=0
    for masa,sub in por_masa.items():
        objetivos={tuple(v[i]-v[i+h] for i in range(0,h*H,h)) for v in sub}
        for pedido in objetivos:
            xs=sum((bloque(h,b) for b in pedido),[])
            if max(xs)>=n or any(y and x<=y for x,y in zip(xs,xs[1:])): continue
            F=f(xs)
            for G in sub:
                if all(a>=b for a,b in zip(F[::h],G[::h])):
                    assert all(a>=b for a,b in zip(F,G))
                    casos+=1
    return casos


def diseno(q,R,b,c,cuenta):
    n=1+q*R
    h=(c*R+b-1)//b
    h2=((b-c)*R+b-1)//b
    assert max(h,h2)<=R
    if n<=250:
        for i in range(q+1):
            for j in range(q+1):
                tope=min(n-1,h*i+h2*j)
                derecha=comb(n,2)-comb(n-tope,2)
                izquierda=c*(i*q-comb(i,2))+(b-c)*(j*q-comb(j,2))
                assert izquierda<=derecha
    if c==0 or c>=2*q:
        assert not c or c>=h+2*q-2
        assert b-c>=h2+2*q-2
        cuenta['simultáneo']+=1
        return
    assert h in (1,2)
    ys=[bloque(h,l*c) for l in range(q,0,-1)]
    xs=sum(ys,[])
    assert xs==sorted(set(xs),reverse=True)
    assert 0<min(xs) and max(xs)<n
    columnas=[[0]*n for i in range(h)]
    for u in ys:
        for a,x in enumerate(u):
            columnas[a][n-x]+=1
    columnas=[list(accumulate(v)) for v in columnas]
    assert Counter(x for v in columnas for x in v if x)==Counter({i:c for i in range(1,q+1)})
    d=[r-sum(v[r] for v in columnas) for r in range(n)]
    assert d[0]==0 and all(y-x in (0,1) for x,y in zip(d,d[1:]))
    assert max(d)<=q*h2
    frecuencias=Counter(y for y in d if 0<y<q*h2)
    W=sum(sorted(frecuencias.values(),reverse=True)[:h2+q-2])
    assert W<=h2+q-2+h*q<=b-c
    pref=list(accumulate(reversed(d),initial=0))
    assert pref[-1]==(b-c)*comb(q+1,2)
    for j in range(1,q):
        assert sum(max(0,y-j*h2) for y in d)<=(b-c)*comb(q-j+1,2)
    cuenta['ancho '+str(h)]+=1


if __name__=='__main__':
    assert __debug__
    casos=sum(lema(h,H,10) for h in range(1,5) for H in range(1,5))
    print('mayorizaciones',casos,flush=True)
    cuenta=Counter()
    for q in range(2,17):
        for R in range(q+2,3*q+4):
            b,r=divmod((q*R+1)*R,q+1)
            if r:continue
            colores=set(range(2*q+1))|{b//2}
            if q<=7:colores.update(range(b//2+1))
            for c in sorted(colores):diseno(q,R,b,c,cuenta)
    print('diseños',dict(cuenta))
