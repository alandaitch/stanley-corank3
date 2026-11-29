# Los tres testigos donde falla (F5) (holgura_por_piso.py, semilla 77): ¿termina allí el D' bicolor OE?
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from bicolor import pila_bicolor
rng = random.Random(77); c0 = 0; out = open("f5_testigos.log", "w")
while c0 < 1500:
    q = rng.choice([5, 7, 7, 11, 11]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); X = rng.sample(resto, rng.randint(3, min(len(resto), 30)))
    pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
    w = {z: 2 for z in pts}; w.update({u: 1 for u in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    K = max(G.wl(L) for L in G.lines)
    C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
    if not C: continue
    c0 += 1
    if q == 11 and nu == 12 and len(C[0]) == 12 and (G.n, len(X)) in ((64, 26), (60, 24)):
        pisos, why = pila_bicolor(G, C[0], "OE")
        r = {"n": G.n, "K": K, "x": len(X), "OE": why if pisos is None else check_ideal(stack_ideal(pisos), target_h(G))[1]}
        print(json.dumps(r)); print(json.dumps(r), file=out)
