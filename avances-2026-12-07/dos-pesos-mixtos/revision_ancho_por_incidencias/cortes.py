"""Perfiles arbitrarios de tres grupos. Comprobación independiente."""
from itertools import combinations_with_replacement
from collections import Counter
from functools import lru_cache
from math import comb


def perfiles(t, r):
    yield ()
    for h in range(2, r+1):
        v = comb(h, 2)
        if v > t:
            break
        for p in perfiles(t-v, h):
            yield (h,) + p


def preparar(n, g):
    h = (sum(g)+n-1)//n
    b = [sum(max(0, z-j) for z in g) for j in range(1, max(g, default=1))]
    cortes = [(h*i, sum(b[:i])) for i in range(len(b)+1)]
    long = []
    for y in b:
        ancho = max(i for i in range(h+1) if i*(i+1)//2 <= y)
        q, r = divmod(y-ancho*(ancho+1)//2, ancho)
        long.extend(i+q+(i>ancho-r) for i in range(ancho, 0, -1))
        long.extend([0]*(h-ancho))
    s = tuple(x for x in long if x)
    if s and (s[0] >= n or sorted(set(s), reverse=True) != long[:len(s)]):
        return None, cortes
    return s, cortes


@lru_cache(None)
def estabilizar(s, n):
    a = list(s)
    hubo = False
    while len(set(a)) != len(a):
        i = max(k for k in a if a.count(k) > 1)
        a.remove(i)
        a.remove(i)
        if i > 1:
            a.append(i-1)
        a.append(i+1)
        assert i+1 < n
        hubo = True
    return [r-sum(x+r >= n for x in a) for r in range(n)], hubo


def probar(n, out):
    t = comb(n, 2)
    tabla = [[] for _ in range(t+1)]
    for g in perfiles(t, n):
        tabla[sum(comb(z, 2) for z in g)].append(preparar(n, g))
    for i, j in combinations_with_replacement(range(t+1), 2):
        if i+j > t:continue
        for x, a in tabla[i]:
            for y, b in tabla[j]:
                for _, c in tabla[t-i-j]:
                    out["perfiles"] += 1
                    for u, f in a:
                        for v, g in b:
                            for w, z in c:
                                out["iniciales"] += 1
                                assert f+g+z <= t-comb(max(n-u-v-w, 0), 2)
                    if x is None or y is None:
                        continue
                    d, choque = estabilizar(tuple(sorted(x+y)), n)
                    assert d[0] == 0 and all(b-a in (0, 1) for a, b in zip(d, d[1:]))
                    assert sum(d) == c[-1][1]
                    out["estados"] += 1
                    out["choques"] += choque
                    for m, r in c:
                        out["posteriores"] += 1
                        assert r <= sum(min(m, a) for a in d)


if __name__ == '__main__':
    out = Counter()
    for n in range(2, 10):
        probar(n, out)
        print(n, sorted(out.items()), flush=True)
