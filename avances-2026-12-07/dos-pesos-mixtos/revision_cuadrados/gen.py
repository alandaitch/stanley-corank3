# Generadores de espacios lineales reales con rectas (2,2), (1,3), (2,1), (1,2) y monocromas.
from itertools import combinations
import random


def cyc(nn, base):
    return [frozenset((i + b) % nn for b in base) for i in range(nn)]


def ag23():
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for p in pts:
        for dvec in [(1, 0), (0, 1), (1, 1), (1, 2)]:
            L = frozenset(idx[((p[0] + t * dvec[0]) % 3, (p[1] + t * dvec[1]) % 3)] for t in range(3))
            lines.add(L)
    return list(lines)


def pappus():
    # 9_3 de Pappus: puntos 0..8
    return [frozenset(s) for s in [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 4, 8), (0, 5, 7), (1, 3, 8),
                                    (1, 5, 6), (2, 3, 7), (2, 4, 6)]]


def desargues():
    # 10_3 de Desargues: puntos = pares de {0..4}, rectas = ternas de {0..4}
    prs = list(combinations(range(5), 2))
    idx = {p: i for i, p in enumerate(prs)}
    out = []
    for tri in combinations(range(5), 3):
        out.append(frozenset(idx[p] for p in combinations(tri, 2)))
    return out


KNOWN = {
    7: [('Fano', cyc(7, (0, 1, 3)))],
    8: [('MK', cyc(8, (0, 1, 3)))],
    9: [('AG23', ag23()), ('Pappus', pappus())],
    10: [('Desargues', desargues())],
    13: [('STS13', cyc(13, (0, 1, 4)) + cyc(13, (0, 2, 7)))],
}


def check_partial_ls(m, triples):
    seen = set()
    for L in triples:
        for pr in combinations(sorted(L), 2):
            assert pr not in seen
            seen.add(pr)
    return True


for _k, _lst in KNOWN.items():
    for _nm, _tr in _lst:
        check_partial_ls(_k, _tr)


def random_packing(m, rng, tries=200):
    used = set()
    out = []
    for _ in range(tries):
        L = frozenset(rng.sample(range(m), 3))
        prs = list(combinations(sorted(L), 2))
        if any(p in used for p in prs):
            continue
        used.update(prs)
        out.append(L)
    return out


