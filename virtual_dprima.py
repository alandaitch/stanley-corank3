"""Algoritmo D' (variante comprimida): implementacion propia del coordinador y verificacion de punta a punta.

El enunciado esta en continuacion-2026-11-27/informe.md, seccion 2. Este codigo no usa el codigo de esa carpeta.
D' paga las ofertas u_i = min(k, f_p + p - i). El Algoritmo D original paga los largos f_i.
Hipotesis numericas del Lema 1 del informe:
  (1) R_i - k <= C(beta_i, 2) - i * beta_i, para 1 <= i <= J;
  (2) b >= floor(k/2) + C(J, 2) + J.
Modos:
  completo nmin nmax : todo multiconjunto admisible. Si valen (1) y (2), D' debe terminar bien.
                       Arma la pila y verifica ideal de orden, pureza y funcion de Hilbert.
  casos              : espacios reales donde falla el Algoritmo G, planos y disenos. Verificacion completa.
  chico areamax      : todos los datos de area chica con J <= min(K-2, k-1). Con (1) y (2), D' debe terminar bien.
"""
import pickle
import sys
from bisect import bisect_left
from math import comb


def algo_dprima(K, k, big):
    """Devuelve la lista de cadenas, o None si D' no termina bien."""
    ms = [m - 1 for m in big if m >= 3]
    if not ms:
        return []
    J = max(ms) - 1
    nu = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]
    free = list(range(1, k)) + [k] * K          # filas libres, orden ascendente
    chains = []
    p = J
    while p >= 1:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            break
        if len(free) < p + 1:
            return None                           # falta la fila f_p
        fp = free[-1 - p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        chain = []
        if q > 0:
            for i in range(1, q + 1):
                assert u[i] <= free[-1 - i]
                chain.append(u[i])
                nu[i] -= u[i]
            del free[len(free) - (q + 1):]
        last = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if last is not None and not (rho < last or rho == last == 0):
                return None
            last = rho
            if rho == 0:
                continue
            if chain and not chain[-1] > rho:
                return None
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, rho)
                if pos == len(free):
                    return None
                del free[pos]
            chain.append(rho)
            nu[i] = 0
        if chain:
            chains.append(chain)
        p = q
    if any(nu[1:]):
        return None
    return chains


def hypotheses(K, k, big):
    """Devuelve (vale (1), vale (2)) para tamanos de rectas `big` (de 3 puntos o mas, distintas de L0)."""
    ms = [m - 1 for m in big]
    J = max(ms) - 1
    area = k * K + comb(k, 2)
    b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
    h1 = True
    for i in range(1, J + 1):
        B = sum(1 for m in ms if m >= i + 1)
        R = sum(max(0, m - i) for m in ms)
        if R - k > comb(B, 2) - i * B:
            h1 = False
    h2 = b >= k // 2 + comb(J, 2) + J
    return h1, h2


if __name__ == "__main__":
    from virtual_labels import check_labels
    from virtual_d import gen, full_check
    mode = sys.argv[1]
    if mode == "completo":
        nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
        for n in range(nmin, nmax + 1):
            tot = hyp = bad_nohyp = ok_nohyp = 0
            for K in range(3, n):
                for big in gen(n, K):
                    if not big:
                        continue
                    tot += 1
                    big = list(big)
                    ch = algo_dprima(K, n - K, big)
                    h1, h2 = hypotheses(K, n - K, big)
                    if h1 and h2:
                        hyp += 1
                        assert ch is not None, ("CONTRAEJEMPLO: D' falla con (1) y (2)", n, K, big)
                    if ch is None:
                        bad_nohyp += 1
                        continue
                    if not (h1 and h2):
                        ok_nohyp += 1
                    check_labels(n, K, big, ch)
                    full_check(n, K, big, ch)
            print("n = %d | admisibles: %d | con (1) y (2): %d, D' termina bien y la pila verifica en todos | sin hipotesis: D' bien en %d, falla en %d"
                  % (n, tot, hyp, ok_nohyp, bad_nohyp), flush=True)
    elif mode == "chico":
        amax = int(sys.argv[2])
        tot = hyp = fail_nohyp = 0
        for K in range(3, 40):
            for k in range(1, 40):
                area = k * K + comb(k, 2)
                if area > amax:
                    break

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
                    ch = algo_dprima(K, k, big)
                    h1, h2 = hypotheses(K, k, big)
                    if h1 and h2:
                        hyp += 1
                        assert ch is not None, ("CONTRAEJEMPLO: D' falla con (1) y (2)", K, k, list(big))
                        check_labels(K + k, K, list(big), ch)
                    elif ch is None:
                        fail_nohyp += 1
        print("area <= %d: %d datos | con (1) y (2): %d (D' termina bien en todos) | D' falla sin hipotesis: %d" % (amax, tot, hyp, fail_nohyp))
    elif mode == "casos":
        cases = []
        data = pickle.load(open("revision/seccion11/fallas_reales.pkl", "rb"))
        seen = set()
        for e in data:
            key = (e[0], tuple(sorted(e[-1], reverse=True)))
            if key in seen:
                continue
            seen.add(key)
            allb = sorted([s for s, c in key[1] for _ in range(c) if s >= 3], reverse=True)
            cases.append(("falla real de G", key[0], allb[0], allb[1:]))
        for q in (2, 3, 4, 5, 7, 8):
            v = q * q + q + 1
            cases.append(("plano proyectivo de orden %d" % q, v, q + 1, [q + 1] * (v - 1)))
            if q >= 3:
                cases.append(("plano afin de orden %d" % q, q * q, q, [q] * (q * q + q - 1)))
        for v, m in ((13, 3), (25, 4), (28, 4), (41, 5), (45, 5), (61, 5), (66, 6)):
            cases.append(("diseno 2-(%d,%d,1)" % (v, m), v, m, [m] * (v * (v - 1) // (m * (m - 1)) - 1)))
        for name, n, K, big in cases:
            h1, h2 = hypotheses(K, n - K, big)
            ch = algo_dprima(K, n - K, big)
            assert ch is not None, ("D' falla", name)
            check_labels(n, K, big, ch)
            full_check(n, K, big, ch)
            print("%s | n = %d | K = %d | (1): %s | (2): %s | D': termina bien, pila verificada" % (name, n, K, h1, h2), flush=True)
