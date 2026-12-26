# Mapa de regimenes en gp5 4 con las siete posiciones presentes y sin puntos libres.
# Pesos de R fijos (sin solucion de (F)). Pesos de L al azar en [1, G]. Para cada G cuenta:
#   con pila (P1) en 1 eje (buscador exhaustivo de otra IA), y, entre las que no, cuantas cubre el Teorema RP.
# Uso: python3 mapa_regimenes.py SEMILLA CANTIDAD
import random, sys, os, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import Geo
from gp5_4_ag_buscar import search

def rp_aplica(a, L, R):
    aR = sum(a[r] for r in R); mx = max(a[r] for r in R)
    livianos = [u for u in L if a[u] < aR - mx]
    return len(livianos) <= 1

if __name__ == "__main__":
    seed, cnt = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    g = Geo({"A", "B", "C", "h1", "h2", "h3", "h4"}, 0)
    for rw in [(3, 2, 7, 7, 9), (5, 7, 9, 3, 1), (8, 4, 7, 6, 9)]:
        base = dict(zip(["r1", "r2", "r3", "r4", "e"], rw))
        aR = sum(rw); print("pesos de R", rw, "a(R) =", aR, "umbral RP =", aR - max(rw), flush=True)
        for G in [2, 4, 8, 12, 16, 24, 32, 48, 64, 128]:
            con = sin_rp = sin_nada = 0; t0 = time.time(); ej = None
            for it in range(cnt):
                a = dict(base)
                for u in g.L: a[u] = rng.randint(1, G)
                if search(g, a): con += 1
                elif rp_aplica(a, g.L, g.R): sin_rp += 1
                else:
                    sin_nada += 1
                    if ej is None: ej = {u: a[u] for u in g.L}
            print("  G = %3d: con pila (P1) %d; sin (P1) pero con RP %d; sin (P1) y sin RP %d  (%.0f s)%s" % (
                G, con, sin_rp, sin_nada, time.time() - t0, "  ejemplo: %s" % ej if ej else ""), flush=True)
