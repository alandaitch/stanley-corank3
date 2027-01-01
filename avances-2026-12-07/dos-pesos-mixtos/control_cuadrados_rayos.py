"""Cotas enteras y certificados de los cuadrados por rayos. Python 3.10+."""

from collections import Counter
from math import comb


def distribuciones(unidades, dobles, limite):
    """Orden lexicográfico decreciente. Un solo dato para todos los rayos sin unidades."""
    if unidades == 0:
        yield ((0, dobles),) if dobles else ()
        return
    for u in range(1, min(unidades, limite[0]) + 1):
        for d in range(dobles + 1):
            if (u, d) <= limite:
                for cola in distribuciones(unidades-u, dobles-d, (u, d)):
                    yield ((u, d),) + cola


def cotagruesa(m, z, d, y):
    a = max(m, z)
    libre = max(0, z*d-z*(z-1)) + max(0, a*y-2*m*z-z*(z-1))
    return m*z + z*d + a*y + 5*libre - 3*(m+z+2*d+2*y+2)


def perdida(grupos, primero=False):
    impares = sorted(u+2*d for u, d in grupos if u % 2)
    k = len(impares)
    if k % 2 == 0:
        return sum(impares)-k//2
    pares = sum(u+2*d for u, d in grupos if u % 2 == 0)
    inicio = int(primero)
    return pares + 2*sum(impares[inicio:inicio+k//2]) + k//2


def revisar():
    excepcional = Counter()
    print('z cuartetos borde minimo_borde pendientes listas listas_solo_unidades')
    for z in range(2, 8):
        cuartetos = pendientes = listas = simples = 0
        borde = []
        for m in range(1, 20):
            t = m+z
            for d in range(21):
                for y in range(41):
                    cuartetos += 1
                    margen = cotagruesa(m, z, d, y)
                    if d == 20 or y == 40:
                        borde.append(margen)
                        assert margen >= 0
                    if margen >= 0:
                        continue
                    pendientes += 1
                    for cola in distribuciones(z, y, (m, d)):
                        grupos = ((m, d),) + cola
                        listas += 1
                        U = sum(u*(t-u) for u, v in grupos)//2
                        V = sum(v*(t-u) for u, v in grupos)
                        if d+y == 0:
                            simples += 1
                            Q = min(U//6, (U-m*z)//3)
                            assert perdida(grupos, True) <= U-4*Q
                        R = min(U, sum(min(v*((t-u)//2), U-u*(t-u))
                                       for u, v in grupos))
                        L = perdida(grupos)
                        if U+2*V-4*(R+(U-R)//6) >= L:
                            continue
                        for r in range(R+1):
                            for q in range((U-r)//6+1):
                                if U+2*V-4*(r+q) < L:
                                    excepcional[grupos, r, q] += 1
        print(z, cuartetos, len(borde), min(borde), pendientes, listas, simples)
    assert excepcional == Counter({(((1, 1),)*k, comb(k, 2), 0): 1 for k in (3, 5)})
    print('Excepciones', sorted(excepcional))


def certificado(filas):
    k = len(filas)//3 + 1
    E = {(i, j) for i in range(3*k) for j in range(3*k) if i//3+j//3 < k-1}
    edades = {(i, j): int(c) for j, fila in enumerate(filas)
              for i, c in enumerate(fila)}
    assert E == edades.keys()
    marcas = {p for p in E if edades[p] == 0}
    for i, j in E:
        assert edades[i, j] == min(a+b-i-j for a, b in marcas if a >= i and b >= j)
    n = comb(k, 2)
    assert Counter(edades.values()) == Counter({0: 3*n, 1: 4*n, 2: 2*n})
    print('Rayos', k, 'edades 0,1,2', 3*n, 4*n, 2*n)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Activá las aserciones.')
    revisar()
    certificado(['101012', '102101', '212100', '102', '121', '010'])
    certificado(['101212121210', '210101010121', '210112121010',
                 '121001011', '010022100', '121211100', '010100',
                 '122210', '011210', '100', '210', '210'])
