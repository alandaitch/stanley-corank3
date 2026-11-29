# Instancias estructuradas para la Conjetura B: X = AG(2,q) menos t rectas paralelas de una dirección;
# L0 = recta del infinito; las direcciones "quitadas" son unidades y las demás son dobles.
# Aquí L0 tiene masa máxima y la desigualdad (F3) puede fallar.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from bicolor import pila_bicolor, ESTRATEGIAS
from math import comb
out = open("redes.log", "w")
for q in [3, 5, 7, 11]:
    P, lines = pg_lines(q); idx = {p: i for i, p in enumerate(P)}
    inf = [i for i, p in enumerate(P) if p[0] == 0]
    for caso in ("una unidad", "dos unidades"):
        # dirección (0,0,1): rectas x = cte. Quitamos la recta x = 0. Segunda unidad: dirección (0,1,0), quitamos y = 0.
        quitar = set(idx[(1, 0, b)] for b in range(q)); U = [idx[(0, 0, 1)]]
        if caso == "dos unidades":
            quitar |= set(idx[(1, a, 0)] for a in range(q)); U.append(idx[(0, 1, 0)])
        X = [i for i, p in enumerate(P) if p[0] == 1 and i not in quitar]
        pts = X + inf; w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
        G = Geo(pts, restrict(pts, lines), w)
        L0 = [L for L in G.lines if set(inf) <= L][0]
        K = G.wl(L0); maxsec = max(G.wl(L) for L in G.lines if L != L0)
        sec = [L for L in G.lines if L != L0]
        imp = [len(L) - 1 for L in sec if any(w[p] == 1 for p in L)]; par = [len(L) - 1 for L in sec if not any(w[p] == 1 for p in L)]
        JO = max(imp) - 1; JE = max(par) - 1; x = len(X); S2 = 2 * len(par) + len(imp)
        r = {"q": q, "caso": caso, "n": G.n, "K": K, "max sec": maxsec, "x": x, "JO": JO, "JE": JE, "S": S2 / 2,
             "F3": x // 2 + comb(JO + 1, 2) + comb(JE + 1, 2)}
        for e in ESTRATEGIAS:
            pisos, why = pila_bicolor(G, L0, e)
            if pisos is None: r[e] = why
            elif G.n <= 120: r[e] = check_ideal(stack_ideal(pisos), target_h(G))[1]
            else: r[e] = "ok (sin verificador: n grande)"
        print(json.dumps(r)); print(json.dumps(r), file=out, flush=True)
