# Novedad del Teorema F5 frente a la construcción G (Prop. 9.2) y al criterio C6.
# Recorre el catálogo hasta 9 puntos y las parábolas. Usa las funciones del autor anterior (sólo lectura).
import sys, json, pickle
sys.path.insert(0, "../pesos-uno-y-dos")
from math import comb
from nucleo import Geo, pg_lines, restrict
from gruesos_cortos import residual, hyp_numeric
from f5 import hipotesis_F5
from perfiles import lineas, bprima
from control_f5 import cubiertos
from collections import Counter
def perfil(G):
    ws = sorted((G.wl(L) for L in G.lines), reverse=True)
    return G.n, ws[0], [x for x in ws[1:] if x >= 3]
def G_aplica(n, K, sec):
    for m in range(0, (n - K)//2 + 1):
        r = residual(n, K, sec, m)
        if r is None: break
        thick, (n2, K2, s2), T3, T4 = r
        if n2 - K2 == 0 and not s2: return True
        if n2 - K2 >= 1 and hyp_numeric(n2, K2, s2): return True
    return False
def C6(n, K, sec):
    k = n - K; J = max([x - 2 for x in sec], default=0)
    return J < k and bprima(n, K, sec) >= k//2 + comb(J, 2) + J - 1
if __name__ == "__main__":
    st = Counter()
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(4, 10):
        for trip in cat[m]:
            L = lineas(m, trip)
            if any(len(x) == m for x in L): continue
            for bits in range(1 << m):
                w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
                G = Geo(range(m), [set(x) for x in L], w)
                L0 = hipotesis_F5(G)
                if L0 is None: continue
                n, K, sec = perfil(G)
                # el perfil de G y C6 usa la recta de masa máxima
                fuera = not cubiertos(G, L0)
                g, c6 = G_aplica(n, K, sec), C6(n, K, sec)
                st["F5"] += 1; st["fuera de U,U4,D,..."] += fuera
                st["fuera y sin G ni C6"] += fuera and not g and not c6
    print(json.dumps(st))
    for q in [5, 7, 11, 13]:
        P, lines = pg_lines(q); idx = {p: i for i, p in enumerate(P)}
        X = [idx[(1, a, (a*a) % q)] for a in range(q)]; pend = [idx[(0, 1, b)] for b in range(q)]
        w = {p: 2 for p in X}; w.update({p: 1 for p in pend})
        G = Geo(X + pend, restrict(X + pend, lines), w); n, K, sec = perfil(G)
        print("parabola q=%d" % q, "G:", G_aplica(n, K, sec), "C6:", C6(n, K, sec), "cubierto por:", cubiertos(G, hipotesis_F5(G)))