def random_space(n, m, rng, cfg=None):
    """Genera un espacio lineal al azar. Devuelve (big_lines, info)."""
    cfg = cfg or {}
    Q = list(range(n))
    T = list(range(n, n + m))
    used = set()
    lines = []
    info = {}

    def prs(L):
        return list(combinations(sorted(L), 2))

    def free(L):
        return all(p not in used for p in prs(L))

    def add(L):
        L = frozenset(L)
        assert free(L)
        used.update(prs(L))
        lines.append(L)

    # recta grande de T (monocroma, tamaño 4 o 5)
    if m >= 6 and rng.random() < cfg.get('pTbig', 0.15):
        k = rng.choice([4, 5]) if m >= 8 else 4
        add(rng.sample(T, k))
        info['Tbig'] = k
    # recta grande de Q
    if n >= 4 and rng.random() < cfg.get('pQbig', 0.2):
        k = rng.choice([3, 4]) if n >= 6 else 3
        add(rng.sample(Q, k))
        info['Qbig'] = k
    # ternas en T
    base = None
    if m in KNOWN and rng.random() < cfg.get('pknown', 0.5):
        nm, tr = rng.choice(KNOWN[m])
        perm = T[:]
        rng.shuffle(perm)
        triples = [frozenset(perm[x] for x in L) for L in tr]
        triples = [L for L in triples if free(L)]
        if rng.random() < 0.5:
            keep = rng.randint(max(1, len(triples) // 2), len(triples))
            rng.shuffle(triples)
            triples = triples[:keep]
        base = nm
    else:
        pk = random_packing(m, rng, tries=rng.randint(5, 300))
        triples = [frozenset(T[x] for x in L) for L in pk]
        triples = [L for L in triples if free(L)]
    info['base'] = base or 'azar'
    rng.shuffle(triples)
    patt = cfg.get('patt', rng.choice([0.6, 0.85, 1.0]))
    for L in triples:
        if not free(L):
            continue
        if rng.random() < patt:
            cand = [q for q in Q if all((min(q, t), max(q, t)) not in used for t in L)]
            if cand:
                q = rng.choice(cand)
                add(L | {q})
                continue
        add(L)
    # rectas mixtas de 3 y 4 puntos en orden aleatorio
    tC = cfg.get('tC', rng.randint(1, max(1, n * m // 8)))
    tH = cfg.get('tH', rng.randint(0, n * m // 2))
    tV = cfg.get('tV', rng.randint(0, max(0, n * m // 6)))
    kinds = ['C'] * tC + ['H'] * tH + ['V'] * tV
    rng.shuffle(kinds)
    for kd in kinds:
        for _ in range(60):
            if kd == 'C':
                q1, q2 = rng.sample(Q, 2)
                t1, t2 = rng.sample(T, 2)
                L = {q1, q2, t1, t2}
            elif kd == 'H':
                q1, q2 = rng.sample(Q, 2)
                L = {q1, q2, rng.choice(T)}
            else:
                t1, t2 = rng.sample(T, 2)
                L = {rng.choice(Q), t1, t2}
            if free(L):
                add(L)
                break
    return lines, info


def z3_space(n, m, Ttri, Tbig=(), Qbig=(), targets=None, seed=0, timeout_ms=60000, forbid_frac=0.0, sym_break=True):
    """Realiza por SAT un espacio lineal con las ternas Ttri en T (cada una puede llevar un punto de Q),
    rectas fijas Tbig y Qbig, y conteos exactos targets = dict(V3, C, H, V).
    Los puntos de T se numeran n..n+m-1 en Ttri/Tbig; Q es 0..n-1."""
    import z3
    rng = random.Random(seed)
    Q = list(range(n))
    T = list(range(n, n + m))
    covT = set()
    for L in list(Ttri) + list(Tbig):
        for p in combinations(sorted(L), 2):
            assert p not in covT
            covT.add(p)
    covQ = set()
    for L in Qbig:
        for p in combinations(sorted(L), 2):
            assert p not in covQ
            covQ.add(p)
    fT = [p for p in combinations(T, 2) if p not in covT]
    fQ = [p for p in combinations(Q, 2) if p not in covQ]
    X = {}
    S = z3.Solver()
    S.set('timeout', timeout_ms)
    S.set('random_seed', seed)
    mixed = {(q, t): [] for q in Q for t in T}
    qp = {p: [] for p in fQ}
    tp = {p: [] for p in fT}
    tri = {i: [] for i in range(len(Ttri))}
    allv = {'V3': [], 'C': [], 'H': [], 'V': []}

    def mk(name, kind):
        v = z3.Bool(name)
        if forbid_frac and rng.random() < forbid_frac:
            S.add(z3.Not(v))
        allv[kind].append(v)
        return v

    for q in Q:
        for i, L in enumerate(Ttri):
            v = mk('x_%d_%d' % (q, i), 'V3')
            X[('x', q, i)] = v
            tri[i].append(v)
            for t in L:
                mixed[(q, t)].append(v)
    for pq in fQ:
        for pt in fT:
            v = mk('s_%d_%d_%d_%d' % (pq + pt), 'C')
            X[('s', pq, pt)] = v
            qp[pq].append(v)
            tp[pt].append(v)
            for q in pq:
                for t in pt:
                    mixed[(q, t)].append(v)
        for t in T:
            v = mk('h_%d_%d_%d' % (pq + (t,)), 'H')
            X[('h', pq, t)] = v
            qp[pq].append(v)
            for q in pq:
                mixed[(q, t)].append(v)
    for q in Q:
        for pt in fT:
            v = mk('v_%d_%d_%d' % ((q,) + pt), 'V')
            X[('v', q, pt)] = v
            tp[pt].append(v)
            for t in pt:
                mixed[(q, t)].append(v)
    for lst in list(mixed.values()) + list(qp.values()) + list(tp.values()) + list(tri.values()):
        if len(lst) > 1:
            S.add(z3.AtMost(*lst, 1))
    # cobertura exacta si los conteos saturan los pares mixtos
    tot = 0
    if targets and all(not isinstance(v, tuple) for v in targets.values()):
        tot = 3 * targets.get('V3', 0) + 4 * targets.get('C', 0) + 2 * targets.get('H', 0) + 2 * targets.get('V', 0)
        if tot == n * m:
            for lst in mixed.values():
                S.add(z3.PbEq([(v, 1) for v in lst], 1))
        elif tot == n * m - 1:
            S.add(z3.PbGe([(v, 1) for lst in mixed.values() for v in lst], tot))
    # ruptura de simetría en Q (sin rectas fijas en Q): ternas por punto no crecientes
    if not Qbig and Ttri and sym_break:
        cq = [z3.Sum([z3.If(X[('x', q, i)], 1, 0) for i in range(len(Ttri))]) for q in Q]
        for q in range(n - 1):
            S.add(cq[q] >= cq[q + 1])
    for kd, val in targets.items():
        if isinstance(val, tuple):
            lo, hi = val
            S.add(z3.PbGe([(v, 1) for v in allv[kd]], lo))
            S.add(z3.PbLe([(v, 1) for v in allv[kd]], hi))
        else:
            S.add(z3.PbEq([(v, 1) for v in allv[kd]], val))
    res = S.check()
    if res != z3.sat:
        return None, str(res)
    mdl = S.model()
    lines = []
    attached = set()
    for key, v in X.items():
        if not z3.is_true(mdl.eval(v)):
            continue
        if key[0] == 'x':
            lines.append(frozenset(Ttri[key[2]]) | {key[1]})
            attached.add(key[2])
        elif key[0] == 's':
            lines.append(frozenset(key[1] + key[2]))
        elif key[0] == 'h':
            lines.append(frozenset(key[1] + (key[2],)))
        else:
            lines.append(frozenset((key[1],) + key[2]))
    for i, L in enumerate(Ttri):
        if i not in attached:
            lines.append(frozenset(L))
    lines += [frozenset(L) for L in Tbig] + [frozenset(L) for L in Qbig]
    return lines, 'sat'
