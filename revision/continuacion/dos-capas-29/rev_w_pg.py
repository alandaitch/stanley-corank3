# Teorema W(b) con x >= 9: dobles en subconjuntos de PG(2,q), u0 = 7|D|+4 unidades abstractas en L0.
import sys, random, time, itertools
from rev_w import caso_W, geo_con_unidades

def pg(q):
    pts = []
    for a in range(q):
        for b in range(q): pts.append((a, b, 1))
    for a in range(q): pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    lines = []
    for L in pts:
        lines.append(frozenset(i for i, P in enumerate(pts) if sum(x * y for x, y in zip(L, P)) % q == 0))
    return pts, lines

def main(q, N, seed, xmin, xmax):
    rnd = random.Random(seed)
    pts, lines = pg(q)
    res = {}; t0 = time.time(); xs = []
    while sum(res.values()) < N and time.time() - t0 < 150:
        L0 = rnd.choice(lines)
        dobL0 = set(rnd.sample(sorted(L0), rnd.randint(0, min(3, len(L0)))))
        x = rnd.randint(xmin, xmax)
        fuera = rnd.sample([p for p in range(len(pts)) if p not in L0], x)
        S = sorted(set(fuera) | dobL0)
        idx = {p: i for i, p in enumerate(S)}
        L0loc = [idx[p] for p in S if p in L0]
        sub = [tuple(idx[p] for p in S if p in L) for L in lines]
        sub = [L for L in sub if len(L) >= 3]
        # L0 puede tener <2 puntos en S: agregamos unidades nuevas igual (recta abstracta)
        sub = [L for L in sub if set(L) != set(L0loc)]
        P = len(S)
        D = P
        u0 = 7 * D + 4
        # geo_con_unidades espera L0 como recta de puntos de S y todo punto fuera de L0 doble
        g, L0i = geo_con_unidades(P, sub, L0loc, set(L0loc), u0)
        ok, msg = caso_W(g, L0i, 'b', rnd.choice(['llenar', 'azar']), rnd)
        k = 'ok' if ok is True else 'falla'
        res[k] = res.get(k, 0) + 1; xs.append(x)
        if ok is not True: print('FALLA', q, x, msg)
    print('PG(2,%d) x en [%d,%d]:' % (q, xmin, xmax), res, 'x>=9:', sum(1 for v in xs if v >= 9), '%.0fs' % (time.time() - t0))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
