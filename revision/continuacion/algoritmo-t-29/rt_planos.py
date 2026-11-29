# Seccion 5: (B'') en PG(2,q) completo con L rayo. Perfil numerico: q+1 rayos de q, q^2 exteriores de q+1.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_lib import torre, filas_de, primera_ronda, Bpp, datos, algT
for q in (3, 4, 5, 7, 8, 9, 11, 13):
    g = [q] * (q + 1); ells = [q + 1] * (q * q)
    W, e, H, J, E = datos(g, ells)
    T = torre(g, q); k = T['k']; h = len(T['Z']); filas = filas_de(T['Hs'])
    q1, W1, d = primera_ronda(k, filas, E)
    ok, pide = Bpp(k, h, J, E, e, q1, W1, d)
    res = algT(k, filas, E)
    print(f"q={q} k={k} h={h} J={J} q1={q1} W1={W1} e={e} (B'') pide={pide} vale={ok} cociente={pide/e:.2f} T termina={res[0]}")
