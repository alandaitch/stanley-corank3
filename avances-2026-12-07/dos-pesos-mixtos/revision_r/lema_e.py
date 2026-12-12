# Control del Lema E y de O(N, m, T) contra búsquedas exactas.
# Uso: python3 lema_e.py NMAX MMAX
# 1. O por programación dinámica = O por forma cerrada = O por fuerza bruta.
# 2. Criterio del Lema E = existencia de empaque (todas las sumas alcanzables con N cajas).
# 3. Si el criterio vale, el empaque constructivo de la prueba da cajas válidas.
import sys
import itertools
import random
import numpy as np
import lib_r as L


def O_bruto(N, m, T):
    M = m // 3
    mejor = L.INF
    for t in itertools.product(range(M + 1), repeat=N):
        if sum(t) == T:
            mejor = min(mejor, sum((m - 3 * u) % 2 for u in t))
    return mejor


def alcanzables(N, m):
    """reach[A, B, T] = hay N cajas de capacidad m con esas sumas."""
    dA, dB, dT = N * m + 1, N * m // 2 + 1, N * (m // 3) + 1
    reach = np.zeros((dA, dB, dT), dtype=bool)
    reach[0, 0, 0] = True
    ops = [(x, y, u) for u in range(m // 3 + 1) for y in range((m - 3 * u) // 2 + 1)
           for x in range(m - 3 * u - 2 * y + 1)]
    for _ in range(N):
        nuevo = np.zeros_like(reach)
        for (x, y, u) in ops:
            nuevo[x:, y:, u:] |= reach[:dA - x, :dB - y, :dT - u]
        reach = nuevo
    return reach


def main():
    nmax, mmax = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(7)
    casos_O = casos_E = si = no = constr = 0
    for N in range(1, nmax + 1):
        for m in range(1, mmax + 1):
            M = m // 3
            for T in range(0, N * M + 2):
                o1 = L.O_dp(N, m, T)
                o2 = L.O_cerrado(N, m, T)
                ok = (o1 == o2)
                if (M + 1) ** N <= 200000:
                    ok = ok and (o1 == O_bruto(N, m, T))
                assert ok, ('O', N, m, T, o1, o2)
                casos_O += 1
            reach = alcanzables(N, m)
            dA, dB, dT = reach.shape
            for A in range(0, dA + 1):
                for B in range(0, dB + 1):
                    for T in range(0, dT + 1):
                        real = (A < dA and B < dB and T < dT and bool(reach[A, B, T]))
                        crit = L.criterio_E(N, m, A, B, T)
                        assert real == crit, ('Lema E', N, m, A, B, T, real, crit)
                        casos_E += 1
                        if crit:
                            si += 1
                            cajas = L.empaque(N, m, A, B, T)
                            assert cajas is not None
                            cajas2 = L.empaque(N, m, A, B, T, rng)
                            assert cajas2 is not None
                            constr += 2
                        else:
                            no += 1
        print('N', N, 'casos O', casos_O, 'casos E', casos_E, 'con empaque', si, 'sin empaque', no,
              'empaques construidos', constr, flush=True)
    print('FIN casos O', casos_O, 'casos E', casos_E, 'con empaque', si, 'sin empaque', no,
          'empaques construidos', constr)


if __name__ == '__main__':
    main()
