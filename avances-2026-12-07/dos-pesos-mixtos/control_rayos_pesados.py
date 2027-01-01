"""Base con dos escaleras distintas y rayos pesados. Anchos positivos."""
from collections import Counter
from itertools import accumulate
from math import gcd


def bandas(q,b):
    g = gcd(q,b)
    n = (b-1)*q//b
    longitudes = [q*(b-((t+1)*b+q-1)//q) for t in range(n)]
    finales = {}
    for k in range(1,b-1):
        t,r = divmod(k*q,b)
        if r:
            assert t not in finales and longitudes[t]==q*(b-k-1)
            finales[t] = list(range(b-1,r,-1))
    fijas = {}
    libres = []
    disponibles = Counter()
    for j in range(1,b//2+1):
        deficit = q*q-(q*g if j%g==0 else 0)
        if 2*j==b:
            assert deficit%2==0
            deficit //= 2
        disponibles[j] = deficit
    for t,L in enumerate(longitudes):
        cola = finales.get(t,[])
        if t==0:
            fila = [max((-x)%b,1) for x in range(1,L+1)]
            fijas[t] = fila
        elif L-len(cola)<b-1:
            assert L==q and cola
            fila = [b-1]*(L-len(cola)) + cola
            fijas[t] = fila
        else:
            fila = list(range(b-1,0,-1))+cola
            libres.append((t,L-len(fila),cola))
        disponibles.subtract(min(j,b-j) for j in fila)
    assert all(a>=0 for a in disponibles.values())
    extra = list(disponibles.elements())
    assert len(extra)==sum(r for _,r,_ in libres)
    for t,r,cola in libres:
        ini = list(range(1,b)) + [extra.pop() for _ in range(r)]
        fijas[t] = sorted(ini, reverse=True) + cola
    assert not extra
    for t,L in enumerate(longitudes):
        fila = fijas[t]
        assert len(fila)==L and fila[0]==b-1
        assert all(d==b-1 or c-1<=d<=c for c,d in zip(fila,fila[1:]))
    return fijas


def base(q,b):
    assert q>=3 and 2<=b<=q
    m = q*b
    cortes = bandas(q,b)
    alturas = Counter()
    sitios = []
    previo = set()
    for x in range(1,m):
        h = (m-x)//q*q
        puntos = {h,m-x}
        for t in range(h//b):
            puntos.add(t*b+cortes[t][x-1])
            puntos.add((t+1)*b)
        puntos.discard(0)
        a = 0
        for z in sorted(puntos):
            assert not previo or z in previo or z+1 in previo
            alturas[z-a] += 1
            a = z
            y = m-x-z
            if y:
                assert y>0 and x+(-x)%q+z<=m and x+(-x)%b+y<=m
                if q%b<=1:
                    assert y+z+(-z)%b<=m
                sitios.append((x,y,z))
        previo = puntos
    esperado = Counter({r:b for r in range(1,q)})
    esperado.update({r:q*q for r in range(1,b)})
    assert alturas==esperado
    return sitios


def numerador(sitios):
    # Cortes en x y escalera en yz. Cada término es el de una caja.
    num = Counter()
    total = 0
    x0 = 0
    for x in sorted({x for x,y,z in sitios}):
        perfil = []
        for y,z in sorted(((y,z) for u,y,z in sitios if u>=x),reverse=True):
            if not perfil or z>perfil[-1][1]:
                perfil.append((y,z))
        y0 = 0
        for y,z in reversed(perfil):
            assert x0<x and y0<y and z>0
            total += (x-x0)*(y-y0)*z
            for a,eps in ((x0,1),(x,-1)):
                for d,s in ((y0,1),(y,-1)):
                    num[a+d] += eps*s
                    num[a+d+z] -= eps*s
            y0 = y
        x0 = x
    return num,total


def control_base(q,b,S):
    n = q*b
    C = Counter({0:1,n-1:n*q,n:-len(S)})
    C[n-q] -= b
    C[n-b] -= q*q
    N,T = numerador(S)
    assert N==C
    return T


def pesos(q,b,modo):
    # Rayos verticales de la carta afín. La recta del infinito es liviana.
    A = {}
    for i in reversed(range(q+1-b)):
        D = b+sum(map(max,A.values()))
        if modo==0:
            A[i] = [D]*q
        elif modo==1:
            A[i] = [3*D]+[D+(i+y)%(D+1) for y in range(1,q)]
        elif modo==2:
            A[i] = [(q-1)*D]+[min((q-1)*D,D+1+y) for y in range(1,q)]
            if i==q-b-1:
                A[i] = [(q-1)*D]+[1]*(q-1)
        else:
            assert modo==3
            A[i] = [3*D]+[D+D*(y%2) for y in range(1,q)]
    return [A[i] for i in sorted(A)]


def pasos(q,b,A,c):
    t = len(A)
    for i,fila in enumerate(A):
        for y,w in enumerate(fila):
            # Pendiente 1 une el último de i-1 con el primero de i.
            transversal = [b+sum(A[j][(y+s*(j-i))%q] for j in range(i+1,t))
                           for s in [1,0]+list(range(2,q))]
            if y==0 or i==t-2:
                transversal.sort(reverse=True)
            radial = c+sum(fila[y+1:])
            yield w,transversal+([radial] if radial else [])


def esc(lista):
    W = sum(lista)
    return [(W-s,s) for s in accumulate(lista[:-1])]


def insercion(S,t,lista):
    W = sum(lista)
    E = esc(lista)
    assert all(any(x<=u and y<=v for u,v in E) for x,y,z in S)
    T = [(x,y,z+t) for x,y,z in S] + [(u,v,t) for u,v in E]
    assert all(x+y+z==W+t for x,y,z in T)
    return T


def certificado(q,b,A,c):
    # Sólo q primo. Centros de (i,0) a (i,q-1) para cada rayo i.
    S = [(y,x,z) for x,y,z in base(q,b)]
    if c:
        R = insercion([(y,z,x) for x,y,z in S],c,[q]*b)
        S = [(x,y,z) for y,z,x in R]
    for w,lista in reversed(list(pasos(q,b,A,c))):
        S = insercion(S,w,lista)
    return S


def control_plano(q,b,A,c):
    assert all(q%p for p in range(2,q)) and len(A)==q+1-b
    S = certificado(q,b,A,c)
    assert len(set(S))==len(S)
    F = A+[[1]*q for _ in range(b-1)]
    puntos = [a for fila in F for a in fila]+[1]*q+([c] if c else [])
    rectas = [c+sum(fila) for fila in F]+[q+c]
    for s in range(q):
        for l in range(q):
            rectas.append(1+sum(fila[(s*x+l)%q] for x,fila in enumerate(F)))
    n = sum(puntos)
    C = Counter({0:1,n:-len(S)})
    for a in puntos:
        C[n-a] += q
    for a in rectas:
        C[n-a] -= 1
    assert sum(C.values())==0
    N,T = numerador(S)
    assert N==C
    return n,len(S),T


if __name__=='__main__':
    assert __debug__
    B = R = A = 0
    for q in range(3,31):
        for b in range(2,q+1):
            S = base(q,b)
            B += 1
            if q<=10 or (q,b)==(19,6):
                total = control_base(q,b,S)
                R += 1
                if q==19:
                    print("base",q,b,"sitios",len(S),"celdas",total)
    print("bases",B,"numeradores",R)
    for q in (3,5,7):
        for b in range(2,q+1):
            for modo in range(4):
                for c in (0,1,q+1):
                    resultado = control_plano(q,b,pesos(q,b,modo),c)
                    A += 1
                    if (q,b,c)==(7,4,1):
                        print("plano",q,b,"cruce",c,"modo",modo,"masa, sitios, celdas",resultado)
    print("planos ponderados",A)
