#!/usr/bin/env python3
"""Control independiente de las secciones 2.3 y 3 de RESULTADO.md.
Escrito solo desde las definiciones del encargo. Corre: python3 control_N_RP.py > control_N_RP.log
"""
import random
import time
import sys
from itertools import combinations, permutations


def T(j):
    return (j + 2) * (j + 1) // 2 if j >= 0 else 0


class Geo:
    def __init__(self, pts, long_lines):
        self.pts = list(pts)
        self.lines = []
        self.lof = {}
        for ln in long_lines:
            ln = frozenset(ln)
            assert ln <= set(self.pts)
            self.lines.append(ln)
            for p, q in combinations(sorted(ln), 2):
                assert (p, q) not in self.lof, "par repetido"
                self.lof[(p, q)] = ln
                self.lof[(q, p)] = ln
        for p, q in combinations(self.pts, 2):
            if (p, q) not in self.lof:
                ln = frozenset((p, q))
                self.lines.append(ln)
                self.lof[(p, q)] = ln
                self.lof[(q, p)] = ln
        self.d = {p: sum(1 for ln in self.lines if p in ln) for p in self.pts}

    def line(self, p, q):
        return self.lof[(p, q)]


def hvec(geo, w):
    n = sum(w[p] for p in geo.pts)
    la = [sum(w[p] for p in ln) for ln in geo.lines]
    h = []
    for t in range(n - 2):
        v = T(t)
        v -= sum(T(t - n + a) for a in la)
        v += sum((geo.d[p] - 1) * T(t - n + w[p]) for p in geo.pts)
        h.append(v)
    return h


def collinear(geo, N):
    N = list(N)
    if len(N) <= 2:
        return True
    ln = geo.line(N[0], N[1])
    return all(x in ln for x in N)


def stage_classes(geo, N, j):
    comp = {}
    for q in N:
        if q != j:
            comp.setdefault(geo.line(j, q), set()).add(q)
    return [frozenset(c) for c in comp.values()]


def cuts_of(w, pi):
    ws = [sum(w[x] for x in c) for c in pi]
    cs, acc = [], 0
    for x in ws[:-1]:
        acc += x
        cs.append(acc)
    return cs


def check_stack(geo, w, stages):
    """Devuelve (estructura_ok, lema4_ok, mensaje)."""
    N = set(geo.pts)
    cuts, aj = [], []
    for j, pi in stages:
        if j not in N:
            return False, False, "j ya borrado"
        if collinear(geo, N):
            return False, False, "rango<3"
        exp = sorted(sorted(c) for c in stage_classes(geo, N, j))
        got = sorted(sorted(c) for c in pi)
        if exp != got:
            return False, False, "clases incorrectas"
        cuts.append(cuts_of(w, pi))
        aj.append(w[j])
        N.discard(j)
    if not collinear(geo, N):
        return False, False, "resto no colineal"
    for s in range(len(stages) - 1):
        for lp in cuts[s + 1]:
            if not any(lp <= l <= lp + aj[s + 1] for l in cuts[s]):
                return True, False, "lema4 falla etapa %d" % (s + 1)
    return True, True, "ok"


def gamma_check(geo, w, stages):
    n = sum(w[p] for p in geo.pts)
    G = set()
    H = 0
    for j, pi in stages:
        cs = cuts_of(w, pi)
        W = sum(sum(w[x] for x in c) for c in pi)
        xy = set()
        for l in cs:
            for x in range(l):
                for y in range(W - l):
                    xy.add((x, y))
        for z in range(H, H + w[j]):
            for x, y in xy:
                G.add((x, y, z))
        H += w[j]
    for (x, y, z) in G:
        if x and (x - 1, y, z) not in G:
            return False, "no ideal"
        if y and (x, y - 1, z) not in G:
            return False, "no ideal"
        if z and (x, y, z - 1) not in G:
            return False, "no ideal"
    for (x, y, z) in G:
        if (x + 1, y, z) not in G and (x, y + 1, z) not in G and (x, y, z + 1) not in G:
            if x + y + z != n - 3:
                return False, "maximal de grado %d != n-3" % (x + y + z)
    cnt = {}
    for (x, y, z) in G:
        cnt[x + y + z] = cnt.get(x + y + z, 0) + 1
    h = hvec(geo, w)
    if any(t > n - 3 for t in cnt):
        return False, "grado alto"
    for t in range(n - 2):
        if cnt.get(t, 0) != h[t]:
            return False, "conteo grado %d: %d != %d" % (t, cnt.get(t, 0), h[t])
    return True, "ok"


