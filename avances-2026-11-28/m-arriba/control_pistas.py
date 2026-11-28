# Control de pistas.py: catálogo hasta 9 puntos y azar. Cada pila se verifica contra h.
import sys, json, pickle, random
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict
from perfiles import lineas
from pistas import pila_mejor
from collections import Counter
st = Counter(); fallas = []
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(4, int(sys.argv[2]) + 1):
        for gi, trip in enumerate(cat[m]):
            Ls = lineas(m, trip)
            if any(len(x) == m for x in Ls): continue
            for bits in range(1 << m):
                w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
                G = Geo(range(m), [set(x) for x in Ls], w)
                K = max(G.wl(L) for L in G.lines); U = set(p for p in G.pts if w[p] == 1)
                C = [L for L in G.lines if G.wl(L) == K and U <= L]
                if not C: continue
                st["instancias"] += 1; res = None
                for L0 in C:
                    pisos, v = pila_mejor(G, L0)
                    if pisos is not None: res = v; break
                if res: st["ok " + res] += 1
                else:
                    st["falla"] += 1
                    if len(fallas) < 30: fallas.append((m, gi, bits, v))
else:
    seed, N = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); c0 = 0
    while c0 < N:
        q = rng.choice([3, 5, 7, 7, 11]); P, lines = pg_lines(q)
        L0 = lines[rng.randrange(len(lines))]
        resto = [i for i in range(len(P)) if i not in L0]
        a = rng.sample(L0, rng.randint(2, len(L0))); X = rng.sample(resto, rng.randint(2, min(len(resto), 24)))
        pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
        w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
        try: G = Geo(pts, restrict(pts, lines), w)
        except AssertionError: continue
        K = max(G.wl(L) for L in G.lines)
        C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
        if not C: continue
        c0 += 1; st["instancias"] += 1
        pisos, v = pila_mejor(G, C[0])
        if pisos is not None: st["ok " + v] += 1
        else:
            st["falla"] += 1
            if len(fallas) < 12: fallas.append((q, len(X), len(C[0]) - nu, nu, v))
print(json.dumps(st))
for f in fallas: print("falla", f)
