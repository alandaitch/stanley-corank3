# Búsqueda de realizaciones con z3, codificación propia.
# Q = 0..n-1, T = n..n+m-1. Solo se piden las rectas mixtas de tres o más puntos;
# los demás pares quedan en rectas de dos puntos.
# Uso: python3 realiza.py MS n m H3 C H V [n m H3 C H V ...]
import sys
import time
from itertools import combinations
import z3


def candidatas(n, m):
    Q = list(range(n))
    T = list(range(n, n + m))
    out = {}
    out[(3, 1)] = [tuple(q) + (t,) for q in combinations(Q, 3) for t in T]
    out[(2, 2)] = [tuple(q) + tuple(t) for q in combinations(Q, 2) for t in combinations(T, 2)]
    out[(2, 1)] = [tuple(q) + (t,) for q in combinations(Q, 2) for t in T]
    out[(1, 2)] = [(q,) + tuple(t) for q in Q for t in combinations(T, 2)]
    return out


def realizar(vec, ms):
    n, m, H3, C, H, V = vec
    cand = candidatas(n, m)
    pedido = {(3, 1): H3, (2, 2): C, (2, 1): H, (1, 2): V}
    s = z3.Solver()
    s.set('timeout', ms)
    var = {}
    por_par = {}
    for tipo, lista in cand.items():
        vs = []
        for L in lista:
            b = z3.Bool('L' + '_'.join(map(str, L)))
            var[L] = b
            vs.append(b)
            for p, q in combinations(L, 2):
                por_par.setdefault((p, q), []).append(b)
        s.add(z3.PbEq([(b, 1) for b in vs], pedido[tipo]))
    for par, bs in por_par.items():
        if len(bs) > 1:
            s.add(z3.PbLe([(b, 1) for b in bs], 1))
    # Simetría: si hay una recta (3,1), la llamamos {0, 1, 2, n}.
    if H3 >= 1:
        s.add(var[(0, 1, 2, n)])
    elif C >= 1:
        s.add(var[(0, 1, n, n + 1)])
    r = s.check()
    if r == z3.sat:
        mod = s.model()
        lineas = [list(L) for L, b in var.items() if z3.is_true(mod.eval(b, model_completion=True))]
        return 'sat', lineas
    return ('unsat' if r == z3.unsat else 'unknown'), None


if __name__ == '__main__':
    ms = int(sys.argv[1])
    nums = list(map(int, sys.argv[2:]))
    for k in range(0, len(nums), 6):
        v = tuple(nums[k:k + 6])
        t = time.time()
        e, lineas = realizar(v, ms)
        print('realiza %s: %s en %.0f s %s' % (v, e, time.time() - t, lineas if lineas else ''))
        sys.stdout.flush()
