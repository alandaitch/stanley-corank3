"""Revisión independiente del reparto entre centros. Python 3."""
from collections import Counter
from itertools import accumulate, combinations, product

datos = Counter()


def tr(n):
    return n * (n - 1) // 2


def espacios(n):
    pares = set(combinations(range(n), 2))
    opciones = [t for k in range(n, 2, -1) for t in combinations(range(n), k)]

    def extender(resto, elegidas, i):
        yield elegidas + sorted(resto)
        for j in range(i, len(opciones)):
            p = set(combinations(opciones[j], 2))
            if p <= resto:
                yield from extender(resto - p, elegidas + [opciones[j]], j + 1)
    yield from extender(pares, [], 0)


def tamanos(n):
    def buscar(cola, suma, limite):
        lista = cola + [2] * suma
        if len(lista) >= n:
            k, m = lista[:2]
            if (len(lista) >= (k-1)*(m-1)+2
                    and (len(lista)-1)*(n-1) >= k*k*(n-k)
                    and sum(tr(x-1) for x in lista[1:]) <= tr(n-k)):
                yield lista
        for i in range(3, limite + 1):
            if tr(i) > suma or sum(cola)+i > n+tr(len(cola)+1):
                break
            yield from buscar(cola + [i], suma-tr(i), i)
    yield from buscar([], tr(n), n-1)


