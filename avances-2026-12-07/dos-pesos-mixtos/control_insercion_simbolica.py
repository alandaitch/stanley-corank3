"""Inserción en tres variables. Python 3.10 o posterior."""

from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product

AX = range(3)


def sublists(A, nonempty=False):
    for r in range(int(nonempty), len(A)+1):
        yield from combinations(A, r)


def partitions(n, a=1):
    if not n:
        yield ()
    for i in range(a, n+1):
        for row in partitions(n-i, i):
            yield (i,)+row


def sites(n):
    return [(x, y, n-x-y) for x in range(1,n) for y in range(1,n-x)]


@cache
def trees(v):
    # Por cada árbol guarde sus cortes con aristas y vértices interiores.
    edges = list(combinations(range(v), 2))
    out = []
    for E in combinations(edges, v-1):
        cuts = []
        for t, (p,q) in enumerate(E):
            X = {p}
            changed = True
            while changed:
                old = len(X)
                for j,(a,b) in enumerate(E):
                    if j != t and (a in X or b in X):
                        X.update((a,b))
                changed = len(X) != old
            if q in X:
                break
            cuts.append((tuple(X),tuple(j for j,(a,b) in enumerate(E) if a in X and b in X)))
        else:
            out.append((E,cuts))
    return out


@cache
def cuts(G, h, delta):
    n = sum(G)
    out = set()
    for a in range(h+1):
        for D in combinations_with_replacement(delta, a):
            # Se pueden renumerar los vértices para fijar la lista de masas.
            M = G+D
            for d in set(permutations(D+(0,)*(len(G)-1))):
                for E,parts in trees(len(M)):
                    if any(d[t] >= min(M[i],M[j]) for t,(i,j) in enumerate(E)):
                        continue
                    W = []
                    for t,(X,L) in enumerate(parts):
                        if not d[t]:
                            w = n - sum(M[i] for i in X) + sum(d[j] for j in L)
                            assert 0 < w < n
                            W.append(min(w,n-w))
                    out.add(tuple(sorted(W)))
    return out


def old_data(S):
    delta = set()
    for values in zip(*S):
        for a,b in combinations(sorted(set(values) | {0}), 2):
            delta.add(b-a)
    return tuple(sorted(delta))


@cache
def old_pairs(S,t):
    return tuple(tuple((v,i) for v,I in zip(S,order) for i in I)
                 for order in product(tuple(sublists(AX,True)), repeat=len(S))
                 if sum(map(len,order))==t)


def lists(S,G,symbolic):
    n = sum(G)
    s = len(G)
    h = len(S)
    if symbolic:
        matrices = cuts(G,h,old_data(S))
    else:
        matrices = [tuple(w for w in range(1,n//2+1) for _ in range(6))]
    # Para cada arista de borde se puede elegir una de las seis orientaciones.
    # En la lista completa de comparación se admiten las seis a la vez.
    for k in range(s):
        trials = {W for M in matrices for W in combinations(M,k)}
        for W in trials:
            axes = [set((p,p.index(0)) for p in permutations((0,w,n-w))) for w in W]
            for P in product(*axes):
                # La ordenación solo se aplica dentro de anchos iguales.
                if len(set(P)) < len(P) or any(W[i]==W[i+1] and P[i]>P[i+1] for i in range(k-1)):
                    continue
                for Q in old_pairs(S,h+s-1-k):
                    yield Q+P


@cache
def terms(V):
    return [(sum(a),(-1)**len(a)) for a in sublists(V)]


def numerator(S):
    N = Counter()
    for A in sublists(S,True):
        sign = (-1)**(len(A)-1)
        for k,c in terms(tuple(map(min,zip(*A)))):
            N[k] += sign*c
    return N


def shift(v,i,f):
    return v[:i]+(v[i]+f,)+v[i+1:]


def translated(P,f):
    return tuple(shift(v,i,f) for v,i in P)


def target(S,G,f):
    n = sum(G)
    B = Counter({0:1,n:len(G)-1})
    B.subtract(n-g for g in G)
    U = numerator(S)
    U.subtract(B)

    Z = B.copy()
    Z.update({k+f:c for k,c in U.items()})
    return Z


def expanded(V):
    A = {x for v in V for x in product(*(range(t) for t in v))}
    H = Counter(map(sum,A))
    for _ in AX:
        H.subtract({k+1:c for k,c in H.items()})
    return H


def scale(v,k):
    return tuple(k*x for x in v)


def lift(S,G,P,k):
    return tuple(scale(v,k) for v in S), scale(G,k), tuple((scale(v,k),i) for v,i in P)


def inspect(S,G,stat):
    n = sum(G)
    expected = target(S,G,n)
    assert numerator(S)==expanded(S)
    sets = []
    for symbolic in (True,False):
        out = set()
        for P in lists(S,G,symbolic):
            stat["cortes" if symbolic else "lista completa"] += 1
            V = translated(P,n)
            if numerator(V)==expected:
                out.add(P)
        sets.append(out)
    assert sets[0]==sets[1]
    stat["pedidos"] += 1
    stat["pedidos positivos"] += bool(sets[0])
    stat["soluciones"] += len(sets[0])
    ordinary = {sum(A) for A in sublists(G)}
    for P in sets[0]:
        if any(w not in ordinary for v,i in P if not v[i] for w in v):
            stat["correcciones necesarias"] += 1
        for f in (1,3):
            assert expanded(translated(P,f))==target(S,G,f)
        T,H,A = lift(S,G,P,10**24+3)
        assert numerator(translated(A,sum(H)))==target(T,H,sum(H))
    return sets[0]


def main():
    for n in (3,4,5):
        stat = Counter()
        for G in partitions(n):
            if len(G)<2:
                continue
            for h in range(1,6-len(G)):
                for S in combinations(sites(n),h):
                    inspect(S,G,stat)
        print(n,sorted(stat.items()),flush=True)
    S = ((1,5,2),(3,2,3),(2,1,5))
    G = (4,4)
    P = tuple((v,0) for v in S+((0,7,1),))
    stat = Counter()
    assert P in inspect(S,G,stat)
    print("Ejemplo",sorted(stat.items()),flush=True)
    # Enumeración de todos los orígenes de borde tras escalar los datos.
    for k in (2,3):
        T,H,Q = lift(S,G,P,k)
        stat = Counter()
        solutions = inspect(T,H,stat)
        assert Q in solutions
        assert all(all(x%k==0 for v,i in A for x in v) for A in solutions)
        print("Factor",k,sorted(stat.items()),flush=True)


if __name__=="__main__":
    main()
