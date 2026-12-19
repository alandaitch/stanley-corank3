"""¿Existe un espacio lineal con n puntos en Q, m en T y las cuentas (H, C, V, V3)?
Solo rectas mixtas de los tipos (2,1), (2,2), (1,2), (1,3); las demás de dos puntos o monocromas."""
import sys, z3
from itertools import combinations

def realizable(n, m, H, C, V, V3, tope=120):
    Q = range(n); T = range(m)
    qp = list(combinations(Q, 2)); tp = list(combinations(T, 2)); tt = list(combinations(T, 3))
    s = z3.Solver(); s.set('timeout', tope * 1000)
    sq = {(a, b): z3.Bool(f'S{a}_{b}') for a in range(len(qp)) for b in range(len(tp))}
    tr = {(q, c): z3.Bool(f'T{q}_{c}') for q in Q for c in range(len(tt))}
    hh = {(a, t): z3.Bool(f'H{a}_{t}') for a in range(len(qp)) for t in T}
    vv = {(q, b): z3.Bool(f'V{q}_{b}') for q in Q for b in range(len(tp))}
    cnt = lambda d: z3.Sum([z3.If(x, 1, 0) for x in d.values()])
    s.add(cnt(sq) == C, cnt(tr) == V3, cnt(hh) == H, cnt(vv) == V)
    def le1(xs):
        if len(xs) > 1:
            s.add(z3.PbLe([(x, 1) for x in xs], 1))
    for q in Q:
        for t in T:
            xs = [sq[a, b] for a, P in enumerate(qp) if q in P for b, R in enumerate(tp) if t in R]
            xs += [tr[q, c] for c, R in enumerate(tt) if t in R]
            xs += [hh[a, t] for a, P in enumerate(qp) if q in P]
            xs += [vv[q, b] for b, R in enumerate(tp) if t in R]
            le1(xs)
    for a in range(len(qp)):
        le1([sq[a, b] for b in range(len(tp))] + [hh[a, t] for t in T])
    for b, R in enumerate(tp):
        xs = [sq[a, b] for a in range(len(qp))] + [vv[q, b] for q in Q]
        xs += [tr[q, c] for q in Q for c, U in enumerate(tt) if set(R) <= set(U)]
        le1(xs)
    r = s.check()
    return True if r == z3.sat else (False if r == z3.unsat else 'tope')

if __name__ == '__main__':
    import signal
    signal.alarm(1200)
    # Las monocromas solo agregan restricciones: un False vale también con ellas.
    for v in [(4, 6, 0, 5, 0, 1), (4, 7, 0, 3, 0, 5)]:
        print(v, realizable(*v), flush=True)
