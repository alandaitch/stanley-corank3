# Genera la tabla final (filas en indices de sigma) y verifica la cobertura con las reglas de eleccion de f.
import itertools, json, random
from fichas import hosts_from_groups
from fichas2 import rlines_from_triples, merge_patterns
from simb_np import solve_symbolic_np

def parse(s):
    """'13=24 ; 14=23' -> lista de fusiones, cada una lista de pares (1-based)."""
    if not s.strip(): return []
    return [[tuple(int(ch) for ch in e) for e in g.strip().split("=")] for g in s.split(";")]

def row_for(k, fus):
    rl = rlines_from_triples(k, [])
    idx = {l: i for i, l in enumerate(rl)}
    pat = [tuple(sorted(idx[frozenset((a - 1, b - 1))] for (a, b) in g)) for g in parse(fus)]
    host, nh = hosts_from_groups(len(rl), pat)
    om = solve_symbolic_np(k, rl, host, nh, tuple(range(k)))
    assert om is not None, fus
    names = []
    for h in om:
        ls = ["".join(str(x + 1) for x in sorted(rl[i])) for i in range(len(rl)) if host[i] == h]
        names.append("=".join(ls))
    return names

G4 = ["", "12=34", "13=24 ; 14=23"]
G5_1 = ["23=45", "24=35", "25=34"]
G5_A = ["13=45 ; 14=35", "13=45 ; 15=34", "14=35 ; 15=34",      # e = 2
        "12=45 ; 14=25", "12=45 ; 15=24", "14=25 ; 15=24",      # e = 3
        "12=35 ; 15=23", "13=25 ; 15=23",                        # e = 4
        "13=24 ; 14=23"]                                         # e = 5
# clase B con 1 = centro: P = {E1 n1 | 1 n2}, Q = {n1 1 | n2 E2}
G5_B = []
seen = set()
for (E1, n1, n2, E2) in itertools.permutations([2, 3, 4, 5]):
    P = frozenset((tuple(sorted((E1, n1))), tuple(sorted((1, n2)))))
    Q = frozenset((tuple(sorted((n1, 1))), tuple(sorted((n2, E2)))))
    key = frozenset((P, Q))
    if key in seen: continue
    seen.add(key)
    s = " ; ".join(sorted("=".join("".join(map(str, e)) for e in sorted(g)) for g in (P, Q)))
    G5_B.append(s)
tabla = {"G4": {f: row_for(4, f) for f in G4},
         "G5": {f: row_for(5, f) for f in [""] + G5_1 + G5_A + G5_B}}
print("filas G4:", len(tabla["G4"]), "filas G5:", len(tabla["G5"]))
json.dump(tabla, open("tablas_fichas.json", "w"), indent=1)

# ---------- cobertura con las reglas ----------
def norm(k, sg, merges):
    pos = {p: i + 1 for i, p in enumerate(sg)}
    gs = []
    for g in merges:
        gs.append("=".join(sorted("".join(map(str, sorted((pos[a], pos[b])))) for (a, b) in g)))
    return " ; ".join(sorted(gs))

def elegir_f(k, merges, orden):
    """orden: puntos de mas pesado a mas liviano. Devuelve f segun las reglas del texto."""
    rank = {p: i for i, p in enumerate(orden)}
    if not merges:
        return orden[0]
    pts = set(x for g in merges for e in g for x in e)
    if k == 4:
        allm = [frozenset((frozenset((0, 1)), frozenset((2, 3)))), frozenset((frozenset((0, 2)), frozenset((1, 3)))), frozenset((frozenset((0, 3)), frozenset((1, 2))))]
        mm = [frozenset(frozenset(e) for e in g) for g in merges]
        h = orden[0]
        if len(merges) == 1:
            M = mm[0]
        else:
            M = [m for m in allm if m not in mm][0]
        return [list(e - {h})[0] for e in M if h in e][0]
    if len(merges) == 1:
        return [p for p in range(k) if p not in pts][0]
    if len(pts) == 4:  # clase A
        e = [p for p in range(k) if p not in pts][0]
        Q = sorted(pts, key=lambda p: rank[p])
        qs = sorted(pts)
        a, b, c, d = qs
        allm = [frozenset((frozenset((a, b)), frozenset((c, d)))), frozenset((frozenset((a, c)), frozenset((b, d)))), frozenset((frozenset((a, d)), frozenset((b, c))))]
        mm = [frozenset(frozenset(x) for x in g) for g in merges]
        M0 = [m for m in allm if m not in mm][0]
        partner = lambda x: [list(pr - {x})[0] for pr in M0 if x in pr][0]
        rho = rank[e] + 1
        if rho <= 3:
            return Q[0]
        if rho == 4:
            qmin = Q[-1]
            return [q for q in Q[:3] if q != partner(qmin)][0]
        return partner(Q[0])
    # clase B: centro = punto con dos rectas fusionadas cuyos otros extremos tambien tienen dos rectas fusionadas
    deg = {p: 0 for p in range(k)}
    nb = {p: [] for p in range(k)}
    for g in merges:
        for (x, y) in g:
            deg[x] += 1; deg[y] += 1; nb[x].append(y); nb[y].append(x)
    return [p for p in range(k) if deg[p] == 2 and all(deg[q] == 2 for q in nb[p])][0]

rng = random.Random(1)
for k, key in ((4, "G4"), (5, "G5")):
    rl = rlines_from_triples(k, [])
    tot = 0
    for pat in merge_patterns(rl):
        if len(pat) > 2: continue
        merges = [[tuple(sorted(rl[i])) for i in g] for g in pat]
        for orden in itertools.permutations(range(k)):
            f = elegir_f(k, merges, list(orden))
            sg = [f] + [p for p in orden if p != f]
            s = norm(k, sg, merges)
            assert s in tabla[key], (k, merges, orden, f, s)
            tot += 1
    print(key, "cobertura: patrones x ordenes verificados:", tot)
