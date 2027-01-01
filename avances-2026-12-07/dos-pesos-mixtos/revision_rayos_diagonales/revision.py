"""Revisión de Rayos diagonales. Python 3.10 o posterior, -B, aserciones activas."""
from collections import Counter
from itertools import accumulate, combinations, product
from random import Random

R = Random(127001)
tot = Counter()


def geometria(A, B, C, F, p):
    # Etiquetas enteras de puntos. F da el símbolo, no su peso.
    q = len(A)
    w = A+B+C+([p] if p else [])
    o = [3*q] if p else []
    lineas = []
    for u in range(3):
        linea = [i for i in range(u*q, (u+1)*q) if w[i]]+o
        if len(linea) >= 2:
            lineas.append(linea)
    hist = Counter()
    for i, fila in enumerate(F):
        for j, k in enumerate(fila):
            linea = [x for x in (i, q+k, 2*q+j) if w[x]]
            lineas.append(linea)
            # Serie invertida del dual de la restricción de rango dos.
            for d in range(sum(w[x] for x in linea)-1):
                hist[d] += (len(linea)-1)*(d+1)-sum(max(0, d+1-w[x]) for x in linea)
    pares = Counter(P for linea in lineas for P in combinations(linea, 2))
    activos = [i for i, x in enumerate(w) if x]
    assert pares == Counter(combinations(activos, 2))
    n = sum(w)
    N = Counter({0: 1})
    for i in activos:
        N[n-w[i]] -= 1
    for linea in lineas:
        N[n-sum(w[x] for x in linea)] -= 1
        for x in linea:
            N[n-w[x]] += 1
    cantidad = 1-len(activos)+sum(len(Z)-1 for Z in lineas)
    N[n] -= cantidad
    return hist, N, cantidad


def marcas(A, B, C, F):
    X = list(accumulate(A, initial=0))
    Y = list(accumulate(C, initial=0))
    q = len(A)
    V = {}
    S = set()
    def caja(x, y, a, c):
        if not a or not c:
            return
        m = x+a, y+c
        assert m not in S
        S.add(m)
        for i in range(x, x+a):
            for j in range(y, y+c):
                assert (i, j) not in V
                V[i, j] = sum(m)-i-j-2
    for i in range(q):
        y = Y[i]
        for t in range(q):
            j = (i+t) % q
            c = B[F[i][j]]+(C[j] if j >= i else 0)
            caja(X[i], y, A[i], c)
            y += c
        assert y == sum(B+C)
    for j in range(q):
        x = X[j+1]
        for t in range(q):
            i = (j+t+1) % q
            a = B[F[i][j]]+(A[i] if i > j else 0)
            caja(x, Y[j], a, C[j])
            x += a
        assert x == sum(A+B)
    assert len(S) == q*(q+sum(bool(b) for b in B))
    assert (X[-1], sum(B+C)) in S and (sum(A+B), Y[-1]) in S
    return V, S


def verificar(A, B, C, F, clave, falla=False):
    q = len(A)
    V, S = marcas(A, B, C, F)
    W = sum(A+B+C)
    # Recorrer el tablero al revés. Buscar la marca más próxima sin usar su rectángulo.
    d = {}
    for x in reversed(range(sum(A+B))):
        for y in reversed(range(sum(C)+(sum(B) if x < sum(A) else 0))):
            if (x+1, y+1) in S:
                d[x, y] = 0
            else:
                d[x, y] = 1+min(d.get((x+1, y), W), d.get((x, y+1), W))
                assert d[x, y] < W
    assert d.keys() == V.keys()
    if falla:
        assert d != V
        tot['fallos_previstos'] += 1
        return
    assert d == V
    tot[clave] += 1
    tot['celdas'] += len(d)
    for p in (0, R.randint(1, 7)):
        if not p and q == 1:
            continue
        hist, objetivo, cantidad = geometria(A, B, C, F, p)
        assert Counter(d.values()) == hist
        # Cada columna tridimensional se suma por sus grados inicial y final.
        n = W+p
        H = {(x, y): n-2-x-y-e for (x, y), e in d.items()}
        assert min(H.values()) >= 0
        N = Counter()
        maximos = set()
        for (x, y), h in H.items():
            assert h >= max(H.get((x+1, y), 0), H.get((x, y+1), 0))
            if h > max(H.get((x+1, y), 0), H.get((x, y+1), 0)):
                maximos.add((x+1, y+1, h))
            if h:
                N[x+y] += 1
                N[x+y+h] -= 1
        for _ in range(2):
            D = N.copy()
            for t, v in N.items():
                D[t+1] -= v
            N = D
        assert N == objetivo
        assert maximos == {(x, y, n-x-y) for x, y in S if x+y < n}
        assert len(maximos) == cantidad
        tot['maximales'] += len(maximos)
        tot['series'] += 1


def exteriores(q, b):
    return [R.randint(1, 5)]+[b+R.randrange(4) for _ in range(q-1)]


def ciclo(B):
    q = len(B)
    F = [[(j-i) % q for j in range(q)] for i in range(q)]
    A = exteriores(q, max(B))
    C = exteriores(q, max(B))
    verificar(A, B, C, F, 'ciclicos_parciales' if 0 in B else 'ciclicos', B[0] > B[-1])


def otro(q, parcial=False):
    U = R.sample(range(q), q)
    Z = R.sample(range(q), q)
    V = R.sample(range(q), q)
    F = [[V[i ^ j if q in (4, 8) else (i+j) % q] for j in Z] for i in U]
    B = [max(1, (q-1)//2)+R.randrange(2) for i in range(q)]
    if parcial:
        B[R.randrange(q)] = 0
    k = B.index(min(B))
    z = next(i for i in range(q) if F[i][-1] == k)
    F[z], F[-1] = F[-1], F[z]
    b = max(B)+(q-1)//2*(max(B)-min(B))
    if parcial:
        V = [list(accumulate((B[F[i][(i+a) % q]] for a in range(q)), initial=0))
             for i in range(q)]
        H = [list(accumulate((B[F[(j+a+1) % q][j]] for a in range(q)), initial=0))
             for j in range(q)]
        dif = [X[i][t+1]-X[i+1][t] for X in (V, H)
               for i in range(q-1) for t in range(1, q)]
        if min(dif) < 0:
            return
        b = max(max(dif), max(B))
    verificar(exteriores(q, b), B, exteriores(q, b), F,
              'otros_parciales' if parcial else 'otros_latinos')


if __name__ == '__main__':
    for q in range(1, 6):
        for v in product(range(1, 4), repeat=q):
            ciclo(list(v))
    for q in range(6, 11):
        for _ in range(4):
            B = [R.randint(1, 5) for i in range(q)]
            B[0], B[-1] = sorted((B[0], B[-1]))
            ciclo(B)
    for q in range(2, 11):
        for _ in range(4):
            otro(q)
    for q in range(2, 6):
        for v in product(range(3), repeat=q):
            if 0 in v and max(v) and v[0] <= v[-1]:
                ciclo(list(v))
    for q in range(2, 9):
        for _ in range(8):
            otro(q, True)
    print(dict(tot))
