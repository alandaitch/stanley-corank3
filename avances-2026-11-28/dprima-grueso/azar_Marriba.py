# Regla M invertida (finos abajo, gruesos arriba) en geometrías al azar más grandes.
# Primero el modelo de filas (rápido). Si falla, el MILP con tiempo acotado.
# Cada pila hallada se verifica contra h calculado desde la geometría.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import pg_lines, geo_pg_subset, check_ideal, stack_ideal, target_h
from pilas_milp import solve_stack
from perfiles import bprima, sigma
from filas import resolver, columnas, pisos
seed, N, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed); out = open("azar_Marriba_%d.log" % seed, "w"); c = 0; vistos = set()
while c < N:
    q = rng.choice([3, 5, 5, 7]); P, lines = pg_lines(q)
    m = rng.randint(9, min(len(P), 16)); sub = rng.sample(range(len(P)), m)
    try: G = geo_pg_subset(q, sub)
    except AssertionError: continue
    w = {p: rng.choice([1, 2, 2]) for p in sub}; G = G.reweight(w)
    ws = sorted((G.wl(L) for L in G.lines), reverse=True); n, K = G.n, ws[0]
    sec = [x for x in ws[1:] if x >= 3]
    if n > nmax or bprima(n, K, sec) >= 0: continue
    key = (n, K, tuple(sec))
    if key in vistos: continue
    vistos.add(key); H = n - K; sg = sigma(n, K, sec)
    g = H//2 if (H % 2 == 1 or sg == 0) else H//2 - 1
    p = [1]*(H - 2*g) + [2]*g
    h = target_h(G)
    niv, why = resolver(n, K, sec, p, tl=30); modo = "filas"
    if niv is not None:
        fl = pisos(p, columnas(niv))
    else:
        ft = {}; z = 0
        for t in p: ft[z] = t - 1; z += t
        for x in range(H): ft.setdefault(x, 0)
        fl, why = solve_stack(n, K, sec, thick=True, time_limit=240, fixed_tau=ft); modo = "milp"
    r = why if fl is None else check_ideal(stack_ideal(fl), h)[1]
    print(json.dumps({"q": q, "puntos": sorted(sub), "dobles": sorted(x for x in sub if w[x] == 2),
                      "n": n, "K": K, "bp": bprima(n, K, sec), "sigma": sg, "g": g, "modo": modo, "res": r}),
          file=out, flush=True)
    c += 1
