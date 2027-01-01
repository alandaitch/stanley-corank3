"""Medias binarias. Control de la construcción, con Python 3.10+ y aserciones."""

from collections import Counter
from itertools import accumulate, combinations
from random import Random


def cortes(w, fila):
    return list(accumulate(sum(w[v] for v in par) for par in fila))[:-1]


def ascendente(n, h):
    """Fila F_h del artículo, puntos exteriores numerados n,...,2n-1."""
    b = 1 << (h.bit_length()-1)
    fila = []
    for l in range(0, n, 2*b):
        fijos = l+b*((l//(2*b)) % 2)
        fila.extend((n+x, n+(x ^ h)) for x in range(fijos, fijos+b))
    assert all(a ^ c == h for a, c in fila)
    assert sorted(x for par in fila for x in par) == list(range(n, 2*n))
    return fila


def preparar(w, n):
    exteriores = w[n:2*n]
    assert exteriores == sorted(exteriores)
    delta = exteriores[-1]-exteriores[0]
    filas = [None]+[ascendente(n, h) for h in range(1, n)]
    gratis = 0
    for t in range(2, n):
        saltos = [b-a for a, b in zip(cortes(w, filas[t-1]), cortes(w, filas[t]))]
        assert 0 <= min(saltos) <= max(saltos) <= w[t]
        d = t & -t
        cantidad = d//2 if d == t else d
        assert max(saltos) <= cantidad*delta <= (n//4)*delta
        gratis += int(w[t] < (n//4)*delta)
    return [None]+[f[::-1] for f in filas[1:]], gratis


def cubrir(G, eje1, eje2, total, cs):
    for v in G:
        assert any(v[eje1] <= c <= total-v[eje2] for c in cs)


def uniforme(w, n, fila):
    m = n//2
    D = sum(w[n:2*n])
    assert sorted(fila[0]) == [n+m-1, n+m]
    palabra = [n+m]+[v for par in fila[1:] for v in sorted(par)]
    orden = [n+m-1]+[v for v in range(n, 2*n-1) if v not in (n+m-1, n+m)]
    x = 0
    G = []
    for v in orden:
        x += w[v]
        if v in palabra:
            palabra.remove(v)
        assert palabra[0] == n+m and palabra[-1] == 2*n-1
        for z in list(accumulate(w[u] for u in palabra))[:-1]:
            G.append((x, D-x-z, z))
    assert len(G) == (n-1)*(n-2)//2
    cubrir(G, 2, 1, D, cortes(w, fila))
    cubrir(G, 0, 1, D, list(accumulate(w[n:2*n]))[:-1])
    return G


def extender(w, n, H):
    S = sum(w[1:n])
    D = sum(w[n:2*n])
    filas, gratis = preparar(w, n)
    G = uniforme(w, n, filas[n-1])
    G = [(x+S, y, z) for x, y, z in G]
    x = S
    for h in range(n-1, 0, -1):
        fila = filas[h]+([tuple(range(h+1, n))] if h+1 < n else [])
        for z in cortes(w, fila):
            G.append((x, D+S-x-z, z))
        x -= w[h]
    assert x == 0
    cs = list(accumulate(w[1:n]))[:-1]
    assert {(x, y) for x, y, z in G if z == D} == {(c, S-c) for c in cs}
    assert all(z <= D for x, y, z in G)
    cubrir(H, 0, 1, S, cs)
    G.extend((x, y, z+D) for x, y, z in H)
    cubrir(G, 0, 1, S+D, list(accumulate(w[1:2*n]))[:-1])
    return G, gratis


def comprobar(w, G):
    """Numerador de cajas por secciones y de la geometría por incidencias."""
    N = sum(w)
    assert len(G) == len(set(G))
    assert all(sum(v) == N and min(v) > 0 for v in G)
    var = sorted({x for x, _, _ in G}, reverse=True)+[0]
    num = Counter()
    for x, prox in zip(var, var[1:]):
        alto = 0
        for y, z in sorted(((y, z) for a, y, z in G if a >= x), reverse=True):
            if z <= alto:
                continue
            for u, signo in ((prox, 1), (x, -1)):
                num[u+alto] += signo
                num[u+y+alto] -= signo
                num[u+z] -= signo
                num[u+y+z] += signo
            alto = z
    m = len(w)-1
    esperado = Counter({0: 1})
    for i, j in combinations(range(1, m+1), 2):
        k = i ^ j
        if k > j:
            esperado[N-w[i]-w[j]-w[k]] -= 1
    for a in w[1:]:
        esperado[N-a] += (m-3)//2
    esperado[N] = -sum(esperado.values())
    assert esperado == num


def ejemplos():
    rng = Random(130)
    for r in range(3, 8):
        tot = excepciones = pasos = 0
        casos = 12 if r < 7 else 4
        for i in range(casos):
            w = [0, 1, 10000, 90000]
            for d in range(2, r):
                n = 1 << d
                if i % 3 == 0:
                    w.extend([7]*n)
                elif i % 3 == 1:
                    w.extend(100000*d+x for x in sorted(rng.sample(range(200), n)))
                else:
                    w.extend(100000*d+x for x in sorted(rng.sample(range(100, 210), n)))
            if i % 3 == 2:
                # Amplitud grande en el último estrato, concentrada en el punto final.
                n = 1 << (r-1)
                w[2*n-1] += 8000
                if r >= 4:
                    w[2] = 12000
            G = []
            for d in range(2, r):
                n = 1 << d
                G, gratis = extender(w, n, G)
                comprobar(w[:2*n], G)
                tot += len(G)
                pasos += 1
                excepciones += gratis
        print("r", r, "casos", casos, "extensiones", pasos, "sitios construidos", tot,
              "centros bajo cota global", excepciones)


if __name__ == "__main__":
    ejemplos()
