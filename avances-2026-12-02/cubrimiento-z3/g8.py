# Igual que g6.py, con busqueda por niveles sobre los conjuntos buenos alcanzables (sirve para k = 7).
import itertools, sys, time, json
import numpy as np
from fichas import line_of, hosts_from_groups
from fichas2 import rlines_from_triples

def solve_bfs(k, rl, host, nh, sg, Lidx):
    S = k - 1
    delta = np.zeros((nh, S, k), dtype=np.int16)
    for s in range(S):
        for t in range(s + 1, k):
            delta[host[Lidx[sg[s]][sg[t]]], s, t] += 1
        for t in range(s + 2, k):
            delta[host[Lidx[sg[s + 1]][sg[t]]], s, t] -= 1
    unit = np.zeros((S, k), dtype=np.int16)
    for s in range(S): unit[s, s + 1] = 1
    masks = np.array([0], dtype=np.int64)
    C = np.zeros((1, S, k), dtype=np.int16)
    parents = []
    for level in range(nh):
        nm = []; nc = []; npar = []; nx = []
        for x in range(nh):
            sel = np.nonzero((masks >> x) & 1 == 0)[0]
            if len(sel) == 0: continue
            c2 = C[sel] + delta[x][None, :, :]
            ok = (c2[:, :, 0] == 0).all(axis=1)
            pre = np.cumsum(c2[:, :, 1:], axis=2)
            ok &= (pre >= 0).all(axis=(1, 2))
            up = unit[None, :, :] - c2
            pre2 = np.cumsum(up[:, :, 1:], axis=2)
            ok &= (pre2 >= 0).all(axis=(1, 2))
            if level == nh - 1:
                ok[:] = True   # el conjunto total siempre da D = a(r_{s+1})
            idx = sel[ok]
            if len(idx) == 0: continue
            nm.append(masks[idx] | (1 << x)); nc.append(c2[ok]); npar.append(idx); nx.append(np.full(len(idx), x))
        if not nm: return None
        nm = np.concatenate(nm); nc = np.concatenate(nc); npar = np.concatenate(npar); nx = np.concatenate(nx)
        um, first = np.unique(nm, return_index=True)
        parents.append((npar[first], nx[first]))
        masks = um; C = nc[first]
    # reconstruir
    order = []; i = 0
    for level in range(nh - 1, -1, -1):
        par, xs = parents[level]
        order.append(int(xs[i])); i = int(par[i])
    return order[::-1]

def main(k, maxf, only_sizes=(2, 3)):
    rl = rlines_from_triples(k, [])
    n = len(rl)
    idx = {l: i for i, l in enumerate(rl)}
    Lidx = [[line_of(rl, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
    groups = []
    for size in only_sizes:
        for c in itertools.combinations(range(n), size):
            if all(not (rl[a] & rl[b]) for a, b in itertools.combinations(c, 2)):
                groups.append(c)
    pats = [()]
    for g in groups: pats.append((g,))
    if maxf >= 2:
        for g1, g2 in itertools.combinations(groups, 2):
            if not set(g1) & set(g2): pats.append((g1, g2))
    perms = list(itertools.permutations(range(k)))
    linemap = [[idx[frozenset(pm[x] for x in rl[i])] for i in range(n)] for pm in perms]
    def act(j, pat):
        lm = linemap[j]
        return tuple(sorted(tuple(sorted(lm[i] for i in g)) for g in pat))
    # clases: orbitas por busqueda en anchura sobre el conjunto de patrones
    left = set(tuple(sorted(tuple(sorted(g)) for g in p)) for p in pats)
    classes = []
    while left:
        p = min(left)
        orb = set(act(j, p) for j in range(len(perms)))
        left -= orb
        classes.append((p, len(orb)))
    print("k", k, "patrones etiquetados", len(pats), "clases", len(classes)); sys.stdout.flush()
    t0 = time.time(); total_bad = 0; cert = {}
    for c, orbsize in sorted(classes, key=lambda z: (len(z[0]), z[0])):
        pat = list(c)
        host, nh = hosts_from_groups(n, pat)
        stab = [perms[j] for j in range(len(perms)) if act(j, c) == c]
        seen = set(); reps = []
        for o in perms:
            if o in seen: continue
            reps.append(o)
            for g in stab: seen.add(tuple(g[x] for x in o))
        bad = 0; rows = []
        for o in reps:
            ok = False
            for f in o[::-1]:
                sg = tuple([f] + [p for p in o if p != f])
                om = solve_bfs(k, rl, host, nh, sg, Lidx)
                if om is not None:
                    ok = True; rows.append([list(sg), om]); break
            if not ok: bad += 1
        total_bad += bad
        desc = [[tuple(sorted(rl[i])) for i in g] for g in pat]
        print(len(pat), "fusiones", desc, "anfitriones", nh, "estab", len(stab), "camaras", len(reps), "sin solucion", bad, "seg %.0f" % (time.time() - t0)); sys.stdout.flush()
        cert[json.dumps(desc)] = {"anfitrion": host, "filas": rows, "sin": bad}
        json.dump({"k": k, "rectas": [sorted(l) for l in rl], "clases": cert}, open("tabla_gp%d_f%d.json" % (k, maxf), "w"))
    print("TOTAL camaras sin solucion simbolica:", total_bad)

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 2, only_sizes=tuple(int(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (2, 3))
