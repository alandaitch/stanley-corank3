"""Regla combinada para el Teorema H con caminos de muescas.

Regla A: p en una recta maxima; pila D' fija; busqueda de muescas (muescas.buscar).
Regla B: pila real fina con recta final L que contiene a p; en cada piso la muesca es la del
         bloque de p; las muescas forman una cadena (Teorema R). Busqueda en profundidad.
Regla C: como B, pero con cualquier eleccion de muescas (muescas.buscar en la hoja).
Uso: python3 regla.py m [desde hasta]   (catalogo; verifica cada exito contra el conteo de bases)
"""
import itertools
import sys
import time
from collections import Counter
from base import filas_dprima, ideal_pila, rayos, camino, verificar, prueba, rango2
import geom
from muescas import buscar, palabra, notch


def comparable(a, b):
    return (a[0] <= b[0] and a[1] <= b[1]) or (a[0] >= b[0] and a[1] >= b[1])


def cortes(row):
    out = []
    s = 0
    for c in row[:-1]:
        s += c
        out.append(s)
    return out


def ventana(row, prev):
    """Cada corte l' de row tiene un corte l de prev con l' <= l <= l'+1."""
    if prev is None:
        return True
    cp = set(cortes(prev))
    return all(l in cp or (l + 1) in cp for l in cortes(row))


def pila_real(g, p, L, modo="B", limite=50000, torre=False):
    centros = []
    """Devuelve (filas, eleccion) o None. modo B: muesca del bloque de p. modo C: cualquiera."""
    m = g.m
    Lmask = sum(1 << x for x in L)
    W = m - 1
    nodos = [0]
    ry = None
    if modo == "C":
        ry = sorted((g.w(x) for x in g.groups((1 << m) - 1, p)), reverse=True)

    def rec(Q, prev, rows, elec, cadena):
        nodos[0] += 1
        if nodos[0] > limite:
            return None
        fuera = Q & ~Lmask
        if fuera == 0:
            if modo == "B":
                return rows, elec
            r = buscar(rows, ry, limite=5000)
            return (rows, r) if isinstance(r, list) else None
        z = len(rows)
        Wz = W - z
        cands = [j for j in range(m) if fuera >> j & 1]
        if torre and len(rows) > 0:
            # seguir con la recta por p del centro anterior
            ult = centros[-1]
            linea = g.line_of[p][ult]
            cands.sort(key=lambda j: 0 if (linea >> j & 1) else 1)
        for j in cands:
            Q2 = Q & ~(1 << j)
            gs = g.groups(Q2, j)
            B = [(bin(b).count("1"), bool(b >> p & 1)) for b in gs]
            vistos = set()
            perms = itertools.permutations(B)
            if torre:
                pb = [x for x in B if x[1]]
                ot = sorted([x for x in B if not x[1]], reverse=True)
                pre = [tuple(pb + ot), tuple(ot + pb), tuple(pb + ot[::-1]), tuple(ot[::-1] + pb)]
                perms = itertools.chain(pre, itertools.permutations(B))
            for perm in perms:
                if perm in vistos:
                    continue
                vistos.add(perm)
                row = [c for c, _ in perm]
                if not ventana(row, prev):
                    continue
                jp = [i for i, (_, t) in enumerate(perm) if t][0] + 1
                q = notch(row, jp, Wz)
                if modo == "B" and not all(comparable(q, r) for r in cadena):
                    continue
                centros.append(j)
                res = rec(Q2, row, rows + [row], elec + [(jp, row[jp - 1])], cadena + [q])
                centros.pop()
                if res is not None:
                    return res
                if nodos[0] > limite:
                    return None
        return None

    return rec((1 << m) - 1, None, [], [], [])


def resolver(m, big, p, limite=50000):
    g = geom.Geo(m, big, [1] * m)
    K = max([len(L) for L in big], default=2)
    ry = rayos(m, big, p)
    if (K - 1) in ry:
        rows = filas_dprima(m, big)
        r = buscar(rows, ry)
        if isinstance(r, list):
            return "A", rows, r
    lineas = sorted([tuple(sorted(L)) for L in g.lines if p in L], key=len, reverse=True)
    for modo in ("B", "C"):
        for L in lineas:
            res = pila_real(g, p, L, modo, limite)
            if res is not None:
                return modo, res[0], res[1]
    return None


if __name__ == "__main__":
    m = int(sys.argv[1])
    cat = geom.catalogo(m)
    a0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    a1 = int(sys.argv[3]) if len(sys.argv) > 3 else len(cat)
    c = Counter()
    t0 = time.time()
    for gi in range(a0, min(a1, len(cat))):
        big = cat[gi]
        K = max([len(L) for L in big], default=2)
        for p in range(m):
            ry = rayos(m, big, p)
            pos = "en %d rectas maximas" % ry.count(K - 1)
            r = resolver(m, big, p)
            if r is None:
                c[(pos, "sin regla")] += 1
                print("SIN REGLA", gi, p, ry, sorted(len(L) for L in big), flush=True)
                continue
            modo, rows, elec = r
            G = ideal_pila(rows)
            T = [x for x in G if sum(x) == m - 3]
            P = camino(palabra(rows, elec), 2)
            ok = prueba(P, G, T, rango2(ry)) and verificar(P, T, m, big, p)
            c[(pos, modo, "verificado" if ok else "FALLA")] += 1
            if not ok:
                print("FALLA", gi, p, ry, modo, rows, elec, flush=True)
    print("m", m, "geometrias", a0, "a", a1, sorted(c.items()), "seg", round(time.time() - t0, 1), flush=True)
