"""FANO_CORTES.md. Ningún humano revisó este archivo.

Uso: python3 -B control_fano_cortes.py
Recorrido sin catálogo hasta siete puntos. En las fallas de dominancia
compara el criterio y las ventanas exactas para pesos reales ordenados.
"""
import itertools
import z3

from control_dominancia_ternas import prepara, vecinos, pila_dom
from control_dominancia_un_lado import todos_los_sistemas


FILAS = [
    ("013 024 056 125 146 236 345", 0, 1, 2),
    ("014 023 056 125 136 246 345", 0, 2, 1),
    ("014 025 036 123 156 246 345", 1, 2, 0),
]


def criterio(t, a):
    for texto, l, x, d in FILAS:
        completa = {tuple(map(int, r)) for r in texto.split()}
        if set(t) not in (completa, completa - {(l, x, 3)}):
            continue
        h, s = a[3]+a[4], sum(a[:3])
        parejas = [a[i]+a[j] for i, j, k in t if k == 6]
        assert len(parejas) == 3
        return z3.Or(a[l] == a[x], a[3] == a[d],
                     *[z3.Or(p >= h, p >= s) for p in parejas])
    return z3.BoolVal(True)


def listas(i, t, a):
    pares = [(x, y) for x, y, k in t if k == i]
    libres = set(range(i)) - {x for r in pares for x in r}
    bloques = pares + [(x,) for x in sorted(libres)]
    for orden in itertools.permutations(bloques):
        yield [sum(a[x] for r in orden[:j] for x in r) for j in range(1, len(orden))]


def alcanzable(n, t, a):
    anteriores = [([], z3.BoolVal(True))]
    for i in range(2, n):
        nuevas = []
        for v in listas(i, t, a):
            opciones = []
            for p, posible in anteriores:
                ventanas = [z3.Or([z3.And(u <= w, w <= u+a[i-1]) for w in v]) for u in p]
                opciones.append(z3.And(posible, *ventanas))
            nuevas.append((v, z3.Or(opciones)))
        anteriores = nuevas
    return z3.Or([ok for _, ok in anteriores])


def principal():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    print("Fano y orden puro. Ningún humano revisó este archivo.")
    print("z3", z3.get_version_string())
    for n in range(3, 8):
        total = 0
        fallas = []
        vec, alto = prepara(n)
        for t in todos_los_sistemas(n):
            total += 1
            if not pila_dom(n, vecinos(n, t), vec, alto, list(range(n))):
                fallas.append(t)
        print(n, "puntos.", total, "sistemas.", len(fallas), "sin pila de dominancia.")
        assert (total, len(fallas)) == [(2, 0), (5, 0), (26, 0), (271, 0), (5596, 14)][n-3]
        a = [z3.Real(f"a{i}") for i in range(n-1)]
        especiales = 0
        for t in fallas:
            test = criterio(t, a)
            especiales += not z3.is_true(test)
            s = z3.SolverFor("QF_LRA")
            s.add(a[0] > 0, *[x <= y for x, y in zip(a, a[1:])])
            s.add(z3.Xor(alcanzable(n, t, a), test))
            respuesta = s.check()
            print(" ".join("".join(map(str, r)) for r in t),
                  "universal" if z3.is_true(test) else "criterio (1)", respuesta)
            assert respuesta == z3.unsat, t
        assert especiales == (6 if n == 7 else 0)
    print("RESULTADO: todas las comparaciones coinciden.")


if __name__ == "__main__":
    principal()
