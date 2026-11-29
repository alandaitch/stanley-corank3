"""Verifica contra h el ideal del teorema D en una grilla m x n con p en el infinito de las rectas de m puntos.

Uso: python3 verif_grilla.py m n [a]
"""
import sys
import time

import base as B
import triangulo as T
sys.path.insert(0, B.UPP2)
import grandes as G  # noqa: E402

m, n = int(sys.argv[1]), int(sys.argv[2])
a = int(sys.argv[3]) if len(sys.argv) > 3 else 1
t0 = time.time()
mm, R = G.grilla(n, m, [(0, 1, 0)])
p = mm - 1
rayos, ext = B.perfil_completo(mm, R, p)
orden = tuple(sorted(rayos))
filas, hip = T.filas_tablero(orden, ext, 2)
ok, msg = B.filas_ok(orden, filas, B.b_de(list(ext)))
okI, msgI = B.verificar_ideal(mm, R, p, orden, filas, pesos_a=(a,))
print("grilla %dx%d puntos %d hipotesis %s filas %s ideal a=%d %s seg %.1f" % (m, n, mm, hip, msg, a, msgI, time.time() - t0))
