# Las fallas de las variantes A, B y C: ¿existe igual una pila toda gruesa?
# Regenera las fallas de control_pistas.py azar y consulta el MILP de PU con todos los pisos gruesos.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from pilas_milp import solve_stack
from pistas import pila_mejor
seed, N, tl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); c0 = 0
out = open("fallas_milp_%d.log" % seed, "w")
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
    c0 += 1
    pisos, v = pila_mejor(G, C[0])
    if pisos is not None or G.n > 34: continue
    ws = sorted((G.wl(L) for L in G.lines), reverse=True); sec = [m for m in ws[1:] if m >= 3]
    H = G.n - K; ft = {h: (1 if h % 2 == 0 else 0) for h in range(H)}
    fl, why = solve_stack(G.n, K, sec, thick=True, time_limit=tl, fixed_tau=ft)
    res = why if fl is None else check_ideal(stack_ideal(fl), target_h(G))[1]
    print(json.dumps({"q": q, "x": len(X), "u0": nu, "a0": len(C[0]) - nu, "n": G.n, "K": K, "milp": res,
                      "pisos": None if fl is None else [[int(v) for v in c] for _, c in fl]}), file=out, flush=True)
