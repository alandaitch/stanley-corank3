"""Pruebas exhaustivas de PUNOX1–2 en grados pequeños. Python 3.12."""
from collections import Counter
from itertools import combinations, product
from functools import cache


def capa(r,d):
    return [p for p in product(range(d+1),repeat=r) if sum(p)==d]


def partes(v):
    for j in range(1,len(v)+1):
        yield from combinations(v,j)


@cache
def caja(p):
    return set(product(*(range(t+1) for t in p)))


def ideal(P):
    return set.union(*(caja(p) for p in P))


def paso(p,i,k):
    return p[:i]+(p[i]+k,)+p[i+1:]


def proy(p,i):
    return p[:i]+p[i+1:]


def verificar(r,d):
    datos = Counter()
    def series(J,etiquetas,G,D):
        for f in range(2,d+5):
            F = ideal([paso(p,i,f-1) for p,i in zip(J,etiquetas)])
            esperado = Counter(map(sum,G))
            for z in D:
                for j in range(f):
                    esperado[sum(z)+j] += 1
            if Counter(map(sum,F))!=esperado:
                return False
        return True

    def pareja(A,G,J,T):
        datos["pares"] += 1
        D = T-G
        R = [{proy(x,i):set() for x in T} for i in range(r)]
        for x in D:
            for i in range(r):
                R[i][proy(x,i)].add(x)
        opciones = [[i for i in range(r) if a[i]==0 or paso(a,i,-1) in G] for a in J]
        local = all(any(all(len(R[i][b])==1 for b in caja(proy(a,i)))
                        for i in range(r)) for a in J)
        acepta = False
        for etiqueta in product(*opciones):
            datos["elecciones"] += 1
            rayos = {(i,b) for i,a in zip(etiqueta,J) for b in caja(proy(a,i))}
            assert len(rayos)>=len(D)
            buen = len(rayos)==len(D)
            puntos = [next(iter(R[i][b])) for i,b in rayos if len(R[i][b])==1]
            assert buen==(len(set(puntos))==len(rayos) and set(puntos)==D)
            assert buen==series(J,etiqueta,G,D)
            if buen:
                acepta = True
                datos["simultáneas"] += 1
                assert {paso(a,i,-1) for i,a in zip(etiqueta,J) if a[i]}==set(A)
        if r==3:
            assert acepta==local
        datos["admitidos"] += acepta
    grupos = [(A,ideal(A)) for A in partes(capa(r,d))]
    for J in partes(capa(r,d+1)):
        T = ideal(J)
        for A,G in grupos:
            if G<=T:
                pareja(A,G,J,T)
    print("Variables",r,"grado",d,sorted(datos.items()))


if __name__=="__main__":
    for r,d in [(2,2),(2,3),(3,0),(3,1),(4,0)]:
        verificar(r,d)
