# Arbol de cortes con programacion lineal (sin z3): cada hoja es una celda poliedrica cubierta por un cono.
import sys, time, json
import numpy as np
from scipy.optimize import linprog
from cubrir import *
from arena import find_A2
import l5_v2
from l5_v3 import STRUCT

def center(cell, dim):
    """Maximiza t con v.w >= t*|v|_1 para v en la celda, w >= t, sum w = 1. Devuelve (t, w)."""
    A = []; b = []
    for v in cell:
        nv = sum(abs(c) for c in v)
        A.append([-c for c in v] + [nv]); b.append(0.0)
    for i in range(dim):
        row = [0.0] * (dim + 1); row[i] = -1.0; row[dim] = 1.0
        A.append(row); b.append(0.0)
    res = linprog([0.0] * dim + [-1.0], A_ub=np.array(A, dtype=float), b_ub=np.array(b), A_eq=np.array([[1.0] * dim + [0.0]]), b_eq=[1.0],
                  bounds=[(0, None)] * dim + [(None, None)], method="highs")
    if res.status != 0: return 0.0, None
    return res.x[dim], res.x[:dim]

def min_over(cell, g, dim):
    A = np.array([[-c for c in v] for v in cell], dtype=float) if cell else None
    res = linprog(np.array(g, dtype=float), A_ub=A, b_ub=np.zeros(len(cell)) if cell else None, A_eq=np.array([[1.0] * dim]), b_eq=[1.0],
                  bounds=[(0, None)] * dim, method="highs")
    return res.fun if res.status == 0 else 0.0

def run(conf, order, families, tmax, log, eps=1e-7):
    dim = conf.k + conf.nh
    base = []
    for i in range(conf.k - 1):
        v = [0] * dim; v[order[i]] = 1; v[order[i + 1]] = -1; base.append(v)
    stack = [base]
    leaves = 0; dead = 0; stats = {}; t0 = time.time(); fail = None; maxdepth = 0
    while stack:
        cell = stack.pop()
        t, w = center(cell, dim)
        if w is None or t <= eps:
            dead += 1; continue
        wi = [max(1, int(round(x * 10 ** 7))) for x in w]
        found = None
        for fam in families:
            found = fam(conf, wi)
            if found: break
        if not found:
            fail = wi; break
        desc, cone = found
        cone = [v for v in cone if any(c < 0 for c in v)]
        cur = list(cell)
        for g in cone:
            if min_over(cur, g, dim) < -1e-9:
                stack.append(cur + [[-c for c in g]])
                cur = cur + [g]
        leaves += 1; stats[desc[0]] = stats.get(desc[0], 0) + 1
        maxdepth = max(maxdepth, len(cur))
        if leaves % 200 == 0:
            log("hojas %d pendientes %d muertas %d %s seg %.0f prof %d" % (leaves, len(stack), dead, stats, time.time() - t0, maxdepth))
        if time.time() - t0 > tmax:
            log("TIEMPO: hojas %d pendientes %d muertas %d %s" % (leaves, len(stack), dead, stats)); return None
    if fail:
        log("SIN CONSTRUCCION en %s (hojas %d)" % (fail, leaves)); return False
    log("ARBOL COMPLETO: hojas %d muertas %d %s seg %.0f" % (leaves, dead, stats, time.time() - t0)); return True

if __name__ == "__main__":
    which = sys.argv[1]; ci = int(sys.argv[2]); cam = int(sys.argv[3]); tmax = float(sys.argv[4])
    k, big = STRUCT[which]
    rl = rlines_from_triples(k, big)
    pat = list(l5_v2.pattern_classes(k, rl)[ci])
    host, nh = hosts_from_groups(len(rl), pat)
    conf = Conf(k, rl, host, nh)
    order = l5_v2.chamber_reps(k, l5_v2.stabilizer(k, rl, pat))[cam]
    def log(s):
        print(s); sys.stdout.flush()
    log("%s_%d camara %d %s" % (which, ci, cam, order))
    run(conf, order, (find_A, find_C, find_A2), tmax, log)
