"""Ensayos de ODMX1 y ODMX2. Python 3.12 con aserciones activas."""
from collections import Counter
from functools import lru_cache
from math import gcd
from propagar_en_rayos import dos, verificar


def previa(D,C):
    """Tramo de distancia 2D-C entre dos edades (f-1)C."""
    f = D//C
    dist = 2*D-C
    A = (f-1)*C
    posibles = [D]+list(range(C,dist+1,C))

    @lru_cache(None)
    def seguir(a,saldo):
        for g in posibles:
            if g<=a or g>saldo:
                continue
            if g==saldo:
                if g>A and not (a and A and g==D):
                    return True
                continue
            for b in range(0,min(g,D),C):
                if a and b and g==D:
                    continue
                if seguir(b,saldo-g+b):
                    return True
        return False
    return seguir(A,dist)


def recorridos(D,C):
    """Máximo alcanzable de m-h en cada estado local de un lado."""
    f = D//C
    S = D+C
    pila = [(0,0,False)]
    mejor = {pila[0]:0}
    while pila:
        e = pila.pop()
        a,r,doble = e
        for g in [D]+list(range(C,D,C)):
            if g<=a:
                continue
            for b in range(0,g,C):
                if g==D and (a and b or doble and b==f*C):
                    continue
                z = (r-g+b)%S
                if z>b+C:
                    continue
                k = mejor[e]+(1 if g==D else -g//C)+b//C
                assert k<=f+2
                p = (b,z,g==D and a==f*C and not b)
                if p not in mejor or mejor[p]<k:
                    mejor[p] = k
                    pila.append(p)
    assert max(mejor.values())==f+2
    return len(mejor)


def control_1():
    datos = Counter()
    for f in range(2,11):
        assert previa(2*f+1,2)
        datos["semienteros"] += 1
        for C in range(3,13):
            for i in range(1,C):
                if gcd(i,C)!=1:
                    continue
                D = f*C+i
                assert not previa(D,C)
                datos["cocientes"] += 1
                datos["estados"] += recorridos(D,C)
    print("ODMX1",sorted(datos.items()))


def ampliar(P,q,D,C,datos):
    d,m = divmod(D,C)
    assert m==0 and d>0
    R = [(x,y,z+q*C) for x,y,z in P]
    ant = set()
    for t in range(q):
        M = q*d+t
        F = []
        for j in range(1,q):
            u = max(0,t+j%(d+1)-q)
            if u:
                F.append(((j-1)*d+u,(q-j+1)*d+t-u))
            F.append((j*d,(q-j)*d+t-u))
        if t:
            F.append(((q-1)*d+t,d))
        assert all(any(x>=a and y>=b for x,y in F) for a,b in ant)
        K = Counter()
        x,y = 0,M
        for a,b in F+[(M,0)]:
            assert x<a and y>b
            K[M-x-b] += 1
            x,y = a,b
            if b:
                assert (x+d)//(d+1)+(y+d)//(d+1)<=q
                edad = M-x-y
                assert edad>=0
                if edad:
                    assert (x,y) in ant
                    datos["heredadas"] += 1
                    K[edad] -= 1
                else:
                    R.append((C*x,C*y,C*(q-t)))
        ant = set(F)
        assert K==Counter([d]*q+([t] if t else []))
        datos["filas"] += 1
    assert len(R)==len(P)+q*q-1
    datos["ampliaciones"] += 1
    if d<(q+1)//2-2:
        datos["fuera de DMREX1"] += 1
    return R


def control_2():
    datos = Counter()
    for q in range(2,21):
        for d in range(1,10):
            a = [d,2*d,3]
            P = ampliar(dos(q,*a[:2]),q,3*d,3,datos)
            verificar(q,a,P)
            datos["sitios"] += len(P)
            datos["series"] += 1
    for q in range(2,15):
        a = [3,5]
        P = dos(q,*a)
        while len(a)<q+1:
            D = sum(a)
            c = D//next(i for i in (5,4,3,2,1) if D%i==0)
            P = ampliar(P,q,D,c,datos)
            a.append(c)
            verificar(q,a,P)
            datos["sitios"] += len(P)
            datos["series"] += 1
    print("ODMX2",sorted(datos.items()))


if __name__=='__main__':
    control_1()
    control_2()
