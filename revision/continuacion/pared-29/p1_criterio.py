"""(i) Criterio de filas: certificados exactos en E completo, control del ideal.
(ii) Lema 1 de UPP: con la regla de apoyo, d_U(x,y) = e - x, en particiones al azar sin conteos.
(iii) Teorema M, caso de rayos unitarios: D' real sobre Q_A con recta máxima L0 y triángulo final.
"""
import random
from math import comb
from p1_core import *
from p1_search import search_cert
from p1_dprima import dprima, floors, lemma1_props
rng = random.Random(7)
# (i)
st = {}; seen = set()
for n in range(5, 11):
    for big in load_catalog(n):
        lines = full_lines(n, big)
        for p in range(n):
            Q = [x for x in range(n) if x != p]
            if not is_rank3(Q, lines): continue
            rays, ext = profile(n, lines, p)
            es = sorted(len(L) for L in ext)
            gs = [len(r) for r in rays]; rng.shuffle(gs)
            key = (tuple(gs), tuple(es))
            if key in seen: continue
            seen.add(key)
            dem = {w: sum(1 for l in es if l > w) for w in range(2, max(es) + 1)}
            c = search_cert(staircase_rows(gs), dem, budget=50000)
            if c is None or c == 'timeout':
                st[str(c)] = st.get(str(c), 0) + 1; continue
            err = full_check(n, lines, p, gs, c)
            st['ok' if err is None else 'FALLA'] = st.get('ok' if err is None else 'FALLA', 0) + 1
print('(i)', st)
# (ii)
bad = 0; tot = 0
for _ in range(20000):
    t = rng.randint(2, 5); gs = [rng.randint(1, 4) for _ in range(t)]
    rows = staircase_rows(gs)
    rowsT = []
    for y, w in enumerate(rows):
        for _try in range(200):
            comp = []; s = 0
            while s < w:
                f = rng.randint(1, w - s); comp.append(f); s += f
            if y == 0 or support_ok([rowsT[-1], comp]) is None:
                break
        else:
            comp = [1] * w
        rowsT.append(comp)
    if support_ok(rowsT) is not None: continue
    U = marks_from_rows(rowsT)
    d = dist_brute(rows, U)
    tot += 1
    for y, tr in enumerate(rowsT):
        s = 0
        for w in tr:
            for x in range(s, s + w):
                if d[(x, y)] != s + w - 1 - x: bad += 1
            s += w
print('(ii) particiones', tot, 'celdas con d distinto de e-x:', bad)
# (iii)
st = {}
for n in range(4, 10):
    for big in load_catalog(n):
        L = full_lines(n, big)
        if not is_rank3(range(n), L): continue
        p = n
        lines = [frozenset(x) for x in L] + [frozenset((p, x)) for x in range(n)]
        sizes = sorted(len(x) for x in L)
        K = sizes[-1]; s_ = n; kD = s_ - K
        rest = sizes[:]; rest.remove(K)
        ms = [l - 1 for l in rest if l >= 3]
        ok, J, b, det = lemma1_props(K, kD, ms)
        if not ok:
            st['hip INF falla ' + det] = st.get('hip INF falla ' + det, 0) + 1; continue
        ch, err = dprima(K, kD, ms) if ms else ([], None)
        fl = floors(K, kD, ch)
        rowsT = [[c for c, _ in reversed(fl[y])] for y in range(kD)] + [[K - 1 - j] for j in range(K - 1)]
        gs = [1] * n
        e = full_check(n + 1, lines, p, gs, rowsT)
        st['ok' if e is None else 'FALLA ' + e] = st.get('ok' if e is None else 'FALLA ' + e, 0) + 1
print('(iii)', st)
