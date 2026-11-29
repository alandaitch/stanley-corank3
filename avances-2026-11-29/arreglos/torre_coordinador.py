# Torres de transversales (C7): experimento de la IA coordinadora.
# Dada una matroide N de rango 3 con pesos, una recta final L y un orden de borrado de los demas puntos,
# arma un arreglo: haz de L en la base y, por cada centro (del ultimo al primero), una recta transversal
# cuyas masas de cruce son las masas de las rectas de N_s por ese centro. No pide anidamiento ni fidelidad.
# Al final verifica: Hilbert de Gamma_A = h del dual de (N, a), por conteo de bases.
import random, itertools, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, 'control_coordinador.py')).read().split("random.seed")[0])
_t = open(os.path.join(_d, 'control_coordinador2.py')).read()
exec(_t[_t.index("def general_check"):_t.index("random.seed(int")])

def pg_points(q):
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q): pts.append((0, 1, b))
    pts.append((0, 0, 1))
    return pts

def blocks_of(points, q):
    lines = {}
    for i, j in itertools.combinations(range(len(points)), 2):
        P, Q = points[i], points[j]
        n = ((P[1]*Q[2]-P[2]*Q[1]) % q, (P[2]*Q[0]-P[0]*Q[2]) % q, (P[0]*Q[1]-P[1]*Q[0]) % q)
        k = next(x for x in n if x); inv = pow(k, -1, q); n = tuple((x*inv) % q for x in n)
        lines.setdefault(n, set()).update([i, j])
    return [frozenset(s) for s in lines.values()]

def cross_masses(c, apex, w):
    g = {}
    for a, ww in zip(apex, w):
        v = inter(c, a); g[v] = g.get(v, 0) + ww
    return sorted(g.values())

def torre(m, blocks, w, L, order, G, rng):
    line_of = {}
    for B in blocks:
        for x, y in itertools.combinations(sorted(B), 2): line_of[(x, y)] = B
    Lp = sorted(L)
    apex = [(3*i - 3*len(Lp)//2, 0, 0) for i in range(len(Lp))]      # haz: misma altura
    idx = list(Lp); wt = [w[p] for p in Lp]
    cand = [(x, y, 0) for x in range(-G, G+1) for y in range(-G, G+1)]
    for p in reversed(order):
        present = idx
        classes = {}
        for q in present:
            B = line_of[(min(p, q), max(p, q))]
            classes[B] = classes.get(B, 0) + w[q]
        target = sorted(classes.values())
        ok = [c for c in cand if all(gp(c, a) for a in apex) and cross_masses(c, apex, wt) == target]
        if not ok: return None
        c = rng.choice(ok)
        apex.append(c); idx.append(p); wt.append(w[p])
    return apex, wt

rng = random.Random(int(sys.argv[1])); q = int(sys.argv[2]); G = int(sys.argv[3])
allpts = pg_points(q)
st = {"instancias": 0, "con_torre": 0, "verificadas": 0, "falla_hilbert": 0, "ordenes_probados": 0, "ordenes_con_torre": 0}
for trial in range(int(sys.argv[4])):
    m = rng.randint(5, min(8, len(allpts)))
    pts = rng.sample(allpts, m)
    blocks = blocks_of(pts, q)
    if any(len(B) == m for B in blocks): continue
    w = [rng.randint(1, 2) for _ in range(m)]
    if sum(w) > 11: continue
    st["instancias"] += 1
    found = None
    for attempt in range(int(sys.argv[5]) if len(sys.argv) > 5 else 12):
        L = rng.choice(blocks); order = [p for p in range(m) if p not in L]; rng.shuffle(order)
        st["ordenes_probados"] += 1
        r = torre(m, blocks, w, L, order, G, rng)
        if r is not None:
            st["ordenes_con_torre"] += 1
            if found is None: found = r
    if found is None:
        print("SIN TORRE", sorted(map(sorted, [B for B in blocks if len(B) >= 3])), w); continue
    st["con_torre"] += 1
    apex, wt = found
    res = general_check(apex, wt)
    # h de N: reordenar pesos segun el orden de los puntos originales no hace falta: h depende de (N, w)
    h = hvec_from_N(m, blocks, w)
    if res is not None and res[0] == h and res[1]: st["verificadas"] += 1
    else:
        st["falla_hilbert"] += 1
        if st["falla_hilbert"] <= 3: print("FALLA HILBERT", res, h)
print(st)
