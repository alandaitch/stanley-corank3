# Control de la regla exacta de la prueba del Teorema P'' (quitar dos unidades de arena desde la derecha).
# Catálogo de 4 a 9 puntos, unidades en L0 de masa máxima, D' bicolor OE. Verifica ventanas, conteos e ideal.
# También controla la cota del paso 4: bolsillos impares <= epsilon + cadenas impares muertas.
import sys, json, pickle
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, check_ideal, stack_ideal, target_h
from perfiles import lineas
from haz import anidan
from arena import pila_arena
from bicolor import sistema_bicolor
from collections import Counter
cat = pickle.load(open("../../catalog3_9.pkl", "rb")); st = Counter()
for m in range(4, int(sys.argv[1]) + 1):
    for gi, trip in enumerate(cat[m]):
        Ls = lineas(m, trip)
        if any(len(x) == m for x in Ls): continue
        for bits in range(1 << m):
            w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
            G = Geo(range(m), [set(x) for x in Ls], w)
            K = max(G.wl(L) for L in G.lines); U = set(p for p in G.pts if w[p] == 1)
            C = [L for L in G.lines if G.wl(L) == K and U <= L]
            if not C: continue
            L0 = C[0]; X = [p for p in G.pts if p not in L0]; x = len(X)
            sec = [L for L in G.lines if L != L0]
            imp = [L for L in sec if any(w[p] == 1 for p in L)]; par = [L for L in sec if not any(w[p] == 1 for p in L)]
            sis, why = sistema_bicolor(x, K, [len(L) - 1 for L in imp], [len(L) - 1 for L in par], "OE")
            st["instancias"] += 1
            if sis is None: st["sin sistema"] += 1; continue
            co, ce = sis
            marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
            pisos, why = pila_arena(G.n, K, x, co + ce, marca, len(imp), len(par), regla="derecha")
            if pisos is None: st["falla: " + why[:30]] += 1; continue
            ok = all(anidan(a[1], b[1], 2) for a, b in zip(pisos, pisos[1:])) and check_ideal(stack_ideal(pisos), target_h(G))[0]
            st["ok" if ok else "mal"] += 1
            st["cadenas impares <= u0"] += len(co) <= len(U)
print(json.dumps(st)); open("control_regla.log", "w").write(json.dumps(st) + "\n")
