# Control de la variante V1 (cadenas con arena) con unidades en L0.
# Modos: catalogo mmax | azar semilla N | nomax semilla N | planos
import sys, json, pickle, random
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict
from perfiles import lineas
from v1 import pila_v1, mejor_v1
from collections import Counter
st = Counter(); fallas = []
modo = sys.argv[1]
def probar(G, C, etiqueta):
    st["instancias"] += 1; res = None
    for L0 in C:
        pisos, e = mejor_v1(G, L0)
        if pisos is not None: res = e; break
    if res is not None: st["ok extra=%d" % res] += 1
    else:
        st["falla"] += 1
        if len(fallas) < 25: fallas.append((etiqueta, e))
if modo == "catalogo":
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
                if C: probar(G, C, (m, gi, bits))
    nombre = "control_v1_catalogo%s.log" % sys.argv[2]
elif modo == "planos":
    for q in [2, 3, 5, 7]:
        P, lines = pg_lines(q); L0 = lines[0]
        for u0 in sorted(set([1, 2, 3, (q + 1) // 2, q, q + 1])):
            w = {p: 2 for p in range(len(P))}; w.update({p: 1 for p in L0[:u0]})
            G = Geo(range(len(P)), lines, w); probar(G, [frozenset(L0)], ("PG", q, u0))
            print("PG(2,%d) u0=%d" % (q, u0), dict(st)); 
    nombre = "control_v1_planos.log"
else:
    seed, N = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); c0 = 0
    while c0 < N:
        q = rng.choice([3, 5, 7, 7, 11]); P, lines = pg_lines(q)
        L0 = lines[rng.randrange(len(lines))]
        resto = [i for i in range(len(P)) if i not in L0]
        a = rng.sample(L0, rng.randint(2, len(L0) if modo == "azar" else 4))
        X = rng.sample(resto, rng.randint(2, min(len(resto), 24)))
        pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
        w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
        try: G = Geo(pts, restrict(pts, lines), w)
        except AssertionError: continue
        K = max(G.wl(L) for L in G.lines)
        L0g = [L for L in G.lines if set(a) <= L][0]
        if modo == "azar":
            C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
            if not C: continue
            C = C[:1]
        else:
            if G.wl(L0g) == K: continue
            C = [L0g]
        c0 += 1; probar(G, C, (q, len(X), len(C[0]) - nu, nu))
    nombre = "control_v1_%s_%d.log" % (modo, seed)
print(json.dumps(st)); out = open(nombre, "w"); print(json.dumps(st), file=out)
for f in fallas: print("falla", f); print("falla", f, file=out)
