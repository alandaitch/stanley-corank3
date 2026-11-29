# Busca contraejemplos a la Conjetura B (D' bicolor OE con sigma = 0 y L0 de masa máxima).
# Modos: a (unidades en L0), a0 (L0 sólo con unidades), b (unidades en otra recta L1), grande (más puntos).
# Verifica cada pila contra h si n <= tope. Si no, confía en los controles internos de arena.py (ventanas y conteos).
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from perfil_bicolor import pila_perfil
from marriba import sigma
from collections import Counter
modo, seed, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); tope = int(sys.argv[4]) if len(sys.argv) > 4 else 70
rng = random.Random(seed); st = Counter(); fallas = []; c0 = 0; intentos = 0
while c0 < N and intentos < 200 * N:
    intentos += 1
    q = rng.choice([5, 5, 7] if modo.startswith("denso") else ([5, 7, 7, 11, 11, 13] if modo != "grande" else [11, 13, 13])); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    xmax = 28 if modo != "grande" else 60
    if modo == "b":
        L1 = lines[rng.randrange(len(lines))]
        if L1 == L0: continue
        a = rng.sample(L0, rng.randint(2, len(L0)))
        cand = [p for p in L1 if p not in L0]
        k = 2 * rng.randint(1, len(cand) // 2); U = rng.sample(cand, k)
        X = list(set(rng.sample(resto, rng.randint(2, min(len(resto), xmax)))) - set(U)); pts = a + X + U
        w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
    else:
        a = rng.sample(L0, rng.randint(2, len(L0)))
        nu = len(a) if modo in ("a0", "denso0") else rng.randint(1, len(a)); U = a[:nu]
        X = rng.sample(resto, rng.randint(len(resto) // 2, len(resto)) if modo.startswith("denso") else rng.randint(2, min(len(resto), xmax))); pts = a + X
        w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    ws = sorted((G.wl(L) for L in G.lines), reverse=True); n, K = G.n, ws[0]; sec = [x for x in ws[1:] if x >= 3]
    if (n - K) % 2 or sigma(n, K, sec) != 0: continue
    L0g = [L for L in G.lines if set(a) <= L][0]
    if G.wl(L0g) != K: continue
    c0 += 1; st["instancias"] += 1
    pisos, why = pila_perfil(n, K, sec, "OE")
    if pisos is None:
        st["falla OE: " + why[:30]] += 1
        otras = [e for e in ("alt", "niveles", "EO", "mayor") if pila_perfil(n, K, sec, e)[0] is not None]
        st["falla OE, sirve otra"] += bool(otras)
        if len(fallas) < 30: fallas.append({"q": q, "puntos": sorted(pts), "unidades": sorted(U), "n": n, "K": K, "motivo": why, "otras": otras})
        continue
    if n <= tope:
        ok = check_ideal(stack_ideal(pisos), target_h(G))[0]; st["verificadas"] += 1; st["verificador ok"] += ok
    st["ok OE"] += 1; st["n max"] = max(st["n max"], n)
print(json.dumps(st)); out = open("busca_contra_B_%s_%d.log" % (modo, seed), "w"); print(json.dumps(st), file=out)
for f in fallas: print("falla", json.dumps(f), file=out)
print(len(fallas), "fallas guardadas")
