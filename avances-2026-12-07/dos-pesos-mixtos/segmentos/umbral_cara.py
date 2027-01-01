"""Verificador entero para los pisos de la cara de 18 a 1023 puntos.

13 de diciembre de 2026. Codex. Ningún humano revisó este texto.
Uso: python3 umbral_cara.py
"""
from collections import Counter
from math import isqrt


def minimo(suma, cantidad):
    """Mínimo de la suma de x(x-1) con suma dada e índices enteros."""
    p, r = divmod(max(0, suma), cantidad)
    return p * (p - 1) * cantidad + 2 * p * r


def posible(v, K, J, U):
    """Cotas necesarias con L <= U. x es el tamaño secundario menos uno."""
    q = v - K
    if U < max(v, 2 + (K - 1) * (J + 1)):
        return False
    if K * (K - 1) + (U - 1) * (J + 2) * (J + 1) < v * (v - 1):
        return False
    if K * q > (U - 1) * (J + 1):
        return False
    # Fijamos una secundaria de tamaño J+2. El resto da al menos esta suma.
    return J * (J + 1) + minimo(K * q - (J + 1), U - 2) <= q * (q - 1)


def admite(v, K, J, U, i, b):
    """Cotas necesarias para B_i <= b. Elegimos b secundarias y la mayor."""
    if b < 0:
        return False
    if b >= v - 1:
        return True
    # Las demás tienen tamaño <= i. Hay a lo sumo s de ellas.
    s = U - 1 - b
    # I cuenta incidencias en las elegidas. Dos cotas, de cruces y de pares.
    pares = v * (v - 1) - K * (K - 1) - s * i * (i - 1)
    I = K + max(K * (v - K) - s * (i - 1) + b, (pares + J) // (J + 1))
    if I > K + b * (J + 2):
        return False
    # Dos elegidas se cortan en a lo sumo un punto.
    return minimo(I, v) <= b * (b + 1)


def basta(v, K, J, L, U, pisos):
    """Un mismo testigo para las cantidades de rectas entre L y U."""
    margen = L - v
    W = v - 1
    usados = [0] * 6
    for r, h in pisos:
        W -= r
        if not (0 <= 2 * h <= W and W - h >= 2):
            return False
        margen += h - 1
        for i in range(2, r):
            usados[i] += 1
        usados[r] += W - h
        usados[r + 1] += h
    k = W - K
    if k < J or margen < k // 2 + J * (J + 1) // 2:
        return False
    for i in range(2, pisos[-1][0] + 2):
        # Para i > J solo se pide que la cantidad residual no sea negativa.
        pedido = usados[i] + (max(1, (k + i - 1) // (i + 1)) if i <= J else 0)
        if admite(v, K, J, U, i, pedido - 1):
            return False
    return True


def resolver(v, K, J, L, U, cuenta):
    if L > U or not posible(v, K, J, U):
        return
    a, b = (v - 3) // 2, (v - 7) // 2
    for pisos in (((2, a),), ((2, a), (4, b))):
        if basta(v, K, J, L, U, pisos):
            cuenta[tuple(r for r, _ in pisos)] += 1
            return
    # Si no alcanza la cota uniforme, separamos las cantidades de rectas.
    if L < U:
        for t in range(L, U + 1):
            resolver(v, K, J, t, t, cuenta)
        return
    for h in range(a, -1, -1):
        if basta(v, K, J, L, U, ((2, h),)):
            cuenta[2,] += 1
            return
        for r in (4, 3):
            for j in range((v - 3 - r) // 2, -1, -1):
                if basta(v, K, J, L, U, ((2, h), (r, j))):
                    cuenta[2, r] += 1
                    return
    print('Sin cubrir:', v, K, J, L)
    cuenta[()] += 1


def main():
    cuenta = Counter()
    for v in range(18, 1024):
        for K in range(3, 1 + min((v + 1) // 2, isqrt(6 * v))):
            for J in range(1, K - 1):
                U = v + (v - 1 - K) // 2 + J * (J + 1) // 2 - 1
                # El primer piso completo gana a-1 y baja la cota en uno.
                corte = U - (v - 3) // 2
                resolver(v, K, J, max(v, corte + 1), U, cuenta)
                resolver(v, K, J, v, corte, cuenta)
    print('Intervalos por espesores:', sorted(cuenta.items()))
    print('Sin cubrir:', cuenta[()])
    if cuenta[()]:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
