"""La observación con m = 3 (TEOREMA_IMPAR, §3).

1. El modelo por punto no tiene vectores con m = 3, C >= 1 y V3 >= 1.
   Se consulta barrido.factible en un rango amplio.
2. La prueba de la §3 usa solo (N1), (N2) y V3 <= n. Se controla que F = (1, 0, 0)
   cumple R en todo vector con m = 3, C >= 1, V3 >= 1 y esas tres cotas.

Uso: python3 m3.py nmax
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'busquedas_cuadrados'))
from lib_impar import hip_R, holgura


def main():
    nmax = int(sys.argv[1])
    from barrido import factible
    m = 3
    en_modelo = probados = relajados = falla_R = 0
    for n in range(5, nmax + 1, 2):
        for C in range(1, n * n):
            for V3 in range(1, n + 2):
                for V in range(0, 2 * n):
                    for H in range(0, 2 * n):
                        vec = (n, m, H, C, V, V3)
                        if n <= 9 and C <= 6 and V <= 6 and H <= 6:
                            probados += 1
                            if factible(*vec):
                                en_modelo += 1
                                print('EN EL MODELO', vec)
                        D = holgura(*vec)
                        if D >= 0 and V + V3 <= n - 2 * C and V3 <= n:   # (N1), (N2) con mu = 1, (H1)
                            relajados += 1
                            if not hip_R(vec, (1, 0, 0)):
                                falla_R += 1
                                print('FALLA R', vec)
    print('m = 3: vectores consultados a factible', probados, 'en el modelo', en_modelo)
    print('m = 3: vectores con (N1), (N2), V3 <= n', relajados, 'sin R con F = (1,0,0)', falla_R)


if __name__ == '__main__':
    main()
