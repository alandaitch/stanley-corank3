"""Control auxiliar de PEEX1 y PEEX3. Usar Python 3.10 o posterior con aserciones."""

from itertools import accumulate, combinations, product

GIROS = ((0, 1, 2), (1, 2, 0), (2, 0, 1))


def cortes(lista):
    return tuple(accumulate(lista, initial=0))


def caja(dims):
    return product(*(range(1, m+1) for m in dims))


def ideal_y_maximos(dims):
    # Toda sección rectangular es una matriz de alturas no crecientes.
    a, b, c = dims
    h = [c]*(a*b)

    def recorrer(t):
        if t == a*b:
            d = {(i+1, j+1, k) for i in range(a) for j in range(b)
                 for k in range(1, 1+h[i*b+j])}
            yield d, [v for v in sorted(d) if all(
                tuple(v[r]+int(r == i) for r in range(3)) not in d
                for i in range(3))]
            return
        sup = min(h[t-b] if t >= b else c, h[t-1] if t % b else c)
        for h[t] in range(sup+1):
            yield from recorrer(t+1)

    yield from recorrer(0)


def vertices(dims, d):
    # Las esquinas de las caras de corte tienen índices desde cero.
    v = set()
    for i, j, k in GIROS:
        for a in range(1, dims[j]+1):
            for b in range(1, dims[k]+1):
                x = [0]*3
                x[j], x[k] = a, b
                t = 0
                for x[i] in range(1, dims[i]+1):
                    if tuple(x) in d:
                        t += 1
                x[i] = t
                for x[j], x[k] in product((a-1, a), (b-1, b)):
                    v.add(tuple(x))
    return v


def proyectar(v, cs):
    return tuple(cs[j][-1]-cs[j][v[j]]+cs[k][v[k]] for i, j, k in GIROS)


def minimos(intervalos, n):
    # Igualdad de restricciones para cualquier conjunto que contenga 0,n.
    r = []
    y = n
    for a, b in sorted(intervalos, key=lambda ab: (-ab[0], ab[1])):
        if a > 0 and b < y:
            r.append((a, b))
            y = b
    return r


def requisitos(d, u, cs, i, j, k):
    m = len(cs[i])-1
    l, r = cs[k][1], cs[j][-1]-cs[j][-2]
    q = [0]*3
    q[j], q[k] = len(cs[j])-1, 1
    for h in range(m+1):
        t = cs[k][-1]+cs[i][h]
        q[i] = h+1
        if tuple(q) not in d:
            yield t, t+r
        q[i] = h
        if h == 0 or (tuple(q) in d and tuple(q) not in u):
            yield t-l, t


def control_peex1():
    for dims in ((1, 1, 1), (1, 2, 3), (2, 2, 2), (2, 2, 3),
                 (3, 3, 2), (3, 3, 3)):
        nd = nu = ns = 0
        listas = []
        for seed in range(3):
            cs = [cortes([1 if seed == 0 else 1+(7*t+4*i*seed+seed) % 9
                          for t in range(m)]) for i, m in enumerate(dims)]
            listas.append(cs)
        for d, maximos in ideal_y_maximos(dims):
            nd += 1
            vc = vertices(dims, d)
            assert set(maximos) <= vc
            for cs in listas:
                tabla = {x: proyectar(x, cs) for x in vc}
                n = sum(c[-1] for c in cs)
                assert len(set(tabla.values())) == len(tabla)
                for r in range(len(maximos)+1):
                    for u in combinations(maximos, r):
                        nu += 1
                        sitios = [v for x, v in tabla.items() if x not in u and min(v)]
                        ns += len(sitios)
                        for i, j, k in GIROS:
                            a = minimos(((v[j], n-v[k]) for v in sitios), n)
                            b = minimos(requisitos(d, u, cs, i, j, k), n)
                            assert a == b, (dims, cs, d, u, i, a, b)
        print("caja", dims, "ideales", nd, "ensayos", nu, "sitios", ns)


def pegar(hijos, w, ternas, hoja):
    a = [hijos[i][0][i] for i in range(3)]
    cs = [cortes(w[p] for p in orden) for orden in a]
    dims = tuple(map(len, a))
    n = sum(c[-1] for c in cs)
    s = 0 if hoja else 3*dims[0]//2+1
    d = {v for v in caja(dims) if sum(v) <= s}
    u = {v for v in d if sum(v) == s}
    for v in sorted(u):
        ternas.append(tuple(a[i][v[i]-1] for i in range(3)))
    sitios = [proyectar(v, cs) for v in vertices(dims, d)-u]
    sitios = [v for v in sitios if min(v)]
    ordenes, parejas = [], []
    for i, j, k in GIROS:
        sitios.extend(tuple(z[r]+(n-cs[i][-1])*(i == r) for r in range(3))
                      for z in hijos[i][2])
        iz, medio, de = [hijos[l][0][i] for l in (k, i, j)]
        ordenes.append(iz+medio+de)
        if hoja:
            parejas.append([])
        else:
            assert iz[-1] == a[k][0] and de[0] == a[j][-1]
            extras = [(iz[-1], medio[0]), (medio[-1], de[0])]
            parejas.append(hijos[k][1][i]+extras+hijos[j][1][i])
    assert all(ordenes[i][-1] == ordenes[k][0] for i, j, k in GIROS)
    assert all(sum(v) == n for v in sitios) and len(sitios) == len(set(sitios))
    for i, j, k in GIROS:
        cs_i = cortes(w[p] for p in ordenes[i])
        supr = set(parejas[i])
        disponibles = [0, n]+[t for t, par in
                              zip(cs_i[1:-1], zip(ordenes[i], ordenes[i][1:]))
                              if par not in supr]
        assert len(disponibles)+len(supr) == len(cs_i)
        assert all(any(v[j] <= c <= n-v[k] for c in disponibles) for v in sitios)
    return ordenes, parejas, sitios


