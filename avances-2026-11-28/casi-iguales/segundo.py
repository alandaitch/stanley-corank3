"""Segundo programa: fuerza bruta sin memoria ni podas por subconjuntos.

Para cada recta final L recorre todos los ordenes de borrado de los puntos fuera de L.
Para cada orden busca ordenes de bloques piso por piso con permutaciones completas.
El anidamiento usa la definicion de la escalera: E' contenida en E por vertices maximos.
No comparte codigo con buscador.py ni con pilas.py.
Sirve para confirmar casos sin pila con pocos puntos fuera de L.
"""
import itertools


def preparar(m, rectas):
    big = [frozenset(L) for L in rectas]
    linea = {}
    for i, j in itertools.combinations(range(m), 2):
        L = next((B for B in big if i in B and j in B), frozenset((i, j)))
        linea[(i, j)] = linea[(j, i)] = L
    todas = set(linea.values())
    return linea, todas


def contenida(comp2, comp1):
    """Escalera de comp2 dentro de escalera de comp1, con totales W2 <= W1.

    Vertice maximo de E(comp2) en el corte l2: (W2 - l2 - 1, l2 - 1).
    Esta en E(comp1) si algun corte l1 cumple W2 - l2 - 1 < W1 - l1 y l2 - 1 < l1.
    """
    W1, W2 = sum(comp1), sum(comp2)
    c1 = list(itertools.accumulate(comp1))[:-1]
    c2 = list(itertools.accumulate(comp2))[:-1]
    return all(any(W2 - l2 < W1 - l1 + 1 and l2 <= l1 for l1 in c1) for l2 in c2)


def pisos_de_orden(m, a, linea, L, orden):
    """Lista de listas de masas de bloques para el orden de borrado dado."""
    Q = set(range(m))
    out = []
    for j in orden:
        Q.discard(j)
        grupos = {}
        for x in Q:
            grupos.setdefault(linea[(j, x)], []).append(x)
        out.append([sum(a[x] for x in G) for G in grupos.values()])
    return out


def anida_orden(pisos):
    """Existe una eleccion de ordenes de bloques con anidamiento en cada transicion.

    Memoria exacta sobre (piso, composicion anterior).
    """
    memo = {}

    def rec(s, prev):
        if s == len(pisos):
            return True
        if (s, prev) in memo:
            return memo[(s, prev)]
        memo[(s, prev)] = r = rec2(s, prev)
        return r

    def rec2(s, prev):
        vistos = set()
        for comp in itertools.permutations(pisos[s]):
            if comp in vistos:
                continue
            vistos.add(comp)
            if prev is not None and not contenida(comp, prev):
                continue
            if rec(s + 1, comp):
                return True
        return False
    return rec(0, None)


def decidir(m, rectas, a, solo_recta=None):
    """True si hay pila real con resto final una recta completa. Devuelve (bool, testigo)."""
    linea, todas = preparar(m, rectas)
    for L in todas:
        if solo_recta is not None and set(L) != set(solo_recta):
            continue
        fuera = [x for x in range(m) if x not in L]
        for orden in itertools.permutations(fuera):
            # Q_s debe tener rango 3: lo garantiza L mas un punto fuera de L.
            pisos = pisos_de_orden(m, a, linea, L, orden)
            if anida_orden(pisos):
                return True, (sorted(L), orden)
    return False, None
