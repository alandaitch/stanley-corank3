"""AETE2. Comprobación del certificado y ejemplos auxiliares de AETE1."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path


def det(A):
    M = [list(r) for r in A]
    f, signo = 1, 1
    for j in range(len(M)-1):
        k = next((i for i in range(j, len(M)) if M[i][j]), None)
        if k is None:
            return 0
        if j != k:
            M[j], M[k] = M[k], M[j]
            signo *= -1
        for i in range(j+1, len(M)):
            for r in range(j+1, len(M)):
                M[i][r], resto = divmod(M[i][r]*M[j][j]-M[j][r]*M[i][j], f)
                assert resto == 0
        f = M[j][j]
    return signo*M[-1][-1]


def verificar():
    V = defaultdict(list)
    num = celdas = 0
    ruta = Path(__file__).with_name('piezas_ampliar_edades_en_tiras.txt')
    for linea in ruta.read_text(encoding='utf-8').splitlines():
        cabeza = linea.split()
        c, g, t, v = map(int, cabeza[:4])
        mascaras = [int(m, 16) for m in cabeza[4:]]
        W, H = g+t, len(mascaras)
        assert H > 0 and H % c == 0
        B = c+t-2
        inicio = [c-1+k for x in (g, t) for k in reversed(range(x))]
        fila = inicio+[B+1]
        q = Counter()
        for y, m in enumerate(reversed(mascaras)):
            assert 0 <= m < 1 << W and m % (1 << (c-1)) == 0
            if v:
                fila[-1] = v-1+y % c
            for x in reversed(range(W)):
                fila[x] = 0 if (m >> x) & 1 else min(fila[x], fila[x+1])+1
                assert fila[x] <= B
                q[fila[x]] += 1
        assert fila[:-1] == inicio
        for k in (g, t):
            for x, y in product(range(k), range(c)):
                q[x+y] -= H//c
        assert sum(q.values()) == 0
        assert all(q[j] == (j+1)*q[0] for j in range(c))
        V[c, g, t, v].append((q[0],)+tuple(q[j] for j in range(c, B)))
        num += 1
        celdas += H*W
    esperados = {(c, g, t, t if c in (6, 7) and g == t == c+2 else 0)
                 for c, m in ((5, 9), (6, 10), (7, 9), (8, 9))
                 for t in range(c+1, m+1) for g in range(c+1, t+1)}
    assert set(V) == esperados
    for clave, vectores in sorted(V.items()):
        n = clave[2]-1
        assert all(len(r) == n for r in vectores)
        menores = {I: det([vectores[k] for k in I])
                   for I in combinations(range(len(vectores)), n)}
        assert any(menores.values())
        for T in combinations(range(len(vectores)), n-1):
            valores = [(-1)**sum(i > k for i in T)*menores[tuple(sorted(T+(k,)))]
                       for k in range(len(vectores)) if k not in T]
            assert not any(valores) or min(valores) < 0 < max(valores)
        print(*clave, 'bandas', len(vectores), 'menores', len(menores))
    assert (len(V), num, celdas) == (24, 210, 223922)
    print('Sublistas, bandas y celdas', len(V), num, celdas)


def contar(W, y0, y1, marcas):
    dist = [10**6]*(W+1)
    q = Counter()
    for y in range(y1, y0-1, -1):
        for x in range(W, 0, -1):
            dist[x-1] = 0 if (x, y) in marcas else 1+min(dist[x-1], dist[x])
            q[dist[x-1]] += 1
    return q


def recorte(c, s):
    H = s+2
    q = contar(2*c, 1, H, {(c, c+1), (2*c, c), (2*c, H)})
    # Se excluyen las c-1 columnas donde va el relleno superior izquierdo.
    q.subtract(2*c+H-x-y for x, y in product(range(1, c), range(c+2, H+1)))
    esperado = Counter(i+j for i, j in product(range(c+1), range(H-c)))
    esperado[s+1] -= 1
    assert all(q[j] == esperado[j] for j in range(2*c, max(q)+1))
    assert all(q[j] == (j+1)*3 for j in range(c))
    assert q[s] == 2
    assert 2*c-1+H+c >= 2*c+H


def transferencia(c, d, delta, eps):
    h = 2*c-d+delta
    L = c+d
    W = L+c
    marcas = {(L, -1), (c, c-1), (L, h-1)}
    marcas |= {(W, y) for y in (-c-1, eps, c, 2*c)}
    return contar(W, -c-1, 2*c, marcas)


def auxiliar():
    n = m = 0
    for c in range(2, 24):
        for s in range(2*c+1, 5*c+1):
            recorte(c, s)
            n += 1
        for d in range(1, c):
            cambio = Counter()
            for delta, eps in product((0, 1), (-1, 0)):
                q = transferencia(c, d, delta, eps)
                if delta == -eps:
                    cambio.update(q)
                else:
                    cambio.subtract(q)
            assert cambio == Counter({2*c-1: 1, 2*c-d-1: -1})
            m += 1
    print('Apoyo. Recortes y transferencias', n, m)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    verificar()
    auxiliar()
    print('Sin diferencias.')
