"""Revisión autónoma para las banderas binarias. Python 3.10 o posterior, con -B."""
from itertools import accumulate, combinations, permutations, product
from collections import defaultdict, Counter
from random import Random


cuenta = Counter()


def mayor(A, w):
    return max(A, key=lambda h: (w[h], h))


def partir(A, w):
    q = len(A)//2
    t = mayor(A, w)
    return ([a for a in A if (a ^ t) & q], [a for a in A if not ((a ^ t) & q)])


def criterio(A, w):
    if len(A) == 1:
        return 1
    B, C = partir(A, w)
    q = len(B)
    a = mayor(range(q, 2*q), w)
    b = mayor(B, w)
    X, Y = [w[a ^ h] for h in range(q)], [w[b ^ h] for h in range(q)]
    modo = 1
    if len(set(X)) > 1 and len(set(Y)) > 1:
        modo = 2
        total = Counter(zip(X, Y))
        for d in range(1, q):
            if Counter((X[h], Y[h ^ d]) for h in range(q)) != total:
                return 0
        for i, j in combinations(range(q), 2):
            if i.bit_length() == j.bit_length() and w[i] == w[j]:
                if X[i] != X[j] and Y[i] != Y[j]:
                    return 0
    t, u = criterio(B, w), criterio(C, w)
    return max(modo, t, u) if t and u else 0


def invertida(A, w):
    # Navegación desde cada posición por bits de menor a mayor.
    valores = []
    for i in range(len(A)):
        C = A
        while len(C) > 1:
            C = partir(C, w)[i & 1]
            i >>= 1
        valores.append(w[C[0]])
    return valores


def construir(A, w, O):
    # O[q] almacena los puntos distintos de cero del subespacio de tamaño q.
    if len(A) == 1:
        return [(A[0], [])]
    B, C = partir(A, w)
    q = len(B)
    Q = O[2*q]
    L, R = construir(B, w, O), construir(C, w, O)
    beta = Q[::2]
    assert len(beta) == q
    for h, k in zip(Q[1::2], O[q]):
        assert h.bit_length() == k.bit_length() and w[h] == w[k]
    lam = L[-1][0]
    pagos = [lam ^ h for h, _ in L[-1][1]]+[lam]
    rezago = [(w[i], w[k]) for i, k in zip(beta, pagos)]
    assert rezago == list(zip(invertida(list(range(q, 2*q)), w), invertida(B, w)))
    salida = []
    for t, bandas in L+R:
        if t in B:
            grupos = [(s, 0) for s in beta]
        else:
            cubetas = defaultdict(list)
            for s in beta:
                cubetas[(w[s], w[t ^ s])].append(s)
            grupos = []
            for clave in rezago:
                s = cubetas[clave].pop()
                grupos.append((s, t ^ s))
        nuevos = [v for z in zip(grupos, bandas) for v in z]+[grupos[-1]]
        salida.append((t, nuevos))
    assert salida[-1][0] == mayor(A, w)
    return salida


def pilas(r, w):
    O = {1: []}
    filas = []
    for j in range(r):
        m = 1 << j
        A = list(range(m, 2*m))
        M = construir(A, w, O)
        for t, G in M:
            assert len(G) == m-1
            assert all(w[h] == w[k] and h.bit_length() == k.bit_length()
                       for (h, _), k in zip(G, O[m]))
        filas.extend(M)
        p, bloques = M[-1]
        O[2*m] = [x for a, b in bloques for x in (b, a)]+[p]
        assert sorted(O[2*m]) == list(range(1, 2*m))
    return filas


def verificar(r, w, filas):
    n = sum(w)
    anterior = avance = 0
    pasos = [0]
    vistos, V = set(), set()
    for t, G in filas:
        assert {p for g in G for p in g if p} == vistos
        assert sum(1+bool(b) for a, b in G) == len(vistos)
        for a, b in G:
            assert (a ^ t) not in vistos if not b else b == a ^ t
        cortes = list(accumulate((w[a]+w[b] for a, b in G), initial=0))
        for h in pasos:
            assert any(h <= s <= h+avance for s in cortes)
            cuenta['ventanas'] += 1
        for y in cortes[1:-1]:
            V.add((n-anterior, y, anterior-y))
        vistos.add(t)
        pasos = cortes
        avance = w[t]
        anterior += avance
    assert vistos == {i for i in range(1, 1 << r) if w[i]}
    m = len(vistos)
    triples = [(i, j, i ^ j) for i, j in combinations(sorted(vistos), 2)
               if i ^ j in vistos and (i ^ j) > j]
    T = (m-1)*(m-2)//2-len(triples)
    assert len(V) == T and all(min(v) > 0 and sum(v) == n for v in V)
    # Barrido por caras de exponentes. Cada altura cubre un intervalo de grados.
    entrada = defaultdict(list)
    for x, y, z in V:
        entrada[x].append((y, z))
    delta = [0]*(n+1)
    pie = [0]*(n+1)
    for x in range(n-2, 0, -1):
        for y, z in entrada[x]:
            pie[y] = max(pie[y], z)
        a = 0
        for y in range(n-x-1, 0, -1):
            a = max(a, pie[y])
            delta[x+y-2] += 1
            delta[x+y-2+a] -= 1
    s = list(accumulate(delta))
    for _ in range(3):
        s = [a-b for a, b in zip(s, [0]+s)]
    objetivo = Counter({0: 1, n: -T})
    for i in vistos:
        objetivo[n-w[i]] += m-2
    for i, j in combinations(vistos, 2):
        if (i ^ j) not in vistos:
            objetivo[n-w[i]-w[j]] -= 1
    for t in triples:
        objetivo[n-sum(w[i] for i in t)] -= 1
        for i in t:
            objetivo[n-w[i]] -= 1
    assert s == [objetivo[i] for i in range(n+1)]
    cuenta['series'] += 1
    cuenta['maximales'] += T


