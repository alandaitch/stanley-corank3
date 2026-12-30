"""Certificado numérico de EMTU1."""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError('Activar aserciones.')
a = [1]*3+[2]*14
L = [tuple(range(5))]
for p, m in enumerate((3, 4, 4)):
    for v in range(m):
        L.append((p,)+tuple(5+4*i+j for i in range(3) for j in range(4)
                            if (i, j, (j-i) % 4)[p] == v))
pares = Counter(P for B in L for P in combinations(B, 2))
assert max(pares.values()) == 1
L.extend(P for P in combinations(range(len(a)), 2) if not pares[P])
m = Counter(sum(a[i] for i in B) for B in L)
assert m == {4: 48, 7: 9, 9: 3}
n = sum(a)
h = [comb(j+2, 2)-sum(r*comb(j-n+s+2, 2) for s, r in m.items() if j >= n-s)
     for j in range(n-2)]
assert sum(i > j for i, j in zip(h, h[1:])) == 4
f = Path(__file__).with_name('maximales_ejemplo_de_masa_treinta_y_uno.txt')
V = [tuple(map(int, r.split())) for r in f.read_text().splitlines()]
assert len(set(V)) == len(V) == h[-1] == 72
assert all(len(v) == 3 and min(v) >= 0 and sum(v) == n-3 for v in V)
divisores = {x for v in V for x in product(*(range(t+1) for t in v))}
assert Counter(map(sum, divisores)) == dict(enumerate(h))
print('Masas y cantidades', sorted(m.items()))
print('Grados', *h)
print('Divisores', len(divisores))
print('Sin diferencias.')
