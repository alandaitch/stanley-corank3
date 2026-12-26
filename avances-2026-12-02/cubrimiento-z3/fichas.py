# Exploracion: pilas (P1) de mismo orden ("modelo de fichas") para N = L u R.
# R = puntos 0..k-1. rlines = rectas generadas por R. host[recta] = punto de L (o fantasma).
# Una pila (sigma, omega) es valida para TODO peso de L si para cada etapa s y cada prefijo P de omega:
#   0 <= D_s(P) <= w[sigma_{s+1}],  D_s(P) = sum_{t>s} w_t [h_s(t) en P] - sum_{t>s+1} w_t [h_{s+1}(t) en P].
import itertools, random, sys
import numpy as np

def gp_lines(k):
    return [frozenset(c) for c in itertools.combinations(range(k), 2)]

def line_of(rlines, p, q):
    for i, l in enumerate(rlines):
        if p in l and q in l:
            return i
    raise ValueError

def petersen_matchings(k=5):
    """Patrones de fusion para GP_k: conjuntos de pares de aristas disjuntas, sin repetir aristas."""
    E = list(itertools.combinations(range(k), 2))
    pe = [(i, j) for i in range(len(E)) for j in range(i + 1, len(E)) if not set(E[i]) & set(E[j])]
    res = []
    def rec(start, used, cur):
        res.append(tuple(cur))
        for idx in range(start, len(pe)):
            i, j = pe[idx]
            if i in used or j in used:
                continue
            rec(idx + 1, used | {i, j}, cur + [(i, j)])
    rec(0, frozenset(), [])
    return E, res

def hosts_from_groups(nlines, groups):
    """groups: lista de tuplas de indices de rectas fusionadas. Devuelve host[i] y cantidad de anfitriones."""
    host = [-1] * nlines
    h = 0
    for g in groups:
        for i in g:
            host[i] = h
        h += 1
    for i in range(nlines):
        if host[i] < 0:
            host[i] = h
            h += 1
    return host, h

_bits_cache = {}
def bits(n):
    if n not in _bits_cache:
        m = np.arange(1 << n)
        B = ((m[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)
        pc = B.sum(axis=1)
        levels = [np.nonzero(pc == l)[0] for l in range(n + 1)]
        _bits_cache[n] = (B, levels)
    return _bits_cache[n]

def good_chain(n, deltas, wins):
    """deltas: matriz (S x n) de incrementos por anfitrion; wins: vector S de ventanas.
    Devuelve un orden omega (lista de anfitriones) o None."""
    B, levels = bits(n)
    D = B @ deltas.T  # (2^n x S)
    good = ((D >= 0) & (D <= wins[None, :])).all(axis=1)
    reach = np.zeros(1 << n, dtype=bool)
    reach[0] = True
    for l in range(1, n + 1):
        ml = levels[l]
        r = np.zeros(len(ml), dtype=bool)
        for x in range(n):
            has = ((ml >> x) & 1) == 1
            r |= has & reach[ml ^ (1 << x)]
        reach[ml] = good[ml] & r
    full = (1 << n) - 1
    if not reach[full]:
        return None
    # reconstruir
    order = []
    cur = full
    while cur:
        for x in range(n):
            if (cur >> x) & 1 and reach[cur ^ (1 << x)]:
                order.append(x)
                cur ^= 1 << x
                break
    return order[::-1]

def solve_tokens(k, rlines, host, nh, w, sigmas=None):
    """Busca (sigma, omega) valido. w: pesos de R. Devuelve (sigma, omega) o None."""
    L = [[line_of(rlines, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
    if sigmas is None:
        sigmas = itertools.permutations(range(k))
    for sg in sigmas:
        deltas = np.zeros((k - 1, nh), dtype=np.int64)
        wins = np.zeros(k - 1, dtype=np.int64)
        for s in range(k - 1):
            wins[s] = w[sg[s + 1]]
            for t in range(s + 1, k):
                deltas[s, host[L[sg[s]][sg[t]]]] += w[sg[t]]
            for t in range(s + 2, k):
                deltas[s, host[L[sg[s + 1]][sg[t]]]] -= w[sg[t]]
        om = good_chain(nh, deltas, wins)
        if om is not None:
            return sg, om
    return None

def rand_weights(k, rng):
    mode = rng.randrange(6)
    if mode == 0:
        return [rng.randint(1, 5) for _ in range(k)]
    if mode == 1:
        return [rng.randint(1, 100) for _ in range(k)]
    if mode == 2:
        return [rng.choice([1, 2, 3, 5, 8, 13, 21, 34, 55, 89]) for _ in range(k)]
    if mode == 3:
        base = rng.randint(50, 100)
        return [base + rng.randint(-3, 3) for _ in range(k)]
    if mode == 4:
        return [rng.choice([1, 10, 100, 1000]) + rng.randint(0, 3) for _ in range(k)]
    return [2 ** rng.randint(0, 6) + rng.randint(0, 1) for _ in range(k)]

def canon_pattern(E, pat, k):
    best = None
    for perm in itertools.permutations(range(k)):
        img = []
        for (i, j) in pat:
            a = tuple(sorted((perm[E[i][0]], perm[E[i][1]])))
            b = tuple(sorted((perm[E[j][0]], perm[E[j][1]])))
            img.append(tuple(sorted((a, b))))
        img = tuple(sorted(img))
        if best is None or img < best:
            best = img
    return best

if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    nsamp = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = random.Random(12345)
    E, pats = petersen_matchings(k)
    classes = {}
    for p in pats:
        c = canon_pattern(E, p, k)
        classes.setdefault(c, []).append(p)
    print("k", k, "patrones", len(pats), "clases", len(classes))
    rl = gp_lines(k)
    tot_fail = 0
    for c in sorted(classes, key=lambda z: (len(z), z)):
        idx = {e: i for i, e in enumerate(E)}
        groups = [(idx[a], idx[b]) for (a, b) in c]
        host, nh = hosts_from_groups(len(rl), groups)
        fails = []
        for it in range(nsamp):
            w = rand_weights(k, rng)
            if solve_tokens(k, rl, host, nh, w) is None:
                fails.append(w)
        tot_fail += len(fails)
        print(len(c), "fusiones", c, "tam_clase", len(classes[c]), "fallas", len(fails), "/", nsamp, fails[:3])
        sys.stdout.flush()
    print("total fallas", tot_fail)