def arbol(d, puntos, w, ternas):
    if d:
        hijos = [arbol(d-1, puntos, w, ternas) for _ in range(3)]
    else:
        hijos = []
        for j in range(3):
            sub = [next(puntos) for _ in range(2 if j == 0 else 1)]
            listas = [sub[:] for _ in range(3)]
            listas[(j-1) % 3].reverse()
            hijos.append((listas, [[], [], []], []))
    return pegar(hijos, w, ternas, d == 0)


def insertar(ordenes, parejas, sitios, w, ternas):
    b = len(w)-3
    n = sum(w[:b])
    for i, j, k in GIROS:
        lista = ordenes[i]
        p = b+i
        cortes_i = cortes(w[t] for t in lista)
        partes = [c for c, par in zip(cortes_i[1:-1], zip(lista, lista[1:]))
                  if par not in parejas[i]]
        for a, q in parejas[i]:
            ternas.append((a, q, p))
        if j < i:
            partes = [w[b+j]]+[x+w[b+j] for x in partes]
        if k < i:
            partes.append(n-w[b+k])
        assert all(any(v[j] <= t <= n-v[k] for t in partes) for v in sitios)
        sitios = [tuple(v[l]+w[p]*(i == l) for l in range(3)) for v in sitios]
        for t in partes:
            v = [0, 0, 0]
            v[i], v[j], v[k] = w[p], t, n-t
            sitios.append(tuple(v))
        n += w[p]
    return sitios


def comprobar(w, ternas, sitios):
    n, m = sum(w), len(w)
    assert all(sum(v) == n and min(v) > 0 for v in sitios)
    assert len(set(sitios)) == len(sitios)
    pares = {tuple(sorted(par)) for t in ternas for par in combinations(t, 2)}
    assert len(pares) == 3*len(ternas)
    lineas = ternas+[ab for ab in combinations(range(m), 2) if ab not in pares]
    num = [0]*(n+1)
    num[0] = 1
    for linea in lineas:
        num[n-sum(w[p] for p in linea)] -= 1
        for p in linea:
            num[n-w[p]] += 1
    for a in w:
        num[n-a] -= 1
    num[n] = -(1-m+sum(len(t)-1 for t in lineas))
    assert -num[n] == len(sitios)
    # En cada pareja de exponentes, los terceros forman un intervalo inicial.
    filas = [[] for _ in range(n)]
    for x, y, z in sitios:
        filas[x].append((y, z))
    alturas = [0]*n
    dh = [0]*(n+1)
    for x in range(n-2, 0, -1):
        for y, z in filas[x]:
            alturas[y] = max(alturas[y], z)
        z = 0
        for y in range(n-1-x, 0, -1):
            z = max(z, alturas[y])
            dh[x+y-2] += 1
            dh[x+y-2+z] -= 1
    for _ in range(2):
        dh = [a-b for a, b in zip(dh, [0]+dh)]
    assert num == dh
    return min(
        sum(p in t for t in ternas) for p in range(m))


def dimension(m, ternas):
    # Gauss sobre F3. La primera posición de cada fila tiene coeficiente uno.
    pivotes = {}
    for t in ternas:
        f = dict.fromkeys(t, 1)
        while f:
            j = min(f)
            if j not in pivotes:
                pivotes[j] = {q: (b*f[j]) % 3 for q, b in f.items()}
                break
            c = f[j]
            for q, b in pivotes[j].items():
                a = (f.get(q, 0)-c*b) % 3
                if a:
                    f[q] = a
                else:
                    f.pop(q, None)
    return m-len(pivotes)


def control_peex3():
    for d in range(1, 5):
        m = 4*3**d+3
        for w in ([1]*m, [1+(23*q+2*q*q) % 11 for q in range(m)]):
            ternas = []
            datos = arbol(d, iter(range(m-3)), w, ternas)
            sitios = insertar(*datos, w, ternas)
            assert len(ternas) == 2*(9**d-3**d)+6*(2**d-1)
            grado = comprobar(w, ternas, sitios)
            assert grado == 2*(2**d-1)
            assert dimension(m, ternas) == 1
            print("profundidad", d, "puntos", m, "masa", sum(w),
                  "ternas", len(ternas), "grado mínimo", grado, "sitios", len(sitios))


if __name__ == "__main__":
    control_peex1()
    control_peex3()
