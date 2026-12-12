#!/usr/bin/env python3
"""Lema 1 de UNIDADES.md: control aritmético con el modelo por punto del lado de Q.

  python3 lema1.py NMAX

La prueba usa de cada punto q de Q solo esto: d_q = μ - c_q en [0, μ],
2 v_q + 3 t_q <= 2 d_q + 1 y c_q <= λ₂(q). Así Σ λ₂(q) >= Σ c_q = 2C.
Este programa controla una afirmación más fuerte que el Lema 1: 2C >= n(2k + 1),
con el k de FRANJA, §2, caso A, en toda distribución por punto.
Para cada (D, V₃) calcula por programación dinámica el mayor V alcanzable:
k crece con V. No usa (N1) ni (N3): es una relajación.
"""
import sys
import time


def tabla(n, mu, Dmax):
    """best[D][V3] = mayor V con n puntos, cada uno con d en [0, μ] y 2v + 3t <= 2d + 1.

    Solo hace falta D <= Dmax = μ - 2 + 2p, pues δ <= p.
    """
    INF = -1
    T3max = (2 * Dmax + n) // 3
    best = [[INF] * (T3max + 1) for _ in range(Dmax + 1)]
    best[0][0] = 0
    opciones = []
    for d in range(mu + 1):
        for t in range((2 * d + 1) // 3 + 1):
            v = (2 * d + 1 - 3 * t) // 2
            opciones.append((d, t, v))
    for _ in range(n):
        nuevo = [[INF] * (T3max + 1) for _ in range(Dmax + 1)]
        for D in range(Dmax + 1):
            fila = best[D]
            for V3 in range(T3max + 1):
                V = fila[V3]
                if V < 0:
                    continue
                for (d, t, v) in opciones:
                    D2, T2 = D + d, V3 + t
                    if D2 <= Dmax and T2 <= T3max and nuevo[D2][T2] < V + v:
                        nuevo[D2][T2] = V + v
        best = nuevo
    return best


def k_franja(n, mu, delta, V, V3):
    """k de FRANJA, §2: caso A con k = max(k0, ⌈Y/2⌉); caso B con k = 0."""
    m = 2 * mu + 1
    k0 = max(0, -delta)
    Y = 3 * V3 + 2 * V + 4 - m - 6 * delta
    if V3 >= 2 * (delta + k0):
        return max(k0, -(-Y // 2)), Y
    return 0, Y


def main(nmax):
    t0 = time.time()
    casos = con_k = 0
    margen = None
    ejemplo = None
    for n in range(5, nmax + 1, 2):
        p = (n - 1) // 2
        for mu in range(2, n + 1):                      # m >= 5 y (N4)
            best = tabla(n, mu, mu - 2 + 2 * p)
            for delta in range(-(mu // 2) - 2, p + 1):  # δ <= p
                D = mu - 2 + 2 * delta
                if D < 0 or D >= len(best):
                    continue
                C = p * mu + 1 - delta
                for V3 in range(1, len(best[D])):
                    Vmax = best[D][V3]
                    if Vmax < 0:
                        continue
                    # (Y1) en la forma de la prueba: 2⌈Y/2⌉ <= V3 - 2δ cuando k = ⌈Y/2⌉
                    k, Y = k_franja(n, mu, delta, Vmax, V3)
                    casos += 1
                    if k < 1:
                        continue
                    con_k += 1
                    u = 2 * k + 1
                    if k == -(-Y // 2) and 2 * k > V3 - 2 * delta:
                        print("FALLA (Y1)", n, mu, delta, V3, Vmax)
                        return
                    if u > mu - 1:
                        print("FALLA u <= μ - 1", n, mu, delta, V3, Vmax)
                        return
                    if k > p - 1:
                        print("FALLA k <= p - 1", n, mu, delta, V3, Vmax)
                        return
                    m2 = 2 * C - n * u
                    if m2 < 0:
                        print("FALLA 2C >= nu", n, mu, delta, V3, Vmax, k)
                        return
                    if margen is None or m2 < margen:
                        margen, ejemplo = m2, (n, mu, delta, V3, Vmax, k)
    print("n impar de 5 a %d, μ de 2 a n, δ <= p, V₃ >= 1, V máximo" % nmax)
    print("ternas (n, μ, δ, V₃) alcanzables: %d; con k >= 1: %d; fallas: 0" % (casos, con_k))
    print("menor 2C - n(2k + 1): %d en (n, μ, δ, V₃, V, k) = %s" % (margen, ejemplo))
    print("tiempo %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main(int(sys.argv[1]))
