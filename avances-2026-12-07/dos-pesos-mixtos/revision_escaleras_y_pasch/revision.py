"""Control propio EYPX. Python 3.10 o posterior. Sin paquetes adicionales."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product

C = range(3)
stats = Counter()


def orders(t):
    if isinstance(t, int):
        return [[t], [t], [t]]
    sub = [orders(u) if u is not None else [[], [], []] for u in t]
    return [sum((sub[j][i] for j in ((i-1) % 3, i, (i+1) % 3)), []) for i in C]


def uniform(seq, *directions):
    if not seq:
        return None
    if len(seq) == 1:
        return seq[0]
    i = next(i for i in C if set(directions) <= {i, (i+1) % 3})
    node = [None]*3
    node[i], node[(i+1) % 3] = seq[0], uniform(seq[1:], *directions)
    return tuple(node)


def subst(tree, p, sub):
    if isinstance(tree, int) or tree is None:
        return sub if tree == p else tree
    return tuple(subst(c, p, sub) for c in tree)


def anti(rows):
    for a, b in combinations(rows, 2):
        if all(x <= y for x, y in zip(a, b)) or all(x >= y for x, y in zip(a, b)):
            return False
    return True


def check(t, stars):
    if isinstance(t, int):
        assert not stars
        return
    lists = [orders(u)[i] if u is not None else [] for i, u in enumerate(t)]
    allpts = sum(lists, [])
    assert len(allpts) == len(set(allpts))
    crossing = []
    sub = [[] for _ in C]
    for star in stars:
        cells = [[v for v in star if v in seq] for seq in lists]
        if all(len(cell) == 1 for cell in cells):
            crossing.append(tuple(lists[i].index(cells[i][0]) for i in C))
        else:
            k = next(i for i in C if len(cells[i]) == 3)
            sub[k].append(star)
    assert anti(crossing)
    for i in C:
        if lists[i]:
            check(t[i], sub[i])


def ladder(A, B, Z, alt=False):
    r = len(A)
    s = 1 if r % 2 else 2
    if s == 1:
        X = uniform([A[0], B[0]], 0)
        D, E = B, A
    else:
        X = (uniform([B[1], A[1]], 0), Z[1], uniform([A[0], B[0]], 0, 2))
        D, E = A, B
    I = (uniform(D[r-1:s:-2], 0), uniform(D[r-2:s-1:-2], 1),
         uniform(Z[s+1:], 0, 2))
    if alt:
        I = (uniform(Z[s+1:], 0), uniform(D[r-1:s:-2], 1), uniform(D[r-2:s-1:-2], 2))
    Y = (I, uniform(E[r-1:s:-2], 1), uniform(E[r-2:s-1:-2], 2))
    return X, Y, uniform([Z[s], Z[0]], 2)


def test_ladders():
    for r in range(3, 45):
        A, B, Z = [list(range(start, start+r)) for start in (0, r, 2*r)]
        stars = [(D[i-1], D[i], Z[i]) for D in (A, B) for i in range(1, r)]
        stars.extend([(A[-1], (A if r % 2 else B)[0], Z[0]),
                      (B[-1], (B if r % 2 else A)[0], Z[0])])
        check(ladder(A, B, Z), stars)
        check(ladder(A, B, Z, True), stars)
        stats["escaleras"] += 2


def partitions(n, bound):
    if n == 0:
        yield []
    for a in range(1, min(bound, n)+1):
        for rest in partitions(n-a, a):
            yield [a]+rest


def matching(vertices):
    if not vertices:
        yield []
        return
    x, *others = vertices
    for y in others:
        for rest in matching([v for v in others if v != y]):
            yield [(x, y)]+rest


def graphs(n):
    # Los primeros dos colores son ciclos pares alternados, incluso dígonos.
    # El tercero es un emparejamiento cualquiera.
    seen = set()
    for sizes in partitions(n//2, n//2):
        G = [[None]*3 for _ in range(n)]
        x = 0
        for a in sizes:
            for j in range(2*a):
                u, v = x+j, x+(j+1) % (2*a)
                G[u][j % 2], G[v][j % 2] = v, u
            x += 2*a
        for pairs in matching(list(range(n))):
            for u, v in pairs:
                G[u][2], G[v][2] = v, u
            keys = []
            for r in range(n):
                order = [r]
                for u in order:
                    for v in G[u]:
                        if v not in order:
                            order.append(v)
                if len(order) < n:
                    break
                keys.append(tuple(tuple(order.index(v) for v in G[u]) for u in order))
            if keys and min(keys) not in seen:
                key = min(keys)
                seen.add(key)
                yield {i: dict(enumerate(row)) for i, row in enumerate(key)}


def edges(G):
    return [(u, v, c) for u in G for c, v in G[u].items() if u < v]


def star(P, u):
    return tuple(P[u, c] for c in C)


def edge_classes(G, P):
    # Núcleo racional exacto de la matriz sin signos.
    E = edges(G)
    mat = [[Fraction(w in (u, v)) for u, v, _ in E] for w in G]
    piv = []
    for j in range(len(E)):
        k = len(piv)
        i = next((s for s in range(k, len(mat)) if mat[s][j]), None)
        if i is None:
            continue
        mat[k], mat[i] = mat[i], mat[k]
        d = mat[k][j]
        mat[k] = [v/d for v in mat[k]]
        for i in range(len(mat)):
            if i != k and mat[i][j]:
                mat[i] = [x-mat[i][j]*y for x, y in zip(mat[i], mat[k])]
        piv.append(j)
    free = [j for j in range(len(E)) if j not in piv]
    coords = {}
    for h, (u, v, c) in enumerate(E):
        if h in free:
            value = tuple(int(j == h) for j in free)
        else:
            value = tuple(-mat[piv.index(h)][j] for j in free)
        coords[P[u, c]] = value
    return coords, len(piv) == len(G)


def base(G, P):
    val, odd = edge_classes(G, P)
    classes = Counter(val.values())
    twins = defaultdict(list)
    for u in G:
        twins[tuple(val[p] for p in star(P, u))].append(u)
    if odd:
        assert max(classes.values()) <= 2
        for ids in twins.values():
            for u, v in combinations(ids, 2):
                assert v in G[u].values()
    lists = []
    for c in C:
        byval = defaultdict(set)
        for u in G:
            byval[val[P[u, c]]].add(P[u, c])
        orders_c = [[]]
        for z in sorted(byval):
            orders_c = [s+list(p) for s in orders_c for p in permutations(sorted(byval[z]))]
        lists.append(orders_c)
    for seqs in product(*lists):
        if anti([tuple(seqs[c].index(P[u, c]) for c in C) for u in G]):
            stats["etiquetas"] += 1
            return tuple(uniform(seqs[c], c) for c in C)
    # Si no hay desempate, reconstruimos la escalera a partir de gemelos.
    assert odd and all(len(z) == 2 for z in twins.values())
    pair = {u: z for z in twins.values() for u in z}
    u, v = pair[min(G)]
    used = []
    A, B, Z = [], [], []
    while u not in used:
        used.extend((u, v))
        c = next(c for c in C if G[u][c] == v)
        Z.append(P[u, c])
        d = next(c for c in C if G[u][c] not in used or
                 (len(used) == len(G) and G[u][c] in used[:2]))
        A.append(P[u, d])
        B.append(P[v, d])
        u, v = G[u][d], G[v][d]
        assert set((u, v)) == set(pair[u])
    assert len(used) == len(G)
    stats["sin_desempate"] += 1
    return ladder(A, B, Z)


def cut(G):
    E = edges(G)
    for k in range(2, len(G)//2+1):
        for U in combinations(G, k):
            crossing = [(u, c) for u in U for c in C if G[u][c] not in U]
            if len(crossing) == 2:
                (u, i), (v, j) = crossing
                assert i == j and u != v and G[u][i] != G[v][j]
                return U, u, v, i


def close(G, ids, u, v, c):
    H = {x: dict(G[x]) for x in ids}
    H[u][c], H[v][c] = v, u
    return H


def split(G, P, Q, t):
    for u, v, c in edges(G):
        if P[u, c] != P[v, c] and Q[u, c] == Q[v, c]:
            t = subst(t, Q[u, c], (P[u, c], P[v, c], None))
    return t


def join_small(P, u, v, c, tree, k4):
    L = orders(tree)[0]
    if L.index(P[u, c]) < L.index(P[v, c]):
        u, v = v, u
    i, j = [a for a in C if a != c]
    if k4 is not None:
        z = P[next(w for w in k4 if w not in (u, v)), c]
        tree = subst(tree, P[v, c], (P[v, c], z, None))
    left = uniform(list(dict.fromkeys([P[u, i], P[v, i]])), 1)
    right = uniform(list(dict.fromkeys([P[u, j], P[v, j]])), 2)
    return tree, left, right


def solve(G, P):
    missing = [(u, v, c) for u, v, c in edges(G) if P[u, c] != P[v, c]]
    U = cut(G)
    if U is None:
        if len(G) == 2:
            rows = list(G)
            i, j = [q[2] for q in missing[:2]]
            result = []
            for c in C:
                seq = list(dict.fromkeys(P[u, c] for u in rows))
                result.append(uniform(seq[::-1] if c == j else seq, c))
            return tuple(result)
        Q = dict(P)
        for u, v, c in missing:
            Q[v, c] = Q[u, c]
        if len(G) == 4:
            u, v, c = missing[0]
            Q[v, c] = P[v, c]
            T = join_small(Q, u, v, c, (P[u, c], P[v, c], None), G)
        else:
            T = base(G, Q)
        return split(G, P, Q, T)

    S, u, v, c = U
    R = [p for p in G if p not in S]
    H = close(G, S, u, v, c)
    J = close(G, R, G[u][c], G[v][c], c)
    assert cut(H) is None
    T = solve(J, P)
    for y in (P[u, c], P[v, c]):
        if y not in orders(T)[0]:
            T = (T, y, None)
    if len(S) == 2:
        stats["corte_paralelas"] += 1
        return join_small(P, u, v, c, T, None)
    if len(S) == 4 and not any(x in S and y in S for x, y, _ in missing):
        stats["corte_K4"] += 1
        return join_small(P, u, v, c, T, S)
    stats["corte_simple"] += 1
    Q = dict(P)
    mark = min(P.values())-1
    Q[u, c] = Q[v, c] = mark
    return subst(solve(H, Q), mark, T)


def test_graphs():
    for n in range(2, 11, 2):
        for G in graphs(n):
            stats["grafos_"+str(n)] += 1
            E = edges(G)
            choices = [set(), set(E)]
            for e in E:
                choices.append({e})
            seen = set()
            for split_edges in choices:
                selected = set()
                P = {}
                closed = set()
                for u, v, c in E:
                    P[u, c] = 3*u+c
                    if (u, v) in closed or (u, v, c) in split_edges:
                        P[v, c] = 3*v+c
                        selected.add((u, v, c))
                    else:
                        P[v, c] = P[u, c]
                        closed.add((u, v))
                key = tuple(sorted(selected))
                if not selected and n == 4 or key in seen:
                    continue
                seen.add(key)
                T = solve(G, P)
                assert sorted(orders(T)[0]) == sorted(set(P.values()))
                check(T, [star(P, u) for u in G])
                stats["arboles"] += 1


def test_pasch():
    for w in product(range(1, 5), repeat=6):
        a, b, c, d, e, f = w
        if d > e:
            continue
        n = sum(w)
        sites = []
        old = []
        for h, row in enumerate(((a, c, b), (a, c+d, b), (a+e, c, b+d))):
            ends = (row[0], row[0]+row[1])
            if old:
                assert all(0 <= x-y <= w[h+2] for x, y in zip(ends, old))
            old = ends
            for x in ends:
                sites.append((n-sum(row), x, sum(row)-x))

        # Las listas se eligen refinando los grupos de los arcos.
        for i, seq in enumerate(((a, e, c, b, d, f), w, w[::-1])):
            cuts = [sum(seq[:j]) for j in range(1, 6)]
            for v in sites:
                assert any(v[(i+1) % 3] <= t <= n-v[(i+2) % 3] for t in cuts)

        target = Counter({0: 1, n: -6})
        for v in w:
            target[n-v] += 2
        for val in (a+b+c, d+e+c, d+b+f, a+e+f, a+d, b+e, c+f):
            target[n-val] -= 1
        num = Counter()
        for k in range(1, 7):
            for vals in combinations(sites, k):
                dimensions = tuple(map(min, zip(*vals)))
                for h in range(4):
                    for factors in combinations(dimensions, h):
                        num[sum(factors)] += (-1)**(k+h+1)
        assert num == target
        stats["pasch"] += 1


if __name__ == "__main__":
    assert __debug__
    test_ladders()
    test_graphs()
    test_pasch()
    for key, value in sorted(stats.items()):
        print(key, value)
