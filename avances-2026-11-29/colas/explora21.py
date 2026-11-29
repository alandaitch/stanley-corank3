# Mínimo de la pérdida sobre TODOS los órdenes de ladrillos (hasta 7 cadenas), contra x-1 y contra beta_1.
# (i) familia de dos rectas largas con rectas de cinco puntos: perfiles que violan x-1 con la regla inversa.
# (ii) familia con a0 = 0 (una recta larga más z puntos): perfiles con pérdida° > beta_1 con la regla 10.3.
import sys, itertools
from math import comb
from base import *
from orden import pisos_orden, perdida, orden_103, orden_inverso

def minimo_total(n, K, ch):
    if len(ch) > 7:
        return None
    return min(perdida(pisos_orden(n, K, ch, list(p))) for p in itertools.permutations(range(len(ch))))

modo = sys.argv[1]
if modo == "i":
    vistos = viol_I = viol_min = sin = 0
    peor = None
    for z in range(9, int(sys.argv[2]) + 1):
        for J in range(5, int(sys.argv[3]) + 1):
            x = J + 1 + z
            K = J + 2
            n = K + x
            for n5 in range(z + 3, comb(z, 2)//3 + 1):
                for n4 in range(0, comb(z, 2) - 3*n5 + 1):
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
                            if perdida(pisos_orden(n, K, ch, orden_inverso(ch))) <= x - 1:
                                continue
                            viol_I += 1
                            mt = minimo_total(n, K, ch)
                            if mt is None:
                                sin += 1
                                continue
                            if mt > x - 1:
                                viol_min += 1
                            if peor is None or (x - 1) - mt < peor[0]:
                                peor = ((x - 1) - mt, n, J, z, n5, n4, n3, x - 1, mt, ch)
    print("perfiles:", vistos, " violan con regla I:", viol_I, " violan con todo orden:", viol_min, " sin calcular:", sin)
    print("peor (x-1 - mínimo, n, J, z, n5, n4, n3, x-1, mínimo, cadenas):", peor)
else:
    vistos = viol = viol_min = 0
    peor = None
    for z in range(10, int(sys.argv[2]) + 1):
        for J in range(z, int(sys.argv[3]) + 1):
            x = J + 2 + z
            for n4 in range(z + 3, z + 7):
                for rho1 in range(0, 6):
                    for a in (1, 2, 3):
                        n3 = a*x + rho1 - J - 2*n4
                        if n3 < 0 or 3*n4 + n3 > comb(z, 2):
                            continue
                        sec = [J + 2] + [4]*n4 + [3]*n3
                        beta1 = len(sec)
                        t = J + 2
                        ch = dprima(x + t, t, sec)
                        if ch is None:
                            continue
                        vistos += 1
                        if perdida(pisos_orden(x + t, t, ch, orden_103(ch))) <= beta1:
                            continue
                        viol += 1
                        mt = minimo_total(x + t, t, ch)
                        if mt is not None and mt > beta1:
                            viol_min += 1
                        if mt is not None and (peor is None or beta1 - mt < peor[0]):
                            peor = (beta1 - mt, x, J, z, n4, n3, beta1, mt, [c[:4] for c in ch])
    print("perfiles con a0 = 0:", vistos, " pérdida° > beta_1 con regla 10.3:", viol, " con todo orden:", viol_min)
    print("peor (beta_1 - mínimo, x, J, z, n4, n3, beta_1, mínimo, cadenas):", peor)
