"""Control independiente de UMTX1. Coordenadas desde uno."""
from collections import Counter
from itertools import product
from math import gcd


def enlace(fases, c, Y, Z, etiqueta):
    """Intercambio de la primera pareja. Comprueba ambos contactos."""
    a, u, d = fases
    tau = Y if etiqueta else 0
    r = (a-u-tau) % c
    if r:
        for h, m in (((d-u) % c or c, r), ((d-u-r) % c or c, -r)):
            assert Z+h >= Y+(m-Y) % c
    return (a-r) % c, (u+r) % c, d


def unidad(a, u, d, c, t):
    """Baja la fase central y registra los montos enviados, en orden."""
    inicio = (u, d)
    montos = []
    for _ in range(pow(t, -1, c)):
        for tau in (t, 0):
            r = (u-d-tau) % c
            montos.append(r)
            u, d = (u-r) % c, (d+r) % c
    assert (u, d) == ((inicio[0]-1) % c, (inicio[1]+1) % c)
    return (a, u, d), tuple(montos)


def circuitos(c, t):
    p = c+1
    valores = {}
    for a, u in product(range(c), repeat=2):
        r = (a-u) % c
        inicio = (a, u, (a-2) % c)
        llegada = enlace(inicio, c, p, t, False)
        assert llegada[:2] == (u, a)
        vuelta, k = unidad(*llegada, c, t)
        fin, l = unidad(*inicio, c, t)
        assert enlace(vuelta, c, p, t, True) == fin
        for clave, montos in ((2 % c, k), ((2-r) % c, l)):
            assert valores.setdefault(clave, montos) == montos
        # Los cuatro lados del cuadrado para la segunda pareja de anchos.
        for i, j in product((0, 1), repeat=2):
            x, y = (a+i) % c, (u+j-i*p) % c
            fases = (x, y, (2*a+u-x-y) % c)
            salida = enlace(fases, c, p, t, i)
            assert salida[0] == (u+j) % c
            assert enlace(salida, c, p, t, i) == fases
    assert len(valores) == c


def conectividad(c, Y, t):
    """Recorre el grafo dirigido de ambos órdenes de anchos del §3."""
    for s in range(c):
        previo = {(a, u): [] for a, u in product(range(c), repeat=2)}
        directo = {}
        for a, u in previo:
            d = (s-a-u) % c
            directo[a, u] = [(a, d), (a, (d+t) % c)]
            h = (d-u) % c or c
            if t+h >= Y+(a-u-Y) % c:
                directo[a, u].append((u, a))
            for v in directo[a, u]:
                previo[v].append((a, u))
        for arcos in (directo, previo):
            vistos = set()
            pila = [(0, 0)]
            while pila:
                x = pila.pop()
                if x not in vistos:
                    vistos.add(x)
                    pila.extend(arcos[x])
            assert len(vistos) == c*c


def bloque(c, b, t, j, signo, h):
    """Reconstruye bases, cimas, marcas y numeradores de los errores."""
    p, s = c+1, b-c-1
    if signo < 0:
        r = j+1
        anchos = (b, p, t)
        bases = (r, 0, h)
        cimas = (c, c+r-1, h)
        marcas = {(b+r, c), (b+p, c+r-1)}
        L, Y = b, p
    else:
        anchos = (p, b, t)
        marcas = {(c, p), (p, 2*c+1)}
        L, Y = b, t
        r = 0
        if j == 0:
            bases = (0, 1-c, 1-c+h)
            cimas = (2*c+1, 1+c, 1-c+h)
            marcas.update({(p+c, 1), (p+b, 1+c)})
        elif j == s+1:
            bases, cimas = (0, 1, h), (2*c+1, 1, h)
        else:
            r = j-s-1
            m = (t-r+c-1)//c
            bases, cimas = (0, 1-c+r, 1-c*m), (2*c+1, 1, 1+r)
            marcas.add((p+b+t, 1+r))
            marcas.update((p+b+r+k*c, 1-k*c) for k in range(m))
    previsto = Counter()
    for w, a, e in zip(anchos, bases, cimas):
        for x, y in product(range(w), range(c)):
            previsto[x+y] += e-a
    for w, factor in ((L, -1), (Y, 1)):
        for x, y in product(range(w), range(c)):
            previsto[x+y] += factor*(c*(y < r)-r)
    for x, y in product(range(p), range(c)):
        previsto[x+y] -= signo
    for i in range(c):
        previsto[c+i] += signo*c
    previsto[c+j] += signo*c
    assert all(v >= 0 for v in previsto.values())
    return anchos, bases, cimas, marcas, +previsto


