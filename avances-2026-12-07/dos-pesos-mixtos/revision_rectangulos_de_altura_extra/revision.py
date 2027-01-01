"""Control de RAEX1 por períodos verticales completos y distancias mínimas."""
from collections import Counter, defaultdict
from itertools import product
from math import gcd


def rectangulo(x, y, copias=1):
    q = Counter()
    for i in range(x+y-1):
        q[i] = copias*min(i+1, x, y, x+y-1-i)
    return q


def histograma(marcas, H, K, c, B):
    """Agrupa abscisas sin marcas y calcula distancias en el cilindro."""
    columnas = defaultdict(list)
    for x, y in marcas:
        assert 1 <= x <= K
        columnas[x].append(y % H)
    assert K in columnas
    xs = sorted(columnas, reverse=True)+[0]
    edades = [K+H]*H
    q = Counter()
    anterior = K
    for x, vecino in zip(xs, xs[1:]):
        ys = sorted(columnas[x])
        assert len(ys) == len(set(ys))
        ys.append(ys[0]+H)
        i = 0
        for y in range(H):
            if ys[i] < y:
                i += 1
            edades[y] = min(edades[y]+anterior-x, ys[i]-y)
        # Entre dos abscisas marcadas cada paso horizontal añade uno.
        for edad, n in Counter(edades).items():
            for j in range(x-vecino):
                q[edad+j] += n
        anterior = x
    assert sum(q.values()) == H*K and max(q) <= B
    assert all(q[i] == len(marcas)*(i+1) for i in range(c))
    return q


def altura_extra(c, b, t):
    p = c+1
    K, H = p+b+t, p*c
    previsto = rectangulo(p, p, c)+rectangulo(b, c, p)+rectangulo(t, c, p)
    for u, d in product(range(c), repeat=2):
        marcas = [(p, i*p) for i in range(c)]
        marcas.extend((p+b, u+i*c) for i in range(p))
        marcas.extend((K, d+i*c) for i in range(p))
        assert histograma(marcas, H, K, c, c+t-2) == previsto


def ciclo(c, b, t, j):
    p, B = c+1, c+t-2
    K = p+b+t
    margen = c*(3+2*B//c)
    bordes = (p, p+b, K)
    marcas = [(c, p), (p, 2*c+1)]
    r = max(0, j-(b-c))
    if not j:
        base = (0, 1-c, 1)
        cima = [2*c+1, 1+c, 1]
        marcas.extend([(p+c, 1), (p+b, 1+c)])
    elif not r:
        base = (0, 1, 1)
        cima = [2*c+1, 1, 1]
    else:
        V = t+(r-t) % c
        base = (0, 1-c+r, 1+r-V)
        cima = [2*c+1, 1, 1+r]
        marcas.extend((p+b+x, 1+r-x) for x in range(r, V, c))
        marcas.append((K, 1+r))

    def ordinarios(i, hasta):
        assert hasta >= cima[i] and (hasta-cima[i]) % c == 0
        marcas.extend((bordes[i], y) for y in range(cima[i]+c, hasta+1, c))
        cima[i] = hasta

    if r:
        # Segundo intercambio de alturas en la pareja terminal.
        r2 = c-r
        V = t+(r2-t) % c
        U = cima[2]+margen
        ordinarios(1, U+V-c)
        ordinarios(2, U)
        marcas.extend((p+b+x, U+V-x) for x in range(r2, V, c))
        marcas.append((K, U+V))
        cima[1:] = [U+V-r2, U+V]
    assert (cima[1]-base[1]) % c == (cima[2]-base[2]) % c == 0
    ordinarios(0, 1+margen+c*(max(cima)//c+1))
    for _ in range(c-1):
        cima[0] += p
        marcas.append((p, cima[0]))
    H = margen+max(y-x for x, y in zip(base, cima))
    assert H % c == 0
    for i in range(3):
        ordinarios(i, base[i]+H)
    q = histograma(marcas, H, K, c, B)
    previsto = Counter()
    for w in (p, b, t):
        previsto.update(rectangulo(w, c, H//c))
    # Los c cambios de la primera fase aportan D_j+(c-1)z^c[p]-R_p.
    previsto.subtract(rectangulo(p, c))
    previsto.update(range(c, 2*c))
    previsto[c+j] += 1
    previsto.update({c+i: c-1 for i in range(p)})
    # El par de IAL conserva su error polinómico aunque su valor sea cero.
    for x in range(b, t):
        for i in range(c):
            previsto[x+i] += (i < r)+(i < c-r)-1
    assert q == previsto, (c, b, t, j)


def ajustes(c):
    """Usa solo h mayor o igual al monto en la primera pareja y el
    intercambio terminal. El criterio no depende de b ni de t."""
    for s in range(c):
        arcos = {}
        inversos = {(a, u): [] for a, u in product(range(c), repeat=2)}
        for a, u in inversos:
            d = (s-a-u) % c
            arcos[a, u] = [(a, d)]
            for tau in (0, 1):
                if ((d-u) % c or c) >= (a-u-tau) % c:
                    arcos[a, u].append(((u+tau) % c, (a-tau) % c))
            for y in arcos[a, u]:
                inversos[y].append((a, u))
        for grafo in (arcos, inversos):
            pila, vistos = [(0, 0)], set()
            while pila:
                x = pila.pop()
                if x not in vistos:
                    vistos.add(x)
                    pila.extend(grafo[x])
            assert len(vistos) == c*c


if __name__ == "__main__":
    for c in range(2, 9):
        ajustes(c)
        ternas = divisor = positivos = extras = 0
        for b in range(c+2, 2*c+1):
            for t in list(range(b, 2*c+3))+[3*c+1]:
                ternas += 1
                divisor += gcd(c, b, t) > 1
                altura_extra(c, b, t)
                extras += c*c
                for j in [0]+list(range(b-c, c)):
                    ciclo(c, b, t, j)
                    positivos += 1
        print(f"c={c}  ternas={ternas}  con_divisor={divisor}  "
              f"ciclos={positivos}  fases_extra={extras}  sin discrepancias")
