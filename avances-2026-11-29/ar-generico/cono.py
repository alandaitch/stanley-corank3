# Criterio de coloreos para Fano en el cono a >= g.
# Para pesos a: h(Fano, a) por K_N/(1-y)^3.
# Cota: la union de las cajas de los 126 coloreos sin recta tricolor.
# Uso: python3 cono.py
import itertools, sys

LINEAS = [(0,1,3),(1,2,4),(2,3,5),(3,4,6),(4,5,0),(5,6,1),(6,0,2)]

def h_fano(a):
    n = sum(a)
    K = {0: 1}
    def suma(e, c):
        K[e] = K.get(e, 0) + c
    for L in LINEAS:
        suma(n - sum(a[p] for p in L), -1)
    for p in range(7):
        suma(n - a[p], 2)
    suma(n, -8)
    # dividir por (1-y)^3: multiplicar por sum C(k+2,2) y^k
    h = [0] * (n + 1)
    for e, c in K.items():
        for k in range(0, n + 1 - e):
            h[e + k] += c * (k + 2) * (k + 1) // 2
    while h and h[-1] == 0:
        h.pop()
    return h

def coloreos():
    out = []
    for col in itertools.product(range(3), repeat=7):
        if len(set(col)) < 3:
            continue
        if any(len({col[p] for p in L}) == 3 for L in LINEAS):
            continue
        out.append(col)
    return out

COL = coloreos()

def cota(a):
    # cantidad de monomios por grado en la union de cajas
    cajas = set()
    for col in COL:
        s = [0, 0, 0]
        for p in range(7):
            s[col[p]] += a[p]
        cajas.add(tuple(s))
    cajas = list(cajas)
    n = sum(a)
    cnt = [0] * (n + 1)
    for x in range(n):
        for y in range(n - x):
            for z in range(n - x - y):
                if any(x < s[0] and y < s[1] and z < s[2] for s in cajas):
                    cnt[x + y + z] += 1
    return cnt

def primer_falla(a):
    h = h_fano(a)
    c = cota(a)
    for j, hj in enumerate(h):
        if c[j] < hj:
            return j, c[j], hj
    return None

if __name__ == "__main__":
    print("coloreos:", len(COL), "tamanos:",
          sorted({tuple(sorted([c.count(0), c.count(1), c.count(2)])) for c in COL}))
    for M in range(1, 9):
        a = [M] * 7
        print("a = %d*1" % M, primer_falla(a))
    sys.stdout.flush()
