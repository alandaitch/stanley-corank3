"""Control de la corrección del 18 de diciembre de 2026 en ULTIMO_PUNTO_LIBRE, §8.

Ningún humano revisó este archivo.

La Conjetura Q′ decía: con rectas de hasta tres puntos y pesos arbitrarios, todo punto f
tiene una cima alcanzable con orden de inserción libre. Es falsa con 9 puntos.
El contraejemplo es el de la revisión del 29 de noviembre contra la hipótesis FC de T3.

Partes:
1. Dos contraejemplos en AG(2,3). Búsqueda exacta sobre todos los órdenes de inserción.
2. La misma decisión con otro algoritmo: recorre los órdenes uno por uno.
3. Cruce de los dos algoritmos en sistemas al azar de 5 a 7 puntos.

Uso: python3 -B control_q_prima.py [casos]
"""
import itertools
import random
import sys
import time

AG23 = [(0, 1, 2), (0, 3, 6), (0, 4, 8), (0, 5, 7), (1, 3, 8), (1, 4, 7),
        (1, 5, 6), (2, 3, 7), (2, 4, 6), (2, 5, 8), (3, 4, 5), (6, 7, 8)]
EJEMPLOS = [((50, 46, 41, 2, 14, 1, 29, 23, 31), 4), ((50, 28, 25, 28, 41, 1, 5, 37, 45), 1)]


def bloques(centro, letras, rectas):
    """Bloques de la palabra de un centro: las rectas por el centro dentro de las letras, y las letras sueltas."""
    usados, res = set(), []
    for r in rectas:
        if centro in r:
            b = tuple(x for x in r if x != centro and x in letras)
            if len(b) >= 2:
                res.append(b)
                usados.update(b)
    for x in sorted(letras):
        if x not in usados:
            res.append((x,))
    return res


def cortes_de(disposicion, a):
    c, res = 0, [0]
    for b in disposicion:
        c += sum(a[x] for x in b)
        res.append(c)
    return tuple(res)


def compatible(viejos, nuevos, ventana):
    """Cada corte viejo c tiene un corte nuevo en [c, c + ventana]."""
    return all(any(c <= d <= c + ventana for d in nuevos) for c in viejos)


def cimas_alcanzables(n, rectas, a, f):
    """Cantidad de disposiciones de W_f, con cortes distintos, que son cima de una pila anidada.

    Baja desde la cima. El estado es el conjunto de letras de la palabra actual y sus cortes.
    Elige el centro anterior g entre las letras y una disposición de su palabra.
    """
    memo = {}

    def vive(letras, cortes):
        if len(letras) <= 1:
            return True
        clave = (letras, cortes)
        if clave not in memo:
            res = False
            for g in letras:
                resto = letras - {g}
                vistos = set()
                for perm in itertools.permutations(bloques(g, resto, rectas)):
                    viejos = cortes_de(perm, a)
                    if viejos in vistos:
                        continue
                    vistos.add(viejos)
                    if compatible(viejos, cortes, a[g]) and vive(resto, viejos):
                        res = True
                        break
                if res:
                    break
            memo[clave] = res
        return memo[clave]

    letras = frozenset(range(n)) - {f}
    vistos, vivas = set(), 0
    for perm in itertools.permutations(bloques(f, letras, rectas)):
        c = cortes_de(perm, a)
        if c not in vistos:
            vistos.add(c)
            vivas += vive(letras, c)
    return vivas, len(vistos)


def pila_de_orden(orden, rectas, a):
    """Decide si un orden de inserción dado admite pila anidada. Sube desde la primera palabra."""
    n = len(orden)
    bls = [bloques(orden[i], frozenset(orden[:i]), rectas) for i in range(n)]
    muertos = set()

    def sube(i, viejos):
        if i == n:
            return True
        if (i, viejos) in muertos:
            return False
        vistos = set()
        for perm in itertools.permutations(bls[i]):
            nuevos = cortes_de(perm, a)
            if nuevos in vistos:
                continue
            vistos.add(nuevos)
            if compatible(viejos, nuevos, a[orden[i - 1]]) and sube(i + 1, nuevos):
                return True
        muertos.add((i, viejos))
        return False

    return sube(2, cortes_de(bls[1], a)) if n >= 3 else True


def ultimo_por_ordenes(n, rectas, a, f):
    """Recorre todos los órdenes de inserción que terminan en f."""
    otros = [x for x in range(n) if x != f]
    return any(pila_de_orden(list(p) + [f], rectas, a) for p in itertools.permutations(otros))


def sistema_azar(n, rng):
    pares, rectas = set(), []
    ternas = list(itertools.combinations(range(n), 3))
    rng.shuffle(ternas)
    for t in ternas:
        ps = set(itertools.combinations(t, 2))
        if not (ps & pares) and rng.random() < 0.9:
            rectas.append(t)
            pares |= ps
    return rectas


if __name__ == "__main__":
    casos = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    t0 = time.time()
    todo_bien = True
    print("Control de la corrección de la Conjetura Q′. Ningún humano revisó este archivo.")

    for a, malo in EJEMPLOS:
        validos = []
        for f in range(9):
            vivas, total = cimas_alcanzables(9, AG23, a, f)
            if vivas:
                validos.append(f)
            if f == malo:
                print(f"Parte 1. AG(2,3) con pesos {a}. Punto {f}: {vivas} cimas alcanzables de {total}.")
                todo_bien = todo_bien and vivas == 0
        print(f"   Puntos que pueden ser el último con orden libre: {validos}.")
        todo_bien = todo_bien and validos == [x for x in range(9) if x != malo]

    for a, malo in EJEMPLOS:
        r = ultimo_por_ordenes(9, AG23, a, malo)
        print(f"Parte 2. Pesos {a}. Los 40320 órdenes que terminan en {malo}, uno por uno: {'alguno tiene pila' if r else 'ninguno tiene pila'}.")
        todo_bien = todo_bien and not r

    rng = random.Random(20261218)
    iguales = distintos = sin = 0
    for _ in range(casos):
        n = rng.choice([5, 6, 7])
        rectas = sistema_azar(n, rng)
        a = tuple(rng.choice([1, 2, 7, 30]) if rng.random() < 0.5 else rng.randint(1, 40) for _ in range(n))
        for f in range(n):
            x = cimas_alcanzables(n, rectas, a, f)[0] > 0
            y = ultimo_por_ordenes(n, rectas, a, f)
            iguales += x == y
            distintos += x != y
            sin += not x
    print(f"Parte 3. Cruce de los dos algoritmos: {iguales + distintos} pares de sistema y último punto. Coinciden {iguales}. Sin pila: {sin}.")
    todo_bien = todo_bien and distintos == 0

    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("la Conjetura Q′ es falsa con 9 puntos. Todo coincide con la nota." if todo_bien else "HAY DIFERENCIAS."))
