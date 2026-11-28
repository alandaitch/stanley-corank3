"""Lema de estiramiento: si un ideal puro para N(a0) admite un eje t y un corte c
con (i) maximales con v_t >= c y (ii) borde superior X de serie y^a0 T, entonces
todo a >= a0 tiene certificado. T = H_P - (1-y) H_Q = H_{N(a0+1)} - H_{N(a0)} desplazado."""
from verificador import maximales, hilbert


def estirar(G, t, c):
    out = set()
    for v in G:
        if v[t] <= c:
            out.add(v)
        if v[t] >= c:
            w = list(v); w[t] += 1
            out.add(tuple(w))
    return out


def borde(G, t, c):
    X = []
    for v in G:
        if v[t] >= c:
            w = list(v); w[t] += 1; w = tuple(w)
            if w not in G:
                X.append(w)
    return X


def ejes_estirables(G, incremento):
    """incremento: lista de coeficientes de H_{N(a0+1)} - H_{N(a0)}."""
    mx = maximales(G)
    out = []
    for t in range(3):
        cmax = min(v[t] for v in mx)
        for c in range(cmax + 1):
            h = hilbert(set(borde(G, t, c)))
            hh = list(h) + [0] * (len(incremento) - len(h))
            inc = list(incremento) + [0] * (len(hh) - len(incremento))
            if hh == inc:
                out.append((t, c))
    return out
