"""Regla de O con m impar (TEOREMA_IMPAR, §1) contra fuerza bruta y programación dinámica.

Uso: python3 regla_o.py
"""
import sys
from lib_impar import O_dp, O_fuerza_bruta, O_regla, INF


def main():
    casos = dif = finitos = 0
    por_K = {}
    for K in (2, 4, 6, 8, 10, 12, 14, 16):
        mmax = 41 if K <= 8 else (31 if K <= 12 else 21)
        for m in range(3, mmax + 1, 2):
            M = m // 3
            for tau in range(0, K * M + 4):
                bf = O_fuerza_bruta(K, m, tau)
                dp = O_dp(K, m, tau)
                rg = O_regla(K, m, tau)
                casos += 1
                por_K[K] = por_K.get(K, 0) + 1
                if bf != INF:
                    finitos += 1
                if not (bf == dp == rg):
                    dif += 1
                    print('DIFERENCIA', K, m, tau, bf, dp, rg)
    print('K par: casos', casos, 'finitos', finitos, 'diferencias', dif)
    print('casos por K:', por_K)
    # Información: con K impar la regla deja de valer en algunos casos.
    casos_i = dif_i = 0
    for K in (3, 5, 7):
        for m in range(5, 26, 2):
            M = m // 3
            for tau in range(0, K * M + 4):
                bf = O_fuerza_bruta(K, m, tau)
                if tau > K * M:
                    rg = INF
                elif M % 2 == 1:
                    rg = max(K - tau, tau % 2)
                else:
                    rg = max(K - tau, tau % 2, tau - K * (M - 1))
                casos_i += 1
                if bf != rg:
                    dif_i += 1
    print('K impar (información): casos', casos_i, 'la regla falla en', dif_i)


if __name__ == '__main__':
    main()
