# Control del Teorema 10.7 (criterio G0-C) frente al Teorema 9.1.
import sys, json, pickle, random
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from g0c import hipotesis_c, pila_c
from g0b import hipotesis
from f6 import hipotesis_F6, sin_insercion
from perfiles import lineas
from collections import Counter
st = Counter()
def uno(G, tag):
    L0 = hipotesis_c(G)
    if L0 is None: return
    st[tag + " hipotesis 10.7"] += 1
    fl, why = pila_c(G, L0)
    if fl is None: st[tag + " criterio falla: " + why] += 1; return
    ok = check_ideal(stack_ideal(fl), target_h(G))[0]
    st[tag + " ideal ok"] += ok; st[tag + " ideal MAL"] += not ok
    nuevo = hipotesis(G) is None
    st[tag + " fuera de 9.1"] += nuevo
    st[tag + " fuera de 9.1, F6 y Teorema I"] += nuevo and hipotesis_F6(G) is None and sin_insercion(G)
if sys.argv[1] in ("catalogo", "catalogo10"):
    cat = pickle.load(open("../../catalog3_9.pkl" if sys.argv[1] == "catalogo" else "../../catalog3_10.pkl", "rb"))
    for m in (range(5, 10) if sys.argv[1] == "catalogo" else [10]):
        for trip in cat[m]:
            L = lineas(m, trip)
            if any(len(y) == m for y in L): continue
            for bits in range(1 << m):
                uno(Geo(range(m), [set(y) for y in L], {p: 1 + ((bits >> p) & 1) for p in range(m)}), "cat")
else:
    rng = random.Random(int(sys.argv[2]))
    for it in range(int(sys.argv[3])):
        q = rng.choice([5, 7]); P, lines = pg_lines(q)
        inf = [i for i, p in enumerate(P) if p[0] == 0]; af = [i for i, p in enumerate(P) if p[0] == 1]
        X = rng.sample(af, rng.randint(5, min(len(af), 16)))
        dirs = rng.sample(inf, rng.randint(3, len(inf))); nu = rng.randint(1, len(dirs) - 1)
        pts = X + dirs; w = {p: 2 for p in pts}
        for d in dirs[:nu]: w[d] = 1
        try: uno(Geo(pts, restrict(pts, lines), w), "azar")
        except AssertionError: pass
print(json.dumps(st, indent=0))
