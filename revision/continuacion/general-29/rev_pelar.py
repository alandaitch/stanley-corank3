"""Revisión de la sección 5.3 (rigidez con pesos genéricos).

Cuatro puntos en posición general, pesos A=1, B=2, C=4, D=8. Enumera todos los T de 3 caras
de grado 12 cuya clausura tiene la función de Hilbert h, y prueba el pelado.
Pelado (definición del texto, implementada aparte): existe eje v y punto p con todas las caras
de coordenada v >= a_p - 1; la sección v = 0 tiene la función de Hilbert de Q/p; el resto,
bajado a_p, se pela para Q - p. Si Q - p es colineal, el resto debe ser vacío.
"""
import itertools
from math import comb


def h_general(clases, rango, r):
    """h del dual de la matroide con clases paralelas (pesos) y función de rango sobre conjuntos de clases."""
    n = sum(clases)
    R = n - r
    g = [0] * (n + 1)
    k = len(clases)
    for s in range(1, k + 1):
        for U in itertools.combinations(range(k), s):
            if rango(U) < r:
                continue
            pol = [1]
            for p in U:
                f = [0] + [comb(clases[p], c) for c in range(1, clases[p] + 1)]
                nue = [0] * (len(pol) + len(f) - 1)
                for i, x in enumerate(pol):
                    for j, y in enumerate(f):
                        nue[i + j] += x * y
                pol = nue
            for t, x in enumerate(pol):
                g[t] += x
    f = [g[n - i] for i in range(R + 1)]
    return [sum((-1) ** (q - i) * comb(R - i, q - i) * f[i] for i in range(q + 1)) for q in range(R + 1)]


def h_gen3(pesos):
    """Puntos en posición general (sin tres colineales), rango 3."""
    return h_general(pesos, lambda U: min(3, len(U)), 3)


def h_r2(pesos):
    return h_general(pesos, lambda U: min(2, len(U)), 2)


def clausura(T):
    G = set()
    for t in T:
        G.update(itertools.product(*(range(x + 1) for x in t)))
    return G


def hilb(G):
    if not G:
        return []
    dmax = max(sum(m) for m in G)
    h = [0] * (dmax + 1)
    for m in G:
        h[sum(m)] += 1
    return h


def maximos(G):
    return [m for m in G if not any(tuple(m[k] + (k == i) for k in range(3)) in G for i in range(3))]


def pelable(pesos, G):
    """pesos: dict punto -> peso (posición general)."""
    if len(pesos) < 3:
        return not G
    T = maximos(G)
    for v in range(3):
        mn = min(t[v] for t in T)
        for p, ap in pesos.items():
            if ap - 1 > mn:
                continue
            resto_p = {q: a for q, a in pesos.items() if q != p}
            sec = {m for m in G if m[v] == 0}
            # Q/p en posición general: cada otro punto es su propio grupo
            if hilb(sec) != h_r2(list(resto_p.values())):
                continue
            resto = set()
            for m in G:
                if m[v] >= ap:
                    q = list(m); q[v] -= ap
                    resto.add(tuple(q))
            if len(resto_p) == 2:
                if not resto:
                    return True
                continue
            if hilb(resto) != h_gen3(list(resto_p.values())):
                continue
            if pelable(resto_p, resto):
                return True
    return False


def main():
    pesos = {'A': 1, 'B': 2, 'C': 4, 'D': 8}
    h = h_gen3(list(pesos.values()))
    d = len(h) - 1
    print('h =', h, 'd =', d)
    tri = [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]
    certs = []
    for T in itertools.combinations(tri, h[-1]):
        G = clausura(T)
        if len(G) == sum(h) and hilb(G) == h:
            certs.append(T)
    nop = [T for T in certs if not pelable(pesos, clausura(T))]
    print('certificados', len(certs), 'no pelables', len(nop))
    ej = ((3, 9, 0), (7, 1, 4), (11, 0, 1))
    G = clausura(ej)
    print('ejemplo: certificado', hilb(G) == h, 'pelable', pelable(pesos, G))


if __name__ == '__main__':
    main()
