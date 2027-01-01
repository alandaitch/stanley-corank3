"""Control auxiliar de ICRF1. Python 3.12 y z3-solver."""
from itertools import combinations_with_replacement, product
from collections import Counter
from z3 import Real, Solver, And, Or, Implies, unsat


def soporte(a, b):
    L = a+b
    # Un funcional en la cara, con la parte inicial reunida en w[0].
    w = [Real(f"w{j}") if j == 0 or j >= a else 0 for j in range(L-1)]
    solver = Solver()
    f = [sum((j-k+1)*w[j] for j in range(k, L-1)) for k in range(L+1)]
    solver.add(f[0]-f[a]-f[b] == 0)
    # Si la cara de soporte contiene el cuadrado, se anula
    # el funcional sobre todo su espacio, por Cara cuadrada.
    solver.add(Implies(f[0]-2*f[a]+f[2*a] == 0,
                       And([w[i] == 0 for i in range(2*a-1)])))
    solver.add(Or([q > 0 for q in w] + [q < 0 for q in w]))
    n = 0
    for p, q, r in combinations_with_replacement(range(a, L+1), 3):
        if p+q < r or p+q+r > 2*L:
            continue
        for s in range(max(r, p+q+r-L), (p+q+r)//2+1):
            t = p+q+r-s
            assert a <= p <= q <= r <= s <= t <= L
            solver.add(f[0]-f[p]-f[q]-f[r]+f[s]+f[t] <= 0)
            n += 1
    assert solver.check() == unsat
    return n


def dist(x, y, p):
    return min(x, y, p-1-x, p-1-y)


def medir(p, d, marcas):
    edades = {}
    for x, y in product(reversed(range(p)), repeat=2):
        edades[x, y] = 0 if (x, y) in marcas else 1+min(
            edades.get((x+1, y), d+1), edades.get((x, y+1), d+1))
    return edades


def pegar(a, b, fase):
    d = a+b-2
    k = a+10*(d+a)+1
    p = a*((2*k+6*d+2*a)//a+1)
    regular = set(product(range(a-1, p, a), repeat=2))
    marcas = {(x, y) for x, y in regular if dist(x, y, p) <= k}
    marcas.update((x, y) for x in range(fase, p, b)
                  for y in range(fase, p, a) if dist(x, y, p) > k+a)
    original = len(marcas)
    edades = medir(p, d, marcas)
    for (x, y), h in edades.items():
        if h <= d:
            continue
        assert k-d <= dist(x, y, p) <= k+a+d
        if any((x+i, y+j) in marcas for i in range(d+1) for j in range(d+1-i)):
            continue
        marcas.add((x+a-1, y+a-1))
    hist = Counter(medir(p, d, marcas).values())
    assert max(hist) <= d
    assert all(hist[j] == (j+1)*len(marcas) for j in range(a))
    assert all(dist(x, y, p) >= a for x, y in marcas ^ regular)
    return len(marcas)-original


def control():
    n = m = r = s = 0
    for a in range(3, 14):
        for b in range(a+1, 2*a-1):
            m += soporte(a, b)
            n += 1
    for a in range(2, 8):
        for b in (2*a-1, 2*a+1):
            for f in (0, a-1):
                s += pegar(a, b, f)
                r += 1
    print("Pares de lados", n)
    print("Desigualdades", m)
    print("Pegados", r)
    print("Marcas adicionales", s)


if __name__ == "__main__":
    control()