# ---------- buscador (P1) hacia adelante con poda por ventanas ----------
def try_order(geo, w, order):
    N = set(geo.pts)
    cl, aj = [], []
    for j in order:
        cl.append(stage_classes(geo, N, j))
        aj.append(w[j])
        N.discard(j)
    K = len(order)
    cw = [[sum(w[x] for x in c) for c in cs] for cs in cl]
    memo = {}

    def solve(s, S):
        key = (s, S)
        if key in memo:
            return memo[key]
        W = cw[s]
        c = len(W)
        a = aj[s]
        used = [False] * c

        def rec(p, cutl, perm):
            if len(perm) == c:
                if s == K - 1:
                    return [tuple(perm)]
                r = solve(s + 1, tuple(cutl))
                return None if r is None else [tuple(perm)] + r
            seen = set()
            last = len(perm) + 1 == c
            for i in range(c):
                if used[i] or W[i] in seen:
                    continue
                seen.add(W[i])
                q = p + W[i]
                if not last and S is not None:
                    if not any(q <= l <= q + a for l in S):
                        continue
                used[i] = True
                perm.append(i)
                r = rec(q, cutl if last else cutl + [q], perm)
                perm.pop()
                used[i] = False
                if r is not None:
                    return r
            return None

        res = rec(0, [], [])
        memo[key] = res
        return res

    r = solve(0, None)
    if r is None:
        return None
    return [(order[s], [cl[s][i] for i in r[s]]) for s in range(K)]


def search_p1(geo, w, L, all_orders=False, only=None):
    R = [p for p in geo.pts if p not in L]
    found = []
    it = [tuple(only)] if only else permutations(R)
    for order in it:
        st = try_order(geo, w, order)
        if st is not None:
            found.append((order, st))
            if not all_orders:
                break
    return found


def naive_has_p1(geo, w, L):
    """Control del buscador: fuerza bruta sin poda (solo geometrias chicas)."""
    R = [p for p in geo.pts if p not in L]
    for order in permutations(R):
        N = set(geo.pts)
        sets = []
        for j in order:
            cs = stage_classes(geo, N, j)
            cuts = set()
            for pm in permutations(range(len(cs))):
                cuts.add((tuple(cuts_of(w, [cs[i] for i in pm]))))
            sets.append((w[j], cuts))
            N.discard(j)
        reach = sets[0][1]
        for s in range(1, len(sets)):
            a, cs = sets[s]
            reach = {c for c in cs if any(all(any(lp <= l <= lp + a for l in S) for lp in c) for S in reach)}
            if not reach:
                break
        if reach:
            return True
    return False


def naive_order(geo, w, order):
    """Fuerza bruta sin poda para un solo orden de borrado."""
    N = set(geo.pts)
    sets = []
    for j in order:
        cs = stage_classes(geo, N, j)
        cuts = set()
        for pm in permutations(range(len(cs))):
            cuts.add(tuple(cuts_of(w, [cs[i] for i in pm])))
        sets.append((w[j], cuts))
        N.discard(j)
    reach = sets[0][1]
    for s in range(1, len(sets)):
        a, cs = sets[s]
        reach = {c for c in cs if any(all(any(lp <= l <= lp + a for l in S) for lp in c) for S in reach)}
        if not reach:
            return False
    return True


