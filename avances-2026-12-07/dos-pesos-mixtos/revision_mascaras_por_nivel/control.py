"""Control independiente. Python estándar, sin optimizadores."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate, permutations, product
from math import comb


def cortes(pedidos, huecos):
    # Concavidad y cota superior por mochila fraccionaria.
    t = s = 0
    for b, m in sorted(pedidos, key=lambda p: Fraction(*p), reverse=True):
        t += m
        s += b
        if s > sum(min(t, d)*a for d, a in huecos.items()):
            return False
    assert s == sum(d*a for d, a in huecos.items())
    return True


def exhaustivo(n, grupos):
    # Las alturas se dan por letra, cada grupo en orden no creciente.
    anchos = []
    bloque = []
    for g, alturas in enumerate(grupos):
        for j in range(1, alturas[0]+1):
            anchos.append(sum(h >= j for h in alturas))
            bloque.append(g)
    P = len(anchos)
    ceros = (0,)*P
    ordenes = set(permutations(tuple(g for g, L in enumerate(grupos) for _ in L)))
    estados = [tuple(accumulate(s, initial=0)) for s in product((0, 1), repeat=n-1)]

    @lru_cache(None)
    def pasos(A, h, g):
        sale = []
        for B in estados:
            X = [y-x for x, y in zip(A, B)]
            if min(X) >= 0 and max(X) <= h:
                b = [0]*P
                for j in range(h):
                    b[bloque.index(g)+j] = sum(v > j for v in X)
                sale.append((B, tuple(b)))
        return sale

    @lru_cache(None)
    def candidatos(D):
        hist = Counter(D)
        W = sorted((a for d, a in hist.items() if d > 0), reverse=True)
        cota = [sum(W[:m+P-2]) for m in anchos]
        d = sum(D)
        lista = []
        busca = []

        def elegir(j, falta):
            if j == P:
                if falta == 0 and cortes(list(zip(busca, anchos)), hist):
                    lista.append(tuple(busca))
                return
            alto = min(falta, (n-1)*anchos[j])
            if j and bloque[j-1] == bloque[j]:
                alto = min(alto, busca[-1]*anchos[j]//anchos[j-1]-cota[j])
            bajo = falta if j == P-1 else 0
            for y in range(bajo, alto+1):
                busca.append(y)
                elegir(j+1, falta-y)
                busca.pop()

        elegir(0, d)
        return lista

    total = activas = 0
    for orden in sorted(ordenes):
        letras = [(grupos[g][orden[:a].count(g)], g) for a, g in enumerate(orden)]
        for A in estados:
            # Recorremos todas las tablas permitidas como caminos entre estados.
            tablas = {(A, ceros)}
            for h, g in letras:
                tablas = {(Y, tuple(a+b for a, b in zip(B, C)))
                          for X, B in tablas for Y, C in pasos(X, h, g)}
            for B in estados:
                if any(a > b for a, b in zip(A, B)):
                    continue
                D = tuple(sorted(b-a for a, b in zip(A, B)))
                for p in candidatos(D):
                    assert (B, p) in tablas
                    total += 1
                    activas += any(p[j] and anchos[j-1] > anchos[j]
                                   and bloque[j-1] == bloque[j] for j in range(1, P))
    print('n', n, 'alturas por letra', grupos, 'órdenes', len(ordenes),
          'pedidos', total, 'con menor ancho activo', activas)
    return total, activas


def tablas():
    suma = usadas = 0
    for G in [((2, 1),), ((3, 1),), ((3, 2),), ((3, 2, 1),),
              ((2, 1), (1,)), ((3, 2), (1,)), ((2, 1), (2, 1))]:
        t, u = exhaustivo(6, G)
        suma += t
        usadas += u
    print('Total de pedidos', suma, 'con menor ancho activo', usadas)



def partir(n, K, c, marcado):
    # Invertimos el retiro de máximos mediante búsqueda binaria.
    L = 16*K
    H = sum(u > L for u in c)
    if H == 0:
        return c, []

    def carga(mu):
        r = [min(y-1, mu) if i < H else 0 for i, y in enumerate(c)]
        return sum(c)-sum(r)+c[0]-r[0]

    u = c[0]-1
    if marcado:
        a = L
        while a < u:
            mid = (a+u)//2
            if carga(mid) <= n:
                u = mid
            else:
                a = mid+1
        assert carga(u) <= n and (u == L or carga(u-1) > n)
    r = [min(y-1, u) for y in c[:H]]
    f = [y-r[i] if i < H else y for i, y in enumerate(c)]
    assert sum(f)+f[0] <= n
    assert min(r) >= L and r == sorted(r, reverse=True)
    return f, r


def perfil(n, K, m, listas):
    assert n >= 128*K*K
    A = []
    grupos = []
    for g in range(2):
        c = [sum(v for h, v in listas[g].items() if h > j) for j in range(1, K)]
        if g:
            assert sum(c)+c[0] <= n*m
        f, r = partir(n, K, c, g)
        frecuencia = [n-sum(f)] + f
        assert frecuencia[0] > 0
        X = []
        total = 0
        for i, y in enumerate(frecuencia):
            if y:
                assert i == 0 or frecuencia[i-1] > 0
                total += i*y
                X.extend([i]*y)
                assert 2*total <= i*len(X)
        A.append(X)
        if r:
            grupos.append((g, r))
    assert sum(h*(h-1)*s for C in listas for h, s in C.items()) == n*(n-1)
    D = Counter(i-x-y for i, (x, y) in enumerate(zip(*A)))
    assert min(D) == 0
    z = 2*sum(t*v for t, v in D.items())  # nD en la nota
    assert z >= n*max(max(D), n-1-4*K)
    activos = exceso = 0
    for t in range(z//n, -1, -1):
        exceso += activos
        activos += D[t]
        assert 2*exceso*(z+n) <= (z-n*t)*(z+n-n*t)
    orden = sorted((y for d, y in D.items() if d), reverse=True)
    P = sum(len(r) for _, r in grupos)
    pedidos = []
    bajas = deficit = 0
    for g, r in grupos:
        b = list(accumulate(reversed(r)))[::-1]
        I = [b[j]+(j+1)*v for j, v in enumerate(r)]
        if g:
            assert I[0] <= n*(m-1)+K
        M = (I[0]+n-1)//n
        if g:
            M = min(M, m-1)
        u = M
        for j, v in enumerate(b):
            if j:
                w = max(min(M, (I[j]+n-1)//n),
                        (u*(v+4*K)-1)//(b[j-1]-u)+1)
                assert 1 <= w <= u
                bajas += w < u
                W = sum(orden[:w+P-2])
                assert w*b[j-1] >= u*(v+W)
                u = w
            assert u <= 8*K or n*u*(2*K-1)**(j+1) <= K*v*(2*K)**(j+1)
            assert n*u+K*g >= I[j]
            deficit = max(deficit, I[j]-n*u)
            pedidos.append((v, u))
    assert cortes(pedidos, D)
    return bajas, deficit


def familias():
    geos = sinteticos = bajas = faltas = mayor = 0
    # Espacios afines con retención de una subrecta por recta.
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 13):
        n = q*q
        while n < 128*q*q:
            n *= q
        R = (n-1)//(q-1)
        for u in (0, 1, R//3, R-1, R):
            for alterno in (False, True):
                C = [Counter(), Counter()]
                for j in range(R):
                    r = q if not alterno else q-j % (q-1)
                    C[int(j < u)][r] += n//q
                    C[0][2] += (comb(q, 2)-comb(r, 2))*(n//q)
                a, d = perfil(n, q, max(u, 2), C)
                geos += 1
                bajas += a
                faltas += d > 0
                mayor = max(mayor, d)
    print('Geometrías', geos, 'caídas de ancho', bajas,
          'perfiles con déficit', faltas, 'máximo', mayor)
    bajas = faltas = mayor = 0
    for K in range(3, 21):
        n = 128*K*K+K-1
        for c in (0, 1, 16*K, 16*K+1):
            # Solo pruebas aritméticas. No se requiere geometría.
            C = [Counter({K: c}), Counter({K: n})]
            C[0][2] += comb(n, 2)-(n+c)*comb(K, 2)
            a, d = perfil(n, K, K, C)
            sinteticos += 1
            bajas += a
            faltas += d > 0
            mayor = max(mayor, d)
    print('Perfiles numéricos', sinteticos, 'caídas de ancho', bajas,
          'perfiles con déficit', faltas, 'máximo', mayor)


if __name__ == '__main__':
    tablas()
    familias()
