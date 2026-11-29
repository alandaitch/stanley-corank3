# Biblioteca propia del revisor. No usa código del autor.
# h por conteo de conjuntos generadores; OE desde la especificación de INF 2 y MA 11.1;
# PVE con la regla del Teorema P‴; verificador del ideal.
import random
from math import comb
from bisect import bisect_left


def h_vector(weights, lines):
    """weights: dict punto->peso; lines: lista de conjuntos de puntos (rectas con >=2 puntos).
    h_i del dual: sum_A y^{n-|A|}(1-y)^{|A|-3} sobre A generadores."""
    n = sum(weights.values())
    s = [comb(n, k) for k in range(n + 1)]
    s[0] -= 1
    for p, a in weights.items():
        for k in range(1, a + 1):
            s[k] -= comb(a, k)
    for L in lines:
        w = sum(weights[p] for p in L)
        for k in range(1, w + 1):
            t = comb(w, k) - sum(comb(weights[p], k) for p in L)
            s[k] -= t
    h = [0] * (n + 1)
    for k in range(3, n + 1):
        if s[k] == 0:
            continue
        e = k - 3
        for j in range(e + 1):
            h[n - k + j] += s[k] * comb(e, j) * (-1) ** j
    while h and h[-1] == 0:
        h.pop()
    return h


def oe(x, K, ms_odd, ms_even, order="OE"):
    free = sorted([x] * K + [l for l in range(1, x) for _ in (0, 1)])
    procs = []
    for ms, b in ((ms_odd, 1), (ms_even, 2)):
        J = max([m - 1 for m in ms] + [0])
        nu = [0] + [sum(max(0, m - c) for m in ms) for c in range(1, J + 1)]
        procs.append(dict(b=b, nu=nu, p=J, chains=[]))
    seq = procs if order == "OE" else procs[::-1]
    for P in seq:
        while P["p"] >= 1 and any(P["nu"][1:P["p"] + 1]):
            p, nu, b = P["p"], P["nu"], P["b"]
            if len(free) < 2 * p + b:
                return None, "sin filas"
            f = lambda i: free[len(free) - (2 * i + b)]
            fp = f(p)
            u = [min(x, fp + p - i) for i in range(p + 1)]
            q = 0
            while q < p and nu[q + 1] >= u[q + 1]:
                q += 1
            ch = []
            for i in range(1, q + 1):
                assert u[i] <= f(i)
                ch.append(u[i]); nu[i] -= u[i]
            if q:
                del free[len(free) - (2 * q + b):]
            for i in range(q + 1, p + 1):
                r = nu[i]
                if r == 0:
                    continue
                if ch and ch[-1] <= r and not (ch[-1] == r == x):
                    return None, "no baja"
                for _ in range(2 + (b if i == 1 else 0)):
                    pos = bisect_left(free, r)
                    if pos == len(free):
                        return None, "sin reserva"
                    del free[pos]
                ch.append(r); nu[i] = 0
            if ch:
                P["chains"].append(ch)
            P["p"] = q
    return (procs[0]["chains"], procs[1]["chains"]), "ok"


def Rvec(ms, c):
    return sum(max(0, m - c) for m in ms)


def check_system(x, n, K, ms_odd, ms_even, co, ce, bO, bE):
    """Devuelve dict con B1,B2,B3,B3*,B4 y A_s."""
    res = {}
    J = max([m - 1 for m in ms_odd + ms_even] + [0])
    ok1 = True
    for c in range(1, J + 3):
        if sum(ch[c - 1] for ch in co if len(ch) >= c) != Rvec(ms_odd, c): ok1 = False
        if sum(ch[c - 1] for ch in ce if len(ch) >= c) != Rvec(ms_even, c): ok1 = False
    for ch in co + ce:
        for a, b2 in zip(ch, ch[1:]):
            if not (a > b2 or a == b2 == x): ok1 = False
        if ch[0] > x or ch[-1] < 1: ok1 = False
    res["B1"] = ok1
    A = []
    ok2 = True; ok4 = K >= 3
    for s in range(1, x + 1):
        bricks = []
        for ch in co:
            j = sum(1 for l in ch if l >= s)
            if j: bricks.append(2 * j + 1)
        for ch in ce:
            j = sum(1 for l in ch if l >= s)
            if j: bricks.append(2 * j + 2)
        a = n - 2 * s - sum(bricks)
        A.append(a)
        if a < 0: ok2 = False
        if a == 0 and len(bricks) == 1: ok4 = False
    res["B2"], res["B4"], res["A"] = ok2, ok4, A
    eps = A[0] % 2
    DO = sum(x - ch[0] for ch in co)
    nE = sum(1 for ch in ce if ch[0] < x)
    res["DO"], res["nE"] = DO, nE
    res["B3"] = eps * x + DO <= bO and nE <= bE
    Pi = sum(1 for a in A if a % 2)
    res["Pi"] = Pi
    res["B3s"] = Pi <= bO and nE <= bE
    return res


