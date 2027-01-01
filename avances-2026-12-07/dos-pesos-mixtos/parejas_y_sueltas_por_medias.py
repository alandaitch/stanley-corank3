"""Control PSMX. Python 3.10 o posterior, aserciones activas."""
from collections import Counter, defaultdict
from itertools import accumulate, combinations
from random import Random

R = Random(130490)
tot = Counter()


def equilibrio(W, grupos, alto):
    valor = lambda g: sum(W[x] for x in g)
    m = len(grupos)
    D = sum(map(valor, grupos))
    g = [(m*valor(v)-D, v) for v in grupos]
    g.sort()
    e = 0
    z = []
    d = g[-1][0]-g[0][0] if g else 0
    while g:
        a, v = g.pop(-1 if e+g[-1][0] <= d else 0)
        e += a
        assert 0 <= e <= d
        z.append(v)
    return z if alto else z[::-1]


def patron(c, u, k, media):
    if not c or not u or media:
        return [2]*c+[1]*u
    p = s = 0
    z = []
    while p < c or s < u:
        if p*u-s*c >= k*c:
            z.extend([1]*k)
            s += k
        else:
            z.append(2)
            p += 1
        assert 0 <= p*u-s*c <= u+k*c
    return z


def recolorear(F):
    U = [list(f) for f in F]
    while max(map(len, U))-min(map(len, U)) >= 2:
        A = max(U, key=len)
        B = min(U, key=len)
        vecinos = defaultdict(set)
        for x, y in A+B:
            vecinos[x].add(y)
            vecinos[y].add(x)
        while vecinos:
            pendiente = [next(iter(vecinos))]
            V = set()
            while pendiente:
                v = pendiente.pop()
                if v not in V:
                    V.add(v)
                    pendiente.extend(vecinos.pop(v))
            R1 = [e for e in A if e[0] in V]
            R2 = [e for e in B if e[0] in V]
            if len(R1) > len(R2):
                assert len(R1) == len(R2)+1
                A[:] = [e for e in A if e[0] not in V]+R2
                B[:] = [e for e in B if e[0] not in V]+R1
                tot['intercambios'] += 1
                break
        else:
            raise AssertionError
    assert len(set(map(len, U))) == 1
    assert Counter(e for f in U for e in f) == Counter(e for f in F for e in f)
    return U


def listas(W, F, k, media):
    m = len(W)
    masa = lambda i: sum(W[x] for e in F[i] for x in e)
    if media:
        orden = sorted(range(len(F)), key=lambda i: -len(F[i]))
        assert all(m*masa(i) == 2*len(F[i])*sum(W) for i in orden)
        empieza_alta = False
    else:
        P = [i for i, f in enumerate(F) if 2*len(f) == m]
        Z = [i for i, f in enumerate(F) if not f]
        U = sorted((i for i, f in enumerate(F) if 0 < 2*len(f) < m), key=masa)
        assert len({len(F[i]) for i in U}) <= 1
        empieza_alta = False
        if P and U:
            alta = m*masa(U[-1]) >= 2*len(F[U[-1]])*sum(W)
            empieza_alta = alta ^ bool(len(P) % 2)
            tot['puente alto' if alta else 'puente bajo'] += 1
        orden = P[:]
        while U:
            orden.append(U.pop(-1 if empieza_alta ^ bool(len(orden) % 2) else 0))
        orden += Z
    filas = []
    for j, i in enumerate(orden):
        alta = empieza_alta ^ bool(j % 2)
        pares = F[i]
        sueltos = [(x,) for x in range(m) if all(x not in e for e in pares)]
        p, u = len(pares), len(sueltos)
        assert 2*p+u == m
        z = {2: iter(equilibrio(W, pares, alta)), 1: iter(equilibrio(W, sueltos, alta))}
        palabras = [next(z[d]) for d in patron(p, u, k, media)]
        if j and not p and not media:
            palabras = [(x,) for g in filas[-1][2] for x in g]
        assert sorted(x for g in palabras for x in g) == list(range(m))
        filas.append((i, alta, palabras))
    return filas


def verificar(W, L, V):
    # Compara el numerador global con el de las líneas originales, antes de recolorear.
    n = sum(W)
    pares = set(combinations(range(len(W)), 2))
    for t in L:
        for e in combinations(sorted(t), 2):
            pares.remove(e)
    L = L+list(pares)
    M = 1-len(W)+sum(len(t)-1 for t in L)
    assert len(V) == M and all(sum(v) == n and min(v) > 0 for v in V)
    meta = Counter({0: 1, n: -M})
    for a in W:
        meta[n-a] -= 1
    for t in L:
        meta[n-sum(W[i] for i in t)] -= 1
        for i in t:
            meta[n-W[i]] += 1
    H = Counter()
    # Barrido en z. En cada intervalo las secciones son uniones de rectángulos.
    inicio = 0
    for fin in sorted({z for x, y, z in V}):
        v = 0
        for x, y in sorted(((x, y) for x, y, z in V if z >= fin), reverse=True):
            if y <= v:
                continue
            for t, a in ((inicio, 1), (fin, -1)):
                H[t+v] += a
                H[t+y] -= a
                H[t+v+x] -= a
                H[t+y+x] += a
            v = y
        inicio = fin
    assert H == meta
    tot['maximales'] += M


