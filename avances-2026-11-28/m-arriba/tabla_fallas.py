# Tabla de éxitos y fallas del Algoritmo H (variante A) por u0 y a0. L0 de masa máxima.
# Catálogo de 4 a 9 puntos y una muestra al azar.
import sys, json, pickle, random
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict
from perfiles import lineas
from haz import pila_haz, verificar
from collections import Counter
def clase(u0, a0): return "u0=%s, a0=%s" % (u0 if u0 <= 3 else ">=4", a0 if a0 <= 1 else ">=2")
cat = pickle.load(open("../../catalog3_9.pkl", "rb")); tc = Counter()
for m in range(4, 10):
    for trip in cat[m]:
        Ls = lineas(m, trip)
        if any(len(x) == m for x in Ls): continue
        for bits in range(1 << m):
            w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
            G = Geo(range(m), [set(x) for x in Ls], w)
            K = max(G.wl(L) for L in G.lines); U = set(p for p in G.pts if w[p] == 1)
            C = [L for L in G.lines if G.wl(L) == K and U <= L]
            if not C: continue
            ok = False
            for L0 in C:
                pisos, why = pila_haz(G, L0)
                if pisos is not None and verificar(G, pisos)[0]: ok = True; break
            tc[(clase(len(U), min(len(L) for L in C) - len(U)), ok)] += 1
rng = random.Random(7); ta = Counter(); c0 = 0
while c0 < 1500:
    q = rng.choice([3, 5, 7, 7, 11]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); X = rng.sample(resto, rng.randint(2, min(len(resto), 22)))
    pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
    w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    K = max(G.wl(L) for L in G.lines)
    C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
    if not C: continue
    c0 += 1
    pisos, why = pila_haz(G, C[0])
    ok = pisos is not None and verificar(G, pisos)[0]
    ta[(clase(nu, len(C[0]) - nu), ok)] += 1
out = open("tabla_fallas.log", "w")
for nombre, t in (("catalogo", tc), ("azar", ta)):
    for k in sorted(set(c for c, _ in t)):
        r = {"muestra": nombre, "clase": k, "ok": t[(k, True)], "falla": t[(k, False)]}
        print(json.dumps(r)); print(json.dumps(r), file=out)
