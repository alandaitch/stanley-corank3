# Control del criterio G0-B en el catálogo y en arcos más rectas largas sin unidades.
import sys, json, pickle, random, itertools
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from g0b import hipotesis, pila_G0B
from f6 import hipotesis_F6, sin_insercion
from perfiles import lineas
from collections import Counter
st = Counter()
def uno(G, tag):
    L0 = hipotesis(G)
    if L0 is None: return
    st[tag + " hipotesis"] += 1
    fl, why = pila_G0B(G, L0)
    if fl is None: st[tag + " criterio falla: " + why] += 1; return
    ok = check_ideal(stack_ideal(fl), target_h(G))[0]
    st[tag + " ideal ok"] += ok; st[tag + " ideal MAL"] += not ok
    f6 = hipotesis_F6(G) is not None
    st[tag + " fuera de F6"] += not f6
    st[tag + " fuera de F6 y de Teorema I"] += (not f6) and sin_insercion(G)
if sys.argv[1] == "catalogo":
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(5, 10):
        for trip in cat[m]:
            L = lineas(m, trip)
            if any(len(x) == m for x in L): continue
            for bits in range(1 << m):
                w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
                uno(Geo(range(m), [set(x) for x in L], w), "cat")
else:
    rng = random.Random(int(sys.argv[2]))
    for it in range(int(sys.argv[3])):
        q = rng.choice([5, 7]); P, lines = pg_lines(q)
        inf = [i for i, p in enumerate(P) if p[0] == 0]; af = [i for i, p in enumerate(P) if p[0] == 1]
        X = rng.sample(af, rng.randint(5, min(len(af), 14)))
        dirs = rng.sample(inf, rng.randint(3, len(inf)))
        nu = rng.randint(1, len(dirs) - 2)
        pts = X + dirs; w = {p: 2 for p in pts}
        for d in dirs[:nu]: w[d] = 1
        try: G = Geo(pts, restrict(pts, lines), w)
        except AssertionError: continue
        uno(G, "azar")
print(json.dumps(st, indent=0))
