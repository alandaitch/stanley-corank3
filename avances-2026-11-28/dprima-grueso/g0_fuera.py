# Busca contraejemplos a G0 fuera de las hipótesis del Teorema 9.1.
# Familias: (A) unidades colineales en M != L0; (B) unidades en L0 con rectas de unidad de masa >= 7;
# (C) unidades en L0 con L0 - U no máxima en S'. Exige H par y sigma = 0 (sobre L0 de masa máxima).
# Pila toda gruesa: primero el modelo de filas; si falla, el MILP del autor anterior.
import sys, json, random, itertools
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from pilas_milp import solve_stack
from filas import resolver, columnas, pisos
from perfiles import sigma
from g0b import hipotesis
from collections import Counter
seed, N, fam = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rng = random.Random(seed); st = Counter(); out = open("g0_fuera_%s_%d.log" % (fam, seed), "w")
def perfil(G):
    ws = sorted(((G.wl(L), L) for L in G.lines), key=lambda t: -t[0])
    return G.n, ws[0][0], [w for w, L in ws[1:] if w >= 3], ws[0][1]
hechos = 0; intentos = 0
while hechos < N and intentos < 200000:
    intentos += 1
    q = rng.choice([3, 5, 7]); P, lines = pg_lines(q)
    sub = rng.sample(range(len(P)), rng.randint(7, min(len(P), 13)))
    Ls = [set(y) for y in restrict(sub, lines)]
    if any(len(y) == len(sub) for y in Ls): continue
    if fam == "A":
        M = rng.choice([y for y in Ls if len(y) >= 3] or [None])
        if M is None: continue
        U = set(rng.sample(sorted(M), rng.randint(2, len(M))))
    else:
        L0c = max(Ls, key=len); U = set(rng.sample(sorted(L0c), rng.randint(1, len(L0c) - 1)))
    w = {p: (1 if p in U else 2) for p in sub}
    try: G = Geo(sub, Ls, w)
    except AssertionError: continue
    n, K, sec, L0 = perfil(G)
    if (n - K) % 2 or sigma(n, K, sec) != 0: continue
    if n > 26: continue
    uni = [p for p in sub if w[p] == 1]
    enL0 = set(uni) <= L0
    pesada = any(G.wl(L) >= 7 for L in G.lines if L != L0 and set(L) & set(uni))
    h9 = hipotesis(G) is not None
    if fam == "A" and enL0: continue
    if fam == "B" and not (enL0 and pesada): continue
    if fam == "C" and not (enL0 and not pesada and not h9): continue
    taus = [2]*((n - K)//2)
    niv, why = resolver(n, K, sec, taus, tl=20)
    if niv is not None:
        fl = pisos(taus, columnas(niv)); modo = "filas"
    else:
        ft = {2*i: 1 for i in range(len(taus))}
        for z in range(n - K): ft.setdefault(z, 0)
        fl, why = solve_stack(n, K, sec, thick=True, time_limit=120, fixed_tau=ft); modo = "milp"
    res = why if fl is None else check_ideal(stack_ideal(fl), target_h(G))[1]
    st[(modo, res)] += 1; hechos += 1
    rec = {"q": q, "puntos": sorted(sub), "unidades": sorted(uni), "n": n, "K": K, "modo": modo, "res": res}
    print(json.dumps(rec), file=out, flush=True)
print(fam, dict((str(k), v) for k, v in st.items()))
