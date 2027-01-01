"""Revisión STMCX. Python 3.10 o posterior con -B y aserciones activas."""
from collections import Counter, defaultdict
from itertools import chain, combinations, repeat
from pathlib import Path
from random import Random
from runpy import run_path

# Programa propio de la revisión anterior para reconstruir los mosaicos por sectores.
mosaico = run_path(str(Path(__file__).resolve().parents[1] /
                      'revision_mosaicos_de_rombos' / 'revision.py'))
rng = Random(10127)
cuenta = Counter()


def X(i, m):
    j = min(i % m, -i % m)
    assert j
    return ([6, 3, -2, 5] if 3*j < m else [2, 2, -5, 1])[j % 4]


def intervalos(w, signo):
    m = len(w)
    d = 0
    for r in range(1, (m-1)//3+1):
        d += w[((2*r-1)*signo) % m]
        a = w[-r*signo % m]
        yield d, d+a
        d += w[(2*r*signo) % m]
        if r < (m-1)//3:
            yield d, d+a
        d += a
    assert d+w[0] == sum(w)


def tabla(s):
    for j in range(s):
        yield from (3+(j != 0), 8, 0, 4, 12, 4, 7, 8, 1, 6, 12, 6)
    for _ in range(s):
        yield from (0, 3, -2, 0, 6, 5)
    for j in range(s):
        yield from (5, -2, -2, 7, 1, 3+(j == s-1))


def margenes(s):
    m = 48*s+1
    oferta = Counter(X(j, m)+X(2*j, m) for j in range(1, (m+1)//2))
    secuencia = tabla(s)
    y = 0
    minimo = 99
    for g in range(8*s):
        U, V, W = next(secuencia), next(secuencia), next(secuencia)
        for t in (U, V, W):
            oferta[t] -= 1
        i = 2*g+1
        a, b, c, d, e, f = [12+X(j, m) for j in (2*i-1, 2*i, i, 2*i+1, 2*i+2, i+1)]
        p = y+24+U
        q = p+24+V
        r = q+24+W
        B = [(p, a, a+c), (p, a+b, a+b+c), (q, a+b+c+d, a+b+c+d+f)]
        n = a+b+c+d+e+f
        if g+1 < 8*s:
            B.append((r, n-f, n))
        minimo = min(minimo, min(min(t-l, h-t) for t, l, h in B))
        y = r-n
    assert not any(oferta.values()) and minimo >= 1 and y == 0
    assert next(secuencia, None) is None
    return minimo


def concreto(m, L, C, variar):
    # En las potencias de 49 se elige un signo según la primera cifra no nula en base 7.
    M = defaultdict(list)
    for a in range(1, (m+1)//2):
        x = a
        while x % 7 == 0:
            x //= 7
        i = a if x % 7 in (1, 2, 4) else -a
        M[X(i, m)+X(2*i, m)].append((i % m, -2*i % m))
    P = [M[u].pop() for u in tabla((m-1)//48)]
    Q = [(-a % m, -b % m) for a, b in P]
    assert sorted(chain.from_iterable(P)) == sorted(chain.from_iterable(Q)) == list(range(1, m))
    assert set(P+Q) == {(x, -2*x % m) for x in range(1, m)}
    w = [3]+[C+L*X(j, m)+(2*j-m if variar else 0) for j in range(1, m)]
    if variar:
        assert len(set(w)) == m and (m-2)*(m-1) < L
    for signo, pares in [(1, P), (-1, Q)]:
        it = iter(pares)
        d = 0
        for l, h in intervalos(w, signo):
            while d < l:
                a, b = next(it)
                d += w[a]+w[b]
            assert l < d < h
        assert d < sum(w[1:])
    return w, P, Q


def proyecciones(m):
    h = (m-1)//6
    G = mosaico['agrupar'](m)
    T, F = mosaico['etiquetas'](mosaico['piezas'](G, m, (rng.randrange(2) for _ in range(m)),
                                                 repeat(0)), m)
    V = [f for f in F if len(set(f)) == 3]
    en_posicion = {tuple(f.count(i) for i in range(3)): f for f in V}
    # Un peso binario por etiqueta distingue todos los subconjuntos.
    w = [1 << i for i in range(m)]
    for eje, signo in [(0, 1), (1, -1)]:
        B = []
        for f in V:
            u = [sum(x for x, a in zip(w, f) if a == i) for i in range(3)]
            par = u[1-eje]-w[0], sum(w)-u[2]-w[0]
            if f.count(eje) == 1:
                B.append(par)
            else:
                # Existencia de una arista hacia la capa inferior.
                vecinos = []
                for k in (1-eje, 2):
                    destino = tuple(f.count(i)-(i == eje)+(i == k) for i in range(3))
                    if destino in en_posicion:
                        vecinos.append(en_posicion[destino])
                assert len(vecinos) == 1
                assert sum(a != b for a, b in zip(f, vecinos[0])) == 1
                cuenta['descensos'] += 1
        assert sorted(B) == sorted(intervalos(w, signo)) and len(B) == 4*h-1
        cuenta['extremos de primera capa'] += len(B)
    return list(T), V


def sumar(w, F):
    return {tuple(sum(x for x, t in zip(w, f) if t == i) for i in range(3)) for f in F}


def insertar(w, T, V, E, i, a, quitar):
    D = sum(w)
    grupos = []
    u = len(w)
    for X in E:
        if len(X) == 2 and quitar and rng.randrange(2):
            grupos.extend([(p,) for p in X])
        else:
            grupos.append(X)
            if len(X) == 2:
                T.append((u, *X))
    C = []
    t = 0
    for g in grupos[:-1]:
        t += sum(w[x] for x in g)
        C.append(t)
    assert all(any(p[1-i] <= s <= D-p[2] for s in C) for p in V)
    R = set()
    for p in V:
        v = list(p)
        v[i] += a
        R.add(tuple(v))
    for s in C:
        R.add((a, s, D-s) if i == 0 else (s, a, D-s))
    w.append(a)
    return R


def completo(w, P, Q, T, F, quitar):
    m = len(w)
    B = list(T)
    V = insertar(w, B, sumar(w, F), [(0,)]+P, 0, 7, quitar)
    V = insertar(w, B, V, [(m, 0)]+Q, 1, 11, quitar)
    n = sum(w)
    pares = set(combinations(range(len(w)), 2))
    for t in B:
        for p in combinations(sorted(t), 2):
            pares.remove(p)
    assert quitar or not pares
    num = Counter({0: 1, n: -len(V)})
    assert len(V) == 1-len(w)+2*len(B)+len(pares)
    for a in w:
        num[n-a] -= 1
    for b in chain(B, pares):
        num[n-sum(w[i] for i in b)] -= 1
        for i in b:
            num[n-w[i]] += 1
    Z = defaultdict(int)
    for x, y, z in V:
        assert x+y+z == n and min(x, y, z) > 0
        Z[x, y] = max(Z[x, y], z)
    delta = [0]*(n+1)
    U = [0]*(n+1)
    for x in range(n-2, 0, -1):
        for y in range(n-x-1, 0, -1):
            a = U[y] = max(U[y], U[y+1], Z.get((x, y), 0))
            if a:
                delta[x+y-2] += 1
                delta[x+y-2+a] -= 1
    dos = [0, 0]+delta
    assert all(num[t] == dos[t+2]-2*dos[t+1]+dos[t] for t in range(n+1))
    cuenta['series'] += 1
    cuenta['maximales'] += len(V)


def ciclos(m):
    P, Q = [], []
    resto = set(range(1, m))
    while resto:
        i = min(resto)
        k = 0
        while i in resto:
            resto.remove(i)
            j = -2*i % m
            (P if k % 2 == 0 else Q).append((i, j))
            i = j
            k += 1
        if k % 2:
            return None
    return P, Q


def pruebas():
    for h in range(1, 16):
        m = 6*h+1
        T, F = proyecciones(m)
        R = ciclos(m)
        if R:
            for eliminar in [False, True]:
                completo([4]+[1]*(m-1), *R, T, F, eliminar)
        if m == 49:
            for eliminar in [False, True]:
                completo(*concreto(m, 1, 12, False), T, F, eliminar)
    for s in (1, 2, 3, 11, 50, 207, 2451, 10007):
        print('s', s, 'margen', margenes(s))
    for j in range(1, 4):
        m = 49**j
        assert pow(2, 3*7**(2*j-1), m) == 1
        concreto(m, m*m, 12*m*m, True)
        print('emparejamientos y cortes con pesos distintos', m)
    for k in sorted(cuenta):
        print(k, cuenta[k])


if __name__ == '__main__':
    pruebas()
