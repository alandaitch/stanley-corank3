"""Ejemplos de G1_PAREJAS.md. Ningún humano revisó este archivo.

Uso: python3 -B control_g1_parejas.py
"""
import itertools
import random
from control_dominancia_un_lado import bloques, prefijos, sirve, transicion


def paso(b, a, g, modo):
    return transicion(prefijos(b), prefijos(a), g, modo)


def directo(b, a, x, g, modo):
    grupos = [[((x, g),)] if p == (x,) else
              [tuple((v,) for v in perm) for perm in itertools.permutations(p)]
              for p in b]
    for elegidos in itertools.product(*grupos):
        z = sum(elegidos, ())
        assert paso(b, z, g, modo)
        for i in range(len(a)+1):
            if paso(z, a[:i]+[(g+1,)]+a[i:], g+1, modo):
                return True
    return False


def criterio(b, a, x, g, modo):
    cortes = {len(p): p for p in [()] + prefijos(a)}
    desde, hasta = 0, g+1
    fallan = set()
    vistos = set()
    opciones = []
    for bloque in b:
        if bloque == (x,):
            bloque = (x, g)
        elif len(bloque) == 2:
            opciones.append([tuple(sorted(vistos | {v}, reverse=True)) for v in bloque])
        vistos.update(bloque)
        opciones.append([tuple(sorted(vistos, reverse=True))])
    for lista in opciones:
        j = len(lista[0])

        def vale(con, sin):
            candidatos = [cortes[k] for k in sin if k in cortes]
            candidatos += [(g+1,)+cortes[k] for k in con if k in cortes]
            return any(sirve(p, v, g+1, modo) for p in lista for v in candidatos)

        if not vale([], [j, j+1]):
            hasta = min(hasta, j)
        if not vale([j-1, j], []):
            desde = max(desde, j)
        if not vale([j], [j]):
            fallan.add(j)
    return any(desde <= q <= hasta and q not in fallan for q in cortes)


def lista(texto):
    return [tuple(map(int, b)) for b in texto.split()]


def ejemplos():
    b = lista("2 5 1 03 4")
    a = lista("6 14 35 02")
    assert paso(lista("2 1 0 3 4"), b, 5, "uno")
    assert paso(b, a, 6, "uno") and not paso(b, a, 6, "dos")
    casos = 0
    for z in itertools.permutations(lista("0 1 2 3 4 56")):
        for i in range(5):
            casos += 1
            assert not (paso(b, z, 6, "uno") and paso(z, a[:i]+[(7,)]+a[i:], 7, "uno"))
    z = lista("2 56 1 0 3 4")
    assert paso(b, z, 6, "uno") and paso(z, lista("6 14 7 02 35"), 7, "uno")
    assert not criterio(b, a, 5, 6, "uno")
    print("Nueve puntos.", casos, "intentos sin éxito. Reparación verificada.")
    b, a = lista("0 12 3"), lista("0 34 1 2")
    assert paso(lista("0 1 2"), b, 3, "uno") and paso(b, a, 4, "uno")
    assert all(not paso(lista(t), a, 4, "uno") for t in ("0 1 2 3", "0 2 1 3"))
    assert criterio(b, a, 0, 4, "uno") and directo(b, a, 0, 4, "uno")
    print("Siete puntos. Criterio exacto positivo. La condición simple falla.")


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    print("G1 con parejas. Ningún humano revisó este archivo.")
    ejemplos()
    rng = random.Random(19122026)
    for modo in ("uno", "dos"):
        probados = sirven = 0
        for _ in range(8000):
            g = rng.randrange(3, 10)
            x = rng.randrange(g)
            usados = {tuple(sorted((x, g)))}
            rectas = []
            for centro in (g, g+1):
                pares = list(itertools.combinations(range(centro), 2))
                rng.shuffle(pares)
                for p in pares:
                    r = p + (centro,)
                    nuevos = set(itertools.combinations(r, 2))
                    if not (usados & nuevos) and rng.random() < .25:
                        usados.update(nuevos)
                        rectas.append(r)
            b, a = (bloques(list(range(g+2)), rectas, i) for i in (g, g+1))
            rng.shuffle(b)
            rng.shuffle(a)
            if not paso(b, a, g, modo):
                continue
            pred = criterio(b, a, x, g, modo)
            assert pred == directo(b, a, x, g, modo)
            probados += 1
            sirven += pred
        print(modo, probados, "transiciones locales sorteadas.", sirven, "aceptadas.")
    print("RESULTADO: todo coincide.")


if __name__ == "__main__":
    main()
