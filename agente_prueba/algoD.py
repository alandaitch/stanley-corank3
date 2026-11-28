"""Algoritmo D (salida descendente). Variante propia de la regla voraz.

Todas las necesidades arrancan activas. Cada ronda arma UNA cadena con filas libres consecutivas.
El nivel j toma la fila j de la ronda si su necesidad alcanza. Si no alcanza, el nivel j y los mas
profundos salen: pagan su resto con una etiqueta final en la menor fila libre que la contiene.
Devuelve (cadenas, info) o (None, motivo).
"""
import bisect

STANLEY = (__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..")))


def needs(big):
    ms = [m - 1 for m in big if m >= 3]
    if not ms:
        return [], 0
    J = max(ms) - 1
    return [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)], J


def algoD(K, k, big):
    R, J = needs(big)
    if J == 0:
        return [], {"rondas": 0}
    nu = [0] + R[:]
    free = list(range(1, k)) + [k] * K      # ascendente
    chains = []
    p = J
    rounds = 0
    min_gap = None
    reserved = 0
    while p >= 1:
        rounds += 1
        m = len(free)
        # filas candidatas: free[m-1] (doble), free[m-2] (nivel 1), ...
        q = 0
        for j in range(1, p + 1):
            if m - 1 - j < 0:
                break
            if nu[j] >= free[m - 1 - j]:
                q = j
            else:
                break
        chain = []
        if q >= 1:
            for j in range(1, q + 1):
                lab = free[m - 1 - j]
                chain.append(lab)
                nu[j] -= lab
            del free[m - 1 - q:]
        # salidas: niveles q+1..p
        prev = None
        for j in range(q + 1, p + 1):
            rho = nu[j]
            if prev is not None and not (rho < prev or (rho == 0 and prev == 0)):
                return None, "orden de restos (ronda %d, nivel %d)" % (rounds, j)
            prev = rho
            if rho == 0:
                continue
            cnt = 2 if j == 1 else 1
            for _ in range(cnt):
                pos = bisect.bisect_left(free, rho)
                if pos >= len(free):
                    return None, "sin fila para el resto (ronda %d, nivel %d)" % (rounds, j)
                del free[pos]
                reserved += 1
            if chain and not (chain[-1] > rho):
                return None, "resto no menor que la etiqueta previa"
            chain.append(rho)
            nu[j] = 0
        for j in range(q + 1, p + 1):
            if nu[j] != 0:
                return None, "resto sin pagar"
        p = q
        if chain:
            chains.append(chain)
        for j in range(1, p):
            g = nu[j] - nu[j + 1]
            if min_gap is None or g < min_gap:
                min_gap = g
    if any(x != 0 for x in nu):
        return None, "necesidad sin pagar"
    return chains, {"rondas": rounds, "min_gap": min_gap, "libres": len(free), "reservadas": reserved}


if __name__ == "__main__":
    import sys
    sys.path.insert(0, STANLEY)
    from virtual_labels import check_labels
    for q in range(2, 14):
        v = q * q + q + 1
        for name, n, K, big in (("PG", v, q + 1, [q + 1] * (v - 1)), ("AG", q * q, q, [q] * (q * q + q - 1))):
            if K < 3:
                continue
            ch, info = algoD(K, n - K, big)
            if ch is None:
                print(name, q, "FALLA:", info)
            else:
                check_labels(n, K, big, ch)
                print(name, q, "ok", info)
