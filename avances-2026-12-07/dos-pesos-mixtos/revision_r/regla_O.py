# Regla exacta de O(N, m, T) propuesta en O7, frente a la programación dinámica de lib_r.
# Una caja es mala si t y m tienen distinta paridad. Con j cajas de t impar se alcanzan
# las sumas T = j (mod 2) con j <= T <= j*Mi + (N - j)*Mp.
# m par: O = menor j factible. m impar: O = N - mayor j factible.
# Uso: python3 regla_O.py NMAX MMAX
import sys
import lib_r as L


def regla(N, m, T):
    M = m // 3
    Mi = M if M % 2 == 1 else M - 1
    Mp = M if M % 2 == 0 else M - 1
    js = [j for j in range(N + 1) if (T - j) % 2 == 0 and j <= T and (j == 0 or Mi >= 1)
          and T <= j * max(Mi, 0) + (N - j) * Mp]
    if not js:
        return L.INF
    return min(js) if m % 2 == 0 else N - max(js)


nmax, mmax = int(sys.argv[1]), int(sys.argv[2])
tot = 0
for N in range(1, nmax + 1):
    for m in range(3, mmax + 1):
        for T in range(0, N * (m // 3) + 2):
            assert regla(N, m, T) == L.O_dp(N, m, T), (N, m, T)
            tot += 1
print('regla de O7: N <=', nmax, '3 <= m <=', mmax, 'casos', tot, 'coinciden', tot)
