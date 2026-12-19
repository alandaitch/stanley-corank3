# Observación O1: ¿dónde supera el modelo por punto el tope de la Proposición E?
# Para cada (n, m) busca el mayor C de un vector del modelo por punto con C >= 1 y V3 >= 1.
# Lo compara con el tope p * f + (n mod 2), con p = n // 2 y f = m // 2.
# Uso: python3 exceso.py SEG NMAX MMAX
import sys, signal, time
sys.path.insert(0, '.')
from lib_seg import *

SEG, NMAX, MMAX = map(int, sys.argv[1:4])
signal.alarm(SEG + 60)
t0 = time.time()
hallados = []
for n in range(3, NMAX + 1):
    for m in range(4, MMAX + 1):
        tope = (n // 2) * (m // 2) + n % 2
        cmax = 0
        for (H, C, V, V3) in sorted(candidatos(n, m), key=lambda v: -v[1]):
            if C <= max(cmax, tope):
                break
            if modelo_por_punto_dp(n, m, H, C, V, V3):
                cmax = max(cmax, C)
        if cmax > tope:
            hallados.append((n, m, cmax, tope))
            print('exceso en (n, m) = (%d, %d): C máximo %d, tope %d' % (n, m, cmax, tope))
            sys.stdout.flush()
print('RESUMEN', hallados)
print('FIN %.0fs' % (time.time() - t0))
