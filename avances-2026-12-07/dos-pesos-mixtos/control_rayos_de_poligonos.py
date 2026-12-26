"""Comparación del criterio de intervalos con las cláusulas originales."""
from itertools import combinations, product
from math import comb


def sitios(n):
    return [(i, j, n-i-j) for i in range(1, n-1) for j in range(1, n-i)]


def opciones(S):
    # Cada segmento se guarda mediante coordenada fija, mínimos y máximos.
    rayos = []
    for v in S:
        for i in range(3):
            for fijo in ((i+1) % 3, (i+2) % 3):
                bajo = list(v)
                alto = list(v)
                bajo[i] = max((w[i] for w in S
                               if w[fijo] == v[fijo] and w[i] < v[i]), default=0)
                alto[3-fijo-i] += v[i]-bajo[i]
                rayos.append((fijo, bajo, alto))
    return rayos


def cruzan(A, B):
    i, a, b = A
    j, c, d = B
    return c[i] < a[i] < d[i] and a[j] < c[j] < b[j]


def dos_sat(rayos):
    # Clausura transitiva del grafo de implicaciones.
    h = len(rayos)
    R = [0]*h
    largos = [x for x, (_, a, b) in enumerate(rayos) if sum(b)-sum(a) > 2]
    for x, y in combinations(largos, 2):
        if cruzan(rayos[x], rayos[y]):
            R[x] |= 1 << (y ^ 1)
            R[y] |= 1 << (x ^ 1)
    activos = [x for x, fila in enumerate(R) if fila]
    for z in activos:
        bit = 1 << z
        for x in activos:
            if R[x] & bit:
                R[x] |= R[z]
    for x in range(0, h, 2):
        if R[x] >> (x+1) & 1 and R[x+1] >> x & 1:
            return False
    return True


def intervalos(n, S):
    # -1 si falla el umbral, 0 si falla la propagación, 1 si existe partición.
    grupos = {}
    decision = []
    for v in S:
        for i in range(3):
            j, k = (i+1) % 3, (i+2) % 3
            anchos = [v[i], v[i]]
            theta = 0
            for w in S:
                if w[i] >= v[i]:
                    continue
                if w[j] == v[j]:
                    anchos[0] = min(anchos[0], w[k]-v[k])
                if w[k] == v[k]:
                    anchos[1] = min(anchos[1], w[j]-v[j])
                if w[j] > v[j] and w[k] > v[k]:
                    theta = max(theta, w[i])
            t = v[i]-min(anchos)
            if t < theta:
                return -1, None
            h = len(decision)
            decision.append(int(anchos[0] > anchos[1]))
            if t == theta:
                grupos.setdefault((i, t), []).append(
                    (v[j], n-t-v[k], h, anchos[0] < anchos[1]))
    for lista in grupos.values():
        lista.sort()
        for l, r, h, _ in lista:
            if decision[h]:
                for L, R, H, forzado in lista:
                    if l < L < r < R:
                        if forzado:
                            return 0, None
                        decision[H] = 1
    return 1, decision



def filtros(S):
    # Basta el filtro generado por el mínimo de cada pareja.
    vecinos = [sum(1 << q for q, w in enumerate(S)
                   if any(a == b for a, b in zip(v, w))) for v in S]
    for h, k in combinations(range(len(S)), 2):
        if vecinos[h] >> k & 1:
            continue
        x, y, z = map(min, S[h], S[k])
        filtro = sum(1 << q for q, w in enumerate(S)
                     if w[0] >= x and w[1] >= y and w[2] >= z)
        listos, cola = 0, 1 << h
        while cola:
            bit = cola & -cola
            listos |= bit
            cola = (cola | vecinos[bit.bit_length()-1]) & filtro & ~listos
        if not listos >> k & 1:
            return False
    return True


def sombras(n, v):
    return tuple(sum(1 << (x*n+y)
                     for x, y, z in product(*(range(a) for a in v))
                     if x+y+z == t) for t in range(n-2))


