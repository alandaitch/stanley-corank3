"""Transferencias con una segunda tira de ancho variable."""
from contactos import pieces
from perfiles import vsub


def test(c, u):
    a = c+1
    w = a+c+u
    p = (w//2, w-w//2) if u else (w,)
    b = c+max(p)-2
    m, g = 6*c*c, 8*c
    fixed = [(sum(p[:i+1]), y) for i in range(len(p))
             for y in [*range(c-g, 1, c), *range(2*m+c, 2*m+g+1, c)]]

    def fill(x, k, lo, hi):
        dots = []
        if not k:
            for h in pieces(hi-lo, c):
                lo += h
                dots.append((x+c, lo))
        else:
            for h in pieces(hi-lo, 2*c-k):
                dots.extend([(x+c, lo+c), (x+c+k, lo+h)])
                lo += h
        assert lo == hi
        return dots

    fixed += fill(a, u, 0, m-c-1) + fill(a, u, m+c-u, 2*m)
    fixed.append((w, m+c-u))

    def count(r, d, e):
        h = 2*c-1+d
        start = m-r-1
        dots = fixed + fill(0, 1, 0, start) + fill(0, 1, start+h, 2*m)
        dots += [(c, start+c), (a, start+h), (a+c, m+e)]
        covered = set()
        for x, y in dots:
            assert c <= x <= w and c-g <= y <= 2*m+g
            for i in range(c):
                for j in range(c-i):
                    pt = (x-i, y-j)
                    assert pt not in covered
                    covered.add(pt)
        dots = set(dots)
        row = [b+1]*(w+2)
        left, right = [0]*(b+1), [0]*(b+1)
        for y in range(2*m+g, -g, -1):
            for x in range(w, 0, -1):
                row[x] = 0 if (x,y) in dots else 1+min(row[x], row[x+1])
                assert row[x] <= b
                if 1 <= y <= 2*m:
                    assert row[x] <= 2*c-1
                dest = left if x <= a else right
                dest[row[x]] += 1
        assert row[1:w+1] == [c-1+j for width in p for j in range(width-1,-1,-1)]
        return left, right

    for r in range(c-1):
        diffs = []
        for d in (0, 1):
            l1, r1 = count(r, d, -1)
            l0, r0 = count(r, d, 0)
            exp = [0]*(b+1)
            exp[2*c-2-r+d] += 1
            exp[c+r] -= 1
            assert vsub(l1, l0) == tuple(exp)
            diffs.append(vsub(r1, r0))
        assert diffs[0] == diffs[1]


if __name__ == "__main__":
    print("c   anchos   transferencias   tableros")
    for c in range(2, 11):
        for u in range(c):
            test(c, u)
        print(c, c, c*(c-1), 4*c*(c-1))
