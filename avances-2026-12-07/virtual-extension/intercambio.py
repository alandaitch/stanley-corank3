"""Bloques contiguos para dos excepciones. Ningún humano revisó este código."""
from itertools import accumulate
import random,signal
from tabla import completar,verificar


def grupos(xs,p,forzado=None):
    q=sorted(xs,key=lambda j:-1 if j is None else p[j])
    k=q.pop(0)
    l=q.pop(q.index(forzado) if forzado is not None and forzado in q else 0)
    return [[k,l]]+[[j] for j in q]


def construir(p,g,X,Y,U,w,y):
    m=len(Y)
    K=X&Y
    assert m>=2 and len(X)==m and len(K)<=1 and U not in X|Y and y>=w>0
    comun=next(iter(K),None)
    a=grupos(sorted(Y),p,comun)
    b=grupos(sorted(X-Y)+[None]*len(K),p)
    masa=lambda q:sum(p[j] for j in q if j is not None)
    a.sort(key=masa)
    b.sort(key=masa,reverse=True)
    pares=sorted(zip(a,b),key=lambda t:-max(len(t[0]),len(t[1])))
    cargas=[masa(u)+masa(v) for u,v in pares]
    extras=[[] for _ in pares]
    for j in [U]+sorted(set(range(len(p)))-X-Y-{U}):
        i=min(range(m-1),key=cargas.__getitem__)
        cargas[i]+=p[j]
        extras[i].append(j)
    if not K:
        # Si se puede, alejar los dos cambios de orientación.
        k=next(i for i,(_,v) in enumerate(pares) if len(v)==2)
        s=next(i for i,q in enumerate(extras) if U in q)
        if k!=s:
            perm=[k]+[i for i in range(m-1) if i not in (k,s)]+[s]
            pares=[pares[i] for i in perm]
            extras=[extras[i] for i in perm]
    ka=next(i for i,(u,_) in enumerate(pares) if len(u)==2)
    kb=next(i for i,(_,v) in enumerate(pares) if len(v)==2)
    if K:
        z=max(ka,kb)
        assert abs(ka-kb)<=1
        if pares[ka][0][z-ka]!=comun:pares[ka][0].reverse()
        if pares[kb][1][z-kb] is not None:pares[kb][1].reverse()
    ys=[j for u,v in pares for j in u]
    xs=[j for u,v in pares for j in v]
    asignacion=[[j for j in u+v if j is not None]+extras[i] for i,(u,v) in enumerate(pares)]
    assert max(cargas)-min(cargas)<=m//2
    abajo=[];arriba=[];antes=True
    for i,(v,u) in enumerate(zip(ys,xs)):
        if u is None:
            assert v==comun
            arriba.append(v);abajo.append(v)
        else:
            abajo.extend([v,u] if i<=kb else [u,v])
            arriba.extend([u,v] if antes else [v,u])
        if i<m-1:
            abajo.extend(extras[i])
            arriba.extend(extras[i])
            if U in extras[i]:antes=False
    assert sorted(arriba)==sorted(abajo)==list(range(len(p)))
    for i,q in enumerate(asignacion):
        assert set(q)<=set(abajo[abajo.index(ys[i]):abajo.index(ys[i+1])+1])
    _,filas,_=completar(p,Y,abajo,asignacion)
    verificar(p,Y,abajo,filas)
    P=list(accumulate(g[j]+w*(j in X)+y*(j==U) for j in arriba))[:-1]
    Q=list(accumulate(g[j]+w*(j in Y) for j in abajo))[:-1]
    assert all(any(b<=a<=b+y for a in P) for b in Q if 0<b<sum(g)+m*w)
    return arriba,abajo,filas


def pruebas():
    rnd=random.Random(9903)
    num=0
    for m in range(2,19):
        for c in (0,1):
            for _ in range(12):
                X=set(range(m))
                Y=set(range(c))|set(range(m,2*m-c))
                U=2*m-c
                p=[0]*(U+1)
                resto=m*(m-1)//2
                while resto:
                    q=rnd.randint(1,min(m//2,resto))
                    p.append(q);resto-=q
                rnd.shuffle(p)
                w=rnd.randint(1,30)
                y=w+rnd.randrange(30)
                g=[rnd.randint(0,y if j in X-Y else 10*y) for j in range(len(p))]
                construir(p,g,X,Y,U,w,y)
                num+=1
    print("Tablas con intercambio:",num)


if __name__=='__main__':
    signal.alarm(45)
    pruebas()
