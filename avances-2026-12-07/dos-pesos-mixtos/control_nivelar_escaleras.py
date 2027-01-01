"""Control auxiliar de Nivelar escaleras de exteriores con pesos distintos."""
from itertools import combinations
from collections import Counter
from random import Random


rnd = Random(30122026)
pair = lambda a: combinations(sorted(a), 2)


def experiment(b, partitions, free):
    Q = list(range(len(b)))
    K = sum(b)
    high = max(b)

    def mass(g):
        return sum(b[i] for i in g)

    def rho(g):
        return mass(g)-max(b[i] for i in g)

    # Crear los datos de la geometría. Los índices desde len(b) son de A.
    weights = b[:]
    groups = []
    long_lines = []
    blocks = []
    for f in partitions:
        rest = set(Q)
        center = len(weights)
        d = rnd.randint(1, 15)
        weights.append(d)
        g = sorted(f, key=rho, reverse=True)
        for l in g:
            assert set(l) <= rest
            rest -= set(l)
            long_lines.append([center]+l)
        groups.append((g[0], d, g[1:]+[[i] for i in sorted(rest)]))
        free = free+g[1:]
    long_lines += [l for l in free if not any(set(l) <= set(x) for x in long_lines)]
    for l in free:
        if len(l) >= 3:
            groups.append((l, 0, [[i] for i in Q if i not in l]))

    rnd.shuffle(groups)
    for l, d, g in groups:
        n = len(l)*(len(l)-1)//2
        c = [high+rnd.choice([0, 0, 0, 2]) for _ in range(2+n)]
        c[1] = max([c[1]]+[rho(x) for x in g])
        weights.extend(c)
        blocks.append((l, d, g, c))
    loose = [rnd.randint(1, 9) for _ in range(rnd.randint(0, 3) if groups else 2)]
    weights.extend(loose)
    weights.append(rnd.randint(1, 7))
    n = sum(weights)
    A = list(range(len(Q), len(weights)))
    lines = long_lines+[A]
    allpairs = set(pair(range(len(weights))))
    for l in lines:
        for p in pair(l):
            allpairs.remove(p)
    lines += sorted(allpairs)

    # Numerador matroidal sin usar las capas.
    rhs = [0]*(n+1)
    rhs[0] = 1
    rep = Counter()
    for l in lines:
        rhs[n-sum(weights[i] for i in l)] -= 1
        rep.update(l)
    for i, x in enumerate(weights):
        rhs[n-x] += rep[i]-1
    rhs[n] -= 1-len(weights)+sum(len(l)-1 for l in lines)

    # Construcción en coordenadas desde uno.
    P = [0]*K
    M = [0]*K
    marks = set()

    def layer(t):
        u, v = [], []
        for w, y in t:
            r = len(u)+w
            if P[r-1] < y:
                marks.add((r, y))
            u.extend([y]*w)
            v.extend([y+r]*w)
        assert len(u) == K and u == sorted(u, reverse=True)
        assert v == sorted(v)
        assert all(x <= y for x, y in zip(P, u))
        assert all(x <= y for x, y in zip(M, v))
        P[:], M[:] = u, v

    order = Q
    for d in loose:
        layer([(b[i], P[0]+d) for i in order])
    changes = 0
    for l, d, g, c in blocks:
        rnd.shuffle(l)
        rnd.shuffle(g)
        for v in g:
            v.sort(key=b.__getitem__, reverse=True)
        tail = [i for u in g for i in u]
        order = l+tail
        layer([(b[i], P[0]+c[0]) for i in order])
        base = P[0]+d
        H = {i: mass(l[j+1:]) for j, i in enumerate(l)}
        layer([(b[i], base+H[i]) for i in l]+[(mass(u), base) for u in g])
        step = iter(c[1:-1])
        for a, pivot in enumerate(l[1:], 1):
            seq = l[:]
            for j in range(a-1, -1, -1):
                x = seq[j]
                assert H[x]-H[pivot] == b[pivot]
                H[x] = H[pivot]
                base += next(step)
                t = [(b[i], base+H[i]) for i in seq]
                t[j:j+2] = [(b[x]+b[pivot], base+H[x])]
                layer(t+[(b[i], base) for i in tail])
                seq[j:j+2] = [pivot, x]
                changes += 1
        layer([(b[i], base+c[-1]) for i in order])

    assert P == [sum(weights[i] for i in A[:-1])]*K
    for j in range(len(Q)-1, 0, -1):
        layer([(b[i], P[sum(b[x] for x in order[:l])]+(b[order[j]] if l < j else 0))
               for l, i in enumerate(order)])
    # Divisores. Sobre cada (x,y) se toma el mayor exponente z posible.
    delta = [0]*(n+1)
    top = [-1]*(max(P)+2)
    for x in range(K, 0, -1):
        for y in range(P[x-1], 0, -1):
            top[y] = max(top[y], top[y+1], n-1-x-y if (x, y) in marks else -1)
            assert top[y] >= 0
            delta[x+y-2] += 1
            delta[x+y-1+top[y]] -= 1
    for _ in range(2):
        delta = [x-y for x, y in zip(delta, [0]+delta)]
    assert delta == rhs
    return (1, len(groups), changes, len(marks), sum(P), n)

def cases():
    for e in range(2, 12):
        Q = list(range(e))
        for t in range(3):
            b = [rnd.randint(1, 9) for _ in Q]
            if t == 1:
                b = [4]*e
            yield b, [], []
            yield b, [[Q[:]]], []
            yield b, [], [Q[:]]
            if e >= 6:
                yield b, [[Q[:e//2], Q[e//2:]]], []
        for _ in range(24):
            b = [rnd.randint(1, 7) for _ in Q]
            available = set(pair(Q))
            parts, pure = [], []
            for _ in range(7):
                which = set(Q)
                g = []
                while len(which) >= 2:
                    candidates = [p for p in sorted(available) if set(p) <= which]
                    if not candidates:
                        break
                    u = list(rnd.choice(candidates))
                    for i in rnd.sample(sorted(which-set(u)), len(which)-2):
                        if set(pair(u+[i])) <= available and rnd.random() < .4:
                            u.append(i)
                    g.append(u)
                    which -= set(u)
                    available -= set(pair(u))
                if g:
                    if rnd.random() < .65:
                        parts.append(g)
                    else:
                        pure.extend(g)
            yield b, parts, pure


if __name__ == "__main__":
    out = [experiment(*data) for data in cases()]
    print("Casos, tramos, cambios, marcas, celdas, masa máxima")
    print(*(sum(s) for s in list(zip(*out))[:5]), max(s[5] for s in out))
