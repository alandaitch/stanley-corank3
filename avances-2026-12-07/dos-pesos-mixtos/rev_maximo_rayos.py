"""Comprobación independiente por inserción. Ningún humano revisó este texto."""
from functools import lru_cache
from collections import defaultdict
from itertools import combinations, permutations, accumulate

trios = [tuple(map(int, t)) for t in
         "235 567 145 079 478 289 026 349 368 018 169 127".split()]
third = {}
for t in trios:
    for a, b, c in permutations(t):
        assert (a, b) not in third
        third[a, b] = c


def blocks(g, R):
    seen = set()
    for j in sorted(R):
        if j in seen:
            continue
        v = third.get((g, j))
        if v in R:
            seen.add(v)
            yield (1 << j) + (1 << v)
        else:
            yield 1 << j


def letters(c):
    return "".join(str(i) for i in range(9) if c >> i & 1)


@lru_cache(None)
def dom(a, b):
    # Inyección de las letras, de mayor a menor.
    A, B = letters(a)[::-1], letters(b)[::-1]
    return len(A) <= len(B) and all(x <= y for x, y in zip(A, B))


@lru_cache(None)
def words(g, R):
    B = tuple(blocks(g, R))
    return [tuple(accumulate(v))[:-1] for v in permutations(B)]


def reachable(order, start):
    ray = tuple(accumulate(order))[:-1]
    print("rayos", *map(letters, order))
    prev = {}
    counts = []
    for k in range(start, 10):
        curr = defaultdict(set)
        for T in combinations(range(9), k):
            for g in T:
                R = tuple(i for i in T if i != g)
                if k != start and R not in prev:
                    continue
                m = sum(1 << j for j in R)
                family = [V for V in words(g, R) if not V or
                          any(dom(V[-1], C) and dom(C, m) for C in ray)]
                if not family:
                    continue
                full = (1 << len(family)) - 1
                if k == start:
                    valid = full
                else:
                    has = defaultdict(int)
                    for i, V in enumerate(family):
                        for v in V:
                            has[v] |= 1 << i
                    valid = 0
                    requests = {}
                    for h, A in prev[R]:
                        group = full
                        for a in A:
                            if (h, a) not in requests:
                                mask = 0
                                for v, bitset in has.items():
                                    if dom(a, v) and dom(v, a + (1 << h)):
                                        mask |= bitset
                                requests[h, a] = mask
                            group &= requests[h, a]
                            if not group:
                                break
                        valid |= group
                        if valid == full:
                            break
                while valid:
                    bit = valid & -valid
                    curr[T].add((g, family[bit.bit_length() - 1]))
                    valid -= bit
        prev = curr
        counts.append(sum(map(len, curr.values())))
    print("filas alcanzables desde", start, counts)
    return counts[-1]


W = sorted(blocks(9, range(9)), key=int.bit_length)
assert not reachable(W, 5)
for i in range(len(W)-1):
    U = W[:]
    U[i], U[i+1] = U[i+1], U[i]
    if i == 0:
        assert not reachable(U, 5)
    assert bool(reachable(U, 3)) == (i != 0)

def mask(w):
    return sum(1 << int(c) for c in w)


seen = []
ray = tuple(accumulate([W[0], W[2], W[1], W[3], W[4]]))
A = ()
for g, row, turn, indices in [
        (1, "", 0, ""), (4, "1", 0, ""), (5, "14", 0, ""),
        (6, "1 4 5", 1, ""), (0, "1 6 4 5", 2, "12"),
        (3, "0 1 6 4 5", 2, "234"), (8, "01 36 4 5", 3, "1123"),
        (7, "3 0 56 1 48", 3, "234"), (2, "35 4 06 17 8", 4, "1133")]:
    ordered = [mask(b) for b in row.split()]
    assert g not in seen and sorted(ordered) == sorted(blocks(g, seen))
    V = tuple(accumulate(ordered))[:-1]
    if V:
        C = ray[turn-1]
        assert turn and dom(V[-1], C) and dom(C, sum(ordered))
    assert len(indices) == len(A)
    for a, i in zip(A, indices):
        b = V[int(i)-1]
        assert dom(a, b) and dom(b, a + (1 << seen[-1]))
    A = V
    seen.append(g)
print("Pila de la tabla verificada.")