# ---------- geometrias A ----------
def geo_gp54(with_h=True):
    h = ["h1", "h2", "h3", "h4"] if with_h else []
    L = ["A", "B", "C"] + h
    pts = ["r1", "r2", "r3", "r4", "e"] + L
    longl = [L, ["r1", "r2", "A"], ["r3", "r4", "A"], ["r1", "r3", "B"], ["r2", "r4", "B"],
             ["r1", "r4", "C"], ["r2", "r3", "C"]]
    if with_h:
        longl += [["e", "r%d" % i, "h%d" % i] for i in range(1, 5)]
    return Geo(pts, longl), set(L)


def main():
    t0 = time.time()
    # ---- A0 control del buscador contra fuerza bruta
    rng = random.Random(7)
    g, L = geo_gp54(False)
    # geometria chica: se sacan r4 y e del problema? no: se usa gp54 sin h pero con pocos puntos de R.
    # Para que la fuerza bruta sea viable se usa una geometria de R=4 puntos: sin e.
    pts = ["r1", "r2", "r3", "r4", "A", "B", "C"]
    gs = Geo(pts, [["A", "B", "C"], ["r1", "r2", "A"], ["r3", "r4", "A"], ["r1", "r3", "B"], ["r2", "r4", "B"],
                   ["r1", "r4", "C"], ["r2", "r3", "C"]])
    Ls = {"A", "B", "C"}
    acuerdo = 0
    pos = 0
    NT = 40
    for _ in range(NT):
        w = {p: rng.randint(1, 4) for p in ["r1", "r2", "r3", "r4"]}
        big = rng.choice([1, 3, 10])
        for p in "ABC":
            w[p] = rng.randint(1, 3) * big + rng.randint(0, 2)
        a = bool(search_p1(gs, w, Ls))
        b = naive_has_p1(gs, w, Ls)
        acuerdo += (a == b)
        pos += a
    print("A0 control buscador vs fuerza bruta (geometria chica): acuerdo %d de %d (con pila %d)" % (acuerdo, NT, pos))
    sys.stdout.flush()

    # ---- A1
    g, L = geo_gp54(True)
    names = ["r1", "r2", "r3", "r4", "e", "A", "B", "C", "h1", "h2", "h3", "h4"]
    inst = [
        (3, 2, 7, 7, 9, 640074, 161670, 79065, 9126, 38908, 318160, 19285),
        (5, 7, 9, 3, 1, 9315, 19362, 317792, 38895, 162031, 641147, 78572),
        (8, 4, 7, 6, 9, 78589, 639987, 318022, 19406, 39233, 161879, 9273),
    ]
    a1_sin = 0
    for i, v in enumerate(inst):
        w = dict(zip(names, v))
        t1 = time.time()
        f = search_p1(g, w, L)
        print("A1 instancia %d: pila_P1=%s (120 ordenes, %.0fs)" % (i + 1, bool(f), time.time() - t1))
        a1_sin += (not f)
        sys.stdout.flush()

    # ---- A0b control por orden contra fuerza bruta, en las geometrias de A1 y A2/A3
    rngb = random.Random(99)
    ga, La = geo_gp54(True)
    Ra = [p for p in ga.pts if p not in La]
    nb = ab = pb = 0
    cases = []
    for v in inst:
        cases.append((ga, dict(zip(names, v)), Ra))
    for _ in range(1):
        cases.append((ga, {p: rngb.randint(1, 3) for p in ga.pts}, Ra))
    g2b, L2b = geo_gp54(False)
    R2b = [p for p in g2b.pts if p not in L2b]
    cases.append((g2b, dict(zip(["r1", "r2", "r3", "r4", "e", "A", "B", "C"], (7, 1, 8, 6, 9, 78827, 640538, 19252))), R2b))
    for gg, ww, RR in cases:
        ords = [tuple(rngb.sample(RR, len(RR))) for _ in range(1 if gg is g2b else 2)]
        if gg is g2b:
            ords.append(("r1", "r3", "e", "r2", "r4"))
        for od in ords:
            x = try_order(gg, ww, od) is not None
            y = naive_order(gg, ww, od)
            nb += 1
            ab += (x == y)
            pb += x
    print("A0b control por orden vs fuerza bruta: acuerdo %d de %d (con pila %d)" % (ab, nb, pb))
    sys.stdout.flush()

    # ---- A2
    g2, L2 = geo_gp54(False)
    w = dict(zip(["r1", "r2", "r3", "r4", "e", "A", "B", "C"], (7, 1, 8, 6, 9, 78827, 640538, 19252)))
    fa = search_p1(g2, w, L2, all_orders=True)
    print("A2 ordenes de borrado con pila (P1): %d de 120" % len(fa))
    claimed = ("r1", "r3", "e", "r2", "r4")
    fc = search_p1(g2, w, L2, only=claimed)
    print("A2 orden de la nota (r1,r3,e,r2,r4) tiene pila: %s" % bool(fc))
    a2_ok = False
    if fa:
        for order, st in fa[:1] + fc:
            e_, l4, msg = check_stack(g2, w, st)
            print("A2 pila para orden %s: estructura=%s lema4=%s" % (",".join(order), e_, l4))
            a2_ok = a2_ok or (e_ and l4)
        for order, st in fa[:1]:
            print("A2 clases/cortes de ejemplo, orden %s" % ",".join(order))
            for j, pi in st:
                print("   j=%s cortes=%s" % (j, cuts_of(w, pi)))
    sys.stdout.flush()

    # ---- A3
    rng = random.Random(2026)
    a3_pila = a3_g = 0
    for i in range(30):
        w = {p: rng.randint(1, 3) for p in g.pts}
        f = search_p1(g, w, L)
        if f:
            a3_pila += 1
            e_, l4, msg = check_stack(g, w, f[0][1])
            ok, gm = gamma_check(g, w, f[0][1])
            if e_ and l4 and ok:
                a3_g += 1
            else:
                print("A3 instancia %d: pila hallada pero falla: %s %s" % (i, msg, gm))
    print("A3 con_pila %d de 30, gamma_ok %d" % (a3_pila, a3_g))
    sys.stdout.flush()

    # ---- B
    tot_p = tot_l4 = tot_gc = tot_gok = tot_struct = 0
    per_k = {}
    for k in (4, 5, 6):
        rngk = random.Random(1000 + k)
        np_ = nl = ng = nok = 0
        m_hist = {}
        for it in range(600):
            geo, w, R, Ls, free, u, j1 = gen_B(rngk, k, False)
            stages = build_RP(geo, w, R, Ls, free, u, j1, rngk)
            e_, l4, msg = check_stack(geo, w, stages)
            m_hist[len(u)] = m_hist.get(len(u), 0) + 1
            if not e_:
                tot_struct += 1
                print("B k=%d estructura invalida: %s" % (k, msg))
                continue
            np_ += 1
            if not l4:
                nl += 1
                print("B k=%d lema4 falla: %s" % (k, msg))
            n = sum(w.values())
            if n <= 60:
                ng += 1
                ok, gm = gamma_check(geo, w, stages)
                nok += ok
                if not ok:
                    print("B k=%d gamma falla: %s" % (k, gm))
        print("B k=%d: pilas %d, lema4_fallas %d, gamma chequeados %d ok %d, distribucion m=%s" % (k, np_, nl, ng, nok, dict(sorted(m_hist.items()))))
        tot_p += np_
        tot_l4 += nl
        tot_gc += ng
        tot_gok += nok
        sys.stdout.flush()

    # ---- negativo
    rngn = random.Random(555)
    neg_fail = 0
    neg_n = 0
    while neg_n < 500:
        k = rngn.choice([4, 5, 6])
        geo, w, R, Ls, free, u, j1 = gen_B(rngn, k, True)
        if w is None:
            continue
        stages = build_RP(geo, w, R, Ls, free, u, j1, rngn)
        e_, l4, msg = check_stack(geo, w, stages)
        assert e_, msg
        neg_n += 1
        neg_fail += (not l4)
    print("negativo: fallan %d de 500" % neg_fail)
    print("tiempo total %.0fs, estructuras invalidas B: %d" % (time.time() - t0, tot_struct))
    print("TOTAL A1 sin_pila %d de 3; A2 pila_hallada %s; A3 con_pila %d de 30, gamma_ok %d; B pilas %d, lema4_fallas %d, gamma_ok %d de %d; negativo fallan %d de 500"
          % (a1_sin, "S" if a2_ok else "N", a3_pila, a3_g, tot_p, tot_l4, tot_gok, tot_gc, neg_fail))


