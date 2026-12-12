"""Cifras del control de la codificación (TEOREMA_IMPAR, §2).

1. Elecciones del control de hipótesis: n en {5, 7}, m en {5, 7, 9, 11}, 1 <= C <= 6,
   0 <= H <= 5, 0 <= V <= 3, 1 <= V3 <= 8 y 0 <= Delta <= 3. Toda F para R y R′.
   Toda F de altura m - 2 o m con s en [0, C], h en [0, H] y nu en {0, 2} para R-es y R-ew.
2. Vectores del control de candidatos: el conjunto relajado con n <= 9 y m <= 13.

Uso: python3 cifras_control.py
"""
from lib_impar import holgura, relajados


def nF(alto):
    return sum((alto - 3 * c) // 2 + 1 for c in range(alto // 3 + 1))


def main():
    tot = {'R': 0, "R'": 0, 'R-es': 0, 'R-ew': 0}
    for n in (5, 7):
        for m in (5, 7, 9, 11):
            for C in range(1, 7):
                for H in range(0, 6):
                    for V in range(0, 4):
                        for V3 in range(1, 9):
                            D = holgura(n, m, H, C, V, V3)
                            if D < 0 or D > 3:
                                continue
                            tot['R'] += nF(m)
                            tot["R'"] += nF(m)
                            tot['R-es'] += nF(m - 2) * (C + 1) * (H + 1) * 2
                            tot['R-ew'] += nF(m) * (C + 1) * (H + 1) * 2
    print('elecciones del control de hipótesis:', tot, 'total', sum(tot.values()))
    k = sum(1 for n in (5, 7, 9) for m in range(5, 14, 2) for _ in relajados(n, m))
    print('vectores del control de candidatos (n <= 9, m <= 13):', k)


if __name__ == '__main__':
    main()
