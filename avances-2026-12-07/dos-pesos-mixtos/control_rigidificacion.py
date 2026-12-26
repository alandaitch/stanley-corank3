"""Verificá cruces de órdenes y tres intercambios. Python 3.12 y SymPy 1.14."""
from itertools import combinations, product
from functools import lru_cache

from sympy import Matrix, Rational, zeros, eye, ones, ilcm


def op(a, b, k=-1):
    return tuple(x+k*y for x, y in zip(a, b))


@lru_cache(None)
def lineales(h):
    n, *e = map(tuple, eye(2*h+1).tolist())
    formas = tuple((x, y, op(op(n, x), y)) for x, y in zip(e[::2], e[1::2]))
    return n, formas


def etiquetas(P):
    # Usá el sitio auxiliar -1 para ceros.
    h = len(P)
    n, F = lineales(h)
    F = F+(((0,)*len(n),)*3,)
    M, D = [], []
    for sitio in product(range(-1, h), repeat=3):
        b = tuple(P[s][i] if s >= 0 else 0 for i, s in enumerate(sitio))
        if any(all(b[j] < p[j] for j in range(3)) for p in P):
            continue
        if not all(s < 0 or all(P[s][j] > b[j] for j in range(3) if j != i)
                   for i, s in enumerate(sitio)):
            continue
        M.append(op(op(op(n, F[sitio[0]][0]), F[sitio[1]][1]), F[sitio[2]][2]))
    for t, p in enumerate(P):
        for i in range(3):
            candidatos = [(q[i], s) for s, q in enumerate(P) if s != t
                          and all(q[j] > p[j] for j in range(3) if j != i)]
            s = max(candidatos, default=(0, -1))[1]
            D.append(op(F[t][i], F[s][i]))
    assert len(M) == 2*h+1 and len(D) == 3*h
    return tuple(sorted(M)), tuple(D)


def cruces(n, h):
    universo = [(i, j, n-i-j) for i in range(1, n-1) for j in range(1, n-i)]
    _, F = lineales(h)
    resultados = {}
    for P in combinations(universo, h):
        if sum(len(set(c)) for c in zip(*P)) != 3*h-1:
            continue
        clave = tuple(tuple(sorted(range(h), key=c.__getitem__)) for c in zip(*P))
        i, p, q = next((i, p, q) for i in range(3) for p, q in combinations(range(h), 2)
                       if P[p][i] == P[q][i])
        if (clave, i, p, q) in resultados:
            continue
        j = next(j for j in range(3) if P[p][j] > P[q][j])
        k = 3-i-j
        bloqueador = any(r[i] > P[q][i] and r[j] > P[q][j] and r[k] > P[p][k] for r in P)
        def camara(signo):
            Q = [[4*t for t in v] for v in P]
            Q[p][i] += signo
            Q[p][j] -= signo
            return etiquetas(Q)
        M, D = camara(-1)
        M2, D2 = camara(1)
        if bloqueador:
            assert M == M2 and D == D2
        else:
            diferencia = op(F[q][i], F[p][i])
            assert op(D[3*q+k], diferencia, 1) in M
            assert op(D2[3*p+j], diferencia) in M2
        resultados[clave, i, p, q] = int(bloqueador)
    print('masa', n, 'sitios', h, 'paredes', len(resultados), 'con bloqueador', sum(resultados.values()))


def sitios(a, c):
    n = sum(a)
    u = a[1], a[2], a[0]
    z = tuple(u[i]+a[i+3] for i in range(3))
    P = [z]
    for i in range(3):
        j, k = (i+1)%3, (i+2)%3
        for terna in ((z[i]+a[k], c-z[i], n-c-a[k]),
                      (u[i], n-c-u[i]+a[3+j], c-a[3+j])):
            P.append(terna[-i:]+terna[:-i])
    assert all(min(p) > 0 and sum(p) == n for p in P)
    return P


def vector(P):
    return Matrix([sum(P[0])]+[t for p in P for t in p[:2]])


