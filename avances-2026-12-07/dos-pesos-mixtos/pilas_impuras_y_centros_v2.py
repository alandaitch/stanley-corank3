"""Controles de PICEX1 con Python 3.10 o posterior, -B y aserciones activas."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations

cuenta = Counter()


def pesos(q):
    K, U = 2**(2*q+2), 100*q**4
    V = 100*q*q*K*U
    W, C = 4*V, (2*q+1)*V
    Q = [C+U*(K*(i//2)+2**i) for i in range(2*q)]
    T = [W+i for i in range(q)]
    assert len(set(Q+T)) == 3*q
    assert sum(Q)-2*q*C < V//25
    assert sum(T)+V//25 < 2*C
    assert min(Q)+sum(T[:(q+1)//2]) > 2*max(Q)
    assert (18*q*q+2)*q*q < U//4
    filas = [[] for _ in range(q)]
    por_suma = [[] for _ in range(2*q-1)]
    for i, j in combinations(range(2*q), 2):
        s = i//2+j//2
        por_suma[s].append(Q[i]+Q[j])
        if i % 2 == j % 2 or i//2 == j//2:
            filas[s % q].append((i, j))
    assert all(max(A) < min(B) for A, B in zip(por_suma, por_suma[1:]))
    for F in filas:
        assert sorted(i for p in F for i in p) == list(range(2*q))
    for F, G in combinations(filas, 2):
        g = [set() for _ in Q]
        for x, y in F+G:
            g[x].add(y)
            g[y].add(x)
        assert all(len(v) == 2 for v in g)
        pila = [0]
        vistos = set()
        while pila:
            i = pila.pop()
            if i not in vistos:
                vistos.add(i)
                pila.extend(g[i])
        assert len(vistos) == 2*q
        cuenta['ciclos'] += 1


def estados(t):
    # Probar hasta t+2 edades positivas, permitidas iguales.
    # Las masas se comparan por longitudes por ser sufijos de la misma lista.
    for k in range(t+3):
        for B in combinations_with_replacement(range(1, t+1), k):
            huecos = B+(t,)
            if any(a >= h for a, h in zip((0,)+B, huecos)):
                # Ni siquiera hay asignación inyectiva de huecos mayores a edades.
                continue
            for doble in (False, True):
                for edades in permutations(B if doble else (0,)+B):
                    for n in range(len(edades)+1):
                        def elegir(j, libres, usados):
                            if j == len(edades):
                                assert len(libres) == int(doble)
                                A = tuple(zip(edades, usados))
                                yield A[:n], A[n:], (libres[0] if doble else 0)
                                return
                            limite = edades[j]
                            if j not in (0, n):
                                limite = max(limite, edades[j-1])
                            for i, h in enumerate(libres):
                                if h > limite:
                                    yield from elegir(j+1, libres[:i]+libres[i+1:], usados+(h,))
                        yield from elegir(0, huecos, ())


def altura(A):
    return sum(h-a for a, h in A)


def construir(E, t, cambio):
    I, D, d = E
    b = [sum(500+i for i in range(t-j, t)) for j in range(t+1)]
    X = [b[h] for a, h in I]+[10000+cambio]
    if d:
        X.append(b[d])
    X += [10000-cambio]+[b[h] for a, h in reversed(D)]
    edades = ([b[a] for a, h in I]+[0]*(1+int(bool(d)))+
              [b[a] for a, h in reversed(D)]+[0])
    M = 20000+b[-1]
    x, y = 0, M
    esquinas, viejas = set(), set()
    for u, a in zip(X, edades, strict=True):
        xx = x+u-a
        yy = M-x-u
        assert xx > x and yy < y
        if yy:
            esquinas.add((xx, yy))
            if a:
                viejas.add((xx, yy))
        x, y = xx, yy
    assert (x, y) == (M, 0)
    assert len(esquinas-viejas) == 2
    return esquinas, viejas


def transiciones():
    # Dos parejas sintéticas bastan para estudiar un índice interior.
    # En el índice repetido se fuerza la misma diferencia para las dos esquinas.
    # No se reconstruye aquí la familia de emparejamientos del §1.
    previos = {}
    caminos = {}
    for t in range(1, 8):
        filas = list(estados(t))
        simples = sum(not z[2] for z in filas)
        assert len(filas) == len(set(filas))
        assert simples == 2*3**(t-1)
        assert len(filas)-simples == 3**(t-1)
        for I, D, d in filas:
            assert altura(I)+altura(D)+d == t
            for A in (I, D):
                assert all(a < c for (a, h), (c, k) in zip(A, A[1:]))
        nuevos = {}
        cuenta['estados'] += len(filas)
        if t >= 2:
            for signo in (-1, 1):
                for E in filas:
                    V, viejas = construir(E, t, signo*100)
                    for P, B in previos.items():
                        cuenta['pruebas'] += 1
                        if not viejas <= B:
                            continue
                        if not all(any(x <= u and y <= v for u, v in V) for x, y in B):
                            continue
                        cuenta['aceptadas'] += 1
                        assert not P[2]
                        if E[2]:
                            cuenta['entradas_dobles'] += 1
                            continue
                        assert altura(E[0])-altura(P[0]) == (signo < 0)
                        c = max([0]+[c+(s != signo) for s, c in caminos.get(P, {}).items()])
                        assert c <= 1
                        destino = nuevos.setdefault(E, {})
                        destino[signo] = max(c, destino.get(signo, 0))
        previos = {E: construir(E, t, 0)[0] for E in filas}
        caminos = nuevos
        print('t', t, 'simples', simples, 'dobles', len(filas)-simples)
    assert max(c for Z in caminos.values() for c in Z.values()) == 1


if __name__ == '__main__':
    for q in (17, 19, 23, 29, 31, 47, 71, 97):
        pesos(q)
    transiciones()
    print(dict(cuenta))
