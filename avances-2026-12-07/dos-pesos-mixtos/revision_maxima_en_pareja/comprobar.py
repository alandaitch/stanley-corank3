"""Revisión del intercambio por enumeración independiente. Python 3.10 o posterior."""

from functools import cache
from itertools import combinations, permutations


def cuts(word):
    out = {0: ()}
    p = ()
    for block in word:
        p = tuple(sorted(p + block))
        out[len(p)] = p
    return out


def le(a, b):
    return all(i <= j for i, j in zip(a, b))


def serves(p, targets, added):
    i = len(p)
    return (i in targets and le(p, targets[i]),
            i + 1 in targets and le(targets[i + 1], p + (added,)))


def valid(src, dst, added):
    table = cuts(dst)
    return all(any(serves(a, table, added)) for a in cuts(src).values())


def destinations(src, blocks, added):
    # Cerrar cada corte viejo cuando ya se conocen sus dos posibles servidores.
    old = cuts(src)
    table = {0: ()}

    def walk(prefix, rest):
        if not rest:
            yield prefix
            return
        i = max(table)
        for a, block in enumerate(rest):
            j = i + len(block)
            table[j] = tuple(sorted(table[i] + block))
            if all(any(serves(old[h], table, added)) for h in range(i, j) if h in old):
                yield from walk(prefix + (block,), rest[:a] + rest[a + 1:])
            del table[j]

    yield from walk((), blocks)


def chain(c, m, w, x, y):
    blocks_b = ((m, m + 1),) + tuple((z,) for z in range(m))
    blocks_e = ((m, w), (m + 1, x), (m + 2, y)) + tuple(
        (z,) for z in range(m) if z not in (w, x, y))
    flat = sum(c, ())
    i = flat.index(m)
    b = (tuple((v,) for v in sorted(flat[:i], reverse=True)) +
         ((m, m + 1),) + tuple((v,) for v in sorted(flat[i + 1:])))
    if m == 9 and flat[-1] == m:
        b = ((8,), (3,), (2,), (1,), (0,), (9, 10), (6,), (7,), (5,), (4,))
    if valid(c, b, m + 1):
        e = next(destinations(b, blocks_e, m + 2), None)
        if e is not None:
            assert valid(b, e, m + 2)
            return True
    for b in destinations(c, blocks_b, m + 1):
        e = next(destinations(b, blocks_e, m + 2), None)
        if e is not None:
            assert valid(c, b, m + 1) and valid(b, e, m + 2)
            return True
    return False


def open_criterion(c, m, t):
    for direction in (c, c[::-1]):
        i = direction.index((m,))
        large = [a for a, block in enumerate(direction) if any(t <= v < m for v in block)]
        if min(large) < i < max(large):
            return True
        for j in range(i + 1, len(direction) - 1):
            if len(direction[j]) == 2 and min(large) <= j:
                return True
    return False


def switched(c, m, u):
    return tuple((u,) if b == (m,) else (m,) if b == (u,) else b for b in c)


def counts(c, m, w, x, y, check_chain=True):
    t = min(w, x, y)
    assert not open_criterion(c, m, t)
    flat = sum(c, ())
    a = flat.index(m) + 1
    assert all(z < t for z in flat[:a - 1])
    old = cuts(c)
    movable = [z for z, in (b for b in c if len(b) == 1) if t <= z < m]
    assert x in movable
    results = [0, 0, 0, 0, 0, 0]
    blocks = [(i,) for i in range(m)]
    blocks += [b for b in combinations(range(m), 2) if w not in b and b not in c]
    pieces = [sum(1 << z for z in b) for b in blocks]
    letters = [tuple(z for z in range(m) if (1 << z) & mask) for mask in range(1 << m)]
    for u in movable:
        new_c = switched(c, m, u)
        assert open_criterion(new_c, m, t)
        if check_chain:
            assert chain(new_c, m, w, x, y)
        results[0] += 1
        b = flat.index(u) + 1
        new = cuts(new_c)
        record = all(z <= u or z == m for z in flat[:b - 1])

        @cache
        def dp(mask):
            p = letters[mask]
            first, second = serves(p, old, m)
            if not first and not second:
                return 0, 0, 0
            i = len(p)
            tight = a <= i < b and first and not second and any(
                sum(v >= d for v in p) == sum(v >= d for v in old[i])
                for d in range(u + 1, m + 1))
            fails = not any(serves(p, new, m))
            assert not fails or tight
            if record:
                assert fails == tight
            if fails and u == max(movable):
                above = [v for v in p if v > u]
                assert len(above) == 1 and len(c[-1]) == 2 and above[0] in c[-1]
            if fails and u == movable[0]:
                highs = [v for v in p if v >= t]
                assert len(highs) == 1 and highs[0] > u
            if i == m:
                return 1, 1, 1
            total = good = quiet = 0
            for block in pieces:
                if not block & mask:
                    z, g, q = dp(mask | block)
                    total += z
                    good += g
                    quiet += q
            return total, 0 if fails else good, 0 if tight else quiet

        total, retained, quiet = dp(0)
        if u == movable[0]:
            results[4] += total
            if m - 1 in movable:
                results[5] += total
        results[1] += total
        results[2] += total - retained
        results[3] += retained - quiet
        assert retained >= quiet
        if u == m - 1:
            assert retained == total
        dp.cache_clear()
    return results


