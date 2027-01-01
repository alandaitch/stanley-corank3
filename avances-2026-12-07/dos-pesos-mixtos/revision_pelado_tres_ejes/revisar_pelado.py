"""Incidencias de PG(2,19) y recorridos de capas sin construir ideales."""

from itertools import combinations, product
from collections import deque


def plano(q):
    # Representantes con primera componente no nula igual a uno.
    puntos = [(0,0,1)] + [(0,1,i) for i in range(q)]
    puntos.extend((1,i,j) for i,j in product(range(q), repeat=2))
    O = 0
    indices = set(range(len(puntos)))
    rectas = [frozenset(i for i,(x,y,z) in enumerate(puntos)
                        if (x*a+y*b+z*c) % q == 0) for a,b,c in puntos]
    assert len(rectas) == q*q+q+1
    parejas = set(combinations(sorted(indices),2))
    por = [[] for p in puntos]
    for R in rectas:
        assert len(R)==q+1
        for e in combinations(sorted(R),2):
            parejas.remove(e)
        for p in R:
            por[p].append(R)
    assert not parejas and all(len(f)==q+1 for f in por)
    radial = por[O]
    familias = [radial[:2], radial[2:8], radial[8:14], radial[14:]]
    capas = [set.union(set(),*f)-{O} for f in familias]
    capas[0].add(O)
    assert set.union(*capas)==indices and sum(map(len,capas))==len(indices)
    print("puntos",len(indices),"capas",*map(len,capas))
    return O, por, familias, capas


def pesos(capas):
    factores = []
    for C in capas:
        factores += [len(C)] + [1]*len(C)
    base = 1 + sum(map(len, capas))
    R = 0
    for j, h in enumerate(reversed(factores)):
        assert R < base**j
        R += h*base**j
    print("dígitos",len(factores),"base",base,"bits del total", R.bit_length())


def incidencia(q,O,por,familias,capas):
    for j in range(1,4):
        capa = capas[j]
        arriba = set.union(*capas[:j])
        for p in arriba:
            assert min(len(R & capa) for R in por[p])==0
        minimo = min(len((R-{u}) & capa)-3 for u in capa for R in por[u])
        assert minimo>=2
        print("capa",j+1,"pares de transición",len(arriba)*len(capa),
              "mínimo en un rayo de llegada tras tres bajas",minimo)
    for i in range(3):
        abajo = set.union(*capas[i+1:])
        A,B = familias[i][:2]
        verificados = 0
        for p in abajo:
            usadas = set()
            pares = []
            for R in por[p]:
                if O in R:
                    continue
                (a,) = R & A
                (b,) = R & B
                assert {a,b} <= capas[i] and a!=b and not {a,b} & usadas
                usadas.update((a,b))
                pares.append(R)
            assert len(pares)==q
            for u in abajo-{p}:
                assert sum(u in R for R in pares)<=1
                verificados += 1
        print("capa superior",i+1,"pares de centros inferiores",verificados)


def ventanas(q):
    # Restando el número de puntos intermedios en la primera dirección,
    # el desfase de los prefijos está en {0,1} en los q cortes interiores.
    # En los extremos tome los valores más desfavorables, 0 y 1.
    estados = {0:1}
    for i in range(1,q+2):
        paso = {}
        for r in ((0,1) if i<=q else (1,)):
            for s, cant in estados.items():
                assert 2+r-s >= 1
                paso[r] = paso.get(r,0)+cant
        estados = paso
    assert estados[1] == 2**q
    print("secuencias de desfases",estados[1])


def palabras():
    # Solo se conserva cuántas veces se visitó cada capa, saturando en 4,
    # y la última capa en cada eje. Identifique ejes por permutación.
    inicial = ((0,0,0,0),(0,0,0))
    vistos = {inicial}
    cola = deque([inicial])
    arcos = 0
    while cola:
        c, ejes = cola.popleft()
        for r, anterior in enumerate(ejes):
            for j in (1,2,3,4):
                if 0 < anterior < j and c[j-1]<4:
                    continue
                # Ningún par de centros inferiores consecutivos en un eje
                # cuando se han quitado hasta tres puntos de la capa superior.
                if any(c[i-1]<4 for i in range(1,min(anterior,j))):
                    continue
                arcos += 1
                d = list(c)
                d[j-1] = min(4,d[j-1]+1)
                f = list(ejes)
                f[r] = j
                siguiente = (tuple(d), tuple(sorted(f)))
                if siguiente not in vistos:
                    cola.append(siguiente)
                    vistos.add(siguiente)
    assert all(c[3]<4 for c,e in vistos)
    print("estados de capas",len(vistos),"transiciones por eje y capa",arcos)
    print("máximo de pasos en la capa 4",max(c[3] for c,e in vistos))


if __name__ == '__main__':
    assert __debug__
    q = 19
    datos = plano(q)
    pesos(datos[-1])
    incidencia(q,*datos)
    ventanas(q)
    palabras()
