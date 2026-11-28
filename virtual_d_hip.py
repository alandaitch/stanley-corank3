"""Controles numericos de la seccion 9 de ALGORITMO_D.md (Teorema A*, Lema SK, Lema F4, Teoremas B* y E).

Modos:
  azar semilla casos : datos al azar con (F1) y (F3). Si valen (S2) y (S1*), el Algoritmo D debe terminar bien.
  chico areamax      : lo mismo, con todos los datos de area chica.
  sk Kmax            : (S2) debe valer con b = max(n - 1, cota SK), para todo K, k, J.
  adm nmin nmax      : multiconjuntos admisibles con (F2) y cota SK. (S2) debe valer. Con J <= 4, (S1*) debe valer.
                       Con k > phi(J), (S1*) debe valer. Cuenta los casos sin cubrir.
"""
import random
import sys
from math import comb
from virtual_d import algo_d, gen


def stats(K, k, big):
    """Devuelve J, b, beta, R. big = tamanos de las rectas de 3 puntos o mas, distintas de L0."""
    ms = [m - 1 for m in big]
    J = max(ms) - 1
    area = k * K + comb(k, 2)
    b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
    beta = [b] + [sum(1 for m in ms if m >= j + 1) for j in range(1, J + 2)]
    R = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 2)]
    return J, b, beta, R


def c_hat(k, j, Rnext):
    c = 0
    while k + (c + 1) + (j + 2) * comb(c + 1, 2) <= Rnext:
        c += 1
    return c


def s2(K, k, J, b):
    return k // 2 + (J - 1) * (J + 2) // 2 <= b


def s1_star(K, k, J, beta, R):
    """(S1*): para cada j, R_(j+1) <= k, o e_j + (J - j) <= beta_j."""
    n = K + k
    for j in range(1, J):
        if R[j + 1] <= k:
            continue
        e = min((n - 1) // (j + 2) - 1, c_hat(k, j, R[j + 1]))
        if e + (J - j) > beta[j]:
            return False
    return True


def phi_ok(k, J):
    """k > (J-1)(J-2) + (J-1/2)^2/6, con enteros."""
    return 24 * k > 24 * (J - 1) * (J - 2) + (2 * J - 1) ** 2


def sk_bound(K, k):
    """Menor entero >= K^2 k / (K + k - 1)."""
    return -((-K * K * k) // (K + k - 1))


def diagonal_ok(k, big):
    return sum(max(0, m - i - 1) for i, m in enumerate(sorted(big, reverse=True))) <= k


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "azar":
        rng = random.Random(int(sys.argv[2]))
        N = int(sys.argv[3])
        tot = hyp = fail_no_hyp = edge = 0
        while tot < N:
            K = rng.randint(4, 22)
            J = rng.randint(1, K - 2)
            k = rng.randint(J + 1, rng.choice([J + 3, 2 * J + 4, J * J + 6, 3 * J * J + 10]))
            area = k * K + comb(k, 2)
            # una recta con m = J + 1 y otras al azar, con sesgo hacia pocas rectas largas
            big = [J + 2]
            left = area - comb(J + 2, 2)
            if left < 0:
                continue
            style = rng.random()
            while left > 0:
                if style < 0.4:
                    m = rng.randint(3, J + 2)
                elif style < 0.7:
                    m = rng.choice([J + 2, J + 2, max(3, J + 1), 3])
                else:
                    m = max(3, min(J + 2, int(rng.expovariate(0.6)) + 3))
                if comb(m, 2) > left or rng.random() < 0.03:
                    break
                big.append(m)
                left -= comb(m, 2)
            # a veces gasta casi toda el area, para tener b chico
            if rng.random() < 0.5:
                while left >= 3:
                    big.append(3)
                    left -= 3
            tot += 1
            J2, b, beta, R = stats(K, k, big)
            assert J2 == J and b >= beta[1]
            ok = algo_d(K, k, big) is not None
            h = s2(K, k, J, b) and s1_star(K, k, J, beta, R)
            if h:
                hyp += 1
                assert ok, ("CONTRAEJEMPLO al Teorema A*", K, k, big)
                if k // 2 + (J - 1) * (J + 2) // 2 == b:
                    edge += 1
            elif not ok:
                fail_no_hyp += 1
        print("al azar: %d | con (S2) y (S1*): %d (D termina bien en todos) | en el borde de (S2): %d | D falla sin hipotesis: %d"
              % (tot, hyp, edge, fail_no_hyp))
    elif mode == "chico":
        amax = int(sys.argv[2])
        tot = hyp = fail_no_hyp = 0
        for K in range(3, 40):
            for k in range(1, 40):
                area = k * K + comb(k, 2)
                if area > amax:
                    break
                # todas las listas decrecientes de tamanos en [3, K] con suma de pares <= area y J <= k - 1
                def rec(prefix, maxsize, left):
                    if prefix:
                        yield prefix
                    for m in range(maxsize, 2, -1):
                        if comb(m, 2) <= left and m - 2 <= k - 1:
                            prefix.append(m)
                            yield from rec(prefix, m, left - comb(m, 2))
                            prefix.pop()
                for big in rec([], K, area):
                    tot += 1
                    J, b, beta, R = stats(K, k, big)
                    ok = algo_d(K, k, big) is not None
                    if s2(K, k, J, b) and s1_star(K, k, J, beta, R):
                        hyp += 1
                        assert ok, ("CONTRAEJEMPLO al Teorema A*", K, k, list(big))
                    elif not ok:
                        fail_no_hyp += 1
        print("area <= %d: %d datos | con (S2) y (S1*): %d (D termina bien en todos) | D falla sin hipotesis: %d" % (amax, tot, hyp, fail_no_hyp))
    elif mode == "sk":
        Kmax = int(sys.argv[2])
        cnt = 0
        for K in range(3, Kmax + 1):
            for k in range(2, K * K + 3 * K):
                b = max(K + k - 1, sk_bound(K, k))
                for J in range(1, min(K - 2, k - 1) + 1):
                    cnt += 1
                    assert s2(K, k, J, b), ("(S2) falla", K, k, J, b)
        print("(S2) vale con b = max(n - 1, cota SK) en %d ternas (K, k, J) con K <= %d" % (cnt, Kmax))
    elif mode == "adm":
        nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
        for n in range(nmin, nmax + 1):
            tot = real = cov = j4 = sparse = 0
            for K in range(3, n):
                k = n - K
                for big in gen(n, K):
                    if not big:
                        continue
                    tot += 1
                    J, b, beta, R = stats(K, k, big)
                    if b < n - 1 or b < sk_bound(K, k):
                        continue
                    real += 1
                    assert diagonal_ok(k, big)
                    assert s2(K, k, J, b), ("(S2) falla", n, K, list(big))
                    h = s1_star(K, k, J, beta, R)
                    if J <= 4:
                        j4 += 1
                        assert h, ("(S1*) falla con J <= 4", n, K, list(big))
                    if phi_ok(k, J):
                        sparse += 1
                        assert h, ("(S1*) falla en el regimen ralo", n, K, list(big))
                    cov += h
            print("n = %d | admisibles: %d | con (F2) y SK: %d | cubiertos por el Teorema A*: %d | sin cubrir: %d | J <= 4: %d | ralos: %d"
                  % (n, tot, real, cov, real - cov, j4, sparse), flush=True)
