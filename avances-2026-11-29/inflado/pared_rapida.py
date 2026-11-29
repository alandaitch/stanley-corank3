"""Regla B rapida, caso pared: bloque de p primero (pared x=0) o ultimo (pared y=0) en todo piso.

Las muescas quedan en un eje: la cadena es automatica (Teorema R). Entonces el estado de la
busqueda es (puntos que quedan, cortes del piso anterior) y se memorizan los estados fallidos.
Los ordenes de bloques se arman de a uno con poda por ventana: cada corte nuevo l' debe cumplir
l' o l'+1 en los cortes anteriores.
Uso: python3 pared_rapida.py archivo.json   o   python3 pared_rapida.py seis q [q ...]
"""
import json
import sys
import time
from base import ideal_pila, camino, inflar, RAIZ
import geom
from muescas import palabra, hilb_rapido, h_formula


def pila_pared(g, p, L, lado, limite=2000000):
    m = g.m
    Lmask = sum(1 << x for x in L)
    malos = set()
    nodos = [0]

    def ordenes(B, prev_cortes, total):
        """B: lista de (tam, es_p). Genera filas (listas de (tam, es_p)) con p primero o ultimo y ventana."""
        pb = [x for x in B if x[1]][0]
        otros = sorted([x for x in B if not x[1]], reverse=True)

        def ok(c):
            return prev_cortes is None or c in prev_cortes or (c + 1) in prev_cortes

        def rec(pref, s, resto, fin):
            # pref: bloques puestos; s: suma; resto: multiconjunto restante (lista ordenada)
            if not resto:
                yield list(pref)
                return
            usados = set()
            for i, x in enumerate(resto):
                if x in usados:
                    continue
                usados.add(x)
                c = s + x[0]
                es_ultimo = (len(resto) == 1 and fin == "ultimo")
                if not es_ultimo and not ok(c):
                    continue
                pref.append(x)
                yield from rec(pref, c, resto[:i] + resto[i + 1:], fin)
                pref.pop()

        if lado == "x":
            if ok(pb[0]):
                for r in rec([pb], pb[0], otros, "ultimo"):
                    yield r
        else:
            # p ultimo: el ultimo corte es total - pb
            for r in rec([], 0, otros, None):
                yield r + [pb]

    def rec(Q, prev):
        nodos[0] += 1
        if nodos[0] > limite:
            return None
        fuera = Q & ~Lmask
        if fuera == 0:
            return []
        clave = (Q, prev)
        if clave in malos:
            return None
        prev_cortes = None if prev is None else set(prev)
        for j in range(m):
            if not (fuera >> j & 1):
                continue
            Q2 = Q & ~(1 << j)
            B = [(bin(b).count("1"), bool(b >> p & 1)) for b in g.groups(Q2, j)]
            total = sum(x[0] for x in B)
            for fila in ordenes(B, prev_cortes, total):
                row = [x[0] for x in fila]
                cs = []
                s = 0
                for c in row[:-1]:
                    s += c
                    cs.append(s)
                if prev_cortes is not None and not all(c in prev_cortes or c + 1 in prev_cortes for c in cs):
                    continue
                r = rec(Q2, tuple(cs))
                if r is not None:
                    return [row] + r
                if nodos[0] > limite:
                    return None
        malos.add(clave)
        return None

    rows = rec((1 << m) - 1, None)
    if not rows:
        return None
    elec = [(1, r[0]) if lado == "x" else (len(r), r[-1]) for r in rows]
    return rows, elec


def correr(nombre, m, R, p):
    t0 = time.time()
    big = [tuple(L) for L in R if len(L) >= 3]
    g = geom.Geo(m, big, [1] * m)
    rectas = [tuple(sorted(L)) for L in g.lines]
    ry = sorted((len(L) - 1 for L in rectas if p in L), reverse=True)
    for L in sorted([L for L in rectas if p in L], key=len, reverse=True):
        for lado in ("x", "y"):
            res = pila_pared(g, p, L, lado)
            if res:
                rows, elec = res
                G = ideal_pila(rows)
                T = [x for x in G if sum(x) == m - 3]
                P = camino(palabra(rows, elec), 2)
                oks = []
                for a in range(1, 6):
                    pes = [1] * m
                    pes[p] = a
                    oks.append(hilb_rapido(inflar(P, T, a - 1)) == h_formula(m, rectas, pes))
                print(nombre, "n", m, "rayos", ry, "recta final de", len(L), "puntos, pared", lado,
                      "| h a=1..5:", oks, "seg", round(time.time() - t0, 1), flush=True)
                return True
    print(nombre, "n", m, "rayos", ry, "sin pared", round(time.time() - t0, 1), flush=True)
    return False


if __name__ == "__main__":
    if sys.argv[1] == "seis":
        from seis import familia
        for q in map(int, sys.argv[2:]):
            m, R, p, _ = familia(q)
            correr("seis rectas q=%d" % q, m, R, p)
    else:
        casos = json.load(open(sys.argv[1]))
        for cs in casos:
            m = int(cs["m"])
            R = json.loads(cs["R"]) if isinstance(cs["R"], str) else cs["R"]
            correr("caso", m, R, int(cs["p"]))
