"""Verificación por caminos entre estados, sin los algoritmos de capas."""
from collections import Counter
from functools import lru_cache
from itertools import product, accumulate

datos = Counter()


@lru_cache(None)
def estados(n):
    return tuple(sorted(((0,) + tuple(accumulate(v)) for v in
                         product((0, 1), repeat=n-1)), key=sum))


def resta(b, a):
    return tuple(y-x for x, y in zip(a, b))


@lru_cache(None)
def predecesores(b):
    lista = []
    for u in estados(len(b)):
        d = resta(b, u)
        if min(d) >= 0 and max(d) > 0:
            lista.append((u, d))
    return lista


def agregar(c, d):
    return tuple(x+d.count(j+1) for j, x in enumerate(c))


def libre(n):
    for a in estados(n):
        posibles = {a: {(0,0,0): 0}}
        for b in estados(n):
            d = resta(b, a)
            if min(d) < 0 or a == b:
                continue
            opciones = {}
            for u, paso in predecesores(b):
                if u not in posibles or max(paso) > 3:
                    continue
                for c, largo in posibles[u].items():
                    suma = agregar(c, paso)
                    if largo + 1 < opciones.get(suma, n):
                        opciones[suma] = largo + 1
            posibles[b] = opciones
            masa = sum(d)
            for t in range(masa//3+1):
                for k in range((masa-3*t)//2+1):
                    c = (masa-3*t-2*k, k, t)
                    if t == 0:
                        paridad = c[0] >= sum(x % 2 for x in d)
                        assert (c in opciones) == paridad
                        datos['paridad'] += 1
                        if not paridad:
                            continue
                    elif c[0] < sum(x >= 1 for x in d) or k < sum(x >= 2 for x in d):
                        continue
                    assert opciones[c] <= min(c[0], max(d))
                    datos['altura ' + str(3 if t else 2 if k else 1)] += 1


@lru_cache(None)
def binaria(a, b, cargas):
    if not cargas:
        return a == b
    return any(max(v) == 1 and sum(v) == cargas[-1]
               and binaria(a, u, cargas[:-1]) for u, v in predecesores(b))


def fijas(n):
    for a in estados(n):
        for b in estados(n):
            d = resta(b, a)
            if min(d) < 0:
                continue
            for c in range(1, 4):
                for cargas in product(range(1, n), repeat=c):
                    peso = sum(cargas)
                    if any(sum(sorted(cargas, reverse=True)[:i]) >
                           sum(min(x, i) for x in d) for i in range(1, c+1)):
                        continue
                    L = max(j for j in range(max(d)+1)
                            if sum(min(j,x) for x in d) <= peso)
                    cuenta = 0
                    for u in estados(n):
                        dif = resta(u, a)
                        if sum(dif) != peso:
                            continue
                        if all(min(L,x) <= y <= min(L+1,x) for x,y in zip(d,dif)):
                            assert binaria(a, u, cargas)
                            cuenta += 1
                    assert cuenta
                    datos['estados intermedios'] += cuenta
                    datos['listas binarias'] += 1


def camino(a, b, c):
    # Búsqueda sin regla de prefijos parciales. Se prueban todos los estados
    # intermedios en orden de suma decreciente, hasta encontrar un camino.
    @lru_cache(None)
    def seguir(u, falta, limite):
        if not any(falta):
            return () if u == b else None
        if limite == 0:
            return None
        for v in reversed(estados(len(a))):
            if v == u or min(resta(b,v)) < 0:
                continue
            paso = resta(v,u)
            if min(paso) < 0 or max(paso) > len(c):
                continue
            prox = tuple(x-paso.count(i+1) for i,x in enumerate(falta))
            if min(prox) >= 0:
                cola = seguir(v, prox, limite-1)
                if cola is not None:
                    return (v,)+cola
        return None
    respuesta = seguir(a, c, min(c[0], max(resta(b,a))))
    assert respuesta is not None
    return respuesta


if __name__ == '__main__':
    for n in range(2, 8):
        libre(n)
    for n in range(2, 6):
        fijas(n)
    # Criterio (1) a altura cuatro con hueco máximo once.
    tramo = camino((0,)*12, tuple(range(12)), (11,10,9,2))
    print('altura cuatro', len(tramo), 'columnas')
    # Plano afín de orden 3 sin un punto. Un centro con una terna.
    # Otro con dos pares. Los otros rayos son de tamaño uno.
    a = (0,)*6+(1,2)
    b = tuple(range(8))
    for u in estados(8):
        if binaria(a, u, (2,)) and min(resta(b, u)) >= 0:
            print('plano afín recortado', u, len(camino(u,b,(9,7))), 'columnas libres')
            datos['tramos afines'] += 1
    assert datos['tramos afines']
    for k in sorted(datos):
        print(k, datos[k])
    print('OK')
