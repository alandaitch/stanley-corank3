"""Mapa de actividades externas para matroides de rango 3 con clases paralelas.

Cada base B de N recibe un monomio en x1, x2, x3.
Regla: cada elemento pasivo e va a beta(e) = max{b en C(B,e), b < e}.
El exponente de x_k cuenta los pasivos asignados al k-esimo elemento de B.
El script verifica: inyectividad, ideal de orden y pureza.
"""
import itertools
import sys


def line_table(m, lines):
    """Devuelve tabla[i][j] = indice de la recta por los puntos i y j."""
    tab = [[-1] * m for _ in range(m)]
    for idx, H in enumerate(lines):
        for i in H:
            for j in H:
                if i != j:
                    tab[i][j] = idx
    for i in range(m):
        for j in range(m):
            if i != j:
                assert tab[i][j] >= 0, "falta una recta"
    return tab


def boxes(m, lines, a, order):
    """Calcula las cajas (esquina inferior, lados) de cada base de S.

    order[k] = punto en la posicion k del orden lineal.
    """
    tab = line_table(m, lines)
    pos = [0] * m
    for k, p in enumerate(order):
        pos[p] = k
    out = []
    for i, j, u in itertools.combinations(range(m), 3):
        pi, pj, pu = order[i], order[j], order[u]
        lij, liu, lju = tab[pi][pj], tab[pi][pu], tab[pj][pu]
        if lij == liu:
            continue  # puntos colineales
        o = [0, 0, 0]
        for c in range(m):
            if c in (i, j, u):
                continue
            pc = order[c]
            on_ij = tab[pc][pi] == lij
            on_iu = tab[pc][pi] == liu
            on_ju = tab[pc][pj] == lju
            if on_ij:
                circ = [i, j]
            elif on_iu:
                circ = [i, u]
            elif on_ju:
                circ = [j, u]
            else:
                circ = [i, j, u]
            below = [b for b in circ if b < c]
            if not below:
                continue  # elemento activo
            beta = max(below)
            o[(i, j, u).index(beta)] += a[pc]
        out.append((tuple(o), (a[pi], a[pj], a[pu]), (pi, pj, pu)))
    return out


def check(bx, n):
    """Devuelve (ok, motivo). Verifica cajas disjuntas, ideal de orden y pureza."""
    cells = set()
    for o, s, _ in bx:
        for x in range(o[0], o[0] + s[0]):
            for y in range(o[1], o[1] + s[1]):
                for z in range(o[2], o[2] + s[2]):
                    c = (x, y, z)
                    if c in cells:
                        return False, "repetido"
                    cells.add(c)
    for (x, y, z) in cells:
        if x and (x - 1, y, z) not in cells:
            return False, "no-ideal"
        if y and (x, y - 1, z) not in cells:
            return False, "no-ideal"
        if z and (x, y, z - 1) not in cells:
            return False, "no-ideal"
    for (x, y, z) in cells:
        if x + y + z < n - 3:
            if ((x + 1, y, z) not in cells and (x, y + 1, z) not in cells
                    and (x, y, z + 1) not in cells):
                return False, "no-puro"
    return True, "ok"


CATALOG = {
    "U33": (3, [(0, 1), (0, 2), (1, 2)]),
    "U34": (4, [p for p in itertools.combinations(range(4), 2)]),
    "U35": (5, [p for p in itertools.combinations(range(5), 2)]),
    "U36": (6, [p for p in itertools.combinations(range(6), 2)]),
}


def with_two_point_lines(m, big):
    """Completa las rectas de 2 puntos."""
    covered = set()
    for H in big:
        for p in itertools.combinations(sorted(H), 2):
            covered.add(p)
    lines = [tuple(H) for H in big]
    for p in itertools.combinations(range(m), 2):
        if p not in covered:
            lines.append(p)
    return m, lines


CATALOG["K4"] = with_two_point_lines(6, [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)])
CATALOG["W3"] = with_two_point_lines(6, [(0, 1, 2), (2, 3, 4), (4, 5, 0)])
FANO_LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
CATALOG["FANO"] = (7, FANO_LINES)
CATALOG["NONFANO"] = with_two_point_lines(7, FANO_LINES[:-1])
CATALOG["P7"] = with_two_point_lines(7, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (2, 4, 5), (2, 3, 6)])
CATALOG["NEAR5"] = with_two_point_lines(5, [(0, 1, 2)])
CATALOG["NEAR5B"] = with_two_point_lines(5, [(0, 1, 2), (0, 3, 4)])
CATALOG["PENCIL5"] = with_two_point_lines(5, [(0, 1, 2, 3)])
CATALOG["PENCIL6"] = with_two_point_lines(6, [(0, 1, 2, 3, 4)])
AG23 = []
for dx, dy in [(1, 0), (0, 1), (1, 1), (1, 2)]:
    seen = set()
    for x0 in range(3):
        for y0 in range(3):
            H = tuple(sorted(((x0 + k * dx) % 3) * 3 + (y0 + k * dy) % 3 for k in range(3)))
            if H not in seen:
                seen.add(H)
                AG23.append(H)
CATALOG["AG23"] = (9, AG23)


def scan(name, amax, perms=None, verbose=True):
    m, lines = CATALOG[name]
    allperm = list(itertools.permutations(range(m))) if perms is None else perms
    good_all = None
    stats = {}
    for a in itertools.product(range(1, amax + 1), repeat=m):
        n = sum(a)
        good = set()
        for od in allperm:
            ok, why = check(boxes(m, lines, a, od), n)
            stats[why] = stats.get(why, 0) + 1
            if ok:
                good.add(od)
        good_all = good if good_all is None else (good_all & good)
        if verbose and not good:
            print(name, "a=", a, "ningun orden sirve")
    return good_all, stats


if __name__ == "__main__":
    name = sys.argv[1]
    amax = int(sys.argv[2])
    g, st = scan(name, amax)
    m = CATALOG[name][0]
    tot = 1
    for k in range(2, m + 1):
        tot *= k
    print(name, "ordenes que sirven para todo a:", len(g), "de", tot, st)
    for od in sorted(g)[:10]:
        print("  ", od)
