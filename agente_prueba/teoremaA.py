"""Verificacion numerica de los lemas y de las hipotesis de los Teoremas A y A' para el Algoritmo D.

ruta_beta(K, k, big):  hipotesis del Teorema A  (S2 y, por par, vida <= beta_j - 2(J-j-1)).
ruta_alfa(K, k, big):  hipotesis del Teorema A' (S2' y, por par, vida <= beta_j - (J-j-1)).
corrida(K, k, big):    corre D y chequea con assert cada desigualdad intermedia de la demostracion.
Cotas a priori (Lema 7): (a) R_{j+1} < k; (c) (n-1)//(j+2); (e) rondas de escalera, c_sombrero.
"""
import sys, bisect
from fractions import Fraction as Fr
from math import comb
from algoD import STANLEY, needs
sys.path.insert(0, STANLEY)


def datos(K, k, big):
    R, J = needs(big)
    n = K + k
    b = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big) + len(big)
    beta = [0] + [R[j - 1] - (R[j] if j < J else 0) for j in range(1, J + 1)]
    return R, J, n, b, beta


def c_sombrero(k, j, Rj1):
    """Lema 7 (e): mayor c >= 0 con k + c + (j+2) C(c,2) <= R_{j+1}. Requiere R_{j+1} >= k."""
    c = 0
    while k + (c + 1) + (j + 2) * comb(c + 1, 2) <= Rj1:
        c += 1
    return c


