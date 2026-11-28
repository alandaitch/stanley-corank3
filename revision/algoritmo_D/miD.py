"""Implementacion independiente del Algoritmo D (a partir del texto de DEMOSTRACION.md, seccion 2)
con chequeo INCONDICIONAL de cada lema de la seccion 3. Revisor adversario."""
from math import comb


class LemaFalso(Exception):
    pass


def c_hat(k, j, Rj1):
    c = 0
    while k + (c + 1) + (j + 2) * comb(c + 1, 2) <= Rj1:
        c += 1
    return c


def e_cota(n, k, j, Rj1):
    return min((n - 1) // (j + 2) - 1, c_hat(k, j, Rj1))


def Rvec(beta):
    J = len(beta)
    R = [0] * (J + 2)
    for j in range(J, 0, -1):
        R[j] = R[j + 1] + beta[j - 1]
    return R


def hip(K, k, beta, b, prima):
    """Hipotesis del Teorema A (prima=False) o A' (prima=True). beta=[beta_1..beta_J]. Supone (F1) aparte."""
    J = len(beta); n = K + k
    if J > K - 2 or J > k - 1:
        return False
    R = Rvec(beta)
    if prima:
        if k // 2 + J * J > b: return False
    else:
        if 2 * (k // 2) + (J - 1) * (J + 2) > 2 * b: return False
    for j in range(1, J):
        if R[j + 1] < k: continue
        e = e_cota(n, k, j, R[j + 1])
        extra = (J - j) if prima else 2 * (J - j - 1) + 1
        if e + extra > beta[j - 1]: return False
    return True


def corre(K, k, beta, b=None, lemas=True):
    """Devuelve dict con ok, motivo, cadenas, y datos de la corrida. Lanza LemaFalso si un lema falla."""
    J = len(beta); n = K + k
    area = k * K + comb(k, 2)
    if b is None:
        b = area - sum((j + 1) * beta[j - 1] for j in range(1, J + 1))
    R = Rvec(beta)
    nu = R[:]                       # nu[1..J]
    free = sorted(list(range(1, k)) + [k] * K, reverse=True)
    reserved = []                   # largos de filas reservadas (todas < k salvo que se reserve una del bloque)
    p = J; t = 0; W = 0; Tw = 0
    gsum = [0] * (J + 2); cesc = [0] * (J + 2); life = [0] * (J + 2)
    usados = [set() for _ in range(J + 3)]   # (O4)
    chains = []
    paso1A = True; paso1Ap = True; alfa = True
    def fail(msg):
        return {"ok": False, "motivo": msg, "t": t, "paso1A": paso1A, "paso1Ap": paso1Ap, "W": W, "Tw": Tw, "b": b}
    while p >= 1:
        t += 1
        f = free                    # descendente
        m = len(f)
        z = len(reserved)
        if lemas:
            if z > J - p: raise LemaFalso(("z_t <= J - p_t", K, k, beta, t))
            if sum(f) != 2 * nu[1] + sum(nu[2:p + 1]) + b - W: raise LemaFalso(("Lema 3", K, k, beta, t))
            if t == 1 and not all(f[i] == k for i in range(J + 1)): raise LemaFalso(("Lema 1", K, k, beta))
            # (O3), (O4) para todo j
            for j in range(0, min(m - 1, J + 1)):
                g = f[j] - f[j + 1]
                rr = [x for x in reserved if f[j + 1] < x < f[j]]
                if f[j + 1] == k:
                    if g != 0: raise LemaFalso(("O3 a", K, k, beta, t, j))
                else:
                    if g != 1 + len(rr): raise LemaFalso(("O3 b", K, k, beta, t, j))
                for x in rr:
                    if x in usados[j]: raise LemaFalso(("O4", K, k, beta, t, j, x))
                    usados[j].add(x)
            for j in range(1, p):
                d = nu[j] - nu[j + 1]
                if d != beta[j - 1] - gsum[j]: raise LemaFalso(("Lema 2 i", K, k, beta, t, j))
                if d < beta[j - 1] - cesc[j] - z: raise LemaFalso(("Lema 2 ii", K, k, beta, t, j))
                if j + 1 < m:
                    if d - (f[j] - f[j + 1]) < beta[j - 1] - cesc[j] - 1 - z: raise LemaFalso(("Lema 2 iii", K, k, beta, t, j))
                # Lema 7 (e) y cota e_j
                if R[j + 1] >= k:
                    if cesc[j] > c_hat(k, j, R[j + 1]): raise LemaFalso(("Lema 7 e", K, k, beta, t, j))
                    if t >= 2 and cesc[j] > e_cota(n, k, j, R[j + 1]): raise LemaFalso(("Lema 7 e_j", K, k, beta, t, j))
                else:
                    if t >= 2: raise LemaFalso(("Lema 7 a", K, k, beta, t, j))
            if Tw > k // 2: raise LemaFalso(("Lema 5 Tw", K, k, beta, t))
            if W > Tw + comb(J, 2): raise LemaFalso(("Lema 5 W", K, k, beta, t, W, Tw))
        # paso 2
        q = 0
        for i in range(1, p + 1):
            if i < m and nu[i] >= f[i]: q = i
            else: break
        if lemas:
            if W <= b - J + 1 and q < p and nu[q + 1] >= 1:
                if not (q + 1 < m and nu[q + 1] < f[q + 1]): raise LemaFalso(("Lema 6 i", K, k, beta, t))
            if W <= b - comb(J + 1, 2) and any(nu[i] > 0 for i in range(1, p + 1)):
                if not m >= p + 1: raise LemaFalso(("Lema 6 ii", K, k, beta, t))
        # pasos 1 / 1' de los teoremas (afirmaciones sobre niveles consecutivos que salen)
        for j in range(q + 1, p):
            d = nu[j] - nu[j + 1]
            if d < z + 1: paso1A = False
            if d < 1: paso1Ap = False
            if j + 1 < m and d < f[j] - f[j + 1]: paso1Ap = False
        ofrecida = {i: (f[i] if i < m else None) for i in range(q + 1, p + 1)}
        chain = []
        if q >= 1:
            w = f[0] - f[1]
            if f[1] < k: Tw += 1
            W += w
            for j in range(1, q):
                gsum[j] += f[j] - f[j + 1]
                if f[j + 1] < k: cesc[j] += 1
            for i in range(1, q + 1):
                chain.append(f[i]); nu[i] -= f[i]; life[i] += 1
            free = f[q + 1:]
        # paso 4
        prev = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if prev is not None and not (rho < prev or (rho == 0 and prev == 0)):
                return fail("orden de restos")
            prev = rho
            if rho == 0: continue
            if ofrecida[i] is None or ofrecida[i] <= rho: alfa = False
            for _ in range(2 if i == 1 else 1):
                cand = [x for x in free if x >= rho]
                if not cand:
                    return fail("sin fila")
                c = min(cand)
                if lemas and c - rho > len(reserved): raise LemaFalso(("Lema 4 ii", K, k, beta, t, i))
                if i >= 2: W += c - rho
                free.remove(c); reserved.append(c)
            chain.append(rho); nu[i] = 0
        p = q
        if chain: chains.append(chain)
        if lemas and p >= 1:
            if W > Tw + comb(J, 2): raise LemaFalso(("Lema 5 W (fin de ronda)", K, k, beta, t, W, Tw))
    if lemas:
        for j in range(1, J):
            if (j + 2) * life[j + 1] > n - 1: raise LemaFalso(("Lema 7 c", K, k, beta))
            if R[j + 1] < k and life[j + 1] != 0: raise LemaFalso(("Lema 7 a fin", K, k, beta))
    assert all(x == 0 for x in nu[1:J + 1])
    return {"ok": True, "cadenas": chains, "paso1A": paso1A, "paso1Ap": paso1Ap, "alfa": alfa, "W": W, "Tw": Tw, "b": b, "rondas": t}


def chequea_E(K, k, beta, chains):
    """(E1), (E2), (E3) en la forma del Corolario 9 (conteo por s)."""
    J = len(beta); n = K + k; R = Rvec(beta)
    sums = [0] * (J + 1)
    cnt = [0] * (k + 2)
    for ch in chains:
        assert 1 <= len(ch) <= J
        for i, lab in enumerate(ch):
            assert 1 <= lab <= k
            sums[i + 1] += lab
            cnt[lab] += 2 if i == 0 else 1
            if i + 1 < len(ch):
                assert lab > ch[i + 1] or (lab == k and ch[i + 1] == k), "E1"
    assert sums[1:] == R[1:J + 1], "E2"
    acc = 0
    for s in range(k, 0, -1):
        acc += cnt[s]
        assert acc <= n - s, "E3"
    return True


def big_de_beta(beta):
    J = len(beta); big = []
    for j in range(J, 0, -1):
        cnt = beta[j - 1] - (beta[j] if j < J else 0)
        big += [j + 2] * cnt
    return big
