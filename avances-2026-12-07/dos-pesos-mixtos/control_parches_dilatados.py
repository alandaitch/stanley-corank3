"""Control de perfiles en parches dilatados. Usar Python 3.10 o posterior."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import comb

from control_parches_de_dos_rectas import coloca, extra, pieza


def perfil(b, q, u):
    # q puntos de peso b, u de peso uno. Se admite la lista vacía.
    l = q*b+u
    return Counter({j: l-1-j-q*max(0,b-1-j) for j in range(l-1)})


def histograma(marcas, b=0):
    # En las piezas del §3 comprueba también los dos bordes.
    R = Counter()
    infinito = sum(map(len,marcas))+1
    arriba = []
    for y in reversed(range(len(marcas))):
        F = marcas[y]
        arriba.extend([infinito]*(len(F)+1-len(arriba)))
        for x in reversed(range(len(F))):
            a = 0 if F[x] else 1+min(arriba[x],arriba[x+1])
            assert a<infinito
            R[a] += 1
            arriba[x] = a
            if b:
                if F[x]:
                    assert x%b==b-1
                if x==len(F)-1:
                    assert a<b
                if y==len(marcas)-1:
                    assert a<b-x%b
    return R


@cache
def bloque(b,q,u,v=None):
    assert q>1 or (v is None and u>=2)
    H = (q-1)*b+u+(v or 0)
    F = [bytearray(q*b) for _ in range(H)]
    a = 0
    C = perfil(b,q,u)
    C.subtract(perfil(b,0,u))
    if v is not None:
        C.update(perfil(b,q,v))
        C.subtract(perfil(b,0,v))
    else:
        for j in range(b):
            C[j] += b*comb(q,2)
    for h in (u,v):
        if h:
            a += h
            F[a-1][-1] = 1
    for i in range(q):
        for j in range(q-1):
            x, y = (i+1)*b-1, a+(j+1)*b-1
            if v is not None:
                if i==q-1 or j==q-2:
                    F[y][x] = 1
            elif i+j==q-2:
                F[y][x] = 1
            elif i+j>q-2:
                for k in range(b):
                    F[y-k][x] = 1
    assert histograma(F,b)==C
    return q,H,F


def controla(b, g, lineas):
    D = sum(g)
    K = max(b*q+u for q,u in lineas)
    g = sorted(g, key=lambda a:a>=b)
    h0 = sum(a for a in g if a<b)
    B = (D-h0)//b*b
    W, P, eta = [], [], []
    w = D
    for a in g[:-1]:
        w -= a
        W.extend([w]*a)
        p = (B if a<b else w)//b
        P.extend([p]*a)
        eta.extend(w%b if a>=b and j%b==0 and j+b<=a else 0 for j in range(a))

    objetivo, simples, grupos = Counter(), Counter(), defaultdict(list)
    T = N = conversiones = 0
    for (q,u),n in lineas.items():
        if not n:
            continue
        assert n>0 and q+u>=2
        for j,c in perfil(b,q,u).items():
            objetivo[j] += n*c
        if q:
            while u>b:
                q += 1
                u -= b
                simples[b] += n
                conversiones += n
            T += n*(b*comb(q,2)+q*u)
            if (q,u)==(1,1):
                N += n
            else:
                grupos[q].extend([u]*n)
        if u>=2:
            simples[u] += n
    Q = sum(n*(l//2) for l,n in simples.items())
    S1 = sum(extra(l) for l,n in simples.items() if n%2)
    Sb = sum(b*comb(q,2) for q,lista in grupos.items() if len(lista)%2)
    assert objetivo.total()==sum(W)==b*T+sum(n*comb(l,2) for l,n in simples.items())
    assert sum(P)+sum(eta)>=T
    assert N*b>=(2*K+b)*D+b*Sb
    assert Q>=(3*K+b-3)*D+K*K+S1

    y0, exceso = len(W), -T
    while exceso<0:
        y0 -= 1
        exceso += P[y0]+eta[y0]
    corte_h = min(exceso,P[y0])
    corte_v = exceso-corte_h
    M = [bytearray([1])*w for w in W]
    barras_v = 0
    for y in range(y0,len(W)):
        for k in range(corte_h if y==y0 else 0,P[y]):
            M[y][k*b:(k+1)*b-1] = bytes(b-1)
        for i in range(corte_v if y==y0 else 0,eta[y]):
            barras_v += 1
            for j in range(b-1):
                M[y+j][b*P[y]+i] = 0

    piezas = []
    for q,lista in grupos.items():
        if q==1:
            piezas += [bloque(b,q,u) for u in lista]
        else:
            for j in range(0,len(lista),2):
                piezas.append(bloque(b,q,*lista[j:j+2]))
    A = [p-1 for p in P[y0+1:] if p>1]
    assert sum(w*h for w,h,F in piezas)==T-N+Sb
    assert sum(A)>=sum(w*h for w,h,F in piezas)
    posiciones = coloca(A,[(w,h) for w,h,F in piezas]) if piezas else []
    assert posiciones is not None
    for (x,y),(w,h,F) in zip(posiciones,piezas):
        for j,r in enumerate(F):
            M[y0+1+y+j][x*b:(x+w)*b] = r

    lista = []
    for l,n in simples.items():
        if l>=3:
            lista.extend([pieza(l,True)]*(n//2))
            if n%2:
                lista.append(pieza(l,False))
    A0 = W[:y0]
    A1 = [w-B for w in W[y0:h0] if w>B]
    j = 0
    for dx,dy,A in ((0,0,A0),(B,y0,A1)):
        if not A:
            continue
        cap = max(0,sum(A)-(K-1)*(A[0]+len(A)))
        i = j
        while j<len(lista) and lista[j][0]*lista[j][1]<=cap:
            cap -= lista[j][0]*lista[j][1]
            j += 1
        pos = coloca(A,[(w,h) for w,h,F in lista[i:j]])
        assert pos is not None
        for (x,y),(w,h,F) in zip(pos,lista[i:j]):
            for r in range(h):
                for s in range(w):
                    if (s,r) not in F:
                        M[dy+y+r][dx+x+s] = 0
    assert j==len(lista)
    assert histograma(M)==objetivo
    print("b D K",b,D,K,"celdas",sum(W),"y0",y0,"B",B,
          "verticales",barras_v,"corte",corte_h,corte_v,
          "conversiones",conversiones,"exceso impar",Sb,S1)


def filas(b,m,u,ciclico):
    # m filas de dos puntos de peso b y u unitarios.
    d = [0]*(u+2)
    for i in range(m):
        k = i if ciclico else 0
        d[k%len(d)] += 1
        d[(k+1)%len(d)] += 1
    g = [b*t+m-t for t in d]
    A = Counter()
    for s,t in combinations(d,2):
        A[2,0] += s*t
        A[1,1] += s*(m-t)+t*(m-s)
        A[0,2] += (m-s)*(m-t)
    A[2,0] -= m
    A[1,1] -= 2*u*m
    A[0,2] -= m*comb(u,2)
    A[2,u] = m
    controla(b,g,A)


if __name__=="__main__":
    assert __debug__
    for b in range(3,10):
        for u in range(2,b+1):
            bloque(b,1,u)
        for q in range(2,6):
            for u in range(b+1):
                bloque(b,q,u)
                for v in range(b+1):
                    bloque(b,q,u,v)
    print("rectangulos del parrafo 3",bloque.cache_info().currsize)
    for b,m,u in ((3,92,3),(4,93,4),(5,72,5),(6,71,8)):
        for ciclico in (False,True):
            filas(b,m,u,ciclico)
    for b in (3,7):
        # Un rayo de 35 puntos de peso b, 220 rayos unitarios.
        controla(b,[35*b]+[1]*220,{(0,2):comb(220,2),(1,1):220*35})
    # Rayos sin exteriores largas. El corte inicial suprime una barra vertical.
    rayos = [(3,22),(7,11),(10,22),(17,19),(22,7),(13,23),(11,10),(5,24)]
    A = Counter()
    for (q,u),(r,v) in combinations(rayos,2):
        A[2,0] += q*r
        A[1,1] += q*v+r*u
        A[0,2] += u*v
    controla(3,[3*q+u for q,u in rayos],A)
