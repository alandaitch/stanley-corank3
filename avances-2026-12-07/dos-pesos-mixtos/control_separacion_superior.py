"""Pilas por rayos reales y comparación con el numerador de las rectas."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random


def geometria(a,L):
    libres=set(combinations(range(len(a)),2))
    for r in L:
        assert len(r)>=3 and set(combinations(r,2))<=libres
        libres.difference_update(combinations(r,2))
    return list(L)+sorted(libres)


def cotas(v):
    return (all(v[i]>=2*sum(v[:i])-2 for i in range(2,len(v))),
            all(v[i]>=3*v[i-1] and (i==len(v)-1 or v[i]>=3*sum(v[:i]))
                for i in range(2,len(v))))


def orden(a,L,hist):
    R=geometria(a,L)
    m=len(a)
    P=[[] for _ in a]
    for r in R:
        for k in range(1,len(r)):P[r[k]].append(r[:k])
    def w(G):return sum(a[i] for i in G)
    def masa(p):return sum(map(w,p))
    def viejos(i):return [G for G in P[i] if w(G)>a[i-1]+1]
    def otros(i):return [G for G in viejos(i) if i-1 not in G]
    def cortes(p):return list(accumulate(map(w,p),initial=0))
    pila=[[],P[1]]
    for i in range(2,m):
        g=a[i-1]
        p=pila[-1]
        H=otros(i)
        G=next(G for G in P[i] if i-1 in G)
        def maximo(q):return max(map(w,q),default=0)
        if not H:
            V=sorted(P[i],key=w,reverse=True)
            if viejos(i):
                assert maximo(p)>=w(G)-g
                if w(p[0])!=maximo(p):V.reverse()
                hist['solo nuevo']+=1
            pila.append(V)
            continue
        A=viejos(i-1)
        inv=bool(A and w(p[0])==maximo(p))
        if inv:p=p[::-1]
        libres=p[:-len(A)] if A else p[:]
        fijos=p[len(libres):]
        assert set(fijos)==set(A)
        assert not A or w(fijos[-1])==maximo(p)
        if len(G)>1 and not A:
            libres.remove(G[:-1])
            fijos=[G[:-1]]
        def mezcla(J):return any((x,) not in libres for x in J)
        M=[J for J in H if mezcla(J)]
        D=[J for J in H if J not in M]
        if A:hist['seguidas']+=1
        if i+1<m and otros(i+1):assert not M and w(G)<=g+1
        assert not M or not A
        assert all((J[-1],) in libres and w(J[:-1])<=g for J in H)
        primero=[]
        if maximo(D)==maximo(P[i]):
            elegido=max(D,key=w)
            D.remove(elegido)
            primero=[elegido]
        if not M:
            primero.extend(D)
            D=[]
        def abrir(Js):
            z=[(p,) for J in Js for p in reversed(J)]
            for q in z:libres.remove(q)
            return z
        izquierda=abrir(primero)
        derecha=abrir(D)
        if M:
            hist['mixtas']+=1
            U={x for J in M for x in J[:-1]}
            reserva=sorted([q for q in libres if U.intersection(q)],key=w,reverse=True)
            for q in reserva:libres.remove(q)
            K=maximo(reserva)
            Y=max(w(J[:-1]) for J in M)
            if Y+K>g+1:
                F=g//2+1
                assert g%2==0 and Y==K==F
                assert all(w(J[:-1])<F or a[J[-1]]==g for J in M)
                hist['paridad']+=1
            M.sort(key=w,reverse=True)
            t=f=0
            for J in M:
                while reserva and f+w(reserva[0])<=t:
                    q=reserva.pop(0)
                    izquierda.append(q)
                    f+=w(q)
                assert 0<=t-f<=g-w(J[:-1])
                x=(J[-1],)
                libres.remove(x)
                izquierda.append(x)
                t+=w(J[:-1])
            libres+=reserva
        relleno=[q for q in P[i] if q not in H and q!=G]
        A1=izquierda+libres+derecha+fijos
        B1=primero+M+relleno+D+[G]
        if i+1<m and not viejos(i+1):hist['salida ligera']+=1
        if maximo(B1)>max(w(B1[0]),w(B1[-1])):
            assert not viejos(i)
        pila[-1]=A1[::-1] if inv else A1
        pila.append(B1[::-1] if inv else B1)
    n=sum(a)
    h=Counter()
    for i in range(1,m):
        V=pila[i]
        assert sorted(V)==sorted(P[i])
        d=masa(V)
        assert d==sum(a[:i])
        if i>1:
            assert all(any(x<=y<=x+a[i-1] for y in cortes(V)[1:-1])
                       for x in cortes(pila[i-1])[1:-1])
        b=Counter({0:1,d:len(V)-1})
        for G in V:b[d-w(G)]-=1
        for j,q in b.items():
            h[n-d-a[i]+j]+=q
            h[n-d+j]-=q
    assert max(w(pila[-1][0]),w(pila[-1][-1]))==maximo(pila[-1])
    f=Counter({0:1})
    for G in R:f[n-w(G)]-=1
    for j,t in enumerate(a):f[n-t]+=sum(j in G for G in R)-1
    f[n]=-sum(f.values())
    assert f==h


def ejemplos():
    rng=Random(704)
    h=Counter()
    for m in range(5,13):
        for modo in (0,1):
            for _ in range(300):
                a=sorted(rng.randint(2,7)*3**rng.randint(0,3) for j in range(m))
                candidatos=[]
                for k in range(3,min(6,m)):
                    for r in combinations(range(m),k):
                        if cotas([a[j] for j in r])[modo]:candidatos.append(r)
                rng.shuffle(candidatos)
                candidatos.sort(key=len,reverse=True)
                L=[]
                for r in candidatos:
                    if all(len(set(r)&set(t))<2 for t in L):L.append(r)
                orden(a,L,h)
                h['listas']+=1
                if any(len(r)>=4 for r in L):h['largas']+=1
    a=[2,2,2,2,6,6,6,18]
    L=[(0,1,6),(2,3,6),(0,2,4,7),(1,3,5,7)]
    assert all(cotas([a[j] for j in r])[0] for r in L)
    orden(a,L,h)
    a=[8,8,14,14,24,42]
    L=[(0,1,4),(2,3,5)]
    assert all(cotas([a[j] for j in r])[1] for r in L)
    orden(a,L,h)
    assert h['paridad'] and h['seguidas']
    print('Muestras y ejemplos',sorted(h.items()))


if __name__=='__main__':
    assert __debug__
    ejemplos()