# ---------- Tarea B ----------
def gen_B(rng, k, negative):
    R = ["r%d" % i for i in range(1, k + 1)]
    while True:
        allpairs = list(combinations(R, 2))
        used = set()
        positions = []
        npos = rng.randint(0, 6)
        for _ in range(npos):
            size = rng.choice([1, 2, 3])
            rng.shuffle(allpairs)
            pos, verts = [], set()
            for pr in allpairs:
                if len(pos) < size and pr not in used and not (set(pr) & verts):
                    pos.append(pr)
                    verts |= set(pr)
            if pos:
                used |= set(pos)
                positions.append(pos)
        nfree = rng.randint(0, 2)
        if len(positions) + nfree >= 2:
            break
    us = ["u%d" % i for i in range(1, len(positions) + 1)]
    vs = ["v%d" % i for i in range(1, nfree + 1)]
    pts = R + us + vs
    Lpts = us + vs
    longl = [Lpts] + [list(pr) + [u] for u, pos in zip(us, positions) for pr in pos]
    geo = Geo(pts, longl)
    w = {r: rng.randint(1, 5) for r in R}
    aR = sum(w.values())
    mx = max(w.values())
    j1 = rng.choice([r for r in R if w[r] == mx])
    order = us[:]
    rng.shuffle(order)
    m = len(order)
    if negative:
        if m < 2 or aR - mx < 2:
            return geo, None, R, Lpts, vs, order, j1
        i = rng.randint(1, m - 1)
    else:
        i = None
    for idx, x in enumerate(order):
        if idx == 0:
            w[x] = rng.randint(1, 9)
        else:
            w[x] = aR - mx + rng.randint(0, 3)
    if negative:
        w[order[i]] = 1
    for v in vs:
        w[v] = rng.randint(1, 9)
    return geo, w, R, Lpts, vs, order, j1


