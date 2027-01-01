"""Parte finita de TRES_COLAS, §§6 y 7. Python 3 sin dependencias."""

from math import isqrt
from itertools import product


def margen_14():
    cuenta = 0
    peor = None
    for J in range(6, 256):
        for g, F in [(2, (J+1)**2+1), (1, (J+2)*(J+1)+1), (0, (J+2)**2+1)]:
            for a in range(1, J-1):
                T = 2 + isqrt(a*F-1)
                for l in range(1, a+1):
                    H = 3*J-a-2*l-g
                    W = l*H + (l*(l-1))//2
                    paridad = (7*H+5*(J-l))//6
                    dato = (F-W-T-paridad, J, g, a, l)
                    if dato[0] < 0:
                        raise ValueError(dato)
                    if peor is None or dato < peor:
                        peor = dato
                    cuenta += 1
    print("Fórmula 14", cuenta, "comprobaciones.")
    print("Mínimo margen y datos J, g, a, l", peor)


def margen_16():
    for cuatro in (False, True):
        cuenta = 0
        peor = None
        for J in range(6, 256):
            E0 = (J+1)**2 + 1
            for a in range(2, J-1):
                for s, u, z in product((max(5, a+1), J), (max(6, a+2), J),
                                       (a, J) if cuatro else (a,)):
                    sigma = s*z+s*u+u*z
                    G = sigma-a*(z+u)-2*(s-a)-3
                    if cuatro:
                        F4 = J*(s+z+u-2)+sigma+6
                        promedio_por_cinco = 3*E0+2*F4
                    else:
                        F3 = (J+2)*(s+u-1)+s*u-s-u+4
                        promedio_por_cinco = 2*E0+3*F3
                    diferencia = promedio_por_cinco-5*(G+12)
                    margen = 9*diferencia**2-1600*a*E0
                    dato = (margen, J, a, s, u, z)
                    if diferencia < 0 or margen < 0:
                        raise ValueError(dato)
                    if peor is None or dato < peor:
                        peor = dato
                    cuenta += 1
        print("Fórmula 16,", 3+cuatro, "rectas,", cuenta, "comprobaciones con repeticiones.")
        print("Mínimo tras cuadrar y datos J, a, s, u, z", peor)


if __name__ == '__main__':
    margen_14()
    margen_16()
