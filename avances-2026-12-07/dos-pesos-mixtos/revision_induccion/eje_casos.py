"""Lista los vectores con n dado que piden eje1 con fila llena o eje2, con sus opciones (k, l).
Uso, desde revision_induccion/: python3 -B eje_casos.py m n"""
import os
import sys

# cono/ y segmentos/ están junto a revision_induccion/. Los módulos de cono/ agregan segmentos/.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cono'))
import eje_filas as ef  # noqa: E402

G, bq, ind = ef.G, ef.bq, ef.ind
m, n = int(sys.argv[1]), int(sys.argv[2])
gen = [(k, c) for k in range(1, 5) for c in bq.Familia(bq.GEN, m, 0, k, False).conteos]
filas2 = [(D, W, a - W, w - D - W) for (D, W, a, w) in ef.contenidos_filas(n, 2)]
for v in ind.region(n, m):
    _, _, H3, C, H, V = v
    if G((n, m - 1, H3, C, H, V)):
        continue
    if any(G((n, m - h, H3, C, H, V - t)) for h in range(2, m - 1) for t in range(0, min(V, n * (h // 2)) + 1)):
        continue
    if any(n - k >= 4 and G((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W))) for k, (D, W, a, w) in gen):
        continue
    opciones = [(k, l) for k in range(0, (n - 1) // 2 + 1) for l in range(0, n - 2 * k)
                if G((n, m - 1, H3 - k, C, H - l, V))]
    if any(2 * k + l < n - 1 for k, l in opciones):
        continue
    e2 = [f for f in filas2 if m >= 4 and G((n, m - 2, H3 - f[0], C - f[1], H - f[3], V - f[2]))]
    print(v, 'opciones de eje1 (todas llenas):', opciones, '; contenidos de eje2:', e2, flush=True)
