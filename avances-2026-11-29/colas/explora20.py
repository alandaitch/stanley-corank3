# Busca espacios reales con pérdida > x-1 aun con la regla inversa (regla I).
# Familia: dos rectas de J+2 puntos que se cortan, z puntos más, n5 rectas de cinco puntos (tres de Z),
# n4 de cuatro (dos de Z) y n3 de tres (uno de Z). Restricciones de realización:
#   3*n5 + n4 <= C(z,2)  (pares de Z)   y   3*n5 + 2*n4 + n3 <= z*(J+1)  (rectas por cada punto de Z).
import sys
from math import comb
from base import *
from orden import pisos_orden, perdida, orden_103, orden_inverso, minimo_empates

hall = []
vistos = 0
for z in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    for J in range(5, int(sys.argv[3]) + 1):
        x = J + 1 + z
        K = J + 2
        n = K + x
        for n5 in range(z + 3, comb(z, 2)//3 + 1):
            for n4 in range(0, comb(z, 2) - 3*n5 + 1):
                # n3 se elige para que el resto del nivel uno sea chico: R_1 = J + 3*n5 + 2*n4 + n3 = a*x + rho
                base = J + 3*n5 + 2*n4
                for a in range(1, 6):
                    for rho in range(0, 6):
                        n3 = a*x + rho - base
                        if n3 < 0 or 3*n5 + 2*n4 + n3 > z*(J + 1):
                            continue
                        sec = [J + 2] + [5]*n5 + [4]*n4 + [3]*n3
                        ch = dprima(n, K, sec)
                        if ch is None:
                            continue
                        vistos += 1
                        pinv = perdida(pisos_orden(n, K, ch, orden_inverso(ch)))
                        if pinv > x - 1:
                            hall.append((n, J, z, n5, n4, n3, x - 1, pinv, perdida(pisos_orden(n, K, ch, orden_103(ch))), [c[:5] for c in ch]))
hall.sort()
print("perfiles vistos:", vistos, " con pérdida > x-1 bajo la regla I:", len(hall))
for h in hall[:8]:
    print(h)
