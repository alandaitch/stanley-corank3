# PG(2,3) completo con el cubrimiento exacto: R = los 9 puntos del plano afin AG(2,3), L = la recta del infinito (4 puntos).
# Las 12 rectas afines tienen 3 puntos; cada punto de L es anfitrion de las 3 rectas de una clase de paralelas.
# Uso: python3 prueba_pg23.py ORDEN [TOPE]        (ORDEN: 9 digitos, de mas pesado a mas liviano)
#      python3 prueba_pg23.py camaras             (cuenta las camaras modulo el grupo afin)
import sys, os, itertools, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_rl as C
P = [(x, y) for x in range(3) for y in range(3)]; idx = {p: i for i, p in enumerate(P)}
CLASES = []
for d in [(1, 0), (0, 1), (1, 1), (1, 2)]:
    rectas = set()
    for p in P:
        rectas.add(tuple(sorted(idx[((p[0] + t * d[0]) % 3, (p[1] + t * d[1]) % 3)] for t in range(3))))
    CLASES.append(sorted(rectas))
LARGAS = [l for cl in CLASES for l in cl]
if __name__ == "__main__":
    if sys.argv[1] == "camaras":
        lin = set(LARGAS); G = []
        # grupo afin: x -> A x + b, con A invertible sobre F_3
        for a, b, c, d in itertools.product(range(3), repeat=4):
            if (a * d - b * c) % 3 == 0: continue
            for e, f in itertools.product(range(3), repeat=2):
                pm = [idx[((a * x + b * y + e) % 3, (c * x + d * y + f) % 3)] for (x, y) in P]; G.append(tuple(pm))
        assert all(set(tuple(sorted(pm[i] for i in l)) for l in LARGAS) == lin for pm in G)
        print("grupo afin: %d; camaras: %d" % (len(G), 362880 // len(G)))
    else:
        orden = sys.argv[1]; tope = int(sys.argv[2]) if len(sys.argv) > 2 else 1200
        ok, cons = C.cubrir_config(9, LARGAS, CLASES, 0, orden, tope, log=lambda s: print(s, flush=True), nombre="pg23")
