"""Control independiente por vectores y filas. Ningún humano revisó este texto."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product, accumulate
from math import comb
import sys

# Una firma enumera las entradas no nulas de la columna en orden decreciente.
FIJAS = ((2, 2, 1, 1), (2, 1, 1, 1), (1, 1, 1, 1))
TIPOS = {(1,)*i for i in range(1, 5)}
TIPOS.update((2,)+(1,)*i for i in range(1, 4))
TIPOS.update([(2,2,1,1), (2,2,1,1,1), (3,2,1)])
TIPOS = sorted(TIPOS)


def canonico(datos):
    return tuple(sorted(datos, reverse=True))


def familias(k=0, saldo=13, datos=FIJAS):
    if saldo == 0:
        yield canonico(datos)
        return
    for i in range(k, len(TIPOS)):
        t = TIPOS[i]
        if sum(t) <= saldo:
            yield from familias(i, saldo-sum(t), datos+(t,))


@lru_cache(None)
def opciones(t):
    return sorted(set(permutations(t+(0,)*(7-len(t)))))


@lru_cache(None)
def vectores(datos, resto=(1,2,3,4,5,6,7), intercaladas=0):
    if not datos:
        return () if not any(resto) else None
    for i, t in enumerate(datos):
        if i and t == datos[i-1]:
            continue
        costo = int(t[0] == 1 and datos[0][0] > 1)
        if costo > intercaladas:
            continue
        for v in opciones(t):
            siguiente = tuple(a-b for a,b in zip(resto,v))
            if any(y-x not in (0,1) for x,y in zip((0,)+siguiente, siguiente)):
                continue
            cola = vectores(datos[:i]+datos[i+1:], siguiente, intercaladas-costo)
            if cola is not None:
                return (v,)+cola
    return None


def por_filas(orden):
    """Orden fijo. Extiende por filas. La diferencia entre prefijos vale 0 o 1."""
    @lru_cache(None)
    def fila(r, anterior, libres):
        if r == 8:
            return not any(libres)

        def avanzar(j, nueva, saldos, d):
            if j == len(orden):
                return d == 1 and fila(r+1, nueva, saldos)
            for e in (0,1):
                a = anterior[j]+e-d
                t = libres[j]
                if a == 0:
                    if len(t) > 7-r:
                        continue
                elif a in t:
                    k = t.index(a)
                    t = t[:k]+t[k+1:]
                else:
                    continue
                if avanzar(j+1, nueva+(a,), saldos+(t,), e):
                    return True
            return False

        return avanzar(0, (), (), 0)
    return fila(1, (0,)*len(orden), orden)


def revisar(datos, columnas):
    assert canonico(tuple(canonico(x for x in v if x) for v in columnas)) == datos
    prev = [0]*len(columnas)
    for r, fila in enumerate(zip(*columnas), 1):
        assert sum(fila) == r
        assert all(a-b in (0,1) for a,b in zip(accumulate(fila), accumulate(prev)))
        prev = fila


def h_rectas(rectas, pesos):
    # Los complementos de independientes son generadores.
    M = sum(pesos.values())
    hist = [0]*(M-2)
    grados = Counter(p for L in rectas for p in L)
    masas = [sum(pesos[p] for p in L) for L in rectas]
    for j in range(M-2):
        i = M-j
        f = comb(M,i) - sum(comb(m,i) for m in masas)
        f += sum((g-1)*comb(pesos[p],i) for p,g in grados.items())
        for k in range(M-2-j):
            hist[j+k] += (-1)**k * comb(M-3-j,k) * f
    return hist


def ejemplo(rayos, puras, a, w):
    # Numeramos Q de 1 a 8 y los puntos de la recta desde 9.
    Q = set(range(1,9))
    T = tuple(range(9,9+len(rayos)))
    lineas = [T]
    for p, grupos in zip(T, rayos):
        falta = Q.copy()
        for grupo in grupos:
            assert set(grupo) <= falta
            falta -= set(grupo)
            lineas.append((p,)+grupo)
        lineas.extend((p,i) for i in sorted(falta))
    lineas.extend(puras)
    libres = set(combinations(sorted(Q.union(T)),2))
    for L in lineas:
        for par in combinations(sorted(L),2):
            libres.remove(par)
    lineas.extend(sorted(libres))
    pesos = dict(zip(T,a))
    pesos.update(dict.fromkeys(Q,w))
    bases = {p:[] for p in T}
    ceros = []
    # Contracciones sucesivas en el orden 1,...,8.
    for q in sorted(Q):
        for L in lineas:
            if q not in L:
                continue
            resto = len([x for x in L if x in Q and x>q])
            if set(L).intersection(T):
                p, = set(L).intersection(T)
                bases[p].append(resto)
            elif resto:
                if min(L) == q:
                    ceros.append(tuple(range(resto,0,-1)))
    mult = [(canonico(x for x in bases[p] if x), pesos[p]) for p in T]
    mult.extend((t,0) for t in ceros)
    datos = canonico(t for t,b in mult if t)
    columnas = vectores(datos, intercaladas=2)
    revisar(datos,columnas)
    orden = []
    for v in columnas:
        firma = canonico(x for x in v if x)
        k = next(i for i,(t,b) in enumerate(mult) if t == firma)
        _,b = mult.pop(k)
        orden.append((b,(0,)+v))
    for t,b in mult:
        assert not t
        orden.append((b,(0,)*8))
    G = set()
    for r in range(8):
        partes = [b+v[r]*w for b,v in orden if b+v[r]*w]
        corto = sum(partes)
        assert corto == sum(a)+r*w
        for corte in list(accumulate(partes))[:-1]:
            G.update(product(range(corte),range(corto-corte),range((7-r)*w,(8-r)*w)))
    h = h_rectas(lineas,pesos)
    assert Counter(map(sum,G)) == dict(enumerate(h))
    for x,y,z in G:
        assert not x or (x-1,y,z) in G
        assert not y or (x,y-1,z) in G
        assert not z or (x,y,z-1) in G
        assert x+y+z == len(h)-1 or (x+1,y,z) in G or (x,y+1,z) in G or (x,y,z+1) in G
    print('Ideal',w,a,puras,len(G))


def main():
    if not __debug__:
        sys.exit('Ejecutar sin -O')
    lista = list(familias())
    assert len(set(lista)) == len(lista) == 220
    pendientes = lista
    print('Familias',len(lista))
    for i in range(3):
        quedan = []
        for datos in pendientes:
            tabla = vectores(datos, intercaladas=i)
            if tabla is None:
                quedan.append(datos)
            else:
                revisar(datos,tabla)
        pendientes = quedan
        print('Máximo de binarias intercaladas',i,'pendientes',len(pendientes))
    fallo, = pendientes
    print('Única pendiente',fallo)
    ordenes = sorted(set(permutations(fallo)))
    assert len(ordenes) == 1680
    for orden in ordenes:
        assert not por_filas(orden)
    print('Órdenes descartados por filas',len(ordenes))
    R = [((1,4),(2,5),(3,6),(7,8)), ((1,5,7),(2,4),(3,8)), ((1,2,3),(4,5,6))]
    S = [((1,5),(2,4),(3,7),(6,8)), ((2,5,7),(1,6),(3,4)), R[2]]
    for w,a in [(1,[1,1,1]),(4,[1,2,3]),(2,[5,3,2])]:
        ejemplo(R, [], a,w)
        ejemplo(R, [(1,6,8),(3,4,7)], a,w)
        ejemplo(R+[(),((1,6,8),)], [], a+[1,2],w)
        ejemplo(S, [(1,4,7,8)], a,w)


if __name__ == '__main__':
    main()
