"""Chequeo aritmetico de los corolarios: las hipotesis de los Teoremas A / A' valen en cada familia.
Trabaja con el vector beta (beta_j = rectas con m_L >= j+1), sin listar las rectas."""
import sys, random
from teoremaA import cota_escalera


def hip(K, k, beta, b, alfa):
    """beta = [beta_1..beta_J]. alfa=False: Teorema A. alfa=True: Teorema A'."""
    J = len(beta); n = K + k
    if J == 0: return True
    if J > K - 2 or J > k - 1: return False
    R = [sum(beta[j:]) for j in range(J)]            # R[j-1] = R_j
    if alfa and k // 2 + J * J > b: return False
    if not alfa and k // 2 + (J - 1) * (J + 2) // 2 > b: return False
    for j in range(1, J):
        e = cota_escalera(n, k, J, j, R[j])
        if e is None: continue
        if e + ((J - j) if alfa else 2 * (J - j - 1) + 1) > beta[j - 1]: return False
    return True


if __name__ == "__main__":
    # (1) disenos 2-(v, m, 1): K = m, J = m - 2, beta_j = b para todo j
    tot = bad = 0
    for m in range(3, 41):
        v = m * m - m + 1; cnt = 0
        while cnt < 60 and v < 200000:
            if (v - 1) % (m - 1) == 0 and (v * (v - 1)) % (m * (m - 1)) == 0:
                b = v * (v - 1) // (m * (m - 1)) - 1
                tot += 1; cnt += 1
                if not hip(m, v - m, [b] * (m - 2), b, False): bad += 1; print("FALLA diseno", v, m)
            v += 1
    print("disenos: %d juegos de parametros (m <= 40, 60 valores de v por m) | hipotesis del Teorema A fallan: %d" % (tot, bad))
    # (2) planos proyectivos y afines de orden q <= 300
    bad = 0
    for q in range(2, 301):
        v = q * q + q + 1
        if not hip(q + 1, v - q - 1, [v - 1] * (q - 1), v - 1, False): bad += 1; print("FALLA PG", q)
        if q >= 3 and not hip(q, q * q - q, [q * q + q - 1] * (q - 2), q * q + q - 1, False): bad += 1; print("FALLA AG", q)
    print("planos de orden 2..300 | hipotesis del Teorema A fallan:", bad)
    # (3) c rectas concurrentes de un plano de orden q
    tot = bad = 0
    for q in range(2, 81):
        for c in range(3, q + 2):
            beta = [q * q + c - 1] * (c - 2) + [c - 1] * (q - 1 - (c - 2))
            tot += 1
            if not hip(q + 1, (c - 1) * q, beta, q * q + c - 1, False): bad += 1; print("FALLA concurrentes", q, c)
    print("rectas concurrentes, q = 2..80: %d casos | hipotesis del Teorema A fallan: %d" % (tot, bad))
    # (4) Teorema B: b >= k//2 + J^2 y k > (J-1)(J-2) + (J-1/2)^2/6 implican las hipotesis del Teorema A'
    rng = random.Random(5); tot = bad = 0
    for _ in range(400000):
        J = rng.randint(1, 14)
        K = J + 2 + rng.choice([0, 0, 1, 3, 10])
        kmin = (24 * (J - 1) * (J - 2) + (2 * J - 1) ** 2) // 24 + 1      # menor entero > (J-1)(J-2) + (J-1/2)^2/6
        k = max(J + 1, kmin) + rng.choice([0, 0, 0, 1, 2, 7, 50])
        beta = sorted([rng.choice([1, 2, 3, 4, rng.randint(1, 4 * J + 4), rng.randint(1, 4 * J + 4), rng.randint(1, k), rng.randint(1, k * k)]) for _ in range(J)], reverse=True)
        b = max(beta[0], k // 2 + J * J) + rng.choice([0, 0, 1, rng.randint(0, k)])
        tot += 1
        if not hip(K, k, beta, b, True): bad += 1; print("FALLA Teorema B", K, k, beta, b)
    print("Teorema B: %d vectores beta al azar | hipotesis del Teorema A' fallan: %d" % (tot, bad))
    # (5) Corolario B1: (F2) y k >= 2J^2 - 2J - 2
    rng = random.Random(8); tot = bad = 0
    for _ in range(400000):
        J = rng.randint(1, 14)
        K = J + 2 + rng.choice([0, 0, 1, 3, 10])
        k = max(J + 1, 2 * J * J - 2 * J - 2) + rng.choice([0, 0, 0, 1, 2, 7, 50])
        beta = sorted([rng.choice([1, 2, 3, 4, rng.randint(1, 4 * J + 4), rng.randint(1, 4 * J + 4), rng.randint(1, k), rng.randint(1, k * k)]) for _ in range(J)], reverse=True)
        b = max(beta[0], K + k - 1) + rng.choice([0, 0, 1, rng.randint(0, k)])
        tot += 1
        if not hip(K, k, beta, b, True): bad += 1; print("FALLA Corolario B1", K, k, beta, b)
    print("Corolario B1: %d vectores beta al azar con (F2) y k >= 2J^2-2J-2 | hipotesis del Teorema A' fallan: %d" % (tot, bad))
    # (6) Teorema C: k >= J^2 - J - 4, beta_{J-1} >= (n-1)//3 + 2J - 4, b >= n - 1
    rng = random.Random(6); tot = bad = 0
    for _ in range(400000):
        J = rng.randint(2, 14)
        K = J + 2 + rng.choice([0, 0, 1, 3, 10])
        k = max(J + 1, J * J - J - 4) + rng.choice([0, 0, 1, 5, 40, 300])
        n = K + k
        low = (n - 1) // 3 + 2 * J - 4
        rest = sorted([low + rng.choice([0, 0, 1, rng.randint(0, n)]) for _ in range(J - 1)], reverse=True)
        beta = rest + [min(rng.randint(1, low + 3), rest[-1])]
        b = max(beta[0], n - 1) + rng.choice([0, 0, 1, rng.randint(0, k)])
        tot += 1
        if not hip(K, k, beta, b, False): bad += 1; print("FALLA Teorema C", K, k, beta, b)
    print("Teorema C: %d vectores beta al azar | hipotesis del Teorema A fallan: %d" % (tot, bad))
