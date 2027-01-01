"""Comprobaciones de canjes sin construir una segunda matroide."""
from itertools import combinations, product
from collections import Counter


def evaluar():
    cuentas = 0
    for a, b, k in product(range(1, 10), range(1, 10), range(3, 24)):
        # Diferencias de los términos que cambian al acortar una recta.
        nucleo = Counter({k*b: 1, (k-1)*b: -1, b: 2*k-3, 0: 2-k})
        if k == 3:
            # Coinciden el grupo acortado y los doses.
            assert (k-1)*b == 2*b
        nucleo[2*b] -= k-1
        for c, viejo, nuevo in (
            (a, [k]+[1]*(k-2), [2]*(k-1)),
            (a+b, [1]*(k-1), [k-1])
        ):
            for lista, signo in ((viejo, 1), (nuevo, -1)):
                for j in lista:
                    nucleo[c+b*j] += signo
                    nucleo[c] -= signo
                    nucleo[b*j] -= signo
                    nucleo[0] += signo
        assert not any(nucleo.values())
        cuentas += 1
    print("Identidades de polinomios", cuentas)


def meta(a, b, p, k, s):
    # A contiene tres centros. Las únicas rectas largas son A y
    # el grupo de k exteriores por el centro liviano.
    pesos = [b]*s+[p, a+b, a]
    rectas = [(s, s+1, s+2), tuple(range(k))+(s+2,)]
    pares = set(combinations(range(s+3), 2))
    for r in rectas:
        for ij in combinations(r, 2):
            pares.remove(ij)
    rectas += list(pares)
    n = sum(pesos)
    f = Counter(i for r in rectas for i in r)
    w = [sum(pesos[i] for i in r) for r in rectas]
    def tr(d):
        return (d+1)*(d+2)//2 if d >= 0 else 0
    return [tr(j)-sum(tr(j-n+m) for m in w)
            +sum((f[i]-1)*tr(j-n+v) for i, v in enumerate(pesos))
            for j in range(n-2)]


def realizar(a, b, p, k, s):
    h = meta(a, b, p, k, s)
    # La única parte larga posible de las dos visibles se sitúa
    # al principio de la segunda. El cono usa Z como generador.
    m = {(b*(x+1)-1, b*(y+1)-1, b*(s-2-x-y)-1)
         for x in range(s-2) for y in range(s-2-x)
         if s-3-x-y < s-k+1}
    v = 0
    for eje, alto, forma in [(0, p, [1]*s),
                             (1, a+b, [k-1]+[1]*(s-k+1)),
                             (1, a, [2]*(k-1)+[1]*(s-2*k+2))]:
        c = v
        pares = []
        for l in forma:
            if c:
                pares.append((c, s*b+v-c))
            c += b*l
        assert c == s*b+v
        assert all(any(q[1-eje] < x and q[2] < y for x, y in pares) for q in m)
        m = {tuple(t+alto*(j == eje) for j, t in enumerate(q)) for q in m}
        for x, y in pares:
            q = [alto-1, alto-1, y-1]
            q[1-eje] = x-1
            m.add(tuple(q))
        v += alto
    r = len(h)-1
    assert all(sum(q) == r for q in m)
    # Alturas de las columnas de divisores. Se cuentan por diferencias.
    alturas = [[-1]*(r+1) for _ in range(r+1)]
    for i, j, l in m:
        alturas[i][j] = l
    diferencias = [0]*(r+2)
    for i in range(r, -1, -1):
        for j in range(r-i, -1, -1):
            if i+j < r:
                alturas[i][j] = max(alturas[i][j], alturas[i+1][j], alturas[i][j+1])
            diferencias[i+j] += 1
            diferencias[i+j+1+alturas[i][j]] -= 1
    v = 0
    for i, t in enumerate(h):
        v += diferencias[i]
        assert v == t
    return len(h), len(m), sum(h)


def ensayar():
    veces = total = sitios = masa = 0
    for k, b in product(range(3, 11), range(2, 6)):
        for a, p, s in [(1, 2*b, 2*k-2), (b, 1, 2*k), (b+2, 2*b+3, 2*k+1)]:
            h, m, t = realizar(a, b, p, k, s)
            veces += 1
            total += h
            sitios += m
            masa += t
    print("Ideales", veces, "coeficientes", total, "sitios", sitios, "monomios", masa)


evaluar()
ensayar()
