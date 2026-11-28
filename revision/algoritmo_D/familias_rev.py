"""Chequeo de los Corolarios C1, C2, C3 y de los Teoremas B, C con cuentas propias. Uso: python3 familias_rev.py SECCION"""
import sys, time
from math import comb
from fractions import Fraction as Fr
sys.path.insert(0, (__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..")) + "/revision/algoritmo_D"))
from miD import corre, hip, chequea_E, Rvec, e_cota, c_hat


def beta_de_tam(n, K, tam):
    """tam = tamanos de TODAS las rectas distintas de L0 con >= 3 puntos o no; devuelve (beta[1..J], b) con b por (F1)."""
    ms = [x - 1 for x in tam]
    J = max(ms) - 1
    beta = [sum(1 for m in ms if m >= j + 1) for j in range(0, J + 1)]
    k = n - K
    assert sum((j + 1) * beta[j] for j in range(J + 1)) == k * K + comb(k, 2), "F1"
    return beta[1:], beta[0]


def teoC(K, k, beta, b):
    J = len(beta); n = K + k
    assert b >= n - 1, "F2"
    assert J <= K - 2 and J <= k - 1, "F3"
    if J == 1: return True
    return k >= J * J - J - 4 and beta[J - 2] >= (n - 1) // 3 + 2 * J - 4


def C1(vrun):
    tot = corr = 0
    for m in range(3, 31):
        v = m * m - m + 1; cnt = 0
        while cnt < 40:
            if (v - 1) % (m - 1) == 0 and (v * (v - 1)) % (m * (m - 1)) == 0:
                B = v * (v - 1) // (m * (m - 1))
                cnt += 1; tot += 1
                K = m; k = v - m; J = m - 2; b = B - 1
                beta = [b] * J
                assert sum((j + 1) * b for j in range(J + 1)) == k * K + comb(k, 2)      # (F1)
                assert b + 1 >= v and v - 1 >= m * (m - 1) and k >= (m - 1) ** 2
                assert teoC(K, k, beta, b), ("C1: no vale Teorema C", v, m)
                assert hip(K, k, beta, b, False), ("C1: no vale Teorema A", v, m)
                if v <= vrun:
                    r = corre(K, k, beta, lemas=(v <= 150)); assert r["ok"] and r["paso1A"]; chequea_E(K, k, beta, r["cadenas"]); corr += 1
            v += 1
    print("C1: %d juegos de parametros; hipotesis de C y de A valen; D corrido en %d" % (tot, corr), flush=True)


def C2(qrun):
    tot = corr = 0
    for q in range(2, 41):
        casos = []
        for s in range(0, q):                      # PG menos s puntos de una recta
            n = q * q + q + 1 - s
            tam = [q + 1] * (q * q + q) if s == 0 else [q + 1] * ((q + 1 - s) * q - 1) + [q] * (s * q) + [q + 1 - s]
            casos.append(("PG", s, n, tam))
        for s in range(1, q + 2):                  # AG mas s impropios
            n = q * q + s
            tam = [q + 1] * (s * q - 1) + [q] * ((q + 1 - s) * q) + ([s] if s >= 2 else [])
            casos.append(("AG", s, n, tam))
        for nom, s, n, tam in casos:
            K = q + 1; k = n - K
            # rectas de 2 puntos: no hay salvo la recta recortada; (F1) lo confirma
            beta, b = beta_de_tam(n, K, tam)
            J = len(beta)
            assert J == q - 1 and n - 1 <= q * q + q and k >= q * q - q, (nom, q, s)
            if J >= 2: assert beta[J - 2] >= q * q + q - 1
            if q >= 3:
                assert teoC(K, k, beta, b), ("C2", nom, q, s)
                assert hip(K, k, beta, b, False), ("C2 A", nom, q, s)
            tot += 1
            if q <= qrun:
                r = corre(K, k, beta, lemas=(q <= 7)); assert r["ok"]; chequea_E(K, k, beta, r["cadenas"]); corr += 1
    print("C2: %d casos (q = 2..40); cuentas del corolario y Teorema C valen (q >= 3); D corrido en %d" % (tot, corr), flush=True)


def C3(qrun):
    tot = corr = 0
    for q in range(2, 61):
        for c in range(3, q + 2):
            n = c * q + 1; K = q + 1; k = n - K
            J = q - 1; b = q * q + c - 1
            beta = [(q * q + c - 1 if j <= c - 2 else c - 1) for j in range(1, J + 1)]
            if q <= 12:
                be2, b2 = beta_de_tam(n, K, [q + 1] * (c - 1) + [c] * (q * q)); assert be2 == beta and b2 == b
            assert b + sum((j + 1) * beta[j - 1] for j in range(1, J + 1)) == k * K + comb(k, 2)   # (F1)
            R = Rvec(beta)
            assert 2 * (k // 2) + (J - 1) * (J + 2) <= 2 * b
            for j in range(1, J):
                if j >= c - 2:
                    assert R[j + 1] == (c - 1) * (q - 1 - j) < k
                elif R[j + 1] >= k:
                    e = e_cota(n, k, j, R[j + 1])
                    assert e + 2 * (J - j - 1) + 1 <= (c * q) // (j + 2) + 2 * (q - j - 2) <= Fr(q * q + q, 3) + 2 * q - 6 <= q * q + 2 <= beta[j - 1]
            assert hip(K, k, beta, b, False), ("C3", q, c)
            tot += 1
            if q <= qrun:
                r = corre(K, k, beta, lemas=(q <= 9)); assert r["ok"] and r["paso1A"]; chequea_E(K, k, beta, r["cadenas"]); corr += 1
    print("C3: %d casos (q = 2..60); cuentas y Teorema A valen; D corrido en %d" % (tot, corr), flush=True)


def TB():
    tot = 0
    for J in range(2, 13):
        kmin = (24 * (J - 1) * (J - 2) + (2 * J - 1) ** 2) // 24 + 1
        assert Fr(kmin) > (J - 1) * (J - 2) + Fr((2 * J - 1) ** 2, 24) >= kmin - 1
        assert 2 * J * J - 2 * J - 2 >= kmin, J            # la implicacion desde k >= 2J^2 - 2J - 2
        for k in list(range(max(J + 1, kmin), max(J + 1, kmin) + 25)) + [200, 1000]:
            for K in (J + 2, J + 3, J + 9, J + 60):
                n = K + k
                for j in range(1, J):
                    d = J - j
                    for beta in range(1, k + 60):
                        if d * beta < k: continue        # R_{j+1} <= d*beta < k: nada que probar
                        tot += 1
                        e = e_cota(n, k, j, d * beta)     # e_j es no decreciente en R_{j+1}: alcanza el maximo
                        assert e + d <= beta, ("Teorema B falla (S1')", J, K, k, j, beta)
        # el umbral es ajustado? con k = kmin - 1 buscar una falla de (S1') (solo informativo)
    print("Teorema B: (S1') vale en %d ternas (J, k, K, j, beta_j) con R_{j+1} maximo" % tot, flush=True)
    for J in range(1, 300):
        for K in (J + 2, J + 3, J + 50):
            k0 = max(J + 1, 2 * J * J - 2 * J - 2)
            for k in range(k0, k0 + 6):
                assert K + k - 1 >= k // 2 + J * J
                assert Fr(k) > (J - 1) * (J - 2) + Fr((2 * J - 1) ** 2, 24)
    for K in range(3, 300):
        n0 = 2 * K * K - 9 * K + 10
        J = K - 2
        assert n0 - K == 2 * J * J - 2 * J - 2
        for JJ in range(1, J + 1):
            assert n0 - K >= 2 * JJ * JJ - 2 * JJ - 2
    print("Teorema B con (F2) y n_0 ok. n_0:", [(K, 2 * K * K - 9 * K + 10) for K in (3, 4, 5, 6, 7, 8, 10, 12)], flush=True)
    for J in range(1, 300):
        k0 = max(J + 1, J * J - J - 4)
        for k in range(k0, k0 + 6):
            for K in (J + 2, J + 5):
                b = K + k - 1
                assert 2 * (k // 2) + (J - 1) * (J + 2) <= 2 * b
    print("Teorema C (S2) ok", flush=True)


if __name__ == "__main__":
    t0 = time.time()
    sec = sys.argv[1]
    if sec == "C1": C1(int(sys.argv[2]))
    if sec == "C2": C2(int(sys.argv[2]))
    if sec == "C3": C3(int(sys.argv[2]))
    if sec == "TB": TB()
    print("%.0fs" % (time.time() - t0))
