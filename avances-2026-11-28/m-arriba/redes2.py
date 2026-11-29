# Más instancias estructuradas para la Conjetura B.
# X = AG(2,q) menos t rectas en t direcciones distintas (pendientes 0..t-1, cada una por un punto distinto del eje).
# Las t direcciones son unidades. Si L0 (recta del infinito) no tiene masa máxima, la instancia se descarta.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from bicolor import pila_bicolor
out = open("redes2.log", "w"); rng = random.Random(5)
for q in [5, 7, 11]:
    P, lines = pg_lines(q); idx = {p: i for i, p in enumerate(P)}
    inf = [i for i, p in enumerate(P) if p[0] == 0]
    for t in range(1, q + 1):
        for rep in range(2):
            pend = rng.sample(range(q), t)                     # direcciones (0,1,m)
            quitar = set()
            for m in pend:
                c = rng.randrange(q)                           # recta y = m x + c
                quitar |= set(idx[(1, a, (m * a + c) % q)] for a in range(q))
            U = [idx[(0, 1, m)] for m in pend]
            X = [i for i, p in enumerate(P) if p[0] == 1 and i not in quitar]
            if len(X) < 3: continue
            pts = X + inf; w = {p: 2 for p in pts}; w.update({u: 1 for u in U})
            try: G = Geo(pts, restrict(pts, lines), w)
            except AssertionError: continue
            L0 = [L for L in G.lines if set(inf) <= L][0]
            K = G.wl(L0); maxsec = max(G.wl(L) for L in G.lines if L != L0)
            if maxsec > K: continue
            r = {"q": q, "t": t, "n": G.n, "K": K, "x": len(X)}
            for e in ("OE", "alt", "niveles"):
                pisos, why = pila_bicolor(G, L0, e)
                if pisos is None: r[e] = why
                elif G.n <= 110: r[e] = check_ideal(stack_ideal(pisos), target_h(G))[1]
                else: r[e] = "ok (sin verificador)"
            print(json.dumps(r)); print(json.dumps(r), file=out, flush=True)
