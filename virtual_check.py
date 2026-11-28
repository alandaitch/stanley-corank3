"""Verificacion independiente de una pila virtual.

Entrada: n, tamanos de rectas y filas (cada fila es una composicion de n - s).
Arma el multicomplejo (union de escaleras, la fila s a altura s - 1).
Chequea: ideal de orden, pureza y funcion de Hilbert igual al h-vector.
"""
import random
import sys


def hvec_from_sizes(n, sizes):
    """h-vector del dual de un espacio lineal con pesos unitarios. Solo usa n y los tamanos de rectas."""
    num = [0] * (n + 1)   # coeficientes en y de (1-y)^3 h(y), grados 0..n
    num[0] = 1
    for K in sizes:
        num[n - K] -= 1
    # los coeficientes de y^(n-1) e y^n quedan fijados por la division exacta
    # dividir por (1-y)^3: h = num * (1 + y + y^2 + ...)^3, truncado en grado n-3
    cur = num[:]
    for _ in range(3):
        acc, out = 0, []
        for v in cur:
            acc += v
            out.append(acc)
        cur = out
    h = cur[:n - 2]
    # chequeo: los terminos de grado n-2 en adelante deben poder anularse con y^(n-1), y^n
    return h


def rows_from_array(N):
    """Filas ordenadas de mayor a menor a partir de N[s][c] = ladrillos de tamano >= c+1."""
    rows = []
    for Ns in N:
        row = []
        for i in range(Ns[0]):
            row.append(sum(1 for v in Ns if v > i))
        rows.append(row)
    return rows


def nested_rows(rows):
    prev = None
    for row in rows:
        cuts, tot = set(), 0
        for c in row[:-1]:
            tot += c
            cuts.add(tot)
        if prev is not None and not all((l in prev) or (l + 1 in prev) for l in cuts):
            return False
        prev = cuts
    return True


def verify_rows(n, sizes, rows):
    cells = set()
    for z, row in enumerate(rows):
        W = sum(row)
        assert W == n - 1 - z, "suma de fila incorrecta"
        assert len(row) >= 2, "fila con un solo ladrillo"
        low = 0
        for c in row[:-1]:
            low += c
            for x in range(low):
                for y in range(W - low):
                    cells.add((x, y, z))
    for (x, y, z) in cells:
        assert not x or (x - 1, y, z) in cells, "no es ideal de orden"
        assert not y or (x, y - 1, z) in cells, "no es ideal de orden"
        assert not z or (x, y, z - 1) in cells, "no es ideal de orden"
    hil = [0] * (n - 2)
    for c in cells:
        hil[sum(c)] += 1
    for (x, y, z) in cells:
        if x + y + z < n - 3:
            assert ((x + 1, y, z) in cells or (x, y + 1, z) in cells or (x, y, z + 1) in cells), "no es puro"
    h = hvec_from_sizes(n, sizes)
    assert hil == h, ("Hilbert distinto", hil, h)
    return h


if __name__ == "__main__":
    from forced import random_linear_space
    from nested_check import hvec_closed, hvec_brute
    from virtual_sa import solve_sa, check_sa
    trials, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    done = fail = brute = 0
    maxn = 0
    while done < trials:
        m = rng.randint(6, 30)
        m, lines = random_linear_space(m, rng, tries=rng.randint(3, 150), maxsize=rng.choice([3, 4, 5, 6, 8]))
        if len(lines) <= 1:
            continue
        sizes = sorted((len(H) for H in lines), reverse=True)
        h_real = hvec_closed(m, lines, [1] * m)
        assert h_real == hvec_from_sizes(m, sizes), "formula por tamanos distinta de la forma cerrada"
        if m <= 11:
            assert h_real == hvec_brute(m, lines, [1] * m)
            brute += 1
        K = sizes[0]
        N = solve_sa(m, sizes, K, True)
        if N is None:
            fail += 1
            print("SIN PILA ALTERNADA (f=K, unos):", m, [x for x in sizes if x > 2], flush=True)
        else:
            check_sa(m, sizes, K, N)
            rows = rows_from_array(N)
            assert nested_rows(rows), "filas ordenadas no anidadas"
            verify_rows(m, sizes, rows)
        done += 1
        maxn = max(maxn, m)
    print("espacios al azar:", done, "| sin pila:", fail, "| maximo de puntos:", maxn, "| h-vector por fuerza bruta:", brute)
