# Novedad de las parábolas del Corolario F6: construcción G (Prop. 9.2), C6, C2 y la obstrucción del Teorema I.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict
from f6 import hipotesis_F6, sin_insercion
from novedad_f5 import G_aplica, C6, perfil
for q in [7, 11, 13]:
    P, lines = pg_lines(q); idx = {p: i for i, p in enumerate(P)}
    X = [idx[(1, a, (a*a) % q)] for a in range(q)]; pend = [idx[(0, 1, b)] for b in range(q)]
    for nu in range(2, q - 2):
        U = pend[:nu]; D = pend[nu:]
        w = {p: 2 for p in X + D}; w.update({p: 1 for p in U})
        G = Geo(X + pend, restrict(X + pend, lines), w); n, K, sec = perfil(G)
        big = [L for L in G.lines if len(L) >= 3]
        c2 = any(all(p in L for L in big) for p in G.pts)
        print(json.dumps({"q": q, "u0": nu, "a0": q - nu, "F6": hipotesis_F6(G) is not None,
                          "sin Teorema I": sin_insercion(G), "G": G_aplica(n, K, sec), "C6": C6(n, K, sec), "C2": c2}))