def build_pve(x, n, co, ce, bO, rng=None, ones_mode="random"):
    """Construye la PVE del Teorema P‴. Devuelve lista de composiciones (pisos s=1..x) o lanza AssertionError."""
    rng = rng or random.Random(0)
    # ítems: dict(kind, chain, size). piso: lista alternada [pocket0, item1, pocket1, ...]
    ev = [dict(k="E", ch=ch) for ch in ce]
    od = sorted([dict(k="O", ch=ch) for ch in co], key=lambda d: -d["ch"][0])
    rng.shuffle(ev)

    def size(it, s):
        j = sum(1 for l in it["ch"] if l >= s)
        if j == 0: return 0
        return 2 * j + (1 if it["k"] == "O" else 2)

    items = []
    for it in ev + od:
        it = dict(it); it["sz"] = size(it, 1); items.append(it)
    tot1 = n - 2
    pockets = [0] * len(items) + [tot1 - sum(i["sz"] for i in items)]
    assert pockets[-1] >= 0
    floors_struct = [(list(pockets), [dict(i) for i in items])]
    for s in range(1, x):
        # transición s -> s+1
        newitems, newpockets = [], [pockets[0]]
        affected = []  # índice en newitems de ítems afectados que siguen
        for t, it in enumerate(items):
            pk_after = pockets[t + 1]
            if it["k"] == "R":
                newpockets[-1] += 2 + pk_after
                continue
            ns = size(it, s + 1)
            if ns == it["sz"]:
                newitems.append(it); newpockets.append(pk_after)
                continue
            assert it["sz"] - ns == 2 or (ns == 0), (it, s)
            if ns == 0 and it["k"] == "O":
                assert it["sz"] == 3
                newpockets[-1] += 3 + pk_after
                continue
            if ns == 0 and it["k"] == "E":
                assert it["sz"] == 4
                nit = dict(k="R", ch=it["ch"], sz=2)
            else:
                nit = dict(it); nit["sz"] = ns
            newitems.append(nit); newpockets.append(pk_after + 2)
            affected.append(len(newitems) - 1)
        # quitar 2
        if newpockets[-1] >= 2:
            newpockets[-1] -= 2
        elif affected:
            t = affected[-1]
            assert newpockets[t + 1] >= 2
            newpockets[t + 1] -= 2
        else:
            cand = [i for i in range(len(newpockets) - 1) if newpockets[i] >= 2]
            assert cand, "sin bolsillo"
            newpockets[rng.choice(cand)] -= 2
        items, pockets = newitems, newpockets
        assert sum(pockets) + sum(i["sz"] for i in items) == n - 2 * (s + 1)
        floors_struct.append((list(pockets), [dict(i) for i in items]))
    # unos
    pis = [sum(1 for p in pk if p % 2) for pk, _ in floors_struct]
    caps = [sum(pk) for pk, _ in floors_struct]
    o = list(pis)
    need = bO - sum(o)
    assert need >= 0 and need % 2 == 0, ("unos", need)
    idx = list(range(x))
    while need > 0:
        cand = [i for i in idx if o[i] + 2 <= caps[i]]
        assert cand, "no alcanzan unos"
        i = rng.choice(cand) if ones_mode == "random" else cand[0]
        o[i] += 2; need -= 2
    comps = []
    for s, (pk, its) in enumerate(floors_struct):
        # repartir o[s] unos entre bolsillos
        ones = [p % 2 for p in pk]
        extra = o[s] - sum(ones)
        while extra > 0:
            cand = [i for i in range(len(pk)) if ones[i] + 2 <= pk[i]]
            i = rng.choice(cand)
            ones[i] += 2; extra -= 2
        comp = []
        for i in range(len(pk)):
            parts = [1] * ones[i] + [2] * ((pk[i] - ones[i]) // 2)
            rng.shuffle(parts)
            comp += parts
            if i < len(its):
                comp.append(its[i]["sz"])
        assert sum(comp) == n - 2 * (s + 1)
        comps.append(comp)
    return comps


def staircase(comp):
    W = sum(comp); cells = set(); acc = 0
    for c in comp[:-1]:
        acc += c
        for a in range(W - acc):
            for b in range(acc):
                cells.add((a, b))
    return cells


def verify(comps, thick, h):
    if any(len(c) < 2 for c in comps):
        return False, "piso de una parte"
    S = set(); z0 = 0
    for comp, t in zip(comps, thick):
        E = staircase(comp)
        for z in range(z0, z0 + t):
            for (a, b) in E:
                S.add((a, b, z))
        z0 += t
    for (a, b, z) in S:
        if (a and (a - 1, b, z) not in S) or (b and (a, b - 1, z) not in S) or (z and (a, b, z - 1) not in S):
            return False, "no ideal"
    top = len(h) - 1
    cnt = [0] * (top + 1)
    for (a, b, z) in S:
        d = a + b + z
        if d > top: return False, "grado"
        cnt[d] += 1
        if d < top and (a + 1, b, z) not in S and (a, b + 1, z) not in S and (a, b, z + 1) not in S:
            return False, "no puro"
    return cnt == h, ("ok" if cnt == h else "hilbert")
