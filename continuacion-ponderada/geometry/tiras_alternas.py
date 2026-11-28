"""Distancias y empaquetados de las franjas con borde derecho alternado."""

from collections import Counter, defaultdict
from math import comb


def paleta(length, maximum):
    quantity = 8 * maximum
    widths = range(length - 2, 0, -2)

    def defect(v):
        return sum(v * max(0, width - v) + (v // 2) * (width >= v) for width in widths)

    shapes = [(width, 2 * quantity, True) for width in widths]
    for width in range(2, length):
        curvature = defect(width - 1) - 2 * defect(width) + defect(width + 1)
        height = quantity + 3 * width - 2 * length + 1 + curvature
        assert width <= height <= 16 * maximum
        shapes.append((width, height, False))
    area = sum(width * height for width, height, _ in shapes)
    batch = 2 * quantity
    assert 4 * area <= batch * (4 * comb(length, 2) - length + 1)
    return batch, shapes


def verificar_distancias(width, height, sparse):
    # Toda salida alcanza el exterior en un paso. Lo marcamos íntegramente.
    outside = [0] * (height + 1)
    histogram = Counter()
    for x in reversed(range(width)):
        column = [0] * (height + 1)
        for y in reversed(range(height)):
            boundary = x == width - 1 and (not sparse or y % 2 == 1)
            marked = y == height - 1 or boundary
            column[y] = 0 if marked else 1 + min(column[y + 1], outside[y])
            histogram[column[y]] += 1
        outside = column
    return histogram


def verificar_paleta(length, maximum):
    batch, shapes = paleta(length, maximum)
    histogram = Counter()
    for width, height, sparse in shapes:
        histogram.update(verificar_distancias(width, height, sparse))
    for level in range(1, length + 1):
        observed = sum(freq for d, freq in histogram.items() if d >= level)
        target = batch * comb(max(0, length - level), 2)
        assert observed == target
    return sum(histogram.values())


def verificar_geometria(n, third):
    maximum = 2 * third
    stock = defaultdict(Counter)
    layers = Counter(third - 1 - j % (third - 3) for j in range(third - 2))
    area = (third**2 - 2) * comb(n, 2)
    for length, copies in layers.items():
        # Each cyclic translate of these points forms one exterior in this layer.
        residues = [2**j for j in range(length)]
        diffs = {(x - y) % n for x in residues for y in residues if x != y}
        assert len(diffs) == length * (length - 1)
        batch, shapes = paleta(length, maximum)
        complete, rem = divmod(n * copies, batch)
        for width, height, _ in shapes:
            stock[width][height] += complete
        stock[length - 1][length - 1] += rem
    filled = sum(w*h*count for w, types in stock.items() for h, count in types.items())
    assert filled <= area
    x = occupied = columns = 0
    for w, counts in sorted(stock.items()):
        todo = list((h, nrect) for h, nrect in sorted(counts.items()) if nrect)
        while todo:
            last = x + w - 1
            upper = third * (n - 1 - last // third)
            lower = 0
            for a in (0, n - 1):
                start = max(x, a)
                if start <= last and start < a+n-1:
                    lower = max(lower, n-1-(start-a))
            assert upper > lower
            while todo:
                h, left = todo[-1]
                here = min(left, (upper-lower)//h)
                occupied += here
                lower += here*h
                if here == left:
                    todo.pop()
                else:
                    todo[-1] = h, left-here
                    break
            x += w
            columns += 1
            assert x <= third * n
    print(f'tercer rayo {third}, puntos {third*n+1}, rectángulos {occupied}, franjas {columns}, área ocupada {filled}')


if __name__ == '__main__':
    cells = 0
    for length in range(3, 31):
        cells += verificar_paleta(length, length+1)
    print(f'28 longitudes, {cells} casillas verificadas por distancias')
    for third, n in ((5,49999), (7,80021), (11,220009), (15,600011)):
        verificar_geometria(n, third)
