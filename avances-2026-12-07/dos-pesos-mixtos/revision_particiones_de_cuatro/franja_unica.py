"""Una fila de cuadrados, incluidos los valores grandes de q."""
from control import read, argv, pairs, exclusions, audit, add
from itertools import product


def safe(block):
    taken = []
    for i in range(1, block.y):
        avoid = {(2*i-1, 1), (2*i, 1), (2*i-1, 2)}
        if i-1 not in taken and not block.dots.intersection(avoid):
            taken.append(i)
    assert len(taken) >= (block.y+2)//3
    return taken


def check(w, widths, dots, available):
    y = sum(widths)//2
    assert len(available) >= (y+2)//3
    assert all(1 <= i < y and i+1 not in available for i in available)
    lo, hi = pairs(w)//3, (pairs(w)+y)//3
    base = {(x, z+2) for x, z in dots}
    for k in range(hi-lo+1):
        marks = base | {(2*i, 2) for i in range(1, y+1) if i not in available[:k]}
        audit(w, lo+k, widths, marks, d=1)
    return hi-lo+1


blocks = [a for a in read(argv[1], True) if a.r == pairs(a.w)//3]
assert len(blocks) == 8
count = 0
for a in blocks:
    print("T", a.w[2], "f", a.w[3]//3, "r", a.r, "posiciones", safe(a))
    count += check(a.w, a.widths, a.dots, safe(a))
print("Bloques individuales con valores de q", count)
count = 0
for a, b in product(blocks, repeat=2):
    w = add(a.w, b.w)
    u, v = a.y, b.y
    m = pairs(w)//3 - a.r - b.r
    deleted = exclusions(u, v)[:m]
    assert len(deleted) == m
    dots = {(x, z+2*v) for x, z in a.dots} | {(x+2*u, z) for x, z in b.dots}
    dots.update((2*x, 2*z) for x in range(1, u+1)
                for z in range(1, v+1) if (x, z) not in deleted)
    available = list(range(1, u, 2)) + [u+i for i in safe(b)]
    count += check(w, a.widths+b.widths, dots, available)
print("Parejas ordenadas con valores de q", count)
print("Todas las verificaciones pasaron.")
