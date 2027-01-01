# Control de dos formas cerradas de (E), propuestas en la revisión.
# m impar, T <= N:  (E) <=> W >= 0 y B + T <= N*mu, con mu = (m-1)/2.
#   Variante con disyunción: W >= 0 y (2H >= N - T o B + T <= N*mu). Es equivalente.
# m par >= 6, T <= 2N: (E) <=> W >= 0.
# Aquí W = N*m - 2H - 2B - 3T, B = 2C + V' y T = V3 - c. Uso: python3 forma_E.py NMAX MMAX
import sys
import lib_r as L

nmax, mmax = int(sys.argv[1]), int(sys.argv[2])
casos = 0
for N in range(2, nmax + 1, 2):
    for m in range(3, mmax + 1):
        for T in range(0, N * (m // 3) + 1):
            for H in range(0, N * m // 2 + 1):
                for B in range(0, N * m // 2 + 1):
                    W = N * m - 2 * H - 2 * B - 3 * T
                    O = L.O_dp(N, m, T)
                    E = O < L.INF and W >= max(0, O - 2 * H)
                    if m % 2 == 1 and T <= N:
                        mu = (m - 1) // 2
                        F = W >= 0 and B + T <= N * mu
                        F2 = W >= 0 and (2 * H >= N - T or B + T <= N * mu)
                        assert F == F2, (N, m, T, H, B)
                    elif m % 2 == 0 and m >= 6 and T <= 2 * N:
                        F = W >= 0
                    else:
                        continue
                    assert E == F, (N, m, T, H, B, E, F)
                    casos += 1
print('formas cerradas de (E): N <=', nmax, 'm <=', mmax, 'casos', casos, 'coinciden', casos)
