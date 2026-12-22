#!/usr/bin/env python3
"""bruto.py -- fuerza bruta literal del revisor independiente.

Uso: python3 bruto.py c p2 p1 p0     (parejas "a,b;c,d" o "-")
Imprime la clase de toda disposicion C de W_{c-2}, en orden lexicografico de bloques:
  0 = con cadena, 1 = falla de dos pasos, 2 = sin continuacion.
Usa solo las definiciones del texto (Tres pasos, seccion 1):
  Gale:  X <= Y si para todo umbral X tiene a lo sumo tantas letras sobre el umbral como Y.
  Servir: V sirve a P si (i) |V|=|P| y P<=V, o (ii) |V|=|P|+1 y V <= P+g.
  Transicion: cada prefijo de D tiene un servidor entre los prefijos de E.
No usa ninguna poda: toda B contra toda C, toda E contra toda B.
"""
import sys
import itertools


def parse(s):
    return [] if s == '-' else [tuple(map(int, t.split(','))) for t in s.split(';')]


def blocks(m, pairs):
    used = set()
    bl = []
    for a, b in pairs:
        assert a != b and a not in used and b not in used and 0 <= a < m and 0 <= b < m
        bl.append(frozenset((a, b)))
        used |= {a, b}
    for i in range(m):
        if i not in used:
            bl.append(frozenset((i,)))
    return bl


def gale(X, Y, top):
    for t in range(0, top + 2):
        if sum(1 for x in X if x >= t) > sum(1 for y in Y if y >= t):
            return False
    return True


def prefixes(bl, order):
    res = [frozenset()]
    cur = set()
    for k in order:
        cur |= bl[k]
        res.append(frozenset(cur))
    return res


def serves(V, P, g):
    if len(V) == len(P) and gale(P, V, g):
        return True
    if len(V) == len(P) + 1 and gale(V, P | {g}, g):
        return True
    return False


def trans(PD, PE, g):
    for P in PD:
        if not any(serves(V, P, g) for V in PE):
            return False
    return True


def main():
    c = int(sys.argv[1])
    p2, p1, p0 = parse(sys.argv[2]), parse(sys.argv[3]), parse(sys.argv[4])
    bC, bB, bE = blocks(c - 2, p2), blocks(c - 1, p1), blocks(c, p0)
    n, g = c - 2, c - 1
    prefE = [prefixes(bE, o) for o in itertools.permutations(range(len(bE)))]
    prefB = [prefixes(bB, o) for o in itertools.permutations(range(len(bB)))]
    alive = [any(trans(PB, PE, g) for PE in prefE) for PB in prefB]
    out = []
    for oc in itertools.permutations(range(len(bC))):
        PC = prefixes(bC, oc)
        cont = False
        chain = False
        for PB, al in zip(prefB, alive):
            if trans(PC, PB, n):
                cont = True
                if al:
                    chain = True
                    break
        out.append('0' if chain else ('1' if cont else '2'))
    print(''.join(out))


if __name__ == '__main__':
    main()
