# Perfiles del Lema E fuera del modelo por punto.
# Uso: python3 perfiles.py n MMIN MMAX
# El Lema E da perfiles con h + 2k + 2v + 3x <= m. El modelo por punto pide además
# k <= C, h <= H y k + h <= n - 1. Los Teoremas P y P+ no usan esas cotas.
# Cuenta los perfiles construidos que las violan para N = n - 1 puntos.
# Usa el modelo por punto por programación dinámica de lib_seg (coincide con barrido.factible
# en todos los vectores de cobertura.py).
import sys
from collections import Counter
import lib_r as L


def main():
    n, m0, m1 = map(int, sys.argv[1:4])
    N = n - 1
    cnt = Counter()
    for m in range(m0, m1 + 1):
        for C in range(1, n * m // 4 + 1):
            for V3 in range(1, (n * m - 4 * C) // 3 + 1):
                for H in range(0, (n * m - 4 * C - 3 * V3) // 2 + 1):
                    for V in range(0, (n * m - 4 * C - 3 * V3 - 2 * H) // 2 + 1):
                        if not L.lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
                            continue
                        for F in L.admitidas(n, m, H, C, V, V3):
                            c, v, z = F
                            cajas = L.empaque(N, m, 2 * H, 2 * C + V - v, V3 - c)
                            perfil = L.perfil_desde_cajas(cajas, C)
                            cnt['perfiles'] += 1
                            if any(q[0] + q[1] > N - 1 for q in perfil):
                                cnt['k+h>N-1'] += 1
                            if any(q[0] > C for q in perfil):
                                cnt['k>C'] += 1
                            if any(q[1] > H for q in perfil):
                                cnt['h>H'] += 1
                            if any(q[0] + q[1] > N - 1 or q[0] > C or q[1] > H for q in perfil):
                                cnt['fuera_del_modelo'] += 1
        print('n', n, 'm hasta', m, dict(cnt), flush=True)


if __name__ == '__main__':
    main()
