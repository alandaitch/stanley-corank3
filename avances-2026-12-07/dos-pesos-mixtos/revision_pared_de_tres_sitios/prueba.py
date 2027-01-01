"""Revisión independiente de PARED_DE_TRES_SITIOS. Python 3 estándar."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product


class Forma(tuple):
    """Forma lineal entera en generadores independientes."""
    def __add__(self, other):
        return Forma(x+y for x, y in zip(self, other))

    def __sub__(self, other):
        return Forma(x-y for x, y in zip(self, other))


def generadores(n):
    return [Forma(int(i == k) for i in range(n)) for k in range(n)]


def perfil_formal(sitios, ordenes):
    # Se obtiene P por expansión de productos en el grupo de exponentes.
    n = sitios[0][0] + sitios[0][1] + sitios[0][2]
    assert all(a+b+c == n for a, b, c in sitios)
    numerador = Counter()
    for J in product((0, 1), repeat=3):
        if not any(J):
            continue
        minimo = [sitios[next(i for i in orden if J[i])][k]
                  for k, orden in enumerate(ordenes)]
        terminos = Counter({n: (-1)**(sum(J)-1)})
        for v in minimo:
            terminos.subtract({u-v: m for u, m in terminos.items()})
        numerador.update(terminos)
    objetivo = Counter({n: 1, n-n: -3})
    objetivo.subtract(numerador)
    return {x: m for x, m in objetivo.items() if m}


def restar(M, D):
    cuenta = Counter(M)
    cuenta.subtract(D)
    return {x: m for x, m in cuenta.items() if m}


def comprobar_listas():
    a, b, d, e, g, h, n = generadores(7)
    c, f, i = n-a-b, n-d-e, n-g-h
    sitios = ((a, b, c), (d, e, f), (g, h, i))
    for x, y in product((True, False), repeat=2):
        l, L = (d, g) if x else (g, d)
        v, V = (b, h) if y else (h, b)
        ordenes = ((0, 1, 2) if x else (0, 2, 1),
                   (0, 2, 1) if y else (2, 0, 1), (1, 2, 0))
        M = [n-L, n-e, n-c, c, n-V-f, n-a-i, n-v-i, n-l-h, n-l-f, n-a-v-f]
        D = [a, b, c, d, e, f, g, h, i, n-a-b-f, n-a-v-i, n-l-h-f]
        assert perfil_formal(sitios, ordenes) == restar(M, D)
    print("Identidad de las dos listas en las 4 elecciones de mínimos.")


def local(x, y, z, w):
    return ((y, z, x+w), (w, y+z, x), (x+y, z, w))


def alternativa(x, y, z, w):
    return ((x, y, z+w), (x, y+z, w), (x+y, z, w))


def comprobar_familias():
    pesos = x, y, z, w = generadores(4)
    pares = [a+b for a, b in combinations(pesos, 2)]
    pedido = restar(pares, pesos*2)
    for orden in ((0, 2, 1), (2, 0, 1)):
        assert perfil_formal(local(*pesos), ((0, 1, 2), orden, (1, 2, 0))) == pedido
        assert perfil_formal(alternativa(*pesos), ((0, 1, 2), orden, (1, 2, 0))) == pedido
    # Verificar las cuatro masas sobrantes con multiplicidades.
    (a, b, c), (d, e, f), (g, h, i) = local(*pesos)
    n, v, l = x+y+z+w, z, w
    M = [n-g, n-e, n-c, c, n-h-f, n-a-i, n-v-i, n-l-h, n-l-f, n-a-v-f]
    D = [a, b, c, d, e, f, g, h, i, n-a-b-f, n-a-v-i, n-l-h-f]
    extras = [x+w, y+z, x+y, w]
    assert Counter(M) == Counter(pares + extras)
    assert Counter(D) == Counter(pesos*2 + extras)
    print("Identidades formales de ambas familias y cuatro masas sobrantes.")


@lru_cache(None)
def caja(X):
    # Producto (1-t^a)(1-t^b)(1-t^c) evaluado en t=128.
    return (1-128**X[0])*(1-128**X[1])*(1-128**X[2])


def minimo(X, Y):
    return tuple(map(min, X, Y))


def cajas(S):
    A, B, C = S
    AB, BC, CA = minimo(A, B), minimo(B, C), minimo(C, A)
    return caja(A)+caja(B)+caja(C)-caja(AB)-caja(BC)-caja(CA)+caja(minimo(AB, C))


def esperado(pesos):
    # El numerador pedido para U_{3,4}.
    n = sum(pesos)
    return (1 - sum(128**(n-a-b) for a, b in combinations(pesos, 2))
            + 2*sum(128**(n-a) for a in pesos) - 3*128**n)


def vecinos(k, radio, variaciones):
    referencia = (2*k, 3*k, 4*k, 5*k)
    ref = local(*referencia)
    total = aciertos = examinados = 0
    for cambio in variaciones:
        pesos = tuple(a+b for a, b in zip(referencia, cambio))
        n = sum(pesos)
        objetivo = esperado(pesos)
        opciones = [[(a+da, b+db, n-a-b-da-db)
                     for da, db in product(range(-radio, radio+1), repeat=2)
                     if abs(n-a-b-da-db-c) <= radio] for a, b, c in ref]
        soluciones = []
        for S in product(*opciones):
            examinados += 1
            if cajas(S) == objetivo:
                soluciones.append(S)
        x, y, z, w = pesos
        prediccion = local(*pesos)
        factible = all(p in lista for p, lista in zip(prediccion, opciones))
        assert soluciones == ([prediccion] if x+y >= w and factible else [])
        assert cajas(alternativa(*pesos)) == objetivo
        aciertos += len(soluciones)
        total += 1
    print(f"k={k} radio={radio} pesos={total} ternas={examinados} soluciones={aciertos}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    comprobar_listas()
    comprobar_familias()
    vecinos(10, 1, product((-1, 0, 1), repeat=4))
    vecinos(20, 2, product(range(-2, 3), (0,), (0,), (0,)))
    vecinos(30, 3, product(range(-3, 4), (0,), (0,), (0,)))
