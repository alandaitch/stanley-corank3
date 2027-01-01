"""Control exacto de OCHO_CORTES.md. Ningún humano revisó este archivo.

Uso: python3 -B control_ocho_cortes.py
Sin catálogo. El único parámetro es el orden de las etiquetas.
"""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, permutations

import z3 as z

from control_dominancia_ternas import pila_dom, prepara, vecinos
from control_dominancia_un_lado import todos_los_sistemas
from control_fano_cortes import FILAS, criterio

A = z.Reals("a0 a1 a2 a3 a4 a5 a6")
ORDEN = [A[0] > 0] + [x <= y for x, y in zip(A, A[1:])]


def prediccion(t):
    casos = []
    for inicio in (0, 1):
        inducido = {(i-inicio, j-inicio, k-inicio) for i, j, k in t
                    if i >= inicio and k < inicio+7}
        for texto, il, ix, id_ in FILAS:
            fila = {tuple(map(int, r)) for r in texto.split()}
            if inducido not in (fila, fila - {(il, ix, 3)}):
                continue
            if inicio == 0:
                casos.append(("inicial", criterio(inducido, A)))
                continue
            u = A[0]
            a = A[1:]
            l, x, d, r, s = a[il], a[ix], a[id_], a[3], a[4]
            pares = [a[i]+a[j] for i, j, k in inducido if k == 6]
            test = z.Or(*[z.Or(p+u >= r+s, p >= l+x+d) for p in pares],
                        x == l, d+u >= r, x == l+u, z.And(x < l+u, r+u <= x+d))
            casos.append(("final", test))
    assert len(casos) <= 1
    return casos[0] if casos else ("resto", z.BoolVal(True))


@lru_cache(None)
def masa(conjunto):
    return sum(A[j] for j in range(7) if conjunto & (1 << j))


@lru_cache(None)
def sirve(i, corte, lista):
    return z.Or([z.And(masa(corte) <= masa(y), masa(y) <= masa(corte)+A[i-1])
                 for y in lista])


@lru_cache(None)
def alcanzables(i, t):
    if i == 1:
        return [((), z.BoolVal(True))]
    pares = [(1 << x) | (1 << y) for x, y, k in t if k == i]
    # Las máscaras de los pares son disjuntas. Sumarlas da su unión.
    partes = pares + [1 << x for x in range(i) if not (sum(pares) & (1 << x))]
    prev = alcanzables(i-1, tuple(r for r in t if r[-1] < i))
    res = []
    for orden in permutations(partes):
        cortes = tuple(accumulate(orden[:-1]))
        condicion = z.Or([z.And(ok, *[sirve(i, x, cortes) for x in viejos])
                          for viejos, ok in prev])
        res.append((cortes, condicion))
    return res


def verificar(t, etiqueta, test):
    # Hecho 8 del puente: si la cima cierra a lo sumo una terna basta el prefijo.
    i = 7 if sum(r[-1] == 7 for r in t) >= 2 else 6
    estados = alcanzables(i, tuple(r for r in t if r[-1] <= i))
    pila = z.Or([ok for _, ok in estados])
    solver = z.SolverFor("QF_LRA")
    solver.add(*ORDEN, z.Xor(pila, test))
    resultado = solver.check()
    assert resultado == z.unsat, (t, resultado)
    if etiqueta != "resto":
        solver = z.SolverFor("QF_LRA")
        solver.add(*ORDEN, z.Not(test))
        assert solver.check() == z.sat


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    print("Orden puro con ocho puntos. Ningún humano revisó este archivo.")
    print("z3", z.get_version_string())
    vec, alto = prepara(8)
    grupos = Counter()
    total = 0
    for t in todos_los_sistemas(8):
        total += 1
        directa = pila_dom(8, vecinos(8, t), vec, alto, list(range(8)))
        # Las seis filas tienen al menos seis ternas. Comprobamos además
        # que ninguna fila excepcional quede en la parte de dominancia.
        if directa and len(t) < 6:
            continue
        etiqueta, test = prediccion(t)
        if directa:
            assert etiqueta == "resto"
            continue
        verificar(t, etiqueta, test)
        grupos[etiqueta] += 1
    print("Sistemas:", total, "Sin pila de dominancia:", sum(grupos.values()))
    for k in ("inicial", "final", "resto"):
        print(k, grupos[k], "diferencias lógicas insatisfacibles.")
    assert total == 231577
    assert grupos == {"inicial": 15, "final": 15, "resto": 67}
    print("Cada una de las 30 excepciones admite pesos sin pila en el orden puro.")
    print("RESULTADO: todo coincide.")


if __name__ == "__main__":
    main()
