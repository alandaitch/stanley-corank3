"""Control 6: cotas elementales propias para tres dobles (y dos dobles).

Rehace sólo con desigualdades elementales, re-derivadas en esta revisión:
  (P) fallo => e <= floor(k/2) + C(J,2) - [colineales] (presupuesto firmado b' = e - 1 + c);
  (X) uniones cruzadas entre A y B: e >= a0 + b0 + x*y - d*min(x,y);
  (I) uniones de cada unitario exterior hacia A: (e - a0)(J+1) >= U(K - t - a);
  (Q) parejas de unitarios exteriores: e(J+2)(J+1) >= U(U - 1 - t(J-1)).
Comprueba que ninguna combinación con J >= 17 (t=3) sobrevive y reporta el máximo V
para cada J sobreviviente, para comparar con la tabla 5,12,...,239 del material.
También verifica las identidades numéricas G(k0) y G'(k0) de DOS_CLASES_DOBLES.
"""
from math import comb, isqrt
import sys
REFINADO = len(sys.argv) > 1


def sobrevive(t, J, k, K):
    # devuelve True si existe (a,b,h,s,c,e) compatible con P, X, I, Q
    if not (K >= J + 2 and k > J):
        return False
    for a in range(0, t + 1):
        if 2 * a > K:
            continue
        U = k - 2 * (t - a)
        if U <= 0:
            continue
        if k - 2 * (t - a) + (t - a) <= 4:  # cuatro exteriores o menos
            continue
        for b in range(0, t + 1):
            for h in (0, 1):
                if h and (a == 0 or b == 0):
                    continue
                if a + b - h > t:
                    continue
                for s in (0, 1):
                    if h + s > 1:
                        continue
                    x = K - 2 * a - s
                    y = J + 2 - 2 * b - s
                    if x < 0 or y < 0:
                        continue
                    d = t - a - b + h
                    a0 = int(a == 0); b0 = int(b == 0)
                    lowX = a0 + b0 + x * y - d * min(x, y)
                    for c in ((0, 1) if t == 3 else (0,)):
                        corr = c if t == 3 else 1  # b' = e-1+c (t=3), b' = e (t=2)
                        E = k // 2 + comb(J, 2) - corr
                        if REFINADO and J >= 2:
                            # T <= (k+1+sqrt(delta2))/3, delta2 <= e + t*(K+k), iterado
                            for _ in range(4):
                                d2 = max(0, E) + t * (K + k)
                                T = min(k // 2, (k + 1 + isqrt(d2)) // 3)
                                E = min(E, T + comb(J, 2) - corr)
                        if E < 0:
                            continue
                        lo = max(lowX, a0 + K - t - a)
                        if lo > E:
                            continue
                        # (I) y (Q) con e = E (son cotas inferiores sobre e)
                        if (E - a0) * (J + 1) < U * (K - t - a):
                            continue
                        if E * (J + 2) * (J + 1) < U * (U - 1 - t * (J - 1)):
                            continue
                        return True
    return False


def barrer(t, Jmax):
    out = {}
    for J in range(1, Jmax + 1):
        vmax = -1
        # k acotado por (Q): para k grande U ~ k y E ~ k/2
        kmax = 1
        while True:
            U = kmax - 2 * t
            E = kmax // 2 + comb(J, 2)
            if U > 0 and E * (J + 2) * (J + 1) < U * (U - 1 - t * (J - 1)):
                break
            kmax += 1
        for k in range(J + 1, kmax + 1):
            E0 = k // 2 + comb(J, 2)
            Kmax = E0 + 2 * t + 2
            Umin = k - 2 * t
            if Umin > 0:  # (I): K <= t + a + E(J+1)/U, con a <= t y U >= k - 2t
                Kmax = min(Kmax, 2 * t + 1 + (E0 * (J + 1)) // Umin)
            for K in range(J + 2, Kmax + 1):
                if sobrevive(t, J, k, K):
                    vmax = max(vmax, k + K - 2 * t)
        out[J] = vmax
    return out


if __name__ == '__main__':
    for J in range(1, 60):
        k0 = J * J + 12 * J + 31
        G = 2 * (k0 - 4) * (k0 - 3 - 2 * J) - (k0 + J * (J - 1)) * (J + 1) * (J + 2)
        assert G == 27 * J ** 3 + 282 * J ** 2 + 1097 * J + 1450
        Gp = 2 * (2 * k0 - 7 - 2 * J) - (J + 1) * (J + 2)
        assert Gp == 3 * J ** 2 + 41 * J + 108
    print('G(k0) y G\'(k0) de DOS_CLASES_DOBLES: identidades correctas para J<60')
    r3 = barrer(3, 50)
    print('tres dobles, máximo V por J con cotas elementales (-1 = ninguno):')
    print(' ', r3)
    r2 = barrer(2, 25)
    print('dos dobles, máximo número de unitarios por J (-1 = ninguno):')
    print(' ', r2)