def cota_escalera(n, k, J, j, Rj1):
    """e_j: cota a priori de las rondas de escalera del nivel j+1 antes de su salida. None si R_{j+1} < k."""
    if Rj1 < k:
        return None
    return min((n - 1) // (j + 2) - 1, c_sombrero(k, j, Rj1))


def _ruta(K, k, big, alfa):
    R, J, n, b, beta = datos(K, k, big)
    if J == 0:
        return True
    if J > K - 2 or J > k - 1:
        return False
    if alfa and k // 2 + J * J > b:
        return False
    if not alfa and k // 2 + (J - 1) * (J + 2) // 2 > b:
        return False
    for j in range(1, J):
        e = cota_escalera(n, k, J, j, R[j])
        if e is None:
            continue
        extra = (J - j) if alfa else 2 * (J - j - 1) + 1
        if e + extra > beta[j]:
            return False
    return True


def ruta_beta(K, k, big):
    """Hipotesis del Teorema A."""
    return _ruta(K, k, big, False)


def ruta_alfa(K, k, big):
    """Hipotesis del Teorema A'."""
    return _ruta(K, k, big, True)


def corrida(K, k, big):
    """Corre D con chequeos. Devuelve info. Lanza AssertionError si falla un lema o si D no termina bien."""
    R, J, n, b, beta = datos(K, k, big)
    area = k * K + comb(k, 2)
    assert area - (2 * R[0] + sum(R[1:])) == b                       # identidad de holgura (F1)
    hb, ha = ruta_beta(K, k, big), ruta_alfa(K, k, big)
    nu = [0] + R[:]
    free = list(range(1, k)) + [k] * K
    p = J; t = 0; z = 0; W = 0; Tw = 0
    life = [0] * (J + 2)
    gapsum = [0] * (J + 2)
    cesc = [0] * (J + 2)   # c_j(t): rondas s < t con |f_{j+1}(s)| < k
    s1 = True        # en toda salida conjunta la diferencia de restos es >= z_t + 1
    alfa = True      # en toda salida, cada resto es menor que su propia fila ofrecida
    while p >= 1:
        t += 1
        m = len(free)
        assert sum(free) == 2 * nu[1] + sum(nu[2:p + 1]) + b - W, "Lema 3: identidad de area"
        for j in range(1, p):
            d = nu[j] - nu[j + 1]
            assert d == beta[j] - gapsum[j]
            assert d >= beta[j] - cesc[j] - z, "Lema 2 (ii): cota de la diferencia"
            if m - 2 - j >= 0:
                assert d - (free[m - 1 - j] - free[m - 2 - j]) >= beta[j] - cesc[j] - 1 - z, "Lema 2 (iii)"
            e = cota_escalera(n, k, J, j, R[j])
            assert (e is None and t == 1) or (e is not None and cesc[j] <= e), "Lema 7: rondas de escalera"
        if ha:
            assert m >= p + 1, "Lema 6': existen todas las filas ofrecidas"
        q = 0
        for j in range(1, p + 1):
            if m - 1 - j < 0: break
            if nu[j] >= free[m - 1 - j]: q = j
            else: break
        if hb or ha:
            assert q == p or nu[q + 1] == 0 or m - 1 - (q + 1) >= 0, "Lema 6: existe la fila del primer nivel que sale"
        offered = {j: (free[m - 1 - j] if m - 1 - j >= 0 else None) for j in range(q + 1, p + 1)}
        zt = z
        if q >= 1:
            if t == 1:
                assert all(free[m - 1 - j] == k for j in range(0, q + 1)), "Lema 1: ronda 1 en el bloque"
            w = free[m - 1] - free[m - 2]
            if free[m - 2] < k: Tw += 1
            else: assert w == 0
            W += w
            for j in range(1, q):
                gapsum[j] += free[m - 1 - j] - free[m - 2 - j]
                if free[m - 2 - j] < k: cesc[j] += 1
            for j in range(1, q + 1):
                nu[j] -= free[m - 1 - j]; life[j] += 1
            del free[m - 1 - q:]
        prev = None; npick = 0
        for j in range(q + 1, p + 1):
            rho = nu[j]
            if prev is not None:
                assert rho < prev or (rho == 0 and prev == 0), "orden de restos"
                if prev - rho < zt + 1: s1 = False
            prev = rho
            if rho == 0: continue
            if offered[j] is None or offered[j] <= rho: alfa = False
            for c in range(2 if j == 1 else 1):
                pos = bisect.bisect_left(free, rho)
                assert pos < len(free), "sin fila para el resto"
                w = free[pos] - rho
                if j >= 2:
                    if s1: assert w <= zt, "Lema 4: desperdicio final <= z_t"
                    if alfa: assert w <= zt + npick, "Lema 4': desperdicio final <= filas reservadas antes"
                    W += w
                del free[pos]; z += 1; npick += 1
            nu[j] = 0
        p = q
        if s1 or alfa:
            assert W <= Tw + comb(J, 2), "Lema 5: cota del desperdicio"
        assert Tw <= k // 2, "Lema 5: rondas con desperdicio"
    assert all(x == 0 for x in nu)
    for j in range(1, J):
        tj = life[j + 1]
        assert (j + 2) * tj <= n - 1, "Lema 7 (c)"
        if R[j] < k: assert tj == 0, "Lema 7 (a)"
    if hb: assert s1, "Teorema A: (S1) en la corrida"
    if ha: assert alfa, "Teorema A': (alfa) en la corrida"
    return {"beta": hb, "alfa": ha, "s1": s1, "alfa_corrida": alfa, "Tw": Tw, "W": W, "b": b, "J": J}


if __name__ == "__main__":
    from virtual_enum import candidates
    from familias import reales, azar
    import random
    modo = sys.argv[1]
    if modo == "adm":
        for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            tot = cb = ca = cu = f2 = f2cu = 0
            for K in range(3, n):
                for big in candidates(n, K):
                    if not any(m >= 3 for m in big): continue
                    info = corrida(K, n - K, big)
                    tot += 1; cb += info["beta"]; ca += info["alfa"]
                    u = info["beta"] or info["alfa"]; cu += u
                    if info["b"] >= n - 1:
                        f2 += 1; f2cu += u
            print("n=%d casos=%d | Teorema A: %d | Teorema A': %d | alguno: %d | con F2: %d, cubiertos: %d, sin cubrir: %d" % (
                n, tot, cb, ca, cu, f2, f2cu, f2 - f2cu), flush=True)
    elif modo == "familias":
        casos = reales([2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19])
        cb = ca = cu = 0
        for name, n, K, big in casos:
            info = corrida(K, n - K, big)
            cb += info["beta"]; ca += info["alfa"]; cu += info["beta"] or info["alfa"]
            if not (info["beta"] or info["alfa"]): print("   no cubierta:", name)
        print("familias reales: %d | Teorema A: %d | Teorema A': %d | alguno: %d" % (len(casos), cb, ca, cu))
        rng = random.Random(7); N = int(sys.argv[2]); cu = al = 0
        for _ in range(N):
            n, K, big = azar(rng, 16, 90)
            info = corrida(K, n - K, big)
            cu += info["beta"] or info["alfa"]; al += info["alfa_corrida"]
        print("al azar: %d | cubiertos por A o A': %d | (alfa) vale en la corrida: %d" % (N, cu, al))
