"""Criterio lateral (primera cadena al final, seccion x=0 de Gamma_Q).

Con Q = N - p, L0 recta maxima de Q (K puntos), k = W-K y
R_j = sum_{L != L0} (|L|-1-j)^+, un rayo de tamanio g >= 3 que empieza
tras un prefijo c es admisible si c >= k, o si g-2 <= J y c < R_{g-2}.
Se busca el mejor orden: cola de rayos con suma <= K (empiezan en >= k),
y el resto por tamanio decreciente desde el origen (orden por plazos).
"""


def R_de_Q(lineasQ_tam):
    L = sorted(lineasQ_tam, reverse=True)
    K = L[0]
    sec = [l - 1 for l in L[1:]]
    J = max(sec) - 1 if sec else 0
    R = [0] * (J + 2)
    for j in range(1, J + 1):
        R[j] = sum(max(m - j, 0) for m in sec)
    return K, J, R


def lateral(W, rayos, lineasQ_tam):
    K, J, R = R_de_Q(lineasQ_tam)
    k = W - K
    largos = sorted([g for g in rayos if g >= 3], reverse=True)
    # probar cada subconjunto "cola" formado por un prefijo de los mayores (heuristica
    # exacta para plazos: la cola conviene con los mayores, que tienen plazos menores)
    import itertools
    n = len(largos)
    for mask in range(1 << min(n, 12)):
        cola = [largos[i] for i in range(min(n, 12)) if mask >> i & 1]
        if sum(cola) > K:
            continue
        resto = [largos[i] for i in range(n) if not (i < 12 and mask >> i & 1)]
        c = 0
        ok = True
        for g in resto:  # decreciente: plazos crecientes
            if c < k and not (g - 2 <= J and c < R[g - 2]):
                ok = False
                break
            c += g
        if ok:
            return True
    return False