def intervalo(formas, punto, direccion):
    vals = [(f*punto)[0] for f in formas]
    pend = [(f*direccion)[0] for f in formas]
    assert all(v != 0 or d == 0 for v, d in zip(vals, pend))
    candidatos = [-v/d for v, d in zip(vals, pend) if d]
    return (1712+max(t for t in candidatos if t<0), 1712+min(t for t in candidatos if t>0))


def siete():
    a = tuple(513-2**(i+1) for i in range(6))
    P = sitios(a, 1712)
    X = vector(P)
    delta = vector(sitios(a, 1713))-X
    M, D = etiquetas(P)
    for j in range(1511, 1932):
        # Todo empate variable de coordenadas tiene denominador uno o dos.
        for r in (1, 3):
            assert (M, D) == etiquetas(sitios(a, Rational(4*j+r, 4)))
    n, F = lineales(7)
    M, D, n = Matrix(M), Matrix(D), Matrix([n])
    assert M.T*M == D.T*D+n.T*n
    filas = [[Matrix([p]) for p in eje] for eje in zip(*F)]
    positivas = sum(filas, [])
    ordenes = positivas+[q-p for f in filas for p, q in combinations(f, 2)]
    signos = positivas+[Matrix([m])-Matrix([d]) for m, d in product(M.tolist(), D.tolist())]
    print('órdenes', intervalo(ordenes, X, delta))
    print('signos', intervalo(signos, X, delta))

    # Matrices de incidencia construidas directamente desde los bloques.
    largas = [(0,4,5), (1,3,5), (2,3,4)]
    rectas = largas+[p for p in combinations(range(6), 2) if not any(set(p)<=set(L) for L in largas)]
    I = eye(6)
    J = Matrix.vstack(*(sum((I.row(i) for i in L), zeros(1, 6)) for L in rectas))
    K = Matrix.vstack(*(I.row(i) for i in range(6) for _ in range(sum(i in L for L in rectas)-1)), ones(1, 6))

    # La biyección va de entradas y etiquetas de salidas fijas
    # a salidas y etiquetas de entradas fijas.
    iz = list(M*X)+list((K*Matrix(a))[:-1, 0])
    de = list(D*X)+list(J*Matrix(a))
    pi = []
    for v in iz:
        pi.append(next(j for j, y in enumerate(de) if y == v and j not in pi))

    def resolver(perm):
        A = M.copy()
        B = zeros(M.rows, J.rows)
        for i, j in enumerate(perm[:M.rows]):
            if j < D.rows:
                A[i, :] -= D.row(j)
            else:
                B[i, j-D.rows] = 1
        salidas = Matrix.vstack(*(D.row(j) for j in perm[M.rows:]), n)
        d = A.cols-A.rank()
        if d:
            assert d == 1 and A*delta == zeros(M.rows, 1)
            assert A*X == B*J*Matrix(a)
            # Fijá una coordenada de pendiente uno en cero.
            f = Matrix([F[1][1]])
            A, B = A.col_join(f), B.col_join(zeros(1, J.rows))
        T, parametros = A.gauss_jordan_solve(B)
        assert not parametros.rows
        V = salidas*T
        assert V.T*V == eye(V.cols) and V*J == K
        return d, T*J, V

    libre, _, V = resolver(pi)
    print('dimensión inicial', libre)
    assert libre == 1
    for c in (Rational(3407, 2), Rational(3427, 2), 1511):
        Y = X+(c-1712)*delta
        assert Y == vector(sitios(a, c))
        i, j = next((i, j) for i, m in enumerate(M*Y) for j, d in enumerate(D*Y)
                    if m == d and (M*delta)[i] != (D*delta)[j]
                    and (c != 1511 or (m == a[2] and (M*delta)[i] == 1 and (D*delta)[j] == 0)))
        nueva = pi.copy()
        otro = pi.index(j)
        nueva[i], nueva[otro] = nueva[otro], nueva[i]
        dim, formula, W = resolver(nueva)
        assert dim == 0 and V == W and formula*Matrix(a) == Y
        den = ilcm(*(t.q for t in formula))
        print('c', c, 'dimensión final', dim, 'denominador de la fórmula', den, 'V conservada')


if __name__ == '__main__':
    for h in (2, 3, 4):
        cruces(10, h)
    siete()
