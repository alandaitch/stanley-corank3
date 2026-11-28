"""D' aplicado directamente a N con un punto pesado (conteos firmados, seccion 6.7).

N: espacio lineal (Wn, rectas) y pesos. R_i se calcula con la masa de las rectas
y con d_p - 1 rectas negativas de tamanio a_p por cada punto pesado.
Devuelve el ideal de la seccion 4 o una excepcion si D' no completa las cadenas.
"""
from teoA import pisos, escalera


def datos_pesados(Wn, rectas, pesos):
    n = sum(pesos)
    wl = [sum(pesos[x] for x in R) for R in rectas]
    i0 = max(range(len(rectas)), key=lambda i: wl[i])
    K = wl[i0]
    k = n - K
    sec = [wl[i] - 1 for i in range(len(rectas)) if i != i0]
    neg = []
    for x in range(Wn):
        if pesos[x] >= 2:
            d = sum(1 for R in rectas if x in R)
            neg += [pesos[x] - 1] * (d - 1)
    J = max(sec) - 1
    R = [0] * (J + 2)
    for i in range(1, J + 1):
        R[i] = sum(max(m - i, 0) for m in sec) - sum(max(m - i, 0) for m in neg)
    return dict(K=K, k=k, J=J, R=R, n=n)


def dprima_d(d, poda=True):
    K, k, J, R = d["K"], d["k"], d["J"], d["R"]
    filas = sorted([k] * K + list(range(1, k)), reverse=True)
    nu = {i: R[i] for i in range(1, J + 1)}
    assert all(v >= 0 for v in nu.values()), "demanda negativa"
    p = J
    cadenas = []
    while p > 0 and any(nu[i] > 0 for i in range(1, p + 1)):
        if len(filas) <= p:
            raise RuntimeError("faltan filas")
        fp = filas[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = {}
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
                cad[i] = u[i]
            filas = filas[q + 1:]
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v > 0:
                cad[i] = v
                for _ in range(2 if i == 1 else 1):
                    cand = [j for j, f in enumerate(filas) if f >= v]
                    if not cand:
                        raise RuntimeError("salida sin fila")
                    filas.pop(cand[-1])
                nu[i] = 0
        if cad:
            labs = [cad[i] for i in sorted(cad)]
            for a_, b_ in zip(labs, labs[1:]):
                if not (a_ > b_ or a_ == b_ == k):
                    raise RuntimeError("cadena no decreciente")
            cadenas.append(labs)
        p = q
        if poda:
            while p > 0 and nu[p] == 0:
                p -= 1
    return cadenas


def ideal_pesado(Wn, rectas, pesos, poda=True):
    d = datos_pesados(Wn, rectas, pesos)
    cad = dprima_d(d, poda)
    P = pisos(d["n"], d, cad)
    G = set()
    for s, comp in enumerate(P, start=1):
        for (x, y) in escalera(comp):
            G.add((x, y, s - 1))
    return G, d, cad
