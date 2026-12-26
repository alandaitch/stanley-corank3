"""Las fallas del conjunto relajado y la cota (H5).

Con r = 1, (H5) da V3 <= n(M - 1) + T con T <= min(n - 2, 2H + Delta).
Recorre el conjunto relajado y mira dos clases de fallas:
- fuera de a1 y a2, la F del Lema R par no cumple R;
- en a2, ningún candidato de la tabla cumple su hipótesis.
Controla que toda falla viole esa cota. Cuenta también los vectores que la violan.
Uso: python3 fallas_h5.py NMAX MMAX
"""
import sys
from collections import Counter
from lib_par import vectores_relajados, caso, F_lema, cumple_R, primer_candidato, holgura


def viola_h5(n, m, H, C, V, V3):
    M = m // 3
    if m - 3 * M != 1:
        return False
    T = min(n - 2, 2 * H + holgura(n, m, H, C, V, V3))
    return V3 > n * (M - 1) + T


def main():
    nmax, mmax = int(sys.argv[1]), int(sys.argv[2])
    c = Counter()
    for n in range(5, nmax + 1, 2):
        for m in range(4, mmax + 1, 2):
            for vec in vectores_relajados(n, m):
                k = caso(*vec)
                v5 = viola_h5(*vec)
                c['viola (H5): ' + str(v5)] += 1
                if k == '':
                    F = F_lema(*vec)
                    if not cumple_R(*vec, F):
                        c['falla la F del lema; viola (H5): ' + str(v5)] += 1
                    elif v5:
                        c['la F del lema sirve aunque viola (H5)'] += 1
                elif k == 'a2':
                    if primer_candidato(*vec) is None:
                        c['a2 sin candidato; viola (H5): ' + str(v5)] += 1
                    elif v5:
                        c['a2 con candidato aunque viola (H5)'] += 1
                elif v5:
                    c['a1 que viola (H5)'] += 1
    for k, v in sorted(c.items()):
        print(k, v)


if __name__ == '__main__':
    main()
