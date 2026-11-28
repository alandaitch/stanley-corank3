"""Teoremas 3 y 4: construcciones explicitas con pesos.

Teorema 3: orden p_1, ..., p_m con a(p_i) >= a(p_(i+2)) + ... + a(p_m) para todo i >= 2.
Borra en ese orden. G_s es la clase que contiene al punto siguiente del orden.
H_s es la clase sobre la recta del centro anterior. H_(s+1) va en la punta de G_s.
G_(s+1) va en la punta opuesta, salvo que coincida con H_(s+1).

Teorema 4: espacio lineal sobre Z_v invariante por la traslacion x -> x + 1.
Pesos no crecientes a_0 >= a_1 >= ... Borra 0, 1, 2, ... con un orden fijo de las rectas por 0.

El script arma cada pila, chequea el anidamiento con pesos y verifica el ideal de orden.
Uso: python3 teo_pesos.py super pruebas semilla | python3 teo_pesos.py ciclico
"""
import itertools
import random
import sys
from activity import line_table
from forced import random_linear_space
from nested import collinear
from nested_check import verify


def nested_weighted(trace, a):
    """Criterio del Lema 4: cada corte nuevo l' tiene un corte previo l con l' <= l <= l' + a_j."""
    prev = None
    for j, cls in trace:
        cuts, tot = [], 0
        for c in cls[:-1]:
            tot += sum(a[p] for p in c)
            cuts.append(tot)
        if prev is not None:
            for lp in cuts:
                if not any(lp <= l <= lp + a[j] for l in prev):
                    return False
        prev = cuts
    return True


def build_super(m, lines, order):
    """Pila del Teorema 3 para el orden dado. Sigue la regla literal del texto."""
    tab = line_table(m, lines)
    Q = set(range(m))
    trace = []
    g_line, g_end = None, None  # recta y punta de la clase G de la etapa anterior
    for s, j in enumerate(order):
        g = {}
        for p in Q:
            if p != j:
                g.setdefault(tab[j][p], []).append(p)
        assert len(g) >= 2, "rango menor que 3"
        Q.discard(j)
        nxt_line = tab[j][order[s + 1]]  # la clase G de esta etapa contiene al punto siguiente
        ends = {0: None, 1: None}
        if s == 0:
            end = 0
        elif nxt_line == g_line:
            end = g_end                   # G coincide con H: conserva la punta
        else:
            end = 1 - g_end               # G va en la punta opuesta a la de H
            if g_line in g:
                ends[g_end] = g_line      # H va en la punta de la G anterior
        ends[end] = nxt_line
        mid = [k for k in g if k not in (ends[0], ends[1])]
        seq = ([ends[0]] if ends[0] is not None else []) + mid + ([ends[1]] if ends[1] is not None else [])
        trace.append((j, [tuple(g[k]) for k in seq]))
        if collinear(Q, tab):
            return trace
        g_line, g_end = nxt_line, end
    raise AssertionError("rango menor que 3")


def weights_for(m, rng, weak):
    """Pesos al azar que cumplen la hipotesis. weak = True usa la hipotesis del Teorema 3 con holgura minima.
    weak = False usa la version fuerte: cada punto pesa al menos la suma de todos los siguientes."""
    order = list(range(m))
    rng.shuffle(order)
    a = [0] * m
    for i in range(m - 1, 0, -1):
        p = order[i]
        tail = sum(a[q] for q in order[i + (2 if weak else 1):])
        a[p] = max(1, tail + rng.randint(0, 2)) if tail else rng.randint(1, 3)
    a[order[0]] = rng.randint(1, sum(a) + 3)  # el primer centro pesa cualquier cosa
    for i in range(1, m):
        assert a[order[i]] >= sum(a[q] for q in order[i + 2:])
    return a, order


def difference_family(n, sizes):
    """Busca bloques base en Z_n con cada diferencia no nula exactamente una vez."""
    used = [False] * n
    blocks = []

    def rec(bi, block, start):
        if bi == len(sizes):
            return all(used[1:])
        if len(block) == sizes[bi]:
            blocks.append(list(block))
            if rec(bi + 1, [0], 1):
                return True
            blocks.pop()
            return False
        for x in range(start, n):
            ds = []
            ok = True
            for y in block:
                d1, d2 = (x - y) % n, (y - x) % n
                if used[d1] or used[d2] or d1 == d2 or d1 in ds or d2 in ds:
                    ok = False
                    break
                ds += [d1, d2]
            if ok:
                for d in ds:
                    used[d] = True
                block.append(x)
                if rec(bi, block, x + 1):
                    return True
                block.pop()
                for d in ds:
                    used[d] = False
        return False

    return blocks if rec(0, [0], 1) else None