def todas(n):
    T = sitios(n)
    sombras_v = {v: sombras(n, v) for v in T}
    cuenta = [0, 0, 0]
    series = [set(), set()]
    for k in range(len(T)+1):
        for S in combinations(T, k):
            rayos = opciones(S)
            ok = dos_sat(rayos)
            caso, eleccion = intervalos(n, S)
            assert ok == (caso == 1), S
            assert (caso >= 0) == filtros(S), S
            cuenta[caso+1] += 1
            if ok:
                elegidos = [rayos[2*i+a] for i, a in enumerate(eleccion)]
                assert not any(cruzan(A, B) for A, B in combinations(elegidos, 2))
            h = [0]*(n-2)
            for v in S:
                for t, capa in enumerate(sombras_v[v]):
                    h[t] |= capa
            series[int(ok)].add(tuple(x.bit_count() for x in h))
    assert sum(cuenta) == 2**len(T)
    assert cuenta[2] == {3: 2, 4: 8, 5: 61, 6: 880, 7: 24056}[n]
    print('n', n, 'subconjuntos', sum(cuenta), 'falla umbral', cuenta[0],
          'falla propagación', cuenta[1], 'admisibles', cuenta[2],
          'series', len(series[1]), 'omitidas', sorted(series[0]-series[1]))
    return series


def parejas(n):
    total = 0
    for u, v in combinations(sitios(n), 2):
        ok = any(a == b for a, b in zip(u, v))
        assert ok == (intervalos(n, [u, v])[0] == 1) == dos_sat(opciones([u, v]))
        total += ok
    assert total == 3 * comb(n-1, 3)
    print('n', n, 'parejas', comb(len(sitios(n)), 2), 'admisibles', total)



def pesos(n, m, inferior=1):
    if m == 1:
        if inferior <= n:
            yield (n,)
    else:
        for a in range(inferior, n//m+1):
            for resto in pesos(n-a, m-1, a):
                yield (a,) + resto


def rectas(m):
    # Toda colección de rectas largas con parejas distintas.
    # Las parejas sobrantes se agregan como rectas ordinarias.
    D = frozenset(combinations(range(m), 2))
    grandes = []
    for t in range(3, m):
        for L in combinations(range(m), t):
            grandes.append((L, frozenset(combinations(L, 2))))

    def agregar(ini, lista, quedan):
        yield lista + tuple(quedan)
        for j in range(ini, len(grandes)):
            L, cubre = grandes[j]
            if cubre <= quedan:
                yield from agregar(j+1, lista+(L,), quedan-cubre)

    yield from agregar(0, (), D)


def matroides(n, realizables):
    perfiles = set()
    cuenta = 0
    for m in range(3, n+1):
        for lineas in rectas(m):
            f = [sum(i in L for L in lineas) for i in range(m)]
            for a in pesos(n, m):
                h = [comb(k+2, 2) for k in range(n-2)]
                for L in lineas:
                    b = n-sum(a[i] for i in L)
                    for k in range(b, n-2):
                        h[k] -= comb(k-b+2, 2)
                for i in range(m):
                    b = n-a[i]
                    for k in range(b, n-2):
                        h[k] += (f[i]-1)*comb(k-b+2, 2)
                perfiles.add(tuple(h))
                cuenta += 1
    assert perfiles <= realizables
    print('n', n, 'espacios ponderados', cuenta, 'perfiles', len(perfiles),
          'sin realización', sorted(perfiles-realizables))


if __name__ == '__main__':
    for n in range(3, 8):
        _, realizables = todas(n)
        matroides(n, realizables)
    for n in range(8, 13):
        parejas(n)
    assert intervalos(6, [(1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2)])[0] == 0
    assert intervalos(6, [(3, 2, 1), (1, 3, 2), (2, 1, 3)])[0] == -1
    for a in range(2, 21):
        for b in range(1, a):
            S = [(a, a, b), (a, b, a), (b, a, a)]
            assert intervalos(2*a+b, S)[0] == 1 and dos_sat(opciones(S))
    print('Ejemplos de los apartados 4 y 5 conformes, 190 triángulos.')
