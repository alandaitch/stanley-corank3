# Solucion simbolica: (sigma, omega) valido para TODO peso con w[sigma_2] >= ... >= w[sigma_k] >= 0 (w[sigma_1] libre).
# Una forma sum c_t w_{sigma_t} (t>=2) es >= 0 en esa camara sii todas sus sumas prefijas (t=2..j) son >= 0.
import itertools
from fichas import gp_lines, line_of, hosts_from_groups
from fichas2 import rlines_from_triples, merge_patterns

def coef_tables(k, rlines, host, nh, sg):
    L = [[line_of(rlines, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
    # delta[s][x] = vector de coeficientes (indices sigma 0..k-1) del incremento de D_s al agregar el anfitrion x
    delta = [[[0] * k for _ in range(nh)] for _ in range(k - 1)]
    for s in range(k - 1):
        for t in range(s + 1, k):
            delta[s][host[L[sg[s]][sg[t]]]][t] += 1
        for t in range(s + 2, k):
            delta[s][host[L[sg[s + 1]][sg[t]]]][t] -= 1
    return delta

def nonneg_on_chamber(c):
    """c: coeficientes por indice sigma (0-based); camara: w_1 >= w_2 >= ... >= w_{k-1} >= 0 (indice 0 libre: c[0] debe ser 0)."""
    if c[0] != 0:
        return False
    s = 0
    for t in range(1, len(c)):
        s += c[t]
        if s < 0:
            return False
    return True

def solve_symbolic(k, rlines, host, nh, sg, all_solutions=False):
    delta = coef_tables(k, rlines, host, nh, sg)
    full = (1 << nh) - 1
    good = [False] * (1 << nh)
    for P in range(1 << nh):
        ok = True
        for s in range(k - 1):
            c = [0] * k
            for x in range(nh):
                if P >> x & 1:
                    for t in range(k):
                        c[t] += delta[s][x][t]
            up = [-v for v in c]
            up[s + 1] += 1
            if not (nonneg_on_chamber(c) and nonneg_on_chamber(up)):
                ok = False
                break
        good[P] = ok
    reach = [False] * (1 << nh)
    reach[0] = True
    for P in range(1, 1 << nh):
        if good[P]:
            for x in range(nh):
                if P >> x & 1 and reach[P ^ (1 << x)]:
                    reach[P] = True
                    break
    if not reach[full]:
        return None
    order = []
    cur = full
    while cur:
        for x in range(nh):
            if cur >> x & 1 and reach[cur ^ (1 << x)]:
                order.append(x)
                cur ^= 1 << x
                break
    return order[::-1]

def host_names(rlines, host, nh):
    names = []
    for h in range(nh):
        ls = ["".join(str(p) for p in sorted(rlines[i])) for i in range(len(rlines)) if host[i] == h]
        names.append("=".join(ls))
    return names

def tabla(k, rlines, pat, verbose=False):
    """Para el patron etiquetado pat: para cada orden estricto de pesos, que f dan solucion simbolica."""
    host, nh = hosts_from_groups(len(rlines), pat)
    res = {}
    cache = {}
    for perm in itertools.permutations(range(k)):  # perm = puntos de mas pesado a mas liviano
        fs = []
        for f in range(k):
            sg = tuple([f] + [p for p in perm if p != f])
            if sg not in cache:
                cache[sg] = solve_symbolic(k, rlines, host, nh, sg)
            if cache[sg] is not None:
                fs.append(f)
        res[perm] = fs
    return res, cache, host, nh

if __name__ == "__main__":
    import sys
    # Cuadrangulo
    for k, big, title in [(4, [], "GP4"), (5, [], "GP5")]:
        rl = rlines_from_triples(k, big)
        pats = merge_patterns(rl)
        # clases bajo S_k
        def canon(pat):
            best = None
            for pm in itertools.permutations(range(k)):
                img = tuple(sorted(tuple(sorted(tuple(sorted(pm[x] for x in rl[i])) for i in g)) for g in pat))
                if best is None or img < best: best = img
            return best
        classes = {}
        for p in pats:
            classes.setdefault(canon(p), p)
        print("==", title, "clases", len(classes))
        for c in sorted(classes, key=lambda z: (len(z), z)):
            pat = classes[c]
            res, cache, host, nh = tabla(k, rl, pat)
            sin = [perm for perm in res if not res[perm]]
            print(len(pat), "fusiones", c, "| ordenes sin solucion simbolica:", len(sin), "/", len(res))
            sys.stdout.flush()
