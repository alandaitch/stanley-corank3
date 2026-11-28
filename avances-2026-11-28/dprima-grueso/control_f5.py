# Control del Teorema F5: catálogo hasta 9 puntos y familias de arcos en AG(2,q).
import sys, json, pickle, random, itertools
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from f5 import hipotesis_F5, pila_F5
from perfiles import lineas, bprima
from collections import Counter

def cubiertos(G, L0):
    """Hipótesis de resultados previos (condiciones suficientes publicadas)."""
    w = G.w; U = [p for p in G.pts if w[p] == 1]; D = [p for p in G.pts if w[p] == 2]
    lin = G.lines
    out = []
    if all(sum(1 for L in lin if u in L and G.wl(L) >= 4) <= 1 for u in U): out.append("U")
    if all(G.wl(L) <= 4 for L in lin if any(w[p] == 1 for p in L)): out.append("U4?")
    tres = any(sum(1 for p in L if w[p] == 1) >= 3 for L in lin)
    rangoU3 = len(U) >= 3 and not any(set(U) <= L for L in lin)
    if (rangoU3 or tres) and all(sum(1 for L in lin if d in L and G.wl(L) >= 5) <= 1 for d in D): out.append("D")
    if len(U) == 1: out.append("una unidad")
    if all(len(L) <= 3 for L in lin): out.append("rectas<=3")
    big = [L for L in lin if len(L) >= 3]
    if big and any(all(p in L for L in big) for p in G.pts): out.append("C2")
    if len(D) <= 4: out.append("<=4 dobles")
    return out

def perfil(G):
    ws = sorted((G.wl(L) for L in G.lines), reverse=True)
    return G.n, ws[0], [x for x in ws[1:] if x >= 3]

if __name__ == "__main__":
    st = Counter(); nuevos = []
    modo = sys.argv[1]
    if modo == "catalogo":
        cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
        for m in range(4, 10):
            for gi, trip in enumerate(cat[m]):
                L = lineas(m, trip)
                if any(len(x) == m for x in L): continue
                for bits in range(1 << m):
                    w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
                    G = Geo(range(m), [set(x) for x in L], w)
                    L0 = hipotesis_F5(G)
                    if L0 is None: continue
                    ok, why = check_ideal(stack_ideal(pila_F5(G, L0)), target_h(G))
                    st["F5"] += 1; st["ok"] += ok
                    n, K, sec = perfil(G); bp = bprima(n, K, sec)
                    c = cubiertos(G, L0); st["b'<0"] += bp < 0
                    if not c: st["fuera de todo"] += 1
                    if not c and bp < 0: st["fuera de todo y b'<0"] += 1
        print(json.dumps(st))
    else:
        seed, N = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(seed); out = open("control_f5_azar_%d.log" % seed, "w")
        c0 = 0
        while c0 < N:
            q = rng.choice([5, 7, 11]); P, lines = pg_lines(q)
            inf = [i for i, p in enumerate(P) if p[0] == 0]            # recta del infinito
            af = [i for i, p in enumerate(P) if p[0] == 1]
            # arco al azar: puntos afines sin tres alineados
            rng.shuffle(af); X = []
            for p in af:
                if len(X) >= rng.randint(4, q + 1): break
                if all(not ({p, a, b} <= set(L)) for a, b in itertools.combinations(X, 2) for L in lines if p in L):
                    X.append(p)
            if len(X) < 3: continue
            sec = set()
            for a, b in itertools.combinations(X, 2):
                for L in lines:
                    if a in L and b in L:
                        sec |= {d for d in L if d in inf}
            U = sorted(sec)
            extra = [d for d in inf if d not in sec]
            dob_inf = rng.sample(extra, rng.randint(0, len(extra)))
            pts = X + U + dob_inf
            w = {p: 2 for p in X + dob_inf}; w.update({p: 1 for p in U})
            G = Geo(pts, restrict(pts, lines), w)
            L0 = hipotesis_F5(G)
            if L0 is None: continue
            ok, why = check_ideal(stack_ideal(pila_F5(G, L0)), target_h(G))
            n, K, sp = perfil(G); bp = bprima(n, K, sp)
            print(json.dumps({"q": q, "X": len(X), "u0": len(U), "a0": len(dob_inf), "n": n, "bp": bp,
                              "ok": ok, "cubierto": cubiertos(G, L0)}), file=out, flush=True)
            c0 += 1