def pinturas(ls, todos):
    c = Counter(x for x in ls if x >= 3)
    p = ls.count(2)
    for vec in product(*(range(c[x]+1) for x in c)):
        grandes = [e for x, k in zip(c, vec) for e in [0]*(c[x]-k)+[1]*k]
        for q in range(p+1) if todos else sorted({0, p//2, p}):
            yield grandes + [0]*(p-q)+[1]*q


def algoritmo(n, ls, colores):
    maxima = [max([k for k, c in zip(ls, colores) if c == e] + [2]) for e in (0, 1)]
    turno = sorted([e for e in range(2) if maxima[e] > 2], key=lambda e: -maxima[e])
    if len(turno) == 2:
        j = sum(maxima) - 3
        l = ls[0] - ls[1]
        if len(ls) < (n-1)//2 + tr(j+1) - tr(l+1):
            datos['fuera de (1)'] += 1
            return None
        datos['dos colores grandes'] += 1
    else:
        datos['hasta un color grande'] += 1
    pedidos = [[sum(max(0, k-i-1) for k, c in zip(ls, colores) if c == e)
                for i in range(1, maxima[e]-1)] for e in range(2)]
    libre = set(range(1, n))
    cadenas = []
    while any(pedidos):
        if turno:
            e = turno.pop(0)
        else:
            e = min((e for e in range(2) if pedidos[e]),
                    key=lambda i: (len(pedidos[i]), -sum(pedidos[i])))
        p = len(pedidos[e])
        assert p and len(libre) > p
        tope = sorted(libre)[-1-p] + p
        assert all(x > y > 0 for x, y in zip(pedidos[e], pedidos[e][1:]))
        pagos = []
        for i, h in enumerate(pedidos[e], 1):
            if h < tope - i:
                break
            pagos.append(tope - i)
        q = len(pagos)
        if q:
            for v in [pagos[0]] + pagos:
                r = max(libre)
                assert r >= v
                libre.remove(r)
        for i in range(p-1, q-1, -1):
            v = pedidos[e][i]
            for _ in range(1 + (i == 0)):
                r = min(x for x in libre if x >= v)
                libre.remove(r)
        pagos.extend(pedidos[e][q:])
        assert all(x > y > 0 for x, y in zip(pagos, pagos[1:]))
        cadenas.append((e, pagos))
        difs = [x-y for x, y in zip(pedidos[e], pagos)]
        while difs and difs[-1] == 0:
            difs.pop()
        assert all(x > 0 for x in difs)
        pedidos[e] = difs
    return cadenas


def tabla(n, ls, colores, cadenas):
    filas = [[0]*(n-1)]
    libres = {}
    obliga = {}
    activos = {}
    u = 0
    for e, etiquetas in cadenas:
        filas[0][u] = len(etiquetas) + 1
        libres[u] = list(range(u+1, u+1+len(etiquetas)))
        obliga[u] = e
        activos[u] = etiquetas[:]
        u += 1 + len(etiquetas)
    for j in range(u, n-1):
        filas[0][j] = 1
    for t in range(1, n):
        nueva = filas[-1][:]
        reducir = sorted(u for u, v in activos.items() if v and v[-1] == t)
        if not reducir:
            j = nueva.index(1)
            nueva[j] = 0
        else:
            for u in reducir:
                activos[u].pop()
                nueva[u] -= 1
            for u in reducir[:-1]:
                nueva[libres[u].pop()] = 1
        filas.append(nueva)
    columnas = []
    extra = sum(colores) - sum(obliga.values())
    for j in range(n-1):
        valores = [fila[j] for fila in filas]
        unos = [s for s, v in enumerate(valores) if v == 1]
        if not unos:
            assert not any(valores) and j not in obliga
            continue
        assert len(unos) == 1 + unos[-1] - unos[0]
        inicio = obliga.get(j, 0)
        cuantos = min(len(unos)-(j in obliga), extra)
        extra -= cuantos
        cuantos += inicio
        cambio = unos[0] + (cuantos if inicio else len(unos)-cuantos)
        if cuantos == 0 or cuantos == len(unos):
            columnas.append((int(cuantos != 0), valores))
        else:
            datos['cambios de color'] += 1
            a = (inicio, valores[:cambio]+[0]*(n-cambio))
            b = (1-inicio, [0]*cambio+valores[cambio:])
            perdida = sum(filas[cambio-1][:j]) - sum(filas[cambio][:j])
            columnas.extend([b, a] if perdida else [a, b])
    assert extra == 0
    assert sum(c for c, v in columnas) <= min(n-1, sum(colores))
    requerido = Counter((e, k) for l, e in zip(ls, colores) for k in range(1, l))
    assert Counter((e, k) for e, v in columnas for k in v if k) == requerido
    acum = [0]*n
    for e, v in columnas:
        acum = [x+y for x, y in zip(acum, v)]
        assert all(x-y in (0, 1) for x, y in zip(acum, acum[1:]))
    assert acum == list(range(n-1, -1, -1))
    datos['tablas'] += 1
    return columnas


def comparar(n, lineas, colores, cols, a, w, uniforme):
    # Un centro diferente por recta marcada y ampliación por parejas libres.
    m = max(3, sum(colores))
    W = m*a + n*w
    cid = iter(range(n, n+m))
    largas = [l+((next(cid),) if e else ()) for l, e in zip(lineas, colores)]
    if not uniforme:
        largas += [tuple(range(n, n+m))]
    libres = set(combinations(range(n+m), 2))
    for L in largas:
        pares = set(combinations(L, 2))
        assert pares <= libres
        libres -= pares
    rectas = largas + list(libres)
    pesos = [w]*n + [a]*m
    # Numerador por inclusión-exclusión.
    h = Counter({0: 1})
    cuenta = Counter(i for L in rectas for i in L)
    for L in rectas:
        h[W-sum(pesos[i] for i in L)] -= 1
    for i, p in enumerate(pesos):
        h[W-p] += cuenta[i]-1
    h[W] = -sum(h.values())
    # Reunir los exponentes de cada tramo real de altura de las escaleras.
    ss = Counter()
    for s in range(n):
        partes = [a*e+w*v[s] for e, v in cols if e or v[s]]
        partes += [a]*(m - sum(e for e, v in cols))
        d = sum(partes)
        for i, j in zip(accumulate(partes), [0]+list(accumulate(partes))):
            k = i-j
            x = s*w+j
            y = d-i
            for u, signo in ((x, 1), (x+w, -1)):
                ss[u] += signo
                ss[u+k] -= signo
                ss[u+y] -= signo
                ss[u+k+y] += signo
    if uniforme:
        # Dilatar los monomios de grado <= m-3 de la simplificación.
        for d in range(m-2):
            for i, c in enumerate((1, -3, 3, -1)):
                ss[n*w+(d+i)*a] += c*tr(d+2)
    assert all(ss[i] == h[i] for i in set(ss) | set(h))
    datos['series contrastadas'] += 1


def ejecutar(n, ls, e, lineas=None):
    cadenas = algoritmo(n, ls, e)
    if cadenas is not None:
        cols = tabla(n, ls, e, cadenas)
        if lineas is not None:
            for a, w, uniforme in ((2, 5, False), (3, 1, True)):
                comparar(n, lineas, e, cols, a, w, uniforme)


if __name__ == '__main__':
    for n in range(1, 7):
        vistos = set()
        for lineas in espacios(n):
            datos['geometrías etiquetadas'] += 1
            ls = tuple(map(len, lineas))
            if ls in vistos:
                continue
            vistos.add(ls)
            for e in pinturas(ls, True):
                ejecutar(n, ls, e, lineas)
    for n in range(7, 12):
        for ls in tamanos(n):
            datos['perfiles numéricos'] += 1
            for e in pinturas(ls, False):
                ejecutar(n, ls, e)
    for q in (2, 3, 4, 5, 7):
        n = q*q + q + 1
        for e in (0, 1):
            ejecutar(n, [q+1]*n, [e]*n)
    for k in sorted(datos):
        print(k, datos[k])
    print('OK')
