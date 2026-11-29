# Geometrías nuevas al azar con pesos 1 y 2 (cualquier b'). Subconjuntos de PG(2,q), q en {3,5,7,11}.
# Métodos: D' fino si b' >= 0; después los de control_final.py. Cada pila se verifica contra h de la geometría.
# Uso: control_azar2.py semilla cantidad nmax pdoble
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import pg_lines, geo_pg_subset, check_ideal, stack_ideal, target_h
from perfiles import bprima
from marriba import sigma
from control_final import resolver
from control_todo import pila_fina
from collections import Counter
seed, N, nmax, pd = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
rng = random.Random(seed); st = Counter(); vistos = set(); pend = []; c = 0
while c < N:
    q = rng.choice([3, 5, 5, 7, 7, 11]); P, lines = pg_lines(q)
    m = rng.randint(8, min(len(P), int(sys.argv[5]) if len(sys.argv) > 5 else 20)); sub = rng.sample(range(len(P)), m)
    try: G = geo_pg_subset(q, sub)
    except AssertionError: continue
    w = {p: (2 if rng.random() < pd else 1) for p in sub}; G = G.reweight(w)
    ws = sorted((G.wl(L) for L in G.lines), reverse=True); n, K = G.n, ws[0]; sec = [x for x in ws[1:] if x >= 3]
    if n > nmax or (n, K, tuple(sec)) in vistos: continue
    vistos.add((n, K, tuple(sec))); c += 1
    bp = bprima(n, K, sec); clase = "b'<0" if bp < 0 else "b'>=0"
    st[clase] += 1; h = target_h(G)
    pisos = pila_fina(n, K, sec) if bp >= 0 else None
    if pisos is not None and check_ideal(stack_ideal(pisos), h)[0]:
        st[clase + ": fina"] += 1; continue
    try: metodo, pisos = resolver(n, K, sec, G)
    except Exception as e: metodo, pisos = None, None
    if pisos is not None and not check_ideal(stack_ideal(pisos), h)[0]: metodo = None
    st["%s: %s" % (clase, metodo or "falla")] += 1
    if metodo is None: pend.append({"q": q, "puntos": sorted(sub), "dobles": sorted(p for p in sub if w[p] == 2), "n": n, "K": K, "bp": bp})
print(json.dumps(st, sort_keys=True)); out = open("control_azar2_%d.log" % seed, "w"); print(json.dumps(st, sort_keys=True), file=out)
for p in pend: print("pendiente", json.dumps(p), file=out)
print(len(pend), "pendientes")
