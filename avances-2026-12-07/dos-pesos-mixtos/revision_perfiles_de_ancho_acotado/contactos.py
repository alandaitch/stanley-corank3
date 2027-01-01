"""Ensayo geométrico de retornos completos en el ancho umbral."""
from perfiles import vsub, lattice, project


def pieces(total, small):
    q, r = divmod(total, small)
    assert q >= r
    return [small]*(q-r) + [small+1]*r


def run(c):
    w, b = 3*c+1, 3*c-2
    a, guard = 6*c*c, 8*c
    low, high = 1-guard, 2*a+guard
    fixed = [(x, y) for x in (c+1, w)
             for y in [*range(c-guard, 1, c), *range(2*a+c, high+1, c)]]
    fixed += [(c, y) for y in range(c, 2*a+1, c)]
    def wide(base, lengths):
        dots = []
        for h in lengths:
            dots.extend([(2*c, base+c), (2*c+1, base+h)])
            base += h
        return dots

    def narrow(base, lengths):
        dots = []
        for h in lengths:
            base += h
            dots.append((w, base))
        return dots

    def count(extra):
        # Triángulos por celdas. Distancias por mínimos de x+y en los sufijos.
        covered = set()
        lines = {}
        for x, y in fixed+extra:
            assert c <= x <= w and low+c-1 <= y <= high
            for i in range(c):
                for j in range(c-i):
                    point = (x-i, y-j)
                    assert point not in covered
                    covered.add(point)
            lines.setdefault(y, []).append(x)
        result = [0]*(b+1)
        nearest = [w+high+1]*(w+1)
        for y in range(high, low-1, -1):
            for x in lines.get(y, ()):
                nearest[x] = x+y
            best = w+high+1
            for x in range(w, 0, -1):
                if nearest[x] < best:
                    best = nearest[x]
                age = best-x-y
                assert 0 <= age <= b
                if y == low:
                    assert age == c-1+(c+1 if x <= c+1 else w)-x
                result[age] += 1
        assert result[0] == len(fixed+extra)
        return tuple(result)

    basis = []
    regular = wide(0, pieces(2*a, 2*c-1))
    normal = narrow(0, [c]*(2*a//c))
    ref = count(regular+normal)
    for j in range(2*c, b+1):
        h = j-c+2
        new = narrow(0, [c]*(a//c) + [h] + pieces(a-h, c))
        v = vsub(count(regular+new), ref)
        assert v[j] == 1 and not any(v[j+1:])
        basis.append(project(c, v))
    jumps = [c]*(a//c) + [c+1]*c + [c]*(a//c-c-1)
    v = vsub(ref, count(regular+narrow(0, jumps)))
    assert v[0] == 1 and not any(v[2*c:])
    basis.append(project(c, v))
    right = []
    for e in (0, -1):
        jumps = pieces(a-c-1, c)+[c+1+e, c-e]+pieces(a-c, c)
        right.append(narrow(0, jumps))
    for r in range(c-1):
        changes = []
        for delta in (0, 1):
            h = 2*c-1+delta
            start = a-r-1
            left = wide(0, pieces(start, 2*c-1)+[h]+pieces(2*a-start-h, 2*c-1))
            v = vsub(count(left+right[1]), count(left+right[0]))
            expected = [0]*(b+1)
            expected[2*c-2-r+delta] += 1
            expected[c+r] -= 1
            assert v == tuple(expected)
            changes.append(v)
        v = vsub(changes[1], changes[0])
        assert v[2*c-1-r] == 1 and v[2*c-2-r] == -1 and sum(map(abs, v)) == 2
        basis.append(project(c, v))
    assert len(basis) == 2*c-1
    rank, index = lattice(basis, 2*c-1)
    assert rank == 2*c-1 and index == 1
    print(c, w, b, high-low+1, c-1, rank, index)


if __name__ == "__main__":
    print("c   W   B   altura   transferencias   rango   índice")
    for c in range(2, 17):
        run(c)
