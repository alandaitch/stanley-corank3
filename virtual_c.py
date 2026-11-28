"""Modelo C: cadenas que solo se achican, con desprendimiento de unos.

Fila 1: cadenas de tamanos mu_i >= 2 y unos. En cada paso se achica un conjunto E de cadenas.
Todas menos la de mas a la derecha desprenden un ladrillo de tamano 1. Si E es vacio, desaparece un uno.
Arreglo: M[s][c] = cantidad de cadenas de tamano >= c en la fila s, para c >= 2.
Condiciones: M decrece en s y en c. M[s+1][c-1] >= M[s][c]. La columna c suma BB_c.
Capacidad: 2 M[s][2] + M[s][3] + ... <= n - s.
"""
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from virtual_u import targets


def solve_c(n, sizes, f, integer=True, time_limit=120):
    """Devuelve las filas (composiciones) de la pila, o None. Usa f como tamano de la recta final."""
    k, C, BB = targets(n, sizes, f)
    cols = list(range(2, C + 1))           # tamanos c = 2..C
    if not cols:
        return [[] for s in range(k)]
    L = len(cols)
    nv = k * L
    idx = lambda s, j: s * L + j
    rowsA = []
    lo = []
    hi = []

    def add(coefs, a, b):
        rowsA.append(coefs); lo.append(a); hi.append(b)

    for j, c in enumerate(cols):
        add({idx(s, j): 1 for s in range(k)}, BB[c - 1], BB[c - 1])
    for s in range(k):
        for j in range(L - 1):
            add({idx(s, j): 1, idx(s, j + 1): -1}, 0, np.inf)
        co = {idx(s, j): 1 for j in range(L)}
        add(dict(co), 0, n - 1 - s - 2)      # dos ladrillos o mas en la fila
        co[idx(s, 0)] = 2
        add(co, 0, n - 1 - s)
    for s in range(k - 1):
        for j in range(L):
            add({idx(s, j): 1, idx(s + 1, j): -1}, 0, np.inf)
        for j in range(1, L):
            add({idx(s + 1, j - 1): 1, idx(s, j): -1}, 0, np.inf)
    A = lil_matrix((len(rowsA), nv))
    for r, co in enumerate(rowsA):
        for v, x in co.items():
            A[r, v] = x
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A.tocsr(), np.array(lo), np.array(hi)),
               integrality=np.ones(nv) if integer else np.zeros(nv), bounds=Bounds(np.zeros(nv), np.full(nv, float(n))),
               options={"time_limit": time_limit})
    if res.status != 0 or res.x is None:
        return None
    if not integer:
        return True
    x = np.rint(res.x).astype(int)
    M = [[x[idx(s, j)] for j in range(L)] for s in range(k)]
    return M


def rows_from_chains(n, M):
    """Arma las filas con posiciones: sigue cada cadena y desprende unos como indica el modelo."""
    k = len(M)
    L = len(M[0])
    if L == 0:
        return [[1] * (n - 1 - s) for s in range(k)]
    # tamanos de las cadenas en la fila 1 (orden decreciente): cadena i tiene tamano 1 + #{j: M[0][j] > i}
    d = M[0][0]
    size = [[0] * d for _ in range(k)]
    for s in range(k):
        for i in range(d):
            size[s][i] = 1 + sum(1 for j in range(L) if M[s][j] > i)
    row = [("c", i) for i in range(d)] + [("u", None)] * (n - 1 - sum(size[0]))
    rows = []
    for s in range(k):
        comp = [size[s][t[1]] if t[0] == "c" else 1 for t in row]
        assert sum(comp) == n - 1 - s, ("suma de fila", s, comp)
        rows.append(comp)
        if s == k - 1:
            break
        shr = [pos for pos, t in enumerate(row) if t[0] == "c" and size[s + 1][t[1]] < size[s][t[1]]]
        for pos in shr:
            i = row[pos][1]
            assert size[s][i] - size[s + 1][i] == 1
        new = []
        if not shr:
            # desaparece el ultimo uno
            last = max(pos for pos, t in enumerate(row) if t[0] == "u")
            new = row[:last] + row[last + 1:]
        else:
            rightmost = shr[-1]
            for pos, t in enumerate(row):
                if t[0] == "c" and size[s + 1][t[1]] == 1 and size[s][t[1]] == 2:
                    new.append(("u", None))        # la cadena pasa a ser un uno
                else:
                    new.append(t)
                if pos in shr and pos != rightmost:
                    new.append(("u", None))        # uno desprendido
        row = new
    return rows


if __name__ == "__main__":
    from virtual_check import verify_rows, nested_rows
    mode = sys.argv[1]
    if mode == "catalogo":
        from virtual_rules import dists_catalog
        for m in (8, 9, 10):
            seen = dists_catalog(m)
            okK = ok2 = 0
            bad = []
            for sizes in seen:
                for f in (sizes[0], 2):
                    M = solve_c(m, sizes, f)
                    if M is None:
                        bad.append((f, [x for x in sizes if x > 2]))
                        continue
                    rows = rows_from_chains(m, M)
                    assert nested_rows(rows), ("no anidada", sizes, f)
                    verify_rows(m, sizes, rows)
                    if f == 2:
                        ok2 += 1
                    else:
                        okK += 1
            print("puntos", m, "| distribuciones", len(seen), "| Modelo C con f=K:", okK, "| con f=2:", ok2, "| fallas:", len(bad))
            for b in bad[:10]:
                print("    falla f=%d: %s" % b)
    else:
        cases = []
        for q in (2, 3, 4, 5, 7, 8, 9):
            v = q * q + q + 1
            cases.append(("PG(2,%d)" % q, v, [q + 1] * v))
            cases.append(("AG(2,%d)" % q, q * q, [q] * (q * q + q)))
        for v in (7, 9, 13, 15, 19, 21, 25, 27, 31, 33, 37, 39, 43, 45, 49, 51):
            cases.append(("S(2,3,%d)" % v, v, [3] * (v * (v - 1) // 6)))
        for v in (13, 16, 25, 28, 37, 40, 49, 52, 61, 64):
            cases.append(("S(2,4,%d)" % v, v, [4] * (v * (v - 1) // 12)))
        for v in (21, 25, 41, 45, 61, 65, 81, 85):
            cases.append(("S(2,5,%d)" % v, v, [5] * (v * (v - 1) // 20)))
        for v in (31, 36, 46, 51, 61, 66, 76, 81, 91):
            if (v - 1) % 5 == 0 and (v * (v - 1)) % 30 == 0:
                cases.append(("S(2,6,%d)" % v, v, [6] * (v * (v - 1) // 30)))
        for q in (2, 3, 4):
            v = q ** 3 + 1
            cases.append(("unital de orden %d" % q, v, [q + 1] * (v * (v - 1) // (q * (q + 1)))))
        for name, n, sizes in cases:
            out = []
            for f in (max(sizes), 2):
                M = solve_c(n, sizes, f)
                if M is None:
                    out.append((f, False)); continue
                rows = rows_from_chains(n, M)
                assert nested_rows(rows)
                verify_rows(n, sizes, rows)
                out.append((f, True))
            print(name, "| puntos", n, "|", out, flush=True)
