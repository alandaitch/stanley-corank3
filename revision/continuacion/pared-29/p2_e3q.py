"""Control exhaustivo de E3, Q y Q4 en el catálogo (revisor, parte II).

Uso: python3 p2_e3q.py MAXM
Para cada (N,p) con Q de rango 3:
- si toda exterior tiene <=3 puntos: construye las filas de E3 (dos variantes de colocación) y verifica el ideal.
- si toda exterior tiene <=4 puntos y hay alguna de 4: evalúa la hipótesis de Q; si vale, construye y verifica.
- si t==4: controla la cadena de casos de Q4.
El ideal se verifica contra h(N(a)^*) por conteo de generadores, a=1,2,3.
"""
import sys
from p2_core import *


def e3_parts(g, c3, mode):
    rows = staircase(g)
    parts = [[1] * w for w in rows]
    left = c3
    order = range(len(rows)) if mode == 0 else reversed(range(len(rows)))
    for y in order:
        if left == 0:
            break
        w = rows[y]
        k = min(w // 2, left)
        parts[y] = [2] * k + [1] * (w - 2 * k)
        left -= k
    return parts, left


def q_parts(g, c3, c4):
    """Construcción del teorema Q con g creciente."""
    t = len(g)
    W = sum(g)
    l = [0]
    for x in g:
        l.append(l[-1] + x)
    # l[i] = g_1+..+g_i ; G_i = W - l[i]; torre j: columnas [G_j, G_{j-1}), altura h_j = l[j-1]
    rows = staircase(g)
    nrows = len(rows)
    trip = [set() for _ in range(nrows)]  # columnas de inicio de triples por fila
    casillas = []
    for j in range(t, 1, -1):
        Gj = W - l[j]
        hj = l[j - 1]
        for r in range(g[j - 1] // 3):
            casillas.append((Gj + 3 * r, hj))
    left = c4
    for (c, hj) in casillas:
        for y in range(hj - 1, -1, -1):
            if left == 0:
                break
            trip[y].add(c)
            left -= 1
    if left > 0:
        return None, 'sin lugar para triples'
    parts = []
    need2 = c3 + c4
    for y in range(nrows):
        w = rows[y]
        P = []
        x = 0
        run = 0
        def flush(run):
            nonlocal need2
            k = min(run // 2, need2)
            need2 -= k
            return [2] * k + [1] * (run - 2 * k)
        while x < w:
            if x in trip[y]:
                P += flush(run)
                run = 0
                P.append(3)
                x += 3
            else:
                run += 1
                x += 1
        P += flush(run)
        parts.append(P)
    if need2 > 0:
        return None, 'sin lugar para dominós'
    return parts, 'ok'


def main(maxm):
    cat = load_catalog(maxm)
    seen = {}
    stats = dict(e3=0, e3bad=0, q=0, qhyp=0, qbad=0, q4=0, q4bad=0, q4_101=0)
    bad = []
    for m in sorted(cat):
        for big in cat[m]:
            lines = all_lines(m, big)
            for p in range(m):
                if not q_rank3(m, lines, p):
                    continue
                rays, ext = rays_ext(m, lines, p)
                rays = sorted(rays, key=len)
                g = [len(L) - 1 for L in rays]
                es = sorted(len(L) for L in ext)
                key = (m, tuple(g), tuple(es))
                if key in seen:
                    continue
                seen[key] = 1
                t = len(g)
                lstar = max(es)
                c3 = es.count(3)
                c4 = es.count(4)
                if lstar <= 3:
                    stats['e3'] += 1
                    for mode in (0, 1):
                        parts, left = e3_parts(g, c3, mode)
                        r = ['sin lugar'] if left else verify_rows(m, lines, p, rays, parts)
                        ok_s, _ = support_ok(parts)
                        if any(x != 'ok' for x in r) or not ok_s:
                            stats['e3bad'] += 1
                            bad.append(('E3', key, mode, r))
                if lstar == 4:
                    stats['q'] += 1
                    cap = sum((g[j - 1] // 3) * sum(g[:j - 1]) for j in range(2, t + 1))
                    hyp = g[-1] >= 3 and c4 <= cap
                    if hyp:
                        stats['qhyp'] += 1
                        parts, msg = q_parts(g, c3, c4)
                        r = [msg] if parts is None else verify_rows(m, lines, p, rays, parts)
                        if parts is not None:
                            ok_s, why = support_ok(parts)
                            if not ok_s:
                                r.append('apoyo %s' % (why,))
                        if any(x != 'ok' for x in r):
                            stats['qbad'] += 1
                            bad.append(('Q', key, r))
                if t == 4:
                    stats['q4'] += 1
                    if g[-1] <= 2:
                        stats['q4_101'] += 1  # teorema 10.1 de PUD: todas las rectas por p con <=3 puntos
                    else:
                        cap = sum((g[j - 1] // 3) * sum(g[:j - 1]) for j in range(2, t + 1))
                        if not (c4 <= g[0] * g[1] <= cap):
                            stats['q4bad'] += 1
                            bad.append(('Q4', key, c4, g[0] * g[1], cap))
        print(m, stats, flush=True)
    print('perfiles', len(seen))
    print('fallas', len(bad))
    for b in bad[:30]:
        print(b)


if __name__ == '__main__':
    main(int(sys.argv[1]))