def matchings(values):
    if not values:
        yield ()
        return
    for v in values[1:]:
        for later in matchings([z for z in values[1:] if z != v]):
            yield ((values[0], v),) + later


def full(m):
    totals = [0] * 6
    amount = 0
    for loose in combinations(range(m), m - 6):
        main = [v for v in range(m) if v not in loose]
        for pairs in matchings(main):
            labels = pairs + tuple((x,) for x in loose) + ((m,),)
            for word in permutations(labels):
                index = word.index((m,))
                top = max((max(b) for b in word[:index]), default=-1)
                for t in range(max(4, top + 1), m - 2):
                    if open_criterion(word, m, t):
                        continue
                    for w, x, y in permutations(range(t, m), 3):
                        if min(w, x, y) != t or x not in loose:
                            continue
                        amount += 1
                        vals = counts(word, m, w, x, y, m == 7)
                        totals = [a + z for a, z in zip(totals, vals)]
    print("m =", m, "cuádruplas (C,w,x,y) orientadas", amount)
    print("Intercambios de C, intercambios con D, pérdidas, falsas alarmas, transiciones, máxima suelta")
    print(*totals)


def larger():
    print("Cada ejemplo informa las mismas seis columnas que las tablas finales.")
    c0 = ((8,), (0, 1), (2, 3), (4,), (5,), (6, 7))
    c1 = ((0, 1), (8,), (2, 3), (5,), (4,), (6, 7))
    c2 = ((9,), (0, 1), (2, 3), (4, 5), (6,), (7,), (8,))
    for word, m, w, x, y in [(c0, 8, 6, 4, 7), (c1, 8, 6, 4, 7), (c2, 9, 6, 7, 8)]:
        print("Ejemplo", word, *counts(word, m, w, x, y, True))
    c4 = ((9,), (0, 1), (2, 3), (5,), (6,), (4,), (7, 8))
    d4 = tuple((i,) for i in (0, 1, 2, 3, 4, 7, 5, 6, 8))
    alt = switched(c4, 9, 4)
    assert not open_criterion(c4, 9, 4) and open_criterion(alt, 9, 4)
    assert valid(d4, c4, 9) and valid(d4, alt, 9)
    assert serves(cuts(d4)[6], cuts(c4), 9) == (True, False)
    assert serves(cuts(d4)[6], cuts(alt), 9) == (False, True)
    assert sum(v >= 7 for v in cuts(d4)[6]) == sum(v >= 7 for v in cuts(c4)[6])
    print("Ejemplo m = 9, el corte 6 cambia de regla sin perder transición.")
    c3 = ((11,), (0, 1), (2, 3), (4, 5), (7,), (8,), (6,), (10,), (9,))
    d = tuple((i,) for i in (0, 1, 2, 3, 4, 5, 6, 10, 7, 8, 9))
    new = switched(c3, 11, 6)
    assert not open_criterion(c3, 11, 6) and open_criterion(new, 11, 6)
    assert valid(d, c3, 11) and valid(d, new, 11)
    assert serves(cuts(d)[8], cuts(c3), 11) == (True, False)
    assert serves(cuts(d)[8], cuts(new), 11) == (False, True)
    assert max(cuts(d)[8]) == 10 and max(cuts(c3)[8]) == 11
    print("Ejemplo m = 11, el corte 8 cambia de regla sin perder transición.")


if __name__ == "__main__":
    larger()
    full(7)
    full(8)
