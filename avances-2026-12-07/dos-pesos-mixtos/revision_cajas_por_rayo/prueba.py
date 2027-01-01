"""Pruebas auxiliares de las cotas de CPR. Use Python 3.10 o posterior."""

from fractions import Fraction as FQ
from itertools import combinations, product
from math import factorial


def cuerpo(q):
    # Extensiones cuadráticas y cúbica con polinomios irreducibles.
    p = {4: 2, 8: 2, 9: 3}.get(q, q)

    def suma(x, y):
        if q in (4, 8):
            return x ^ y
        if q == 9:
            return ((x + y) % 3) + 3 * ((x // 3 + y // 3) % 3)
        return (x + y) % q

    def producto(x, y):
        if q in (4, 8):
            v = 0
            while x:
                if x & 1:
                    v ^= y
                x //= 2
                y *= 2
                if y >= q:
                    y ^= q + 3
            return v
        if q == 9:
            a, b = divmod(x, 3)
            c, d = divmod(y, 3)
            return 3 * ((a * d + b * c) % 3) + (b * d - a * c) % 3
        return x * y % q

    F = range(q)
    assert all(len({producto(x, y) for x in F}) == q for y in F if y)
    return p, suma, producto


def verificar_momentos(q, k, r, frec, candidatos):
    if 2*r > q:
        r, frec = q-r, frec[::-1]
    var = r * (q-r)
    u = k * (k-1)
    dos = tres = cuadrados = 0
    for t, n in enumerate(frec):
        # Use indicadores centrados y multiplicados por q.
        x = q*t-r*k
        y = (q-r)**2*t + r*r*(k-t)
        z = (q-r)**3*t - r**3*(k-t)
        dos += n*(x*x-y)
        tres += n*(x**3-3*x*y+2*z)
        cuadrados += n*(x*x-y)**2
    assert dos == 0
    norma = FQ(cuadrados, q*q*u*u*var*var)
    contribucion = sum(FQ(len(s), q-len(s)) for s in candidatos)
    assert contribucion <= norma <= 1 - FQ((k-2)*r, (k-1)*(q-r))
    if max(map(len, candidatos)) >= 2:
        assert r >= k
        assert contribucion <= FQ(q+1-k, q-1)
        assert sum(map(len, candidatos)) < q+1-k
    if k == 2:
        assert contribucion <= norma == 1
        return
    t = FQ(tres, q*q*u*(k-2))
    tau2 = t*t / (var**3)
    at = (q-2*r)*t / (var*var)
    assert at <= FQ(q-2*r, q-r)
    assert contribucion + (k-2)**2 * tau2 / k <= norma
    assert norma <= (1+(k-2)*at)/(k-1)
    if k >= 4 and q >= 2*k and r >= 2:
        assert (1-at)/(k-1) + (k-2)*tau2/k >= FQ(1, q-1)
        assert contribucion <= FQ(q+1-k, q-1)


def planos(q):
    p, suma, producto = cuerpo(q)
    F = range(q)
    lineas = [(m, tuple(suma(b, producto(m, x)) for x in F)) for m in F for b in F]
    casos = ajustados = maximo = 0
    for bits in range(0, 1 << (q - 2)):
        X = [0, 1] + [x for x in range(2, q) if bits >> (x-2) & 1]
        fuera = [x for x in F if x not in X]
        k = len(X)
        m = q + 1 - k
        V = {0}
        for x in X:
            V = {suma(v, producto(j, x)) for j in range(p) for v in V}
        for f in range(2, 1 << q, 2):
            # El centro horizontal conserva el color. El origen tiene color cero.
            r = f.bit_count()
            candidatos = [set(F) for _ in range(m)]
            mixtas = H = 0
            frec = [0] * (k+1)
            por_pendiente = [0] * q
            segundo = 0
            for a, Y in lineas:
                t = sum((f >> Y[x]) & 1 for x in X)
                frec[t] += 1
                x1 = q*((f >> Y[X[0]]) & 1)-r
                segundo += (x1 * (q*t - k*r - x1))**2
                mixtas += t * (k - t)
                por_pendiente[a] += t * (k - t)
                if 0 < t < k:
                    candidatos[-1].discard(a)
                    for i, x in enumerate(fuera):
                        candidatos[i].discard(Y[x])
                else:
                    H += 1
            assert mixtas == k * (k - 1) * r * (q - r)
            h = k * r % q
            assert q * max(por_pendiente) <= k * k * r * (q - r) - h * (q - h)
            verificar_momentos(q, k, r, frec, candidatos)
            assert len(candidatos[-1]) * len(V) <= q
            assert max(map(len, candidatos)) * k <= q
            D = sum(map(len, candidatos))
            assert D <= m
            menor = min(r, q-r)
            var = r*(q-r)
            cota = 1 - FQ((k-2)*menor, (k-1)*(q-menor))
            norma = FQ(segundo, (q*(k-1)*var)**2)
            bessel = sum(FQ(len(g), q-len(g)) for g in candidatos)
            assert bessel <= norma <= cota
            if D == m and m >= 2 and k >= 3:
                assert menor == 1 and all(len(g) == 1 for g in candidatos)
                minoritario = next(y for y in F if (f >> y & 1) == (r < q-r))
                assert candidatos[-1] == {0}
                assert all(g == {minoritario} for g in candidatos[:-1])
            ajustados += D == m
            maximo = max(maximo, D)
            grados = [int(a in candidatos[-1]) + sum(Y[x] in candidatos[i]
                      for i, x in enumerate(fuera)) for a, Y in lineas]
            assert sum(grados) == q * D
            assert sum(t*t for t in grados) == q*D + D*D - sum(len(v)**2 for v in candidatos)
            assert (q * D)**2 <= H * sum(t*t for t in grados)
            casos += 1
    print('orden, casos, igualdades globales, mayor grupo', q, casos, ajustados, maximo)


def intervalos(pesos):
    # Solo se prueban las condiciones locales de los intervalos trasladados.
    M = sum(pesos)
    todos = set()
    for marcas in product(range(5), repeat=len(pesos)):
        if 3 not in marcas:
            continue
        partes = [sum(w for w, i in zip(pesos, marcas) if i == j) for j in range(5)]
        for eje in range(3):
            b = tuple(partes[:3])
            t = tuple(b[j] + (partes[3] if j == eje else M + 1) for j in range(3))
            assert [j for j in range(3) if t[j] <= M] == [eje]
            todos.add((b, t, eje))
    pares = cruzados = 0
    for (a, h, i), (b, t, j) in combinations(todos, 2):
        if all(max(a[k], b[k]) < min(h[k], t[k]) for k in range(3)):
            continue
        assert a != b and (i, h[i]) != (j, t[j])
        if i == j:
            assert max(a[i], b[i]) >= min(h[i], t[i])
        else:
            cruzados += 1
        pares += 1
    print('pesos, cajas, pares disjuntos, ejes distintos', pesos, len(todos), pares, cruzados)


def torneos():
    # Una pareja de grupos, con un punto por rayo y grupo.
    for m in range(3, 8):
        validos = []
        for bits in product(range(2), repeat=2*m):
            if all(bits[i]+bits[m+j] == 1 for i in range(m) for j in range(m) if i != j):
                validos.append(bits)
        assert sorted(validos) == [(0,)*m+(1,)*m, (1,)*m+(0,)*m]
    print('dos grupos, rayos de 3 a 7, dos orientaciones por caso')
    for n in range(3, 7):
        nodos = range(n)
        parejas = tuple(combinations(nodos, 2))
        ternas = tuple(combinations(nodos, 3))
        buenos = 0
        for bits in product(range(2), repeat=len(parejas)):
            arcos = {(a, b) if t else (b, a) for t, (a, b) in zip(bits, parejas)}
            if not all(any(all(u == v or (u, v) in arcos for v in T) for u in T)
                       for T in ternas):
                continue
            orden = sorted(nodos, key=lambda x: sum(v == x for u, v in arcos))
            assert set(combinations(orden, 2)) == arcos
            buenos += 1
        assert buenos == factorial(n)
        print('grupos, torneos, órdenes', n, 2**len(parejas), buenos)


if __name__ == '__main__':
    assert __debug__
    for caso in (2, 3, 4, 5, 7, 8, 9):
        planos(caso)
    intervalos((1, 1, 2, 3))
    intervalos((1, 2, 4, 8))
    torneos()
