"""Control finito para DMAS1 y DMAS2."""
from collections import Counter
from itertools import product
from math import gcd


def permitido(c, k, x, y, monto):
    """Contacto original para anchos centrales y finales c+x, c+k."""
    m = monto % c
    return not m or k+(y % c or c) >= x+(m-x) % c


def reversible(c, k, r, y):
    """Comprueba los cuatro intercambios al ir y volver por P."""
    a, b, z = (r+2) % c, 0, y % c
    for tau in (2, 0, 0, 2):
        monto = (a-b-tau) % c
        if not permitido(c, k, 2, z-b, monto):
            return False
        a, b = (a-monto) % c, (b+monto) % c
    return (a, b) == ((r+2) % c, 0)


def comparar(c, k, l, r, e):
    y = r-e
    assert reversible(c, k, r, y)
    assert reversible(c, k, r+l, y+2*l)
    assert l % gcd(c, k) == 0


def componentes(c, aristas):
    # Las dos columnas de índices se etiquetan con números de 0 a 2c-1.
    clases = list(range(2*c))
    for x, y in aristas:
        u, v = clases[x], clases[y]
        clases = [u if a == v else a for a in clases]
    return clases


def comprobar_tabla(c, k):
    for r in range(c):
        for e in range(k+1):
            if e == 0 and r in (1, 3 % c):
                continue
            if e == k and r in (1, c-1):
                continue
            assert reversible(c, k, r, r-e)


def divisor_menor(c, k):
    d = gcd(c, k)
    enlaces = []
    for r in range(c):
        comparar(c, k, d, r, d+1)
        if k-d >= 3:
            comparar(c, k, d, r, d+2)
            enlaces.append(((r-d-1) % c, (r-d-2) % c))
        else:
            assert (k, d) in ((3, 1), (4, 2))
            if (r+d) % c not in (1, 3):
                comparar(c, k, d, r, d)
                enlaces.append(((r-d-1) % c, (r-d) % c))
            if r not in (1, c-1):
                comparar(c, k, d, r, d+2)
                enlaces.append(((r-d-1) % c, (r-d-2) % c))
    if (c, k) == (4, 3):
        # Los lados de (2) tienen coeficiente dos en f(1) y g(1).
        v = [0, 1, 0, -1]
        K = [v[(i+1) % 4]-v[i] for i in range(4)]
        assert v[1]-v[-1]-v[2]+v[0] == K[-1]-K[-3] == 2
    else:
        assert len(set(componentes(c, enlaces)[:c])) == 1


def divisor_igual(c, k):
    enlaces = []
    for e, rr in ((k, range(2, k+1+(c >= 3*k))),
                  (k+1, [2]+list(range(4, k+2))), (k+2, [4])):
        for r in rr:
            comparar(c, k, k, r, e)
            enlaces.append((r % c, c+(r+k-e) % c))
    clases = componentes(c, enlaces)
    assert len(set(clases[2:k+2]+clases[c+1:c+k+1+(c >= 3*k)])) == 1


def simplex(c, k):
    n = 0
    # f, g y h equivalen a diferencias de valor de ancho.
    for x in range(k, c-2*k+1):
        for y in range(k, c-x-k+1):
            z = c-x-y
            for q in range(2, k+1):
                totales = Counter()
                for X, Y, Z in ((q, 2, k), (2, q, k), (q, k, 2)):
                    inicial = (x+y, y, 0)
                    fases = list(inicial)
                    for j, m in enumerate((x, x+y, y, -x, z, -y)):
                        i = j % 2
                        assert (fases[i]-fases[i+1]-m) % c == 0
                        if i == 0:
                            assert permitido(c, Z, Y, fases[2]-fases[1], m)
                        fases[i], fases[i+1] = fases[i+1], fases[i]
                        # En el segundo paso x+y equivale a -z.
                        signo = 1 if i == 0 else -1
                        for w, factor in (((X, Y, Z)[i], -1),
                                          ((X, Y, Z)[i+1], 1)):
                            totales[w, (signo*m) % c] += signo*factor
                    assert tuple(fases) == inicial
                assert not any(totales.values())
                n += 3
    return n


def impar_restante(c, k):
    if c != 3*k or k % 2:
        return 0
    x, y, z = k-1, k, k+1
    n = 0
    for q in range(2, k):
        for Y in (2, q):
            fases = [x+y, y, 0]
            for i, m in enumerate((x, x+y, y, -x, z, -y)):
                j = i % 2
                assert (fases[j]-fases[j+1]-m) % c == 0
                if j == 0:
                    assert permitido(c, k, Y, fases[2]-fases[1], m)
                fases[j], fases[j+1] = fases[j+1], fases[j]
            assert fases == [x+y, y, 0]
            n += 1
    return n


def cociente(c, k):
    d = gcd(c, k)
    if d == 1:
        return
    for r in range(c):
        m = r % d
        if d < c and m == 1:
            m = d+1
        assert any((r+i*k) % c == m for i in range(c//d))
        assert permitido(c, k, 2, 1, m)
    if d != c:
        assert permitido(c, k, 2, 1, d)


def grafos(c, k):
    """Calcula directamente la alcanzabilidad en los dos sentidos."""
    n = 0
    for s in range(c):
        esperadas = Counter()
        arcos = {}
        vuelta = {(a, b): [] for a, b in product(range(c), repeat=2)}
        paridades = {}
        for a, b in vuelta:
            z = (s-a-b) % c
            clase = (a % 2+b % 2+z % 2) if gcd(c, k) % 2 == 0 else 0
            esperadas[clase] += 1
            paridades[a, b] = clase
            arcos[a, b] = [(a, z), (a, (z+k) % c)]
            for tau in (0, 2):
                m = a-b-tau
                if permitido(c, k, 2, z-b, m):
                    arcos[a, b].append(((a-m) % c, (b+m) % c))
            for destino in arcos[a, b]:
                vuelta[destino].append((a, b))
        for grafo in (arcos, vuelta):
            vistos = set()
            for v in grafo:
                if v in vistos:
                    continue
                pila = [v]
                previos = len(vistos)
                while pila:
                    u = pila.pop()
                    if u not in vistos:
                        assert paridades[u] == paridades[v]
                        vistos.add(u)
                        pila.extend(grafo[u])
                assert len(vistos)-previos == esperadas[paridades[v]]
        n += len(esperadas)
    return n


if __name__ == "__main__":
    triples = clases = pares = especiales = 0
    for c in range(2, 38):
        for k in range(2, 2*c+1):
            pares += 1
            cociente(c, k)
            if c <= 15:
                clases += grafos(c, k)
            if c == 2 or k == 2:
                continue
            comprobar_tabla(c, k)
            d = gcd(c, k)
            if d < k:
                divisor_menor(c, k)
            elif d < c:
                divisor_igual(c, k)
                triples += simplex(c, k)
                especiales += impar_restante(c, k)
    print(f"2 <= c <= 37, 2 <= k <= 2c, pares de parámetros = {pares}")
    print(f"Circuitos de seis intercambios = {triples}")
    print(f"Circuitos adicionales para c=3k con k par = {especiales}")
    print(f"2 <= c <= 15, clases de fases = {clases}")
    print("Sin discrepancias.")
