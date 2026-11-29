"""Control propio del teorema D (variantes 1 y 2) sobre el catálogo de espacios lineales.
Uso: python3 p1_teoD.py NMAX [orden]
"""
import sys, random
from math import comb
from p1_core import *
from p1_dprima import *


def build_cert(gs, ext_sizes, variant, order='bricks_first', rng=None, force=False):
    """Arma el certificado del teorema D. gs en orden creciente. Devuelve (rowsT, info) o (None, motivo)."""
    W = sum(gs)
    G = gs[-1]; gp = gs[-2]
    k = W - G
    K0 = G - gp + 1
    ls = max(ext_sizes)
    rows = staircase_rows(gs)
    assert len(rows) == k
    if variant == 1:
        if K0 < ls and not force:
            return None, 'K0<l*'
        K, kD = K0, k
        sec = [l - 1 for l in ext_sizes if l >= 3]
    else:
        K, kD = ls, k - ls + 1
        if kD < 1:
            return None, "k'<1"
        rest = sorted(ext_sizes)
        rest.remove(ls)
        sec = [l - 1 for l in rest if l >= 3]
    ok, J, b, det = lemma1_props(K, kD, sec)
    if not ok and not force:
        return None, 'hip: ' + det
    if J == 0:
        chains = []
    else:
        chains, err = dprima(K, kD, sec)
        if err:
            return None, 'D falla: ' + err
        e2 = check_chains(K, kD, sec, chains)
        if e2:
            return None, 'cadenas: ' + e2
    fl = floors(K, kD, chains, order, rng)
    w = window_ok(fl)
    if w is not None:
        return None, 'ventana INF falla en piso %d' % (w + 1)
    rowsT = []
    for y in range(k):
        if y < kD:
            T = K + kD - 1 - y
            comp = fl[y]
            tr = [c for c, _ in reversed(comp)]
            assert sum(tr) == T
        else:
            j = y - kD
            tr = [ls - 1 - j]
            T = ls - 1 - j
        if T > rows[y]:
            return None, 'tablero no cabe en fila %d' % y
        tr = tr + [1] * (rows[y] - T)
        rowsT.append(tr)
    return rowsT, (K, kD, J, b)


def main():
    nmax = int(sys.argv[1])
    order = sys.argv[2] if len(sys.argv) > 2 else 'bricks_first'
    rng = random.Random(1)
    seen = {}
    for n in range(4, nmax + 1):
        for big in load_catalog(n):
            lines = full_lines(n, big)
            for p in range(n):
                Q = [x for x in range(n) if x != p]
                if not is_rank3(Q, lines):
                    continue
                rays, ext = profile(n, lines, p)
                gs = sorted(len(r) for r in rays)
                es = sorted(len(L) for L in ext)
                key = (tuple(gs), tuple(es))
                if key in seen:
                    continue
                seen[key] = (n, lines, p)
    stats = {}
    fails = []
    for key, (n, lines, p) in seen.items():
        gs, es = list(key[0]), list(key[1])
        for var in (1, 2):
            rowsT, info = build_cert(gs, es, var, order, rng)
            if rowsT is None:
                stats[(var, info.split(':')[0])] = stats.get((var, info.split(':')[0]), 0) + 1
                if info.startswith('D falla') or info.startswith('cadenas') or info.startswith('ventana') or info.startswith('tablero'):
                    fails.append((var, key, info))
                continue
            sup = support_ok(rowsT)
            bw = bw_counts(es)
            cnt = {}
            for tr in rowsT:
                for w in tr:
                    cnt[w] = cnt.get(w, 0) + 1
            cnt_ok = all(cnt.get(w, 0) == bw.get(w, 0) for w in set(cnt) | set(bw))
            err = full_check(n, lines, p, gs, rowsT)
            tag = ('ok J=%d' % min(info[2],3)) if (sup is None and cnt_ok and err is None) else 'FALLA'
            stats[(var, tag)] = stats.get((var, tag), 0) + 1
            if tag == 'FALLA':
                fails.append((var, key, 'apoyo=%s conteo=%s ideal=%s' % (sup, cnt_ok, err)))
    print('perfiles', len(seen))
    for k_, v in sorted(stats.items()):
        print(k_, v)
    for f in fails[:30]:
        print('FALLA', f)
    print('fallas', len(fails))


if __name__ == '__main__':
    main()
