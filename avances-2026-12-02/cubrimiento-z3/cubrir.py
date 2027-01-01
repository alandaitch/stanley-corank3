# Cubrimiento perezoso con z3: configuracion fija (R, rectas de R, anfitriones); pesos simbolicos.
# Familias: A = pila (P1) de mismo orden (fichas); C = W2(p1,p2) + pila de mismo orden sobre N'' = L u (R - {p1,p2}).
# Cada construccion da un cono poliedrico de validez. z3 busca un punto positivo fuera de todos los conos.
import itertools, random, sys, time
from fractions import Fraction
import numpy as np
import z3
from fichas import line_of, hosts_from_groups, bits
from fichas2 import rlines_from_triples

class Conf:
    def __init__(self, k, rlines, host, nh):
        self.k, self.rl, self.host, self.nh = k, rlines, host, nh
        self.L = [[line_of(rlines, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
    def pos(self, p, q):
        return self.host[self.L[p][q]]

# ---- formas lineales: vector de largo k + nh (pesos de R, luego de anfitriones) ----
def form(conf, rs=(), hs=(), sign=1):
    v = [0] * (conf.k + conf.nh)
    for r in rs: v[r] += sign
    for h in hs: v[conf.k + h] += sign
    return v
def add(u, v): return [a + b for a, b in zip(u, v)]
def sub(u, v): return [a - b for a, b in zip(u, v)]
def ev(v, w): return sum(a * b for a, b in zip(v, w))

def token_deltas(conf, sg):
    """delta[s][x] = forma (en pesos de R) del incremento de D_s al agregar el anfitrion x."""
    k, nh = conf.k, conf.nh
    m = len(sg)
    delta = [[form(conf) for _ in range(nh)] for _ in range(m - 1)]
    for s in range(m - 1):
        for t in range(s + 1, m):
            delta[s][conf.pos(sg[s], sg[t])][sg[t]] += 1
        for t in range(s + 2, m):
            delta[s][conf.pos(sg[s + 1], sg[t])][sg[t]] -= 1
    return delta

def good_sets(conf, sg, w):
    """Conjuntos P de anfitriones con 0 <= D_s(P) <= w[sg[s+1]] para todo s. Devuelve array bool de 2^nh."""
    nh = conf.nh
    B, levels = bits(nh)
    delta = token_deltas(conf, sg)
    good = np.ones(1 << nh, dtype=bool)
    for s in range(len(sg) - 1):
        d = np.array([ev(delta[s][x], w) for x in range(nh)], dtype=np.int64)
        D = B @ d
        good &= (D >= 0) & (D <= w[sg[s + 1]])
    return good, levels

def chain(nh, good, levels, first=None, last=None):
    """Orden omega (lista) con todos los prefijos buenos; extremos opcionales."""
    reach = np.zeros(1 << nh, dtype=bool)
    full = (1 << nh) - 1
    if first is None:
        reach[0] = True
    else:
        if not good[1 << first]: return None
        reach[1 << first] = True
    start = 1 if first is None else 2
    target = full if last is None else full ^ (1 << last)
    for l in range(start, nh + 1):
        ml = levels[l]
        r = np.zeros(len(ml), dtype=bool)
        for x in range(nh):
            if last is not None and x == last and l < nh: continue
            has = ((ml >> x) & 1) == 1
            r |= has & reach[ml ^ (1 << x)]
        reach[ml] = good[ml] & r
    if last is not None:
        if nh == 1 or not reach[target]: return None
    if not reach[full] and last is None: return None
    order = [] if last is None else [last]
    cur = full if last is None else target
    stop = 0 if first is None else (1 << first)
    while cur != stop:
        for x in range(nh):
            if (cur >> x) & 1 and reach[cur ^ (1 << x)] and (first is None or x != first or cur == (1 << first)):
                order.append(x); cur ^= 1 << x; break
        else:
            return None
    if first is not None: order.append(first)
    return order[::-1]

def token_cone(conf, sg, om):
    """Desigualdades (formas >= 0) de (F) para (sg, om)."""
    delta = token_deltas(conf, sg)
    cone = []
    for s in range(len(sg) - 1):
        D = form(conf)
        for x in om[:-1]:
            D = add(D, delta[s][x])
            cone.append(D)
            cone.append(sub(form(conf, rs=[sg[s + 1]]), D))
    return cone

def stage_data(conf, sg, om):
    """Para cada etapa s: C_s (forma), primera clase f_s y ultima clase u_s (formas)."""
    out = []
    C = form(conf)
    for s in range(len(sg)):
        C = add(C, form(conf, rs=[sg[s]]))
        f = form(conf, hs=[om[0]]); u = form(conf, hs=[om[-1]])
        for t in range(s + 1, len(sg)):
            x = conf.pos(sg[s], sg[t])
            if x == om[0]: f[sg[t]] += 1
            if x == om[-1]: u[sg[t]] += 1
        out.append((C, f, u))
    return out

def rays(conf, p, others, excl_host=None, excl_pts=()):
    """Rayos de p dentro de L u others: lista de formas (peso del rayo), una por anfitrion (salvo excl_host)."""
    res = []
    for x in range(conf.nh):
        if x == excl_host: continue
        v = form(conf, hs=[x])
        for q in others:
            if q in excl_pts: continue
            if conf.pos(p, q) == x: v[q] += 1
        res.append(v)
    return res

def wall_chain(ray_forms, windows, w, allow_full):
    """Busca subconjuntos anidados S_1 <= S_2 <= ... de rayos con lo_s <= a(S_s) <= hi_s.
    windows: lista de (lo, hi) numericos crecientes en lo. Devuelve lista de mascaras o None."""
    n = len(ray_forms)
    vals = [ev(v, w) for v in ray_forms]
    full = (1 << n) - 1
    sums = np.zeros(1 << n, dtype=np.int64)
    for x in range(n):
        sums[(1 << x):(1 << (x + 1))] = sums[:(1 << x)] + vals[x]
    cand = []
    for (lo, hi) in windows:
        ok = np.nonzero((sums >= lo) & (sums <= hi))[0]
        if not allow_full: ok = ok[ok != full]
        if len(ok) == 0: return None
        cand.append(ok)
    # cadena: DFS chico
    def rec(i, prev):
        if i == len(cand): return []
        for m in cand[i]:
            m = int(m)
            if m & prev == prev:
                r = rec(i + 1, m)
                if r is not None: return [m] + r
        return None
    return rec(0, 0)

def find_A(conf, w):
    for sg in itertools.permutations(range(conf.k)):
        good, levels = good_sets(conf, sg, w)
        om = chain(conf.nh, good, levels)
        if om is not None:
            return ("A", sg, om), token_cone(conf, sg, om)
    return None

def find_C(conf, w):
    k, nh = conf.k, conf.nh
    for p1, p2 in itertools.permutations(range(k), 2):
        rest = [q for q in range(k) if q not in (p1, p2)]
        k0_host = conf.pos(p1, p2)
        k0_pts = [q for q in rest if conf.L[p1][q] == conf.L[p1][p2]]  # puntos de R'' en la recta p1p2
        rays2 = rays(conf, p2, rest, excl_host=k0_host, excl_pts=k0_pts)   # rayos de p2 sin K_0
        rays1 = rays(conf, p1, rest, excl_host=k0_host, excl_pts=k0_pts)   # rayos de p1 en N'' - K_0
        for sg in itertools.permutations(rest):
            good, levels = good_sets(conf, sg, w)
            for a in range(nh):
                for b in range(nh):
                    if a == b: continue
                    # ventanas con extremos (a, b)
                    sd = stage_data(conf, sg, [a, b])
                    win2 = [(ev(C, w), ev(C, w) + ev(f, w)) for (C, f, u) in sd]
                    win1 = [(ev(C, w), ev(C, w) + ev(u, w)) for (C, f, u) in sd]
                    ch2 = wall_chain(rays2, win2, w, allow_full=True)
                    if ch2 is None: continue
                    ch1 = wall_chain(rays1, win1, w, allow_full=True)
                    if ch1 is None: continue
                    om = chain(nh, good, levels, first=a, last=b)
                    if om is None: continue
                    cone = token_cone(conf, sg, om)
                    for s, (C, f, u) in enumerate(sd):
                        S2 = form(conf)
                        for i, v in enumerate(rays2):
                            if ch2[s] >> i & 1: S2 = add(S2, v)
                        S1 = form(conf)
                        for i, v in enumerate(rays1):
                            if ch1[s] >> i & 1: S1 = add(S1, v)
                        cone += [sub(S2, C), sub(add(C, f), S2), sub(S1, C), sub(add(C, u), S1)]
                    return ("C", (p1, p2), sg, om, ch2, ch1), cone
    return None

def in_cone(cone, w):
    return all(ev(v, w) >= 0 for v in cone)

def cover(conf, families=(find_A, find_C), extra=None, verbose=True, max_iter=100000, tmax=3600):
    k, nh = conf.k, conf.nh
    xs = [z3.Real("r%d" % i) for i in range(k)] + [z3.Real("h%d" % i) for i in range(nh)]
    sol = z3.Solver()
    for x in xs: sol.add(x > 0)
    if extra is not None:
        for v in extra(xs): sol.add(v)
    cons = []
    t0 = time.time()
    stats = {}
    for it in range(max_iter):
        if sol.check() != z3.sat:
            if verbose: print("  CUBIERTO con", len(cons), "construcciones", stats, "seg %.1f" % (time.time() - t0))
            return True, cons
        md = sol.model()
        vals = [md.eval(x, model_completion=True).as_fraction() for x in xs]
        den = 1
        for v in vals:
            den = den * v.denominator // np.gcd(den, v.denominator) if False else (den * v.denominator) // __import__("math").gcd(den, v.denominator)
        w = [int(v * den) for v in vals]
        found = None
        for fam in families:
            found = fam(conf, w)
            if found: break
        if not found:
            if verbose: print("  SIN CONSTRUCCION en", w, "tras", len(cons), "construcciones", stats)
            return False, (w, cons)
        desc, cone = found
        assert in_cone(cone, w), "cono no contiene el punto"
        # quitar formas triviales (todos los coeficientes >= 0)
        cone = [v for v in cone if any(c < 0 for c in v)]
        cons.append((desc, cone))
        stats[desc[0]] = stats.get(desc[0], 0) + 1
        sol.add(z3.Or([sum(c * x for c, x in zip(v, xs) if c) < 0 for v in cone]) if cone else z3.BoolVal(False))
        if time.time() - t0 > tmax:
            if verbose: print("  TIEMPO agotado con", len(cons), stats)
            return None, cons
    return None, cons

if __name__ == "__main__":
    # Prototipo: cuadrangulo tipo Fano (3 fusiones)
    k = 4
    rl = rlines_from_triples(k, [])
    idx = {l: i for i, l in enumerate(rl)}
    g = lambda a, b, c, d: (idx[frozenset((a, b))], idx[frozenset((c, d))])
    for name, groups in [("GP4 sin fusiones", []), ("GP4 1 fusion", [g(0,1,2,3)]), ("GP4 2 fusiones", [g(0,1,2,3), g(0,2,1,3)]),
                         ("GP4 Fano (3 fusiones)", [g(0,1,2,3), g(0,2,1,3), g(0,3,1,2)])]:
        host, nh = hosts_from_groups(len(rl), groups)
        conf = Conf(k, rl, host, nh)
        print(name, "anfitriones", nh)
        ok, cons = cover(conf, tmax=600)
