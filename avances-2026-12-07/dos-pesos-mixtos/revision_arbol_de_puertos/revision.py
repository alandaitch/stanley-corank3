"""ADPX. Comprobación propia por eliminación de hojas y áreas."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product

C = range(3)
stats = Counter()


def vec(q):
    a, b, c, _ = q
    return c-a, a-b


def opp(q):
    d = max(q[:3])
    return tuple(d-u for u in q[:3]) + (False,)


def profile(*p):
    count = Counter()
    for seq in p:
        for k, val in seq:
            count[k] += val
    return tuple(sorted((k, v) for k, v in count.items() if v))


# Comprobación geométrica de un nodo. La igualdad de área sustituye
# por completo al test de signos sobre las ternas de posiciones.
@lru_cache(120000)
def mass(arcs):
    M = sum(q[0] for q in arcs)
    s = t = area = cost = 0
    for q in arcs:
        if not q[3] and max(q[:3]) >= M:
            return None
        x, y = vec(q)
        area += s*y-t*x
        s, t = s+x, t+y
        a, b, c, _ = q
        cost += a*b+a*c+b*c
    assert s == t == 0
    return M if area+cost == M*M and area > 0 else None


@lru_cache(120000)
def ears(arcs):
    # El nodo que lleva el último puerto queda como raíz.
    # Cada hoja restante corta un intervalo de la palabra actual.
    profiles = set()
    M = mass(arcs)
    if M:
        profiles.add(((M, 1),))
    for lo in range(len(arcs)-2):
        for hi in range(lo+2, len(arcs)):
            if len(arcs) - (hi-lo) < 2:
                continue
            sub = arcs[lo:hi]
            # El desplazamiento de la cuerda fija la nueva terna.
            x = sum(vec(q)[0] for q in sub)
            y = sum(vec(q)[1] for q in sub)
            a = max(-x, y, 0)
            cord = (a, a-y, a+x, False)
            d = max(cord[:3])
            if not d:
                continue
            M = mass(sub+(opp(cord),))
            if M:
                for p in ears(arcs[:lo]+(cord,)+arcs[hi:]):
                    profiles.add(profile(p, ((M, 1), (d, -1))))
    return frozenset(profiles)


def sym(q):
    return tuple(i for i in C if q[i]), q[3]


@lru_cache(None)
def step(state, inp):
    seen, pairs, size = state
    ids, out = inp
    if any(((a+2) % 3, (a+1) % 3) in pairs for a in ids):
        # La secuencia a-1, a+1, a tiene signo negativo.
        return None
    add = {(i, j) for i in C for j in ids if i != j and seen[i]}
    fresh = list(seen)
    for i in ids:
        fresh[i] = 3 if seen[i] else 1 if out else 2
    return tuple(fresh), pairs | add, min(3, size+1)


def final(s):
    return s and s[2] == 3 and all(x in (1, 3) for x in s[0])


def algorithm(arcs):
    m = len(arcs)
    first = ((0, 0, 0), frozenset(), 0)
    partial, avail = {}, {}
    for a in range(m-1, -1, -1):
        Q = [0]*3
        for b in range(a+1, m+1):
            Q = [Q[i]+arcs[b-1][i] for i in C]
            states = partial[a, b] = set()
            for c in range(a+1, b):
                if (c, b) in avail:
                    for s in partial[a, c]:
                        u = step(s, avail[c, b])
                        if u:
                            states.add(u)
            if b-a == m:
                return any(map(final, states))
            if b == a+1:
                q = arcs[a]
            else:
                q = tuple(x-min(Q) for x in Q)+(False,)
                if not any(q[:3]) or not any(final(step(s, sym(opp(q)))) for s in states):
                    continue
            avail[a, b] = sym(q)
            states.add(step(first, sym(q)))


def expected(n, sites):
    # Inclusión y exclusión en la unión de cajas maximales.
    p = Counter({n: 1})
    for k in range(1, len(sites)+1):
        for subset in combinations(sites, k):
            d = [min(x) for x in zip(*subset)]
            for j in range(4):
                for a in combinations(d, j):
                    p[n-sum(a)] += (-1)**(k+j)
    assert p[0] == len(sites)
    del p[0]
    return profile(p.items())


def forests(n, sites):
    border = [(0, y, n-y) for y in range(n-1, 0, -1)]
    vertices = border + list(sites)
    choices = [[r for r in vertices if r[0] < p[0] and r[1] >= p[1] and r[2] >= p[2]]
               for p in sites]
    for roots in product(*choices):
        kids = {v: [] for v in vertices}
        for v, r in zip(sites, roots):
            kids[r].append(v)
        for orders in product(*(permutations(kids[p]) for p in vertices)):
            order = dict(zip(vertices, orders))
            arcs = [(1, 0, 0, True)]*n
            loops = []

            def visit(p):
                for q in order[p]:
                    d = q[0]-p[0]
                    port = (0, p[1]-q[1], d, False)
                    arcs.append(port)
                    loops.append((d, -1))
                    visit(q)
                    arcs.append(opp(port))

            for b in border:
                arcs.append((0, 1, 0, True))
                visit(b)
            arcs.append((0, 1, 0, True))
            arcs.extend([(0, 0, 1, True)]*n)
            yield tuple(arcs), loops


def test(n, sites):
    target = expected(n, sites)
    count = 0
    for word, loops in forests(n, sites):
        valid = algorithm(word)
        answers = ears(word)
        assert valid == bool(answers) and len(answers) <= 1
        assert all(profile(p, loops) == target for p in answers)
        stats["palabras"] += 1
        stats["aceptadas"] += int(valid)
        count += int(valid)
    assert count
    stats["conjuntos"] += 1


def main():
    for n in range(3, 6):
        interior = [(x, y, n-x-y) for x in range(1, n) for y in range(1, n-x)]
        for h in range(len(interior)+1):
            for sites in combinations(interior, h):
                test(n, sites)
            print(n, h, stats)
            if n == 5 and h == 2:
                break
    for g in range(3, 51):
        for u in range(1, g-1):
            for d in range(u+1, g):
                demands = [(u, g+u-d, 0), (0, d, u), (g, 0, g)]
                for size in (1, 2):
                    for subset in combinations(demands, size):
                        v = tuple(map(sum, zip(*subset)))
                        assert max(v)-min(v) > u
                stats["ventanas"] += 1
    print(stats)


if __name__ == '__main__':
    assert __debug__
    main()