def translates(v, blocks):
    """Todas las trasladadas de los bloques. Chequea que formen un espacio lineal invariante."""
    lines = sorted({tuple(sorted((x + g) % v for x in B)) for B in blocks for g in range(v)})
    pairs = set()
    for H in lines:
        for p in itertools.combinations(H, 2):
            assert p not in pairs, "dos rectas comparten un par"
            pairs.add(p)
    assert len(pairs) == v * (v - 1) // 2, "falta un par"
    assert {tuple(sorted((x + 1) % v for x in H)) for H in lines} == set(lines), "no es invariante"
    return lines


def build_shift(v, lines, rng=None):
    """Pila del Teorema 4 para un espacio lineal sobre Z_v invariante por x -> x + 1."""
    tab = line_table(v, lines)
    through0 = [H for H in lines if 0 in H]
    if rng:
        rng.shuffle(through0)
    trace = []
    for s in range(v):
        cls = []
        for K in through0:
            c = tuple(s + d for d in K if d != 0 and s + d <= v - 1)
            if c:
                cls.append(c)
        trace.append((s, cls))
        if collinear(set(range(s + 1, v)), tab):
            return trace
    raise AssertionError


if __name__ == "__main__":
    if sys.argv[1] == "super":
        trials, seed = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(seed)
        full = part = 0
        while full + part < trials:
            m = rng.randint(4, 12)
            m, lines = random_linear_space(m, rng, tries=rng.randint(2, 30), maxsize=min(m - 1, rng.randint(3, 6)))
            if len(lines) <= 1:
                continue
            weak = rng.random() < 0.7
            a, order = weights_for(m, rng, weak)
            tr = build_super(m, lines, order)
            assert nested_weighted(tr, a), ("no anidada", m, a, order, [H for H in lines if len(H) > 2])
            if sum(a) <= 140:
                verify(m, lines, a, tr)
                full += 1
            else:
                part += 1
        print("Teorema 3: verificacion completa:", full, "| solo anidamiento:", part)
    else:
        rng = random.Random(5)
        for q in (2, 3, 4, 5, 7, 8, 9):
            v = q * q + q + 1
            blocks = difference_family(v, [q + 1])
            assert blocks is not None
            lines = translates(v, blocks)
            assert len(lines) == v and all(len(H) == q + 1 for H in lines)
            tr = build_shift(v, lines)
            verify(v, lines, [1] * v, tr)
            for _ in range(20):
                a = sorted((rng.randint(1, 4) for _ in range(v)), reverse=True)
                tr = build_shift(v, lines, rng)
                assert nested_weighted(tr, a)
                if v <= 13:
                    verify(v, lines, a, tr)
            print("Teorema 4: plano ciclico de orden", q, "| puntos", v, "| bloque", blocks[0], "| verificado", flush=True)
        fams = [(v, difference_family(v, sizes)) for v, sizes in ((13, [3, 3]), (19, [3, 3, 3]), (25, [3, 3, 3, 3]), (37, [4, 4, 4]))]
        # familias con orbitas cortas: sistemas triples ciclicos de 15 y 21 puntos
        fams.append((15, [[0, 1, 4], [0, 2, 8], [0, 5, 10]]))
        fams.append((21, [[0, 1, 3], [0, 4, 12], [0, 5, 11], [0, 7, 14]]))
        for v, blocks in fams:
            assert blocks is not None
            lines = translates(v, blocks)
            for _ in range(20):
                a = sorted((rng.randint(1, 5) for _ in range(v)), reverse=True)
                assert nested_weighted(build_shift(v, lines, rng), a)
            a = sorted((rng.randint(1, 2) for _ in range(v)), reverse=True)
            verify(v, lines, a, build_shift(v, lines, rng))
            print("Teorema 4: espacio ciclico de", v, "puntos | rectas", len(lines), "| bloques", blocks, "| verificado", flush=True)
