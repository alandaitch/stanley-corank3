"""Teorema 6: pesos unitarios y ninguna recta con 5 puntos o mas.

Regla: borra un punto con la menor cantidad de rectas de 4 puntos en el conjunto actual.
Ordena las clases de mayor a menor.
El script arma la pila, chequea el anidamiento y verifica el ideal de orden completo.
Uso: python3 teo_cuatro.py pruebas semilla
"""
import itertools
import random
import sys
from activity import line_table
from forced import random_linear_space
from nested import collinear
from nested_check import verify
from pgplanes import pg2, restrict
from teo_dos_rectas import nested_unit
from teo_pesos import difference_family


def build(m, lines, rng=None):
    tab = line_table(m, lines)
    Q = set(range(m))
    trace = []
    while True:
        best, cands = None, []
        for y in sorted(Q):
            g = {}
            for p in Q:
                if p != y:
                    g.setdefault(tab[y][p], []).append(p)
            k = sum(1 for c in g.values() if len(c) >= 3)
            if best is None or k < best:
                best, cands = k, [(y, g)]
            elif k == best:
                cands.append((y, g))
        y, g = rng.choice(cands) if rng else cands[0]
        cls = sorted(g.values(), key=lambda c: -len(c))
        trace.append((y, [tuple(c) for c in cls]))
        Q.discard(y)
        if collinear(Q, tab):
            return trace


def design_25():
    """Sistema de Steiner S(2,4,25) sobre Z_5 x Z_5 por bloques base."""
    base = [[(0, 0), (0, 1), (1, 0), (2, 2)], [(0, 0), (0, 2), (2, 0), (4, 4)]]
    lines = set()
    for B in base:
        for dx in range(5):
            for dy in range(5):
                lines.add(tuple(sorted(((x + dx) % 5) * 5 + (y + dy) % 5 for x, y in B)))
    return 25, sorted(lines)


def is_linear_space(m, lines):
    seen = set()
    for H in lines:
        for p in itertools.combinations(H, 2):
            if p in seen:
                return False
            seen.add(p)
    return len(seen) == m * (m - 1) // 2


if __name__ == "__main__":
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    fixed = []
    m, lines = pg2(3)
    fixed.append(("PG(2,3)", m, lines))
    m, lines = design_25()
    assert is_linear_space(m, lines), "los bloques base de 25 puntos no dan un espacio lineal"
    fixed.append(("S(2,4,25)", m, lines))
    for n, sizes in ((37, [4, 4, 4]), (49, [4, 4, 4, 4])):
        blocks = difference_family(n, sizes)
        assert blocks is not None, "falta la familia de diferencias"
        ls = sorted({tuple(sorted((x + g) % n for x in B)) for B in blocks for g in range(n)})
        assert is_linear_space(n, ls)
        fixed.append(("S(2,4,%d) ciclico" % n, n, ls))
    for name, m, lines in fixed:
        for rep in range(20):
            tr = build(m, lines, rng)
            assert nested_unit(tr), ("no anidada", name)
            verify(m, lines, [1] * m, tr)
        sub = 0
        for rep in range(40):
            keep = rng.sample(range(m), rng.randint(max(5, m // 2), m - 1))
            mm, ll = restrict(m, lines, keep)
            if len(ll) <= 1:
                continue
            tr = build(mm, ll, rng)
            assert nested_unit(tr), ("no anidada", name, keep)
            verify(mm, ll, [1] * mm, tr)
            sub += 1
        print(name, "| puntos", m, "| rectas de 4 puntos:", sum(1 for H in lines if len(H) == 4), "| 20 cadenas verificadas | restricciones verificadas:", sub, flush=True)
    done = 0
    maxm = 0
    while done < trials:
        m = rng.randint(6, 45)
        m, lines = random_linear_space(m, rng, tries=rng.randint(3, 200), maxsize=4)
        if len(lines) <= 1:
            continue
        tr = build(m, lines, rng)
        assert nested_unit(tr), ("no anidada", m, [H for H in lines if len(H) > 2])
        verify(m, lines, [1] * m, tr)
        done += 1
        maxm = max(maxm, m)
    print("Teorema 6: espacios al azar verificados:", done, "| maximo de puntos:", maxm)
