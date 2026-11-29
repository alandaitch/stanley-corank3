# Base común de la ruta de dos capas.
# Lee el catálogo y los programas de carpetas vecinas. No escribe fuera de esta carpeta.
import sys, os, pickle, itertools, random
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "avances-2026-11-28", "pesos-uno-y-dos"))
from nucleo import Geo, pg_lines, restrict, target_h, check_ideal, stack_ideal, nested_ok  # noqa

def catalogo(m):
    """Lista de espacios lineales simples de m puntos (rectas como frozenset)."""
    nombre = "catalog3_10.pkl" if m == 10 else "catalog3_9.pkl"
    cat = pickle.load(open(os.path.join(RAIZ, nombre), "rb"))
    out = []
    for trip in cat[m]:
        L = [frozenset(x) for x in trip]
        cub = set()
        for x in L:
            for a, b in itertools.combinations(sorted(x), 2):
                cub.add((a, b))
        for a, b in itertools.combinations(range(m), 2):
            if (a, b) not in cub:
                L.append(frozenset((a, b)))
        if any(len(x) == m for x in L):
            continue
        out.append(L)
    return out

def sub_pg(q, m, rng):
    """Subconjunto al azar de m puntos de PG(2,q), de rango tres."""
    P, lines = pg_lines(q)
    while True:
        sub = rng.sample(range(len(P)), m)
        L = [frozenset(x) for x in restrict(sub, lines)]
        if all(len(x) < m for x in L):
            return sub, L

def perfil(lines, w, L0):
    """n, K, masas secundarias >= 3, para la recta terminal L0."""
    n = sum(w.values())
    K = sum(w[p] for p in L0)
    sec = sorted((sum(w[p] for p in L) for L in lines if L != L0), reverse=True)
    return n, K, [x for x in sec if x >= 3]

def patron_tau(p):
    """Espesores por piso -> diccionario de capas para pilas_milp.solve_stack."""
    ft = {}
    h = 0
    for t in p:
        ft[h] = t - 1
        h += t
    for x in range(h):
        ft.setdefault(x, 0)
    return ft
