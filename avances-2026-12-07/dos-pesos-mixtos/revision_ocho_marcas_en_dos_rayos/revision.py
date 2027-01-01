"""Control independiente de OMRX. Python 3.10 o posterior, -B."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from random import Random

tot = Counter()
rng = Random(49130)


def aporte(H, i, w, h, a=1):
    H[i] += a
    H[i+w] -= a
    H[i+h] -= a
    H[i+w+h] += a


def barrer(V):
    # Cada marca desbloquea una sección rectangular de nuevas celdas al cortar por x.
    anterior = 0
    for x in sorted({u for u, v in V}):
        y = 0
        for s, v in sorted((u+v, v) for u, v in V if u >= x):
            if v > y:
                yield anterior, y, x-anterior, v-y, s
                y = v
        anterior = x


def franjas(q, a, T, modo):
    S = a+T
    if modo == 2:
        assert q == 4 and 2*a < 2*T <= 3*a
        c = T-a
        V = {(T, a), (2*a, T+c), (a, S), (2*a, 2*T), (T, 2*T+a),
             (2*a, 3*T+c), (a, 2*S), (2*a-c, 4*T)}
        V.update((i*a, j*T) for i in (3, 4) for j in range(1, 5))
    else:
        V = set()
        for t in range(q):
            r = t*a % S if modo else 0
            u = r if r < T else 0
            assert u % a == 0
            for j in range(q):
                V.add(((j+1)*a, t*T+(max(0, u-j*a) or T)))
    assert len(V) == q*q and (q*a, q*T) in V
    assert {y for x, y in V if x == q*a} == set(range(T, q*T+1, T))
    if modo:
        assert all(x >= -y % S for x, y in V)
    return V


def criterio(q, a, T):
    if a % T == 0 or T % a == 0 or T >= (q-2)*a or a >= (q-1)*T:
        return 1
    if q == 4 and a < T and 2*T <= 3*a:
        return 2
    return 0


def incidencias(q, w, p):
    # Se toman las paralelas verticales y opcionalmente la recta del infinito.
    b = len(w)
    W = [a for a in w for _ in range(q)]+([p] if p else [])
    N = sum(W)
    L = [list(range(q*i, q*(i+1)))+([b*q] if p else []) for i in range(b)]
    def altura(i, u, v):
        if i == q:
            return u
        if q == 4:
            d = (u if i % 2 else 0) ^ (2*u if i >= 2 else 0)
            return (d ^ 7 if d >= 4 else d) ^ v
        return (u*i+v) % q
    L.extend([q*i+altura(i, u, v) for i in range(b)] for u, v in product(range(q), repeat=2))
    assert Counter(e for l in L for e in combinations(l, 2)) == Counter(combinations(range(len(W)), 2))
    k = 1-len(W)+sum(len(l)-1 for l in L)
    H = Counter({0: 1, N: -k})
    for a in W:
        H[N-a] -= 1
    for l in L:
        H[N-sum(W[i] for i in l)] -= 1
        for i in l:
            H[N-W[i]] += 1
    return H, k


def tablero(q, w, interno=False):
    M, B = set(), Counter()
    x = 0
    n = sum(w)*q
    for i, a in enumerate(w[:-1]):
        T = sum(w[i+1:])
        modo = criterio(q, a, T) if i else 0
        assert modo or not i
        if modo == 2:
            if i+2 < len(w):
                assert interno
                tot['especiales internas'] += 1
            else:
                tot['especiales finales'] += 1
        M.update((x+u, v) for u, v in franjas(q, a, T, modo))
        aporte(B, 0, a, T, q*q)
        x += q*a
        assert (x, q*T) in M
    centros = (0, rng.randint(1, 50))
    H = [Counter(), Counter()]
    A = Counter()
    for x, y, u, v, s in barrer(M):
        assert x+u+y+v <= s <= n
        aporte(A, s-x-u-y-v, u, v)
        for j, p in enumerate(centros):
            aporte(H[j], x+y, u, v)
            aporte(H[j], x+y+n+p-s, u, v, -1)
        tot['rectángulos'] += 1
    assert A == B
    for j, p in enumerate(centros):
        esperado, k = incidencias(q, w, p)
        assert H[j] == esperado
        assert sum(u+v < n+p for u, v in M) == k
        tot['series'] += 1
        tot['maximales'] += k
    tot['tableros'] += 1


def reordenar(w):
    if len(w) == 2:
        return w
    a, b, c = w[-3:]
    for x, y, z in ((a,b,c), (b,c,a), (a,c,b)):
        if y >= 2*x or 2*y <= 3*x:
            return (z,)+w[:-3]+(x,y)
    raise AssertionError


def identidad():
    # Exponentes como pares formales en a y c, sin evaluar z.
    def mas(*w):
        D = Counter()
        for u in w:
            D.update(u)
        return D
    def factor(u, x, y, signo=-1):
        return mas(u, {(a+x,b+y): signo*z for (a,b),z in u.items()})
    def mon(x, y):
        return Counter({(x,y): 1})
    def tramo(x, y, t, u):
        return factor(mon(x,y), t, u)
    def A(x=0,y=0):
        return tramo(x,y,1,0)
    D = tramo(1,-1,0,2)
    J = mas(A(0,1), A(0,1), tramo(0,0,1,1), tramo(1,0,0,1), A(), D)
    K = mas(A(), A(), D, D, A(1,-1), A(1,-2))
    E = tramo(0,1,1,2)
    L = mas(E, E, A(0,1), A())
    F = tramo(0,0,1,2)
    N = mas(F, F, A(), A(1,0))
    assert mas(factor(J,1,0), factor(mas(K,N),0,1), factor(L,1,-2)) == factor({(0,0):8,(1,0):-8},1,1)


if __name__ == '__main__':
    identidad()
    for q in range(2, 13):
        for a, T in product(range(1, 13), repeat=2):
            modo = criterio(q, a, T)
            if not modo:
                continue
            V = franjas(q, a, T, modo)
            A, B = Counter(), Counter()
            for x, y, u, v, s in barrer(V):
                aporte(A, s-x-u-y-v, u, v)
            aporte(B, 0, a, T, q*q)
            assert A == B
            tot['franjas aisladas'] += 1
    for b in range(2, 6):
        for w in combinations_with_replacement(range(1, 7), b):
            tablero(4, reordenar(w))
    for a in range(2, 25):
        for T in range(a+1, 3*a//2+1):
            tablero(4, [1, a, 1, T-1], True)
    for q in (2, 3, 5, 7, 11):
        for _ in range(6):
            w = [rng.randint(1, 6)]
            for j in range(q-1):
                if sum(w) >= q-2:
                    w.insert(0, rng.randint(1, sum(w)//max(1, q-2)))
                else:
                    w.insert(0, sum(w))
            tablero(q, [rng.randint(1, 20)]+w)
    for k in sorted(tot):
        print(k, tot[k])
