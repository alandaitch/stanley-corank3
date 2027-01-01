# Lema 2 de MEZCLA.md: cotas 1 a 4 de TRES_MAS_UNO §3 para (n, m, H3, H + 2C, V).
# Uso: python3 lema2.py NMIN NMAX MMIN MMAX
# Calcula Phi por programación dinámica y lo compara con la fórmula cerrada (4)-(5).
import sys
from functools import lru_cache
from rejillas import vectores, modelo_por_punto_z3


def phi_dp(cap, npts, C3):
    """max sum v_j con 3 c_j + 2 v_j <= cap, sum c_j = C3, c_j >= 0 enteros."""
    @lru_cache(maxsize=None)
    def f(k, resto):
        if k == 0:
            return 0 if resto == 0 else -10 ** 9
        mejor = -10 ** 9
        for c in range(0, min(resto, cap // 3) + 1):
            mejor = max(mejor, (cap - 3 * c) // 2 + f(k - 1, resto - c))
        return mejor
    return f(npts, C3)


def phi_cerrada(cap, npts, C3):
    q = cap // 3
    if cap % 2 == 0:
        K = 2 * (q // 2)
    else:
        K = q - (1 - (q % 2))
    if cap % 2 == 0:
        om = (C3 % 2) if C3 <= K * npts else C3 - K * npts
    else:
        if C3 <= npts:
            om = npts - C3
        elif C3 <= K * npts:
            om = (C3 - npts) % 2
        else:
            om = C3 - K * npts
    return (npts * cap - 3 * C3 - om) // 2


def main(nmin, nmax, mmin, mmax):
    # 1. Phi: programación dinámica contra la fórmula cerrada
    dif = 0
    casos = 0
    for cap in range(1, 25):
        for npts in range(1, 12):
            for C3 in range(0, npts * (cap // 3) + 1):
                casos += 1
                if phi_dp(cap, npts, C3) != phi_cerrada(cap, npts, C3):
                    dif += 1
    print('Phi: %d casos con capacidad <= 24 y <= 11 puntos; diferencias entre DP y (4)-(5): %d' % (casos, dif))
    # 2. Cotas del Lema 2 en los vectores del filtro
    tot = 0
    mal = []
    for n in range(nmin, nmax + 1):
        for m in range(mmin, mmax + 1):
            for v in vectores(n, m):
                if modelo_por_punto_z3(*v) != 'sat':
                    continue
                _, _, H3, C, H, V = v
                Hp = H + 2 * C
                c1 = 3 * H3 + 2 * Hp + 2 * V <= n * m
                c2 = H3 <= m * (n // 3)
                c3 = Hp <= phi_dp(n, m, H3)
                c4 = V <= n * (m // 2)
                tot += 1
                if not (c1 and c2 and c3 and c4):
                    mal.append((v, c1, c2, c3, c4))
    print('vectores del filtro con n en [%d, %d] y m en [%d, %d]: %d; violan alguna cota: %d %s'
          % (nmin, nmax, mmin, mmax, tot, len(mal), mal[:5]))


if __name__ == '__main__':
    main(*map(int, sys.argv[1:5]))
