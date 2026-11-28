"""Teorema 5: pesos unitarios y cada punto en a lo sumo dos rectas largas.

Recta larga: recta con 4 puntos o mas en el espacio completo.
Construccion: recorre una recta larga u. Borra sus puntos en orden creciente del tamano
de la otra clase larga. La clase de u va en una punta. La otra clase larga va en la otra punta.
Al terminar u, sigue por la otra recta larga del ultimo punto, con las puntas cambiadas.
El script arma la pila, chequea el anidamiento y verifica el ideal de orden completo.
Uso: python3 teo_dos_rectas.py pruebas semilla
"""
import itertools
import random
import sys
from activity import line_table, with_two_point_lines
from nested import collinear
from nested_check import verify


def build(m, lines):
    tab = line_table(m, lines)
    longl = {i for i, H in enumerate(lines) if len(H) >= 4}
    Q = set(range(m))
    trace = []

    def bricks(y):
        g = {}
        for p in Q:
            if p != y:
                g.setdefault(tab[y][p], []).append(p)
        return g

    def stage(y, first_line, last_line):
        """Agrega la etapa de centro y. Devuelve True si el resto queda colineal."""
        g = bricks(y)
        rest = sorted((k for k in g if k not in (first_line, last_line)), key=lambda k: len(g[k]))
        first = g.get(first_line)
        last = g.get(last_line)
        if first is None:
            first = g[rest.pop(0)]
        if last is None:
            last = g[rest.pop(0)]
        mid = [g[k] for k in rest]
        assert all(len(c) <= 2 for c in mid), "clase larga en el medio"
        trace.append((y, [tuple(first)] + [tuple(c) for c in mid] + [tuple(last)]))
        Q.discard(y)
        return collinear(Q, tab)

    def other_long(y, u):
        g = bricks(y)
        best = None
        for k in g:
            if k != u and k in longl and len(g[k]) >= 3:
                assert best is None, "tres rectas largas por un punto"
                best = k
        return best, (len(g[best]) if best is not None else 0)

    def process(u, end):
        """Borra todos los puntos de la recta u. end = 0: la clase de u va primera."""
        pts = [y for y in lines[u] if y in Q]
        info = {y: other_long(y, u) for y in pts}
        pts.sort(key=lambda y: info[y][1])
        last_other = None
        for y in pts:
            v = info[y][0]
            fl, ll = (u, v) if end == 0 else (v, u)
            if stage(y, fl, ll):
                return "fin", None
            last_other = v
        return "sigue", last_other

    nxt = None
    end = 0
    while True:
        if nxt is None:
            cand = [i for i in longl if sum(1 for p in lines[i] if p in Q) >= 1]
            if not cand:
                break
            nxt, end = cand[0], 0
        res, v = process(nxt, end)
        if res == "fin":
            return trace
        if v is not None:
            nxt, end = v, 1 - end
        else:
            nxt = None
    # resto: puntos sin rectas largas
    while True:
        y = min(Q)
        if stage(y, None, None):
            return trace


def nested_unit(trace):
    prev = None
    for _, cls in trace:
        cuts, tot = set(), 0
        for c in cls[:-1]:
            tot += len(c)
            cuts.add(tot)
        if prev is not None and not all((l in prev) or (l + 1 in prev) for l in cuts):
            return False
        prev = cuts
    return True


def random_instance(rng):
    """Espacio lineal desde un grafo simple: puntos = aristas, rectas = estrellas de vertices.
    Incluye grillas (grafos bipartitos completos) y rectas extra de 3 puntos."""
    kind = rng.choice(["grafo", "grafo", "grilla"])
    if kind == "grilla":
        k, l = rng.randint(2, 5), rng.randint(2, 6)
        nv = k + l
        edges = [(i, k + j) for i in range(k) for j in range(l)]
    else:
        nv = rng.randint(3, 10)
        dens = rng.choice([0.3, 0.5, 0.8, 1.0])
        edges = [e for e in itertools.combinations(range(nv), 2) if rng.random() < dens]
    extra = rng.randint(0, 3)
    m = len(edges) + extra
    big = []
    used = set()
    for v in range(nv):
        H = tuple(i for i, e in enumerate(edges) if v in e)
        if len(H) >= 3:
            big.append(H)
            used |= set(itertools.combinations(H, 2))
        elif len(H) == 2:
            used.add(H)
    # rectas extra de 3 puntos: no son largas y no cambian la hipotesis
    for _ in range(rng.randint(0, 2 * m)):
        if m < 3:
            break
        T = tuple(sorted(rng.sample(range(m), 3)))
        prs = set(itertools.combinations(T, 2))
        if not prs & used:
            used |= prs
            big.append(T)
    return with_two_point_lines(m, big)


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    done = 0
    maxm = maxlong = 0
    with_mid2 = 0
    while done < trials:
        m, lines = random_instance(rng)
        if m < 4 or m > 30 or len(lines) <= 1:
            continue
        tab = line_table(m, lines)
        longl = [H for H in lines if len(H) >= 4]
        assert all(sum(1 for H in longl if p in H) <= 2 for p in range(m)), "hipotesis violada"
        tr = build(m, lines)
        assert nested_unit(tr), ("no anidada", m, [H for H in lines if len(H) > 2])
        verify(m, lines, [1] * m, tr)
        done += 1
        maxm = max(maxm, m)
        maxlong = max(maxlong, len(longl))
        with_mid2 += any(len(c) == 2 for _, cls in tr for c in cls[1:-1])
    print("Teorema 5: instancias verificadas:", done, "| maximo de puntos:", maxm,
          "| maximo de rectas largas:", maxlong, "| con clases de 2 puntos en el medio:", with_mid2)