def restringir(w, filas):
    salida = []
    for t, bloques in filas:
        if w[t]:
            G = []
            for a, b in bloques:
                if w[a]:
                    G.append((a, b if w[b] else 0))
                elif w[b]:
                    G.append((b, 0))
            salida.append((t, G))
    return salida


def ensayo(w):
    r = len(w).bit_length()-1
    pruebas = [criterio(list(range(1 << j, 2 << j)), w) for j in range(r)]
    if min(pruebas):
        cuenta['amplio sin simple' if max(pruebas) == 2 else 'simple'] += 1
        verificar(r, w, pilas(r, w))
    else:
        cuenta['no admitidas para la bandera fijada'] += 1


def bandera(w):
    grupo = [i for i in range(1, 16) if w[i] == (1 if w.count(1) >= 8 else 2)]
    parejas = {}
    for a, b in combinations(grupo, 2):
        if (a ^ b) in parejas:
            c, d = parejas[a ^ b]
            break
        parejas[a ^ b] = a, b
    assert len({a, b, c, d}) == 4 and a ^ b ^ c ^ d == 0
    A = [a ^ b, a ^ c, a ^ d]
    y, z = next((y, z) for y, z in combinations(A, 2) if w[y] == w[z])
    lista = [0, y ^ z, y, z]
    lista.extend([a ^ x for x in lista])
    e = next(x for x in range(1, 16) if x not in lista)
    lista.extend([e ^ x for x in lista])
    assert sorted(lista) == list(range(16))
    u = [w[x] for x in lista]
    assert u[2] == u[3] and len(set(u[4:8])) == 1
    assert all(criterio(list(range(1 << j, 2 << j)), u) == 1 for j in range(4))
    cuenta['banderas en dimensión cuatro'] += 1


def colores():
    base = [e for e in combinations(range(1, 8), 3) if e[0] ^ e[1] == e[2]]
    mayor_libre = mayor_ac = 0
    for asignacion in product((-1, 0, 1, 2), repeat=7):
        a = (-1,)+asignacion
        if len(set(a)) < 3:
            continue
        G = [[i for i in range(1, 8) if a[i] == t] for t in range(3)]
        tam = sum(map(len, G))
        E = [e for e in base if all(a[i] >= 0 for i in e)]
        if any(sum(a[i] for i in e) % 3 for e in E):
            continue
        mayor_libre = max(mayor_libre, tam)
        U = [sorted(e, key=a.__getitem__) for e in E if a[e[0]] != a[e[1]]]
        if tam <= mayor_ac:
            continue
        for listas in product(*(permutations(f) for f in G)):
            h = {p: j for f in listas for j, p in enumerate(f)}
            pares = [(e, t) for e in U for t in U if e != t]
            if all(any(h[x] < h[y] for x, y in zip(e, t)) for e, t in pares):
                mayor_ac = tam
                break
    assert (mayor_libre, mayor_ac) == (6, 5)
    print('dimensión tres, máximo libre', mayor_libre, 'con anticadena', mayor_ac)


def principal():
    rng = Random(12027)
    for p in product((1, 2), repeat=7):
        ensayo([0, *p])
    colores()
    for p in product((1, 2), repeat=15):
        bandera([0, *p])
        ensayo([0, *p])
    for r in range(4, 8):
        for _ in range(10):
            q = 1 << (r-3)
            w = [0]
            for j in range(r-2):
                w += [rng.randint(1, 4)]*(1 << j)
            w += [1]*q+[3]*q
            A = [1, 2]+[rng.randint(1, 3) for _ in range(q-2)]
            w += A+A+[rng.randint(1, 6) for _ in range(2*q-1)]+[7]
            assert criterio(list(range(4*q, 8*q)), w) == 2
            ensayo(w)
    for r in range(3, 8):
        for _ in range(12):
            w = [0]
            for j in range(r-1):
                w += [rng.randint(0, 3)]*(1 << j)
            w += [rng.randint(0, 5) for _ in range(1 << (r-1))]
            if sum(a > 0 for a in w) < 4 or min(w[1:]) > 0:
                continue
            M = pilas(r, w)
            verificar(r, w, restringir(w, M))
            cuenta['restricciones'] += 1
    for r in range(5, 8):
        q = 1 << (r-2)
        for i, j in permutations(range(r-3), 2):
            w = [0]+[2]*(q-1)+[1+((h >> i) & 1) for h in range(q)]
            w += [2+((h >> j) & 1) for h in range(q)]
            w += [rng.randint(1, 4) for _ in range(q-1)]+[5]
            assert criterio(list(range(2*q, 4*q)), w) == 0
            verificar(r, w, pilas(r, w))
            cuenta['solo condición alternativa'] += 1
    for k in sorted(cuenta):
        print(k, cuenta[k])


if __name__ == '__main__':
    principal()
