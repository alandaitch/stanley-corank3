"""Censo exacto de realizabilidad en posicion general (reformulacion del coordinador).

Tres apices forman un bloque con roles (E, N, SO) si y solo si
  x_SO < x_N < x_E,  y_SO < y_E < y_N,  x_SO - y_SO = x_N - y_E.
Para una geometria con rectas de 3 puntos se recorre el arbol de asignaciones de roles (6 por terna;
la primera terna se fija por la simetria S_3 de las tres direcciones). Cada nodo es un programa lineal
(margen 1 en las desigualdades estrictas, que es inocuo por escala). Si ninguna hoja es factible,
la geometria NO es realizable en PG. Si una hoja es factible, se busca un punto entero generico
(combinaciones enteras positivas de vertices) y se verifica con el criterio exacto en PG (Hechos 1 y 2).
Si una hoja factible no da punto generico, se informan las coincidencias forzadas (funcionales nulos
sobre el espacio de soluciones).
Uso: python3 censo_pg.py m segundos gi [gi ...]
"""
import itertools
import random
import sys
import time
import numpy as np
from scipy.optimize import linprog
from arreglo import geom, generico
from buscar import costo_pg

PERMS = list(itertools.permutations(range(3)))


def filas(m, terna, perm):
    """Restricciones de una terna con roles: terna[perm[0]] = E, terna[perm[1]] = N, terna[perm[2]] = SO."""
    e, n_, so = terna[perm[0]], terna[perm[1]], terna[perm[2]]
    X = lambda p: p
    Y = lambda p: m + p
    des = []
    for (a, b) in ((X(so), X(n_)), (X(n_), X(e)), (Y(so), Y(e)), (Y(e), Y(n_))):
        r = np.zeros(2 * m)
        r[a] = 1.0
        r[b] = -1.0
        des.append(r)          # var_a - var_b <= -1
    ig = np.zeros(2 * m)
    ig[X(so)] += 1; ig[Y(so)] -= 1; ig[X(n_)] -= 1; ig[Y(e)] += 1
    return des, ig


def factible(m, A, E, obj=None, cota=2000.0):
    c = np.zeros(2 * m) if obj is None else obj
    res = linprog(c, A_ub=np.array(A), b_ub=-np.ones(len(A)), A_eq=np.array(E), b_eq=np.zeros(len(E)),
                  bounds=[(0, cota)] * (2 * m), method="highs")
    return res


def funcionales_malos(m, ternas):
    """Funcionales lineales de coincidencias no deseadas: PG (U1) y ternas ajenas con roles (U2)."""
    out = []
    for p, q in itertools.combinations(range(m), 2):
        for nombre, vec in (("x", (1, 0)), ("y", (0, 1)), ("x-y", (1, -1))):
            r = np.zeros(2 * m)
            r[p] += vec[0]; r[q] -= vec[0]; r[m + p] += vec[1]; r[m + q] -= vec[1]
            out.append((("PG", p, q, nombre), r))
    S = set(ternas)
    for T in itertools.combinations(range(m), 3):
        if T in S:
            continue
        for perm in PERMS:
            _, ig = filas(m, T, perm)
            out.append((("terna", T, perm), ig))
    return out


def censo(m, big, seg, rng):
    ternas = [tuple(sorted(L)) for L in big]
    assert all(len(L) == 3 for L in ternas)
    triples = set(ternas)
    t0 = time.time()
    est = {"nodos": 0, "hojas_factibles": 0}
    hallado = [None]
    forzadas = []

    def hoja(A, E, asign):
        est["hojas_factibles"] += 1
        sols = []
        for _ in range(30):
            obj = np.array([rng.uniform(-1, 1) for _ in range(2 * m)])
            res = factible(m, A, E, obj, cota=40.0)
            if res.status == 0:
                v = np.round(res.x * 12).astype(int)       # vertices con denominador que divide a 12, si los hay
                if np.allclose(v, res.x * 12, atol=1e-6):
                    sols.append(v)
        if not sols:
            return False
        for _ in range(300):
            lam = [rng.randint(0, 9) for _ in sols]
            if sum(lam) == 0:
                continue
            v = sum(l * s for l, s in zip(lam, sols))
            ap = [(int(v[p]), int(v[m + p])) for p in range(m)]
            if generico(ap) and costo_pg(ap, triples, m) == 0:
                hallado[0] = (ap, asign)
                return True
        # sin punto generico: coincidencias forzadas?
        Em = np.array(E)
        _, sv, vt = np.linalg.svd(Em)
        rango = int((sv > 1e-9).sum())
        nucleo = vt[rango:]
        f = [nom for nom, r in funcionales_malos(m, ternas) if np.abs(nucleo @ r).max() < 1e-9]
        forzadas.append((asign, f[:6]))
        return False

    def rec(d, A, E, asign):
        if hallado[0] is not None or time.time() - t0 > seg:
            return
        if d == len(ternas):
            hoja(A, E, asign)
            return
        for perm in (PERMS[:1] if d == 0 else PERMS):
            des, ig = filas(m, ternas[d], perm)
            A2, E2 = A + des, E + [ig]
            est["nodos"] += 1
            if factible(m, A2, E2).status == 0:
                rec(d + 1, A2, E2, asign + [perm])
                if hallado[0] is not None:
                    return

    rec(0, [], [], [])
    completo = time.time() - t0 <= seg
    return hallado[0], est, forzadas, completo, time.time() - t0


if __name__ == "__main__":
    m = int(sys.argv[1])
    seg = float(sys.argv[2])
    rng = random.Random(5)
    cat = geom.catalogo(m)
    for gi in map(int, sys.argv[3:]):
        big = cat[gi]
        if any(len(L) > 3 for L in big):
            print(m, gi, "tiene rectas de 4 o mas puntos: fuera del censo PG", flush=True)
            continue
        h, est, forz, completo, dt = censo(m, big, seg, rng)
        if h is not None:
            print(m, gi, "REALIZABLE en PG", h[0], est, "seg %.1f" % dt, flush=True)
        elif completo and not forz:
            print(m, gi, "NO realizable en PG: ninguna asignacion de roles es factible", est, "seg %.1f" % dt, flush=True)
        elif completo:
            print(m, gi, "INDECISO: hojas factibles sin punto generico", est, "forzadas:", forz[:3], "seg %.1f" % dt, flush=True)
        else:
            print(m, gi, "CORTE por tiempo", est, "seg %.1f" % dt, flush=True)
