"""Control independiente de Proyecciones en la caja. Python 3.10 o posterior con -B."""
from itertools import product, combinations, accumulate
from random import Random
from collections import Counter

abc = range(3)
rnd = Random(43200)
cuenta = Counter()


def ideales(d):
    celdas = list(product(*(range(1, a+1) for a in d)))
    pred = {v: {tuple(t-(i == j) for i, t in enumerate(v))
                for j in abc if v[j] > 1} for v in celdas}

    def paso(h, I):
        if h == len(celdas):
            yield I
            return
        p = celdas[h]
        yield from paso(h+1, I)
        if pred[p] <= I:
            yield from paso(h+1, I | {p})

    for I in paso(0, set()):
        Max = sorted(I-set().union(*(pred[p] for p in I)))
        yield I, Max


def vertices(d, I):
    # Los vecinos extremos de un vértice en la caja ampliada
    # tienen valores distintos exactamente cuando hay contacto.
    for p in product(*(range(a+1) for a in d)):
        q = tuple(t+1 for t in p)
        if (0 in p or p in I) and q not in I:
            yield p


def minimos(A, n):
    S = {(a, b) for a, b in A if a > 0 and b < n}
    return {(a, b) for a, b in S if all(a > c or d > b or (a, b) == (c, d)
                                       for c, d in S)}


def sitios(d, I, M, U, W):
    G = [list(accumulate(v, initial=0)) for v in W]
    masas = [v[-1] for v in G]
    n = sum(masas)
    S = set()
    for v in M-U:
        y = tuple(G[i][v[i]] for i in abc)
        q = tuple(masas[(i+1)%3]+y[i-1]-y[(i+1)%3] for i in abc)
        if min(q):
            S.add(q)
    ambos = True
    for i in abc:
        j, k = (i+1)%3, (i+2)%3
        necesidad = {(u[j], n-u[k]) for u in S}
        test = set()
        medidas = [0, 0, 0]
        medidas[j], medidas[k] = d[j], 1
        for h in range(d[i]+1):
            t = masas[k]+G[i][h]
            medidas[i] = h+1
            derecha = tuple(medidas) not in I
            medidas[i] = h
            izquierda = h == 0 or tuple(medidas) in I-U
            if derecha:
                test.add((t, t+W[j][-1]))
            if izquierda:
                test.add((t-W[k][0], t))
            if h == 0 and derecha or h == d[i] and tuple(medidas) in I:
                ambos = False
        assert minimos(necesidad, n) == minimos(test, n)
        cuenta['criterios de lado'] += 1
    return S, ambos


def numerador(S):
    # Inclusión y exclusión sobre cajas por acumulación de sus intersecciones.
    cajas = Counter()
    for v in sorted(S):
        cambio = Counter({v: 1})
        for p, signo in cajas.items():
            if signo:
                q = tuple(min(x, y) for x, y in zip(p, v))
                cambio[q] -= signo
        cajas.update(cambio)
    num = Counter()
    for p, signo in cajas.items():
        if signo:
            for mask in product(range(2), repeat=3):
                num[sum(a*b for a, b in zip(mask, p))] += signo*(-1)**sum(mask)
    return num


