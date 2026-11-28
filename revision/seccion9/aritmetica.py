"""Aritmetica del Teorema B*, tabla, Proposicion S2 (G(k)) y el ejemplo de 'Que queda abierto'."""
from fractions import Fraction as F
from math import comb
from motor import datos, S1star, S2, ej, phi_ok
from virtual_d import algo_d


def phi(J):
    return (J - 1) * (J - 2) + F(2 * J - 1, 2) ** 2 / 6


# 1. phi creciente en enteros J >= 1, y 6phi(K-2) = 7K^2 - 47K + 78.25
for J in range(1, 400):
    assert phi(J + 1) > phi(J)
for K in range(3, 400):
    assert 6 * phi(K - 2) == 7 * K * K - 47 * K + F(313, 4)
    p = phi(K - 2)
    for k in range(max(1, int(p) - 3), int(p) + 4):
        assert (k > p) == (6 * k >= 7 * K * K - 47 * K + 79)
print("B*: equivalencia entera verificada para K < 400 (cerca del umbral)")

# 2. tabla
tabla = {}
for K in (3, 4, 5, 6, 7, 8, 9, 10, 12):
    n = K + 1
    while 6 * n < 7 * K * K - 41 * K + 79:
        n += 1
    tabla[K] = n
print("menor n cubierto por B*:", tabla)
print("Teorema B (2K^2-9K+10):", {K: 2 * K * K - 9 * K + 10 for K in (5, 6, 7, 8, 9, 10, 12)})
print("Corolario F, J = 5: menor k con k > phi(5):", next(k for k in range(1, 100) if phi_ok(k, 5)))
print("K = 8, J = 6: menor k:", next(k for k in range(1, 100) if phi_ok(k, 6)))

# 3. G(k) de la Proposicion S2: identidad, valores en extremos y G >= 0 en [K, K^2]
for K in range(3, 120):
    G = lambda k: -k * k + (K + 1) ** 2 * k - K * (K - 1) * (K - 3)
    assert G(K) == K * (5 * K - 2) and G(K * K) == K ** 3 + 5 * K * K - 3 * K
    for k in range(K, K * K + 1):
        lhs = 2 * K * K * k - (k + K * (K - 3)) * (K + k - 1)
        assert lhs == G(k) and G(k) >= 0
print("Proposicion S2: G(k) verificada para K < 120")

# 4. ejemplo: 6 rectas de K puntos en posicion general
for K in range(9, 16):
    n = 6 * K - 15
    k = n - K
    big = [K] * 5
    J, b, beta, R = datos(K, k, big)
    s1p = all(R[j + 1] < k or ej(n, k, j, R[j + 1]) + (J - j) <= beta[j] for j in range(1, J))
    print("K=%d: R_2=%d k=%d beta_1=%d | (S1') %s | (S1*) %s | (S2) %s | D %s"
          % (K, R[2], k, beta[1], s1p, S1star(K, k, J, beta, R), S2(k, J, b), algo_d(K, k, big) is not None))