def prueba(W, T, reales, clase, internos=()):
    m = len(W)
    D = sum(W)
    n = D+sum(T)
    v = max(W)-min(W)
    assert min(T) >= [0, 9, 10, 4, 9][clase]*v
    assert len(T) == len(reales)
    L = [(x, y, m+i) for i, f in enumerate(reales) for x, y in f]
    L += [tuple(m+i for i in e) for e in internos]
    F = recolorear(reales) if clase == 4 else reales
    A = listas(W, F, 2 if clase == 2 else 1, clase == 3)
    X = list(accumulate(W[x] for g in A[0][2] for x in g))
    V = {(x, D-y, y-x+n-D) for x, y in combinations(X[:-1], 2)}
    izquierda = []
    derecha = []
    pendientes = len(internos)

    def lateral(U):
        nonlocal pendientes
        k = min(pendientes, len(U)//2)
        pendientes -= k
        return [sum(U[2*i:2*i+2]) for i in range(k)]+U[2*k:]

    prev = None
    for j, (i, alta, palabra) in enumerate(A):
        valores = [sum(W[x] for x in g) for g in palabra]
        if clase == 4:
            assert len(izquierda) == j//2 and len(derecha) == (j+1)//2
        cortes = list(accumulate(lateral(izquierda)+valores+lateral(derecha), initial=0))
        M = cortes[-1]
        if prev is not None:
            assert all(any(x <= y <= x+a for y in cortes) for x in prev)
            tot['ventanas'] += len(prev)
        else:
            assert all(any(x <= t <= D-y for t in cortes) for x, y, _ in V)
        V.update((x, M-x, n-M) for x in cortes[1:-1])
        a = T[i]
        prev = cortes
        if alta:
            izquierda.append(a)
        else:
            derecha.insert(0, a)
    assert not pendientes
    verificar(W+T, L, V)
    tot[('','PSMX1a','PSMX1b','PSMX2','PSMX3')[clase]] += 1
    if max(T) < min(W):
        tot['con todos los centros menores'] += 1
    tot['ternas internas'] += len(internos)


def ronda(m):
    b = m if m % 2 else m-1
    for t in range(b):
        E = [((t-j) % b, (t+j) % b) for j in range(1, (b+1)//2)]
        if b < m:
            E.append((t, b))
        R.shuffle(E)
        yield E


if __name__ == '__main__':
    for m in range(3, 18):
        for c in range(1, (m+1)//2):
            for rep in range(4):
                W = [100*m+i for i in range(m)] if rep == 0 else [R.randint(1, rep+1) for _ in range(m)]
                R.shuffle(W)
                F = [f[:c] for f in ronda(m)]
                T = [max(1, 9*(max(W)-min(W)))+i for i in range(len(F))]
                if rep == 3:
                    F[-1] = []
                prueba(W, T, F, 1)
                if m % 2 == 0:
                    F = list(ronda(m))
                    k = R.randint(1, len(F)-1)
                    F[k:] = [f[:c] for f in F[k:]]
                    if rep % 2 and k+1 < len(F):
                        F[-1] = []
                    prueba(W, [z+max(W)-min(W) for z in T], F, 2)
    for r in range(2, 12):
        for rep in range(6):
            d = R.randint(1, 4)
            W = [100-d]*r+[100+d]*r+[100]*(rep % 2)
            F = []
            for i in range(r):
                f = [(x, r+(x+i) % r) for x in range(r)]
                R.shuffle(f)
                if not rep:
                    F.append(f[:i+1])
                else:
                    F.append(f[:R.randint(0, r)])
            prueba(W, [8*d+i for i in range(r)], F, 3)
    for t in range(4, 14):
        internos = [(i-1, j-1, k-1) for i, j, k in combinations(range(1, t+1), 3) if i ^ j == k]
        for c in range(t//2+1):
            m = 2*(t//2+1)
            W = [R.randint(100, 104) for _ in range(m)]
            g = [c]*t
            if c:
                for i in range(t//2):
                    g[2*i] -= 1
                    g[2*i+1] += 1
            F = [f[:l] for f, l in zip(ronda(m), g)]
            prueba(W, [max(1, 9*(max(W)-min(W)))]*t, F, 4, internos)
    for k in sorted(tot):
        print(k, tot[k])
