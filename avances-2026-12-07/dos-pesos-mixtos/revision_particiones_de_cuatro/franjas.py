"""Controles de los dobles adicionales en la recta inicial."""
from control import audit, read, argv, pairs
from collections import defaultdict


def extra(item, d, deleted):
    dots = {(x, z+2*d) for x, z in item.dots}
    dots.update((2*x, 2*z) for x in range(1, item.y+1)
                for z in range(1, d+1) if (x, z) not in deleted)
    return audit(item.w, item.r+len(deleted), item.widths, dots, d=d)


def drop(y, d):
    if d == 1:
        return []
    pieces = [3] if d%2 else []
    pieces.extend([2]*((d-sum(pieces))//2))
    assert sum(pieces) == d
    removed = []
    h = 0
    for height in pieces:
        removed.extend((i, h+1) for i in range(1, y))
        if height == 3:
            removed.append((y-1, h+2))
        h += height
    assert 3*len(removed) >= d*y
    for x, z in removed:
        assert 1 <= x < y and 1 <= z < d
        assert (x+1, z) not in removed or (x, z+1) not in removed
    return removed


catalog = defaultdict(dict)
for block in read(argv[1], True):
    catalog[block.w][block.r] = block
base = list(read(argv[2], False))
for d in range(1, 7):
    count = coeff = 0
    for w, options in catalog.items():
        y = options[0].y
        cuts = drop(y, d)
        for q in range((pairs(w)+(d*y if d >= 2 else 0))//3+1):
            r = min(q, max(options))
            assert q-r <= len(cuts)
            coeff += extra(options[r], d, set(cuts[:q-r]))
            count += 1
    other = sum(extra(item, d, set()) for item in base)
    print("d", d, "  PCTT1", count, "casos", coeff, "coeficientes   PCTT2", len(base),
          "casos", other, "coeficientes")
print("Todas las verificaciones pasaron.")
