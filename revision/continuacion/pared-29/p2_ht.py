"""Teoremas HT y L: construcción propia y control (revisor)."""
import math
import random
import sys
from p2_core import *
from p2_num import full_check


def ht_parts(g, ran, Sdem):
    """ran: lista (j, a) de ranuras; se colocan desde el borde izquierdo de cada torre en el orden dado.
    Sdem[w] = S''_w para w>=2. Devuelve filas o None."""
    t = len(g)
    W = sum(g)
    l = [0]
    for v in g:
        l.append(l[-1] + v)
    rows = staircase(g)
    used = {}
    R = []
    for (j, a) in ran:
        col = W - l[j] + used.get(j, 0)
        used[j] = used.get(j, 0) + a
        assert used[j] <= g[j - 1]
        R.append(dict(j=j, a=a, col=col, h=l[j - 1], u={}))
    maxw = max([w for w in Sdem if Sdem[w] > 0] + [1])
    for w in range(maxw, 1, -1):
        need = Sdem.get(w, 0)
        elig = [r for r in R if r['a'] >= w]
        base = sum(r['u'].get(w + 1, 0) for r in elig)
        if not (base <= need <= sum(r['h'] for r in elig)):
            return None
        extra = need - base
        for r in elig:
            lo = r['u'].get(w + 1, 0)
            add = min(extra, r['h'] - lo)
            r['u'][w] = lo + add
            extra -= add
    cell = [[None] * w for w in rows]
    for r in R:
        for y in range(r['h']):
            ww = 1
            for w in range(2, r['a'] + 1):
                if y >= r['h'] - r['u'].get(w, 0):
                    ww = w
            if ww >= 2:
                for q in range(ww):
                    cell[y][r['col'] + q] = (r['col'], ww)
    parts = []
    for y, w in enumerate(rows):
        P = []
        col = 0
        while col < w:
            if cell[y][col] is None:
                P.append(1)
                col += 1
            else:
                P.append(cell[y][col][1])
                col += cell[y][col][1]
        parts.append(P)
    return parts


def L_ranuras(g, Sw, Esz, m):
    """ranuras del teorema L: rayo libre primero (g[0])."""
    ran = []
    for j in range(2, len(g) + 1):
        gj = g[j - 1]
        lam = {w: -(-gj * Sw.get(w, 0) // Esz) for w in range(2, m + 1)}
        if m < 2:
            continue
        for i in range(1, lam[2] + 1):
            base = 1 + sum(1 for w in range(2, m + 1) if lam[w] >= i)
            ran.append((j, base))
        if sum(a for (jj, a) in ran if jj == j) > gj:
            return None
    return ran


def S_of(es):
    b = bvec(es)
    mx = max(b) if b else 1
    return {w: sum(b.get(v, 0) for v in range(w, mx + 1)) for w in range(1, mx + 2)}


def test_HT_random(N, seed):
    rnd = random.Random(seed)
    tot = bad = 0
    for it in range(N):
        t = rnd.randint(2, 6)
        g = [rnd.randint(1, 9) for _ in range(t)]
        E = sum(g[i] * g[j] for i in range(t) for j in range(i + 1, t))
        # demanda arbitraria b''
        b = {}
        rem = E
        for _ in range(rnd.randint(0, 30)):
            w = rnd.randint(2, 7)
            if w <= rem:
                b[w] = b.get(w, 0) + 1
                rem -= w
        b[1] = rem
        Sd = {w: sum(v for ww, v in b.items() if ww >= w) for w in range(2, 9)}
        ran = []
        for j in range(2, t + 1):
            cap = g[j - 1]
            while cap >= 2 and rnd.random() < 0.8:
                a = rnd.randint(2, cap)
                ran.append((j, a))
                cap -= a
        rnd.shuffle(ran)
        l = [0]
        for v in g:
            l.append(l[-1] + v)
        hyp = all(sum(l[j - 1] for (j, a) in ran if a >= w) >= Sd[w] for w in range(2, 9))
        if not hyp:
            continue
        parts = ht_parts(g, ran, Sd)
        tot += 1
        if parts is None:
            bad += 1
            print('HT MAL: etiquetas', g, ran, b)
            continue
        ok, why = support_ok(parts)
        cnt = counts(parts)
        cok = all(cnt.get(w, 0) == b.get(w, 0) for w in range(1, 9))
        if not (ok and cok):
            bad += 1
            print('HT MAL', g, ran, b, ok, cok, why)
    return tot, bad


if __name__ == '__main__':
    print('HT demanda arbitraria (apoyo y conteo):', test_HT_random(int(sys.argv[1]), 1))
