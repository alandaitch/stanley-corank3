"""Controles directos de DIFERENCIAS.md. Python 3.10 o posterior."""
from itertools import combinations, product
from math import comb
from collections import Counter


def espacios(s):
    """Elegir las rectas largas sin repetir pares. Los restantes son rectas."""
    pts = range(s)
    opciones = [L for k in range(3, s) for L in combinations(pts, k)]

    def recorrer(i, libres, elegidas):
        yield elegidas + tuple(sorted(libres))
        for j in range(i, len(opciones)):
            L = opciones[j]
            pares = set(combinations(L, 2))
            if pares <= libres:
                yield from recorrer(j+1, libres-pares, elegidas+(L,))

    yield from recorrer(0, set(combinations(pts, 2)), ())


def independientes(a, lineas):
    """Contar los complementos generadores por soporte y tamaño, sin usar (1)."""
    n = sum(a)
    r = n-3
    f = [0]*(r+1)
    for k in range(3, len(a)+1):
        for soporte in combinations(range(len(a)), k):
            if any(set(soporte) <= set(L) for L in lineas):
                continue
            coefs = [1]
            for p in soporte:
                tmp = [0]*(len(coefs)+a[p])
                for i, v in enumerate(coefs):
                    for j in range(1, a[p]+1):
                        tmp[i+j] += v*comb(a[p], j)
                coefs = tmp
            for t in range(3, len(coefs)):
                f[n-t] += coefs[t]
    return [sum((-1)**(d-j)*comb(r-j, d-j)*f[j] for j in range(d+1))
            for d in range(r+1)]


def domino(B):
    """Cada par tiene primero la celda que vamos a quitar."""
    filas = Counter(j for i, j in B)
    a = [filas[j] for j in range(len(filas))] + [0]
    pares = []
    while True:
        for j in range(len(a)-2, -1, -1):
            if a[j] == a[j+1] and a[j]:
                a[j] -= 1
                a[j+1] -= 1
                pares.append(((a[j], j), (a[j], j+1)))
                break
            if a[j]-a[j+1] >= 2:
                a[j] -= 2
                pares.append(((a[j], j), (a[j]+1, j)))
                break
        else:
            break
    for d in range(a[0]-2, -1, -2):
        for i in range(d+1):
            pares.append(((i, d-i), (i+1, d-i)))
    celdas = {p for par in pares for p in par}
    assert celdas <= B and len(celdas) == len(pares)*2
    assert 2*len(pares) == len(B)-abs(sum((-1)**(i+j) for i, j in B))
    return pares


def comprobar(a, lineas, h, cuenta):
    n, s, r = sum(a), len(a), sum(a)-3
    w = [sum(a[p] for p in L) for L in lineas]
    e = n-max(w)
    R = sum(sum(p in L for L in lineas)-1 for p in range(s) if a[p] >= 2)
    assert 2*h[r]-h[r-1] == len(w)-1-R
    A = sum((-1)**(r-d)*v for d, v in enumerate(h))
    impares = sum(t % 2 for t in a)
    carga = sum(sum(a[p] % 2 for p in L)//2 for L in lineas)
    assert 2*A == carga-impares//2 and A >= 0
    dif = [x-y for x, y in zip(h, [0]+h)]
    g = [max(0, v) for v in dif]
    for d, v in enumerate(g):
        z = n-d-1
        assert v == max(0, n-z-sum(max(0, u-z) for u in w))
        if dif[d] < 0:
            assert max(dif[d:]) < 0
        for p in range(s):
            if a[p] >= z:
                assert dif[d] == -sum(max(0, sum(min(a[j], z) for j in L)-z)
                                      for L in lineas if p not in L)
    B = {(i, d-i) for d, v in enumerate(g) for i in range(v)}
    assert len(B) == max(h)
    for i, j in B:
        assert i < e and (not i or (i-1, j) in B) and (not j or (i, j-1) in B)
    pares = domino(B)
    b = a.count(2)
    cor = (max(a) <= 2 and sum(max(0, t-3) for t in w) <= n-3
           and (n-9)*e >= 4*b*(s-2))
    if cor:
        cuenta["corolario"] += 1
        assert dif[-2] >= 0 and 2*h[r]-h[r-1] >= e
    if dif[-2] < 0:
        cuenta["varias_caidas"] += 1
        return
    delta = max(0, -dif[-1])
    if delta:
        assert (delta <= len(pares)) == (2*h[r]-h[r-1] >= A)
    if max(a) >= 3:
        assert delta <= len(pares)
    if delta > len(pares):
        cuenta["no_cubre"] += 1
        return
    cuenta["sin_caidas" if not delta else "caida_cubierta"] += 1
    columnas = Counter(i for i, j in B)
    if delta > sum(l//2 for l in columnas.values()):
        cuenta["solo_por_dominos"] += 1
    S = B-{par[0] for par in pares[:delta]}
    nivel = {(i, j, r-i-j) for i, j in S}
    for d in range(r, -1, -1):
        assert len(nivel) == h[d]
        nivel = {(i-(k == 0), j-(k == 1), u-(k == 2)) for i, j, u in nivel
                 for k, val in enumerate((i, j, u)) if val}


def main():
    for s in (3, 4, 5):
        cuenta = Counter()
        for L in espacios(s):
            cuenta["geometrias"] += 1
            for a in product((1, 2, 3), repeat=s):
                if sum(a) < 4:
                    continue
                cuenta["casos"] += 1
                comprobar(a, L, independientes(a, L), cuenta)
        print("s =", s, dict(sorted(cuenta.items())))
    for b in range(3, 1001):
        n, K = 3*b*b+12, b+2
        assert b*(b-1)+comb(b, 2) <= n-3
        assert (n-9)*(n-K) >= 4*b*(n-b-2)
    print("Ejemplo del apartado 5, desigualdades comprobadas para 3 <= b <= 1000.")


if __name__ == "__main__":
    main()
