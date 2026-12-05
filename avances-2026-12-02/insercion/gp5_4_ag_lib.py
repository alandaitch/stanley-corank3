"""gp5_4_ag_lib: geometría gp5 4, vector h, pilas en 1 y 3 ejes, chequeos.

Trabajo de una IA. Ningún humano revisó este código.
Solo biblioteca estándar.

Geometría: N = L ∪ R, R = {r1, r2, r3, r4, e}.
Rectas de R: 12|34 -> A, 13|24 -> B, 14|23 -> C, {e, ri} -> hi.
Cada punto de L marcado puede faltar. L tiene además puntos libres f1..fk.
"""
from itertools import combinations
from math import comb

QUAD = ("r1", "r2", "r3", "r4")
FANO = {"A": (("r1", "r2"), ("r3", "r4")),
        "B": (("r1", "r3"), ("r2", "r4")),
        "C": (("r1", "r4"), ("r2", "r3"))}


class Geo:
    """Matroide simple de rango 3 dada por sus rectas largas."""

    def __init__(self, present, nfree, with_e=True):
        self.present = set(present)
        self.with_e = with_e
        self.L = [x for x in ("A", "B", "C", "h1", "h2", "h3", "h4")
                  if x in self.present and (with_e or x[0] != "h")]
        self.L += ["f%d" % i for i in range(1, nfree + 1)]
        self.R = list(QUAD) + (["e"] if with_e else [])
        self.points = self.R + self.L
        big = []
        if len(self.L) >= 2:
            big.append(frozenset(self.L))
        for x, prs in FANO.items():
            for pr in prs:
                s = set(pr)
                if x in self.present:
                    s.add(x)
                big.append(frozenset(s))
        if with_e:
            for i in range(1, 5):
                s = {"e", "r%d" % i}
                if "h%d" % i in self.present:
                    s.add("h%d" % i)
                big.append(frozenset(s))
        big = [b for b in big if len(b) >= 2]
        lines = list(dict.fromkeys(big))
        covered = set()
        for b in lines:
            for p, q in combinations(sorted(b), 2):
                covered.add((p, q))
        for p, q in combinations(sorted(self.points), 2):
            if (p, q) not in covered:
                lines.append(frozenset((p, q)))
        # control: dos rectas se cortan en a lo sumo un punto
        for l1, l2 in combinations(lines, 2):
            assert len(l1 & l2) <= 1
        self.lines = lines

    def line_of(self, p, q):
        for l in self.lines:
            if p in l and q in l:
                return l
        raise ValueError

    def classes(self, Q, j):
        """Clases de Q en j: Q - j partido por las rectas por j."""
        Q = set(Q)
        out = []
        for l in self.lines:
            if j in l:
                c = frozenset((l & Q) - {j})
                if c:
                    out.append(c)
        assert sum(len(c) for c in out) == len(Q) - 1
        return out

    def rank3(self, Q):
        Q = list(Q)
        if len(Q) < 3:
            return False
        for l in self.lines:
            if set(Q) <= l:
                return False
        return True


def hvec(geo, a):
    """h_t = T(t) - sum_rectas T(t-n+a(l)) + sum_p (d_p - 1) T(t-n+a_p)."""
    n = sum(a[p] for p in geo.points)

    def T(j):
        return comb(j + 2, 2) if j >= 0 else 0
    deg = {p: 0 for p in geo.points}
    for l in geo.lines:
        for p in l:
            deg[p] += 1
    h = []
    for t in range(n - 2):
        v = T(t)
        for l in geo.lines:
            v -= T(t - n + sum(a[p] for p in l))
        for p in geo.points:
            v += (deg[p] - 1) * T(t - n + a[p])
        h.append(v)
    return h


def cuts(ws):
    out, s = [], 0
    for w in ws[:-1]:
        s += w
        out.append(s)
    return out