def edades(c, b, t, j, signo, h):
    """Calcula todas las edades por recurrencia desde arriba y la derecha."""
    anchos, bases, cimas, marcas, previsto = bloque(c, b, t, j, signo, h)
    B = c+t-2
    techo = max(cimas)+2*c
    piso = min(bases)-B
    total = sum(anchos)
    datos = []
    for w, a, e in reversed(list(zip(anchos, bases, cimas))):
        datos.extend((dx, a, e) for dx in range(w))
    arriba = [10*total]*(total+2)
    visto = Counter()
    for y in range(techo, piso-1, -1):
        fila = [10*total]*(total+2)
        for x, (dx, a, e) in zip(range(total, 0, -1), datos):
            ordinaria = not (a < y <= e)
            if ordinaria:
                altura = a if y <= a else e
                normal = dx+(altura-y) % c
                marcada = normal == 0
            else:
                marcada = (x, y) in marcas
            d = 0 if marcada else 1+min(arriba[x], fila[x+1])
            fila[x] = d
            if not ordinaria:
                assert 0 <= d <= B
                visto[d] += c
            elif y <= techo-c:
                assert d == normal, (c, b, t, j, signo, h, x, y, d, normal)
        arriba = fila
    assert visto == previsto, (c, b, t, j, signo, h, visto, previsto)
    assert all(visto[i] == c*(i+1)*len(marcas) for i in range(c))
    return sum(bases) % c


def reemplazo(c, b):
    """Cuenta el bloque con una copia vecina y comprueba la cota lineal."""
    H = 2*c-1
    marcas = [(b, c), (b+1, H), (b, H+c), (b+1, 2*H)]
    q = Counter()
    for x, y in product(range(1, b+2), range(1, H+1)):
        edad = min(u+v-x-y for u, v in marcas if u >= x and v >= y)
        q[edad] += 1
    assert max(q) == b+c-2
    assert all(q[i] == 2*(i+1) for i in range(c))
    s = b-c-1
    diferencia = q.copy()
    for x, y in product(range(c), range(b)):
        diferencia[x+y] -= 2
    for i in range(c-1):
        diferencia[b+i] -= 1
    for i in range(s+1):
        diferencia[2*c-1+i] += 1
    assert not any(diferencia.values())
    # Vértices del símplex G=1, E_1+...+E_s=c+1 y todos no negativos.
    for j in range(1, s+1):
        g = [-1]*c
        g[j] += c+1
        W = c*sum(g[1:s+1])
        assert W == c*(c+1-s)
        delta = sum(g[s+1:c-1]) if s < c-1 else -g[c-1]
        assert 2*(2*W+delta) >= 3*W
        assert c*H*W+b*c*(2*W+delta) > b*H*W


if __name__ == "__main__":
    for c in range(2, 9):
        casos = tramos = 0
        for b in range(c+2, 2*c+1):
            reemplazo(c, b)
            for t in range(b, 3*c+2):
                if gcd(c, t) > 1:
                    continue
                casos += 1
                circuitos(c, t)
                for Y in (c+1, b):
                    conectividad(c, Y, t)
                for signo in (-1, 1):
                    for j in range(c):
                        if signo == 1 and 0 < j < b-c:
                            continue
                        sumas = set()
                        libre = signo == -1 or j == 0
                        for h in range(max(1, c-2), c+1) if libre else (1,):
                            tramos += 1
                            base = edades(c, b, t, j, signo, h)
                            sumas.update((base+3*q) % c for q in range(c))
                        if libre:
                            assert len(sumas) == c
        print(f"c={c}  ternas={casos}  tramos={tramos}  sin discrepancias")
