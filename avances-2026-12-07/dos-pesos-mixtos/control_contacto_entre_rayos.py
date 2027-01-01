"""Contacto de rayos, cortes e ideales de los planos. Python 3.10 o posterior."""
from bisect import bisect_left
from collections import Counter
from itertools import accumulate, combinations
from random import Random

from control_rayos_pesados import base, insercion, numerador


def contacto(A,B,t):
    ant = list(accumulate(A))
    for s in accumulate(B):
        i = bisect_left(ant,s)
        assert i<len(ant) and s<=ant[i]<=s+t


def ordena(partes,v,pesos):
    inicial = next(r for r in partes if v in r)
    C = pesos[v]
    z = lambda r: sum(pesos[x] for x in r)
    bajas = [z(r) for r in partes if r!=inicial and z(r)<=C+1]
    altas = [z(r) for r in partes if r!=inicial and z(r)>C+1]
    assert sum(altas)<=sum(h for x,h in pesos.items() if x[0]==v[0])
    return [z(inicial)]+bajas+altas,len(altas)


def listas(rayos,lineas,pesos,c):
    anteriores = None
    altas = []
    pasos = []
    for i,fila in enumerate(rayos):
        for j,u in enumerate(fila):
            A = [tuple(z for z in L if z[0]>i) for L in lineas if u in L]
            A = [l for l in A if l]
            if j==len(fila)-1 and i<len(rayos)-1:
                R,h = ordena(A,rayos[i+1][0],pesos)
                altas.append(h)
            else:
                R = sorted((sum(pesos[x] for x in l) for l in A),reverse=True)
            if anteriores:
                contacto(anteriores,R,pesos[u])
                if not j:
                    assert R[0]>=anteriores[0]-pesos[u]
                else:
                    assert max(anteriores)<=pesos[u]+1
            anteriores = R
            pasos.append((pesos[u],R,c+sum(pesos[x] for x in fila[j+1:])))
    return pasos,altas


def casos_de_marcas():
    # Cuatro rayos, tres puntos en cada uno. Quitar transversales y completar con pares.
    r = Random(133)
    rayos = [[(i,j) for j in range(3)] for i in range(4)]
    puntos = [z for R in rayos for z in R]
    n = 0
    for _ in range(24):
        lineas = []
        for s in range(3):
            for k in range(3):
                L = [(i,(s*i+k)%3) for i in range(3)]+[(3,s)]
                L = [x for x in L if r.randrange(5)]
                if len(L)>=3:
                    lineas.append(L)
        for x,y in combinations(puntos,2):
            if x[0]!=y[0] and not any(x in L and y in L for L in lineas):
                lineas.append([x,y])
        w = {}
        for R in reversed(rayos):
            h = max(1,sum(w.values()))
            for x in R:
                w[x] = h+r.randrange(4)
        pasos,_ = listas(rayos[:-1],lineas,w,1)
        marcas = set()
        columnas = []
        for a,R,_ in pasos:
            columnas.extend([sum(R)]*a)
            marcas.update((len(columnas)-1,y-1) for y in accumulate(R))
        A = {}
        D = sum(w.values())+1
        for x in reversed(range(len(columnas))):
            for y in reversed(range(columnas[x])):
                A[x,y] = (0 if (x,y) in marcas else
                          1+min(A.get((x+1,y),D),A.get((x,y+1),D)))
                assert A[x,y]<D
        F = Counter()
        for L in lineas:
            m = sum(w[x] for x in L)
            for j in range(m-1):
                F[j] += m-1-j-sum(max(w[x]-1-j,0) for x in L)
        assert F==Counter(A.values())
        n += len(A)
    print("casos de marcas",24,"celdas",n)


def plano(q,a):
    assert q>2*a+2 and a>=4 and all(q%p for p in range(2,q))
    r,T,V,b = q//2,q*q+1,2**(a*q+2),q+1-a
    rayos = [[(i,j) for j in range(q)] for i in range(q+1)]
    lineas = [[(i,(s*i+k)%q) for i in range(q)]+[(q,s)]
              for s in range(q) for k in range(q)]
    w = {x:1 for R in rayos[a:] for x in R}
    M = []
    for i in reversed(range(a)):
        D = b+2+sum(M)
        M.append((r-1)*D)
        for x in rayos[i]:
            j = x[1]
            h = M[-1]-int(j>0) if j<r else D
            w[x] = T*(V*h+2**(i*q+j))
    c = T*(V+2**(a*q))
    pasos,altas = listas(rayos[:a],lineas,w,c)
    assert altas==[r-1]*(a-2)+[0]
    for i in range(a-1):
        for j,k in ((i,i+1),(i+1,i)):
            A,B = sorted((w[x] for x in rayos[j]),reverse=True)[:2]
            d = max(w[x] for x in rayos[k])
            assert 0<A-B<d and A<(q-1)*d
    S = [(y,x,z) for x,y,z in base(q,b)]
    S = [(x,y,z) for y,z,x in insercion([(y,z,x) for x,y,z in S],c,[q]*b)]
    for h,R,m in reversed(pasos):
        S = insercion(S,h,R+[m])
    n = sum(w.values())+c
    assert len(set(S))==len(S) and all(sum(t)==n for t in S)
    C = Counter({0:1,n:-len(S)})
    for h in list(w.values())+[c]:
        C[n-h] += q
    for R in rayos:
        C[n-c-sum(w[x] for x in R)] -= 1
    clases = {x:[] for R in rayos[a:] for x in R}
    for L in lineas:
        h = sum(w[x] for x in L)
        C[n-h] -= 1
        for x in L:
            if x in clases:
                clases[x].append(h//T)
    assert len({tuple(sorted(v)) for v in clases.values()})==q*b
    A,_ = numerador(S)
    assert A==C
    for k,h,residuo in ((a+2,b,{0,b-1}),(2,q,{0,q-1})):
        for falta in range(2):
            for especial in range(2):
                s = k*(b-1)+especial*(q-b)-falta
                assert {s%h,(s+1)%h}.isdisjoint(residuo)
    print("q a b",q,a,b,"partes largas",*altas,"sitios",len(S))


if __name__=="__main__":
    assert __debug__
    casos_de_marcas()
    for q in (11,13,17,19):
        for a in range(4,(q-1)//2):
            plano(q,a)