def lema4(prev_ws, next_ws, aj):
    """Cada corte l' de next tiene un corte l de prev con l' <= l <= l'+aj."""
    C = cuts(prev_ws)
    for lp in cuts(next_ws):
        if not any(lp <= l <= lp + aj for l in C):
            return False, lp
    return True, None


def check_stack_classes(geo, stages):
    """stages: lista de (q, pi) con pi lista de frozensets. Valida clases y rango."""
    Q = set(geo.points)
    for idx, (q, pi) in enumerate(stages):
        if not geo.rank3(Q):
            return False, "Q no tiene rango 3 en etapa %d" % idx
        cl = geo.classes(Q, q)
        if sorted(map(sorted, cl)) != sorted(map(sorted, pi)):
            return False, "clases mal en etapa %d (%s): %s vs %s" % (idx, q, cl, pi)
        Q.discard(q)
    if geo.rank3(Q):
        return False, "el resto final no es colineal"
    return True, ""


def check_1axis(geo, a, stages):
    ok, msg = check_stack_classes(geo, stages)
    if not ok:
        return False, msg
    W = [[sum(a[p] for p in c) for c in pi] for _, pi in stages]
    for s in range(len(stages) - 1):
        ok, lp = lema4(W[s], W[s + 1], a[stages[s + 1][0]])
        if not ok:
            return False, "Lema 4 falla en %d->%d, corte %d" % (s + 1, s + 2, lp)
    return True, ""


def escalera(ws):
    W = sum(ws)
    out = set()
    for l in cuts(ws):
        for u in range(W - l):
            for v in range(l):
                out.add((u, v))
    return out


def gamma(a, stages3):
    """stages3: lista de (q, d, (e,f), ws). d,e,f en {0,1,2}. Teorema 1'."""
    G = set()
    for q, d, ef, ws in reversed(stages3):
        aq = a[q]
        E = escalera(ws)
        e, f = ef
        assert {d, e, f} == {0, 1, 2}
        new = set()
        for v in G:
            w = list(v)
            w[d] += aq
            new.add(tuple(w))
        for (x, y) in E:
            for z in range(aq):
                w = [0, 0, 0]
                w[d] = z
                w[e] = x
                w[f] = y
                new.add(tuple(w))
        G = new
    return G


def check_gamma(G, h, n):
    """Ideal de orden, pureza en grado n-3, conteo por grado igual a h."""
    for v in G:
        for i in range(3):
            if v[i] > 0:
                w = list(v)
                w[i] -= 1
                if tuple(w) not in G:
                    return False, "no es ideal: %s" % (v,)
    for v in G:
        maxi = True
        for i in range(3):
            w = list(v)
            w[i] += 1
            if tuple(w) in G:
                maxi = False
                break
        if maxi and sum(v) != n - 3:
            return False, "maximal de grado %d" % sum(v)
    cnt = [0] * (n - 2)
    for v in G:
        if sum(v) > n - 3:
            return False, "grado excesivo"
        cnt[sum(v)] += 1
    if cnt != h:
        return False, "conteo distinto"
    return True, ""


def full_check_1axis(geo, a, stages):
    ok, msg = check_1axis(geo, a, stages)
    if not ok:
        return False, msg
    st3 = [(q, 2, (0, 1), [sum(a[p] for p in c) for c in pi]) for q, pi in stages]
    n = sum(a[p] for p in geo.points)
    return check_gamma(gamma(a, st3), hvec(geo, a), n)


def full_check_3axis(geo, a, stages3cl):
    """stages3cl: lista de (q, d, (e,f), pi). Valida clases y Γ."""
    ok, msg = check_stack_classes(geo, [(q, pi) for q, _, _, pi in stages3cl])
    if not ok:
        return False, msg
    st3 = [(q, d, ef, [sum(a[p] for p in c) for c in pi]) for q, d, ef, pi in stages3cl]
    n = sum(a[p] for p in geo.points)
    return check_gamma(gamma(a, st3), hvec(geo, a), n)
