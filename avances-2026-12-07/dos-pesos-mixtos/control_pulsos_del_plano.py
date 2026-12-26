"""Tablas por pulsos, con desarrollo literal de filas y columnas."""
from collections import Counter


def tabla(q,R,b1):
    n=1+q*R
    L,s=divmod(R,q+1)
    assert q>=2 and L>=1
    H=n-1
    A=L*q*(q+1)
    b=n*R//(q+1)
    u=s*(s-1)//(q+1)
    assert u*(q+1)==s*(s-1) and 0<=b1<=b
    corto=s*s-u
    largo=b-corto
    menor=int(2*b1<=b)
    demanda=min(b1,b-b1)
    assert demanda<=largo

    g=list(range(1,q+1))+list(range(q,0,-1))
    por_largo=[[] for k in range(2*q+1)]
    for j in range(L*q):
        i=0
        while (z:=i*q+j*(q+1))<H:
            por_largo[min(H-z,2*q)].append((j-i,z))
            i+=1
    assert all(len(t)==L for t in por_largo[1:-1])
    grupos=[[(d,z)] for d,z in por_largo[2*q]]
    for k in range(1,q):
        grupos.extend([[x,y] for x,y in zip(por_largo[k],por_largo[2*q-k])])
    assert 2*len(grupos)+L==largo
    filas=[{} for i in range(n)]

    def agregar(t,d,e,v):
        if v:
            assert 1-R<=d<=L*q+s-1 and not any((d,e1) in filas[t] for e1 in range(2))
            filas[t][d,e]=v
    def pulso(d,z,e):
        for k,v in enumerate(g[:H-z],1):
            agregar(z+k,d,e,v)

    pos=min(len(grupos),demanda//2)
    for i,G in enumerate(grupos):
        for d,z in G:
            pulso(d,z,menor if i<pos else 1-menor)
    for i,(d,z) in enumerate(por_largo[q]):
        pulso(d,z,menor if i<demanda-2*pos else 1-menor)
    for k in range(s):
        for v in range(1,q+1):
            t=A+k*q+v
            for j in range(k):
                z=v
                if k==s-1 and 2*j<u:
                    z=0 if 2*j+2<=u else max(0,v-(q+1)//2)
                d=L*q-k+2*j
                agregar(t,d,1-menor,z)
                agregar(t,d+1,1-menor,q-z)
            agregar(t,L*q+k,1-menor,v)

    h=Counter()
    columnas=sorted(set().union(*(set(fila) for fila in filas)))
    multiplicidad=Counter(e for d,e in columnas)
    assert multiplicidad[1]<=min(2*R-L-1,b1)
    assert multiplicidad[0]<=min(2*R-L-1,b-b1)
    anterior=[0]*len(columnas)
    for t,fila in enumerate(filas):
        pref=0
        for i,col in enumerate(columnas):
            v=fila.get(col,0)
            if v:h[col[1],v]+=1
            pref+=v
            assert anterior[i]<=pref<=anterior[i]+1
            anterior[i]=pref
        assert pref==t
    assert h==Counter({(e,j):c for e,c in enumerate([b-b1,b1]) for j in range(1,q+1)})


if __name__=="__main__":
    assert __debug__
    cuenta=Counter()
    for q in range(2,11):
        for R in range(q+1,3*(q+1)):
            n=1+q*R
            b,r=divmod(n*R,q+1)
            if r:continue
            s=R%(q+1)
            u=s*(s-1)//(q+1)
            caso='sin cola' if not s else 'trivial' if not u else ('impar' if u%2 else 'par')
            valores=range(b+1) if n<=90 else sorted({0,1,b//5,b//2,(b+1)//2,b-1,b})
            for b1 in valores:
                tabla(q,R,b1)
                cuenta[caso]+=1
    print('perfiles pequeños',sum(cuenta.values()),dict(cuenta))
    for q,R in [(5,21),(5,22),(11,45),(16,17),(20,42),(29,30)]:
        n=1+q*R
        b,r=divmod(n*R,q+1)
        assert not r
        for b1 in (0,b//3,b//2,b):
            tabla(q,R,b1)
        print('q',q,'R',R,'n',n,'b',b,'cuatro repartos')
