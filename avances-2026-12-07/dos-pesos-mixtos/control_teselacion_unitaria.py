"""Verifique las teselaciones, los árboles y la cota para ternas. Python 3.10+."""
from collections import defaultdict
from functools import cache
from math import atan2


@cache
def nivel(n):
    return tuple((x, y, n-x-y) for x in range(n+1) for y in range(n-x+1))


def domina(x, y):
    return all(a >= b for a, b in zip(x, y))


def teselaciones(n):
    # Guarde cada lista de mínimos por su conjunto de huecos.
    piezas = defaultdict(list)
    for m in range(2, n):
        for b in nivel(n-m):
            pieza = frozenset(v for v in nivel(n-2) if domina(v, b))
            for v in pieza:
                piezas[v].append((b, pieza))
    salida = {}

    def busque(libre, lista):
        if not libre:
            huecos = frozenset(v for v in nivel(n-3) if any(domina(v, b) for b in lista))
            assert huecos not in salida
            salida[huecos] = sorted(lista)
            return
        for b, pieza in piezas[min(libre)]:
            if pieza <= libre:
                busque(libre-pieza, lista+[b])

    busque(set(nivel(n-2)), [])
    return salida


def red(n, sitios):
    # Vecinos más próximos con desempate lexicográfico.
    adj = defaultdict(set)

    def una(v, w):
        adj[v].add(w)
        adj[w].add(v)

    unitarios = True
    for v in sitios:
        for i in range(3):
            j, k = (i+1)%3, (i+2)%3
            lista = [w for w in sitios if w[i] < v[i] and w[j] >= v[j] and w[k] >= v[k]]
            if lista:
                w = min(lista, key=lambda w: (-w[i], w))
            else:
                z = list(v)
                z[j] += z[i]
                z[i] = 0
                w = tuple(z)
            una(v, w)
            unitarios &= v[i]-w[i] == 1
    for i in range(3):
        lado = sorted(v for v in nivel(n) if v[i] == 0)
        for v, w in zip(lado, lado[1:]):
            una(v, w)
    siguiente = {}
    for v, A in adj.items():
        orden = sorted(A, key=lambda w: atan2(w[1]-v[1], w[0]-v[0]))
        for j, w in enumerate(orden):
            siguiente[w, v] = v, orden[j-1]
    extremos = set(siguiente)
    caras = []
    izquierda = {}
    while extremos:
        v = min(extremos)
        ciclo = []
        while v in extremos:
            extremos.remove(v)
            ciclo.append(v)
            v = siguiente[v]
        assert v == ciclo[0]
        area = sum(p[0]*q[1]-q[0]*p[1] for p, q in ciclo)
        if area > 0:
            for e in ciclo:
                izquierda[e] = len(caras)
            caras.append(tuple(min(p[i] for p, q in ciclo) for i in range(3)))
        else:
            assert area == -n*n
    aristas = []
    for (p, q), a in izquierda.items():
        if p < q and (q, p) in izquierda:
            aristas.append((a, izquierda[q, p], tuple(min(x, y) for x, y in zip(p, q))))
    return caras, aristas, unitarios


def arboles(n, caras, aristas):
    for u in nivel(n-2):
        V = {a for a, b in enumerate(caras) if domina(u, b)}
        E = [(i, j) for i, j, b in aristas if domina(u, b)]
        assert len(V) == len(E)+1
        A = {min(V)}
        while True:
            B = A | {w for e in E if A.intersection(e) for w in e}
            if A == B:
                break
            A = B
        assert A == V


def compruebe(n):
    piezas = teselaciones(n)
    todas = nivel(n-3)
    redes = 0
    aceptadas = 0
    for mask in range(1 << len(todas)):
        huecos = frozenset(w for i, w in enumerate(todas) if mask >> i & 1)
        sitios = [tuple(x+1 for x in w) for w in todas if w not in huecos]
        if not sitios:
            assert huecos not in piezas
            continue
        caras, aristas, unidad = red(n, sitios)
        arboles(n, caras, aristas)
        redes += 1
        assert unidad == (huecos in piezas)
        if unidad:
            assert all(sum(b) == n-1 for i, j, b in aristas)
            etiquetas = sorted(b for b in caras if sum(b) <= n-2)
            assert etiquetas == piezas[huecos]
            aceptadas += 1
    assert aceptadas == len(piezas)
    print("n", n, "redes", redes, "árboles", redes*len(nivel(n-2)), "teselaciones", aceptadas)


def ternas():
    # La máscara r de la fila corta prohíbe r y su corrimiento en la fila larga.
    previo = {0: 0}
    for k in range(1, 17):
        nuevo = {}
        for s in range(1 << k):
            if s & (s << 1):
                continue
            nuevo[s] = s.bit_count() + max(t for r, t in previo.items() if not (r | r << 1) & s)
        previo = nuevo
        n = k+2
        maximo = max(nuevo.values())
        H = n*(n-1)//2 - 3*maximo
        if n >= 6:
            assert H >= n-4
        if n >= 8:
            assert H >= n-3
        print("n", n, "máximo de ternas", maximo, "sin cubrir", H)


if __name__ == "__main__":
    for n in range(3, 7):
        compruebe(n)
    ternas()