def matroide(w, E):
    n = sum(w)
    N = len(w)
    num = Counter({0: 1, n: -(N-1)*(N-2)//2+len(E)})
    for a in w:
        num[n-a] += N-2
    for a, b in combinations(w, 2):
        num[n-a-b] -= 1
    P = set()
    for T in E:
        num[n-sum(w[i] for i in T)] -= 1
        for i in T:
            num[n-w[i]] -= 1
        for p, q in combinations(sorted(T), 2):
            assert (p, q) not in P
            P.add((p, q))
            num[n-w[p]-w[q]] += 1
    return num


def tres_puntos(S, W, U):
    # Uniformes por intervalos. Cada clase usa su lista propia inversa.
    w = [a for Q in W for a in Q]
    n = sum(w)
    idx = []
    r = 0
    for i, Q in enumerate(W):
        idx.append(list(range(r, r+len(Q))))
        r += len(Q)
        P = list(accumulate(Q[::-1], initial=0))
        for a, b in combinations(P[1:-1], 2):
            p = [0, 0, 0]
            p[i-1], p[i], p[(i+1)%3] = a, n-P[-1]+b-a, P[-1]-b
            S.add(tuple(p))
    E = [tuple(idx[i][v[i]-1] for i in abc) for v in U]
    for i in abc:
        j, k = (i+1)%3, (i+2)%3
        # Orden externo de cada lado y ubicación de sus dos fusiones.
        A, B, C = idx[k][::-1], idx[i], idx[j][::-1]
        bloques = [[v] for v in A[:-1]]+[[A[-1], B[0]]]+[[v] for v in B[1:-1]]
        bloques += [[B[-1], C[0]]]+[[v] for v in C[1:]]
        # El centro agregado antes por j queda al comienzo, por k al final.
        if j < i:
            bloques.insert(0, [r+j])
        if k < i:
            bloques.append([r+k])
        E += [(r+i, x[0], x[1]) for x in bloques if len(x) == 2]
        cortes = list(accumulate((sum(w[p] for p in f) for f in bloques), initial=0))
        assert cortes[-1] == n
        for v in S:
            assert any(v[j] <= t <= n-v[k] for t in cortes)
        peso = rnd.randrange(1, 7)
        w.append(peso)
        S = {tuple(v[l]+peso*(l == i) for l in abc) for v in S}
        for t in cortes[1:-1]:
            v = [0]*3
            v[i], v[j], v[k] = peso, t, n-t
            S.add(tuple(v))
        n += peso
    assert all(min(v) > 0 and sum(v) == n for v in S)
    assert numerador(S) == matroide(w, E)
    cuenta['inserciones triples'] += 1
    cuenta['maximales'] += len(S)



def construccion(altura, offset, E):
    if not altura:
        a, b, c, d = range(offset, offset+4)
        return [[d, a, b, c], [a, b, c, d], [c, d, b, a]], [[], [], []]
    m = 4*3**(altura-1)
    hijos = [construccion(altura-1, offset+m*i, E) for i in abc]
    propios = [hijos[i][0][i] for i in abc]
    for a, b in product(range(1, m+1), repeat=2):
        c = 3*m//2+1-a-b
        if 1 <= c <= m:
            E.append((propios[0][a-1], propios[1][b-1], propios[2][c-1]))
    listas, fusiones = [], []
    for i in abc:
        k, j = (i-1)%3, (i+1)%3
        A, B = hijos[k][0][i], hijos[j][0][i]
        assert A[-1] == propios[k][0] and B[0] == propios[j][-1]
        listas.append(A+propios[i]+B)
        fusiones.append(hijos[k][1][i]+[(A[-1], propios[i][0]),
                                        (propios[i][-1], B[0])]+hijos[j][1][i])
    return listas, fusiones


def familia(d):
    E = []
    n = 4*3**d
    ordenes, fusiones = construccion(d, 0, E)
    for i in abc:
        assert sorted(ordenes[i]) == list(range(n))
        assert ordenes[i][-1] == ordenes[i-1][0]
        E.extend((a, b, n+i) for a, b in fusiones[i])
    assert len(E) == 2*(9**d-3**d)+6*(2**d-1)
    pares = {tuple(sorted(p)) for v in E for p in combinations(v, 2)}
    assert len(pares) == 3*len(E)
    grados = Counter(t for v in E for t in v)
    assert min(grados[t] for t in range(n+3)) == 2*(2**d-1)
    filas = {}
    for e in E:
        v = {i: 1 for i in e}
        while v:
            j = min(v)
            a = v[j]
            if j not in filas:
                filas[j] = {i: a*b % 3 for i, b in v.items()}
                break
            for i, b in filas[j].items():
                c = (v.get(i, 0)-a*b) % 3
                if c:
                    v[i] = c
                else:
                    v.pop(i, None)
    assert len(filas) == n+2
    print('profundidad', d, 'puntos', n+3, 'ternas', len(E), 'rango', len(filas))


def pruebas():
    formas = [(1, 1, 1), (1, 1, 2), (1, 2, 2), (1, 2, 3), (2, 2, 2),
              (2, 2, 3), (2, 3, 3), (3, 3, 3)]
    for d in formas:
        pesos = [[[1]*a for a in d],
                 [[rnd.randint(1, 9) for _ in range(a)] for a in d],
                 [[1 << (sum(d[:i])+j) for j in range(a)] for i, a in enumerate(d)]]
        for I, Max in ideales(d):
            cuenta['ideales'] += 1
            M = set(vertices(d, I))
            assert set(Max) <= M
            for mask in product((0, 1), repeat=len(Max)):
                U = {p for p, sel in zip(Max, mask) if sel}
                cuenta['ideales con elección de fusiones'] += 1
                for l, W in enumerate(pesos):
                    S, ok = sitios(d, I, M, U, W)
                    if ok and l == 1:
                        if any(sum(t == 1 for t in v) >= 2 for v in U):
                            cuenta['excluidos por pareja repetida'] += 1
                        else:
                            tres_puntos(S, W, U)
    for clave in sorted(cuenta):
        print(clave, cuenta[clave])


if __name__ == '__main__':
    pruebas()
    for d in range(1, 5):
        familia(d)