def build_RP(geo, w, R, Ls, free, u, j1, rng):
    k = len(R)
    m = len(u)

    def ordered_rays(x):
        d = {}
        for r in R:
            d.setdefault(geo.line(x, r), []).append(r)
        rs = list(d.values())
        first = [b for b in rs if j1 in b][0]
        rest = [b for b in rs if j1 not in b]
        rng.shuffle(rest)  # orden de los demas rayos: la nota no lo fija
        first = [j1] + [x2 for x2 in first if x2 != j1]
        rest = [rng.sample(b, len(b)) for b in rest]  # orden interno tampoco lo fija
        return [first] + rest

    Bs = [ordered_rays(x) for x in u]
    if m >= 1:
        Bm = Bs[-1]
        jo = list(Bm[0])
        for B in Bm[1:]:
            jo += sorted(B, key=lambda r: w[r])
        tau = [r for B in Bs[0] for r in B]
    else:
        others = [r for r in R if r != j1]
        rng.shuffle(others)
        jo = [j1] + others
        tau = jo[:]
    assert sorted(jo) == sorted(R)
    stages = []
    Lrem = set(Ls)
    fr = free[:]
    rng.shuffle(fr)
    for v in fr:
        Lrem.discard(v)
        cls = [frozenset([r]) for r in tau]
        if Lrem:
            cls.append(frozenset(Lrem))
        stages.append((v, cls))
    for i, x in enumerate(u):
        Lrem.discard(x)
        cls = [frozenset(B) for B in Bs[i]]
        if Lrem:
            cls.append(frozenset(Lrem))
        stages.append((x, cls))
    for s in range(k - 2):
        stages.append((jo[s], [frozenset([r]) for r in jo[s + 1:]]))
    return stages


if __name__ == "__main__":
    main()
