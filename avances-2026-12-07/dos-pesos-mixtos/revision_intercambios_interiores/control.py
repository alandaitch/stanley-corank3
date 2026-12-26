"""Control independiente de INTERCAMBIOS_INTERIORES.md. Python 3.10 o posterior."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations

W, S, U = 17, 4, 30
N = 9*W+S+U
E = range(3)
H = range(40)
BASE = [
    (8, 11, 24), (8, 23, 12), (8, 31, 4), (10, 27, 6),
    (12, 11, 20), (14, 13, 16), (14, 23, 6), (16, 19, 8),
    (18, 11, 14), (18, 15, 10), (18, 21, 4), (20, 17, 6),
    (24, 15, 4), (10, 19, 14), (14, 17, 12), (12, 21, 10)
]
DELTA = [
    (0, 0), (0, 2), (0, 0), (1, 0), (0, 0), (-1, 1), (1, 0), (0, 0),
    (-1, 0), (-1, 0), (1, -1), (0, -1), (0, 0), (-1, 2), (-1, 1), (0, 1)
]+[(0, 0)]*24
T = [(x, y, -x-y) for x, y in DELTA]


def filas(w, s, u):
    f = [((1+i)*w, u+s, (8-i)*w) for i in range(1, 8)]
    f += [((1+i)*w, u, (8-i)*w+s) for i in range(1, 9)]
    cortes = [i*w for i in range(1, 6)]+[5*w+u, 6*w+u, 6*w+u+s, 7*w+u+s]
    return f+[(w, a, 8*w+u+s-a) for a in cortes]


def sitio(t):
    f = [(Fraction(x*W, 4), S+U+Fraction((y-7)*W, 4), Fraction(z*W, 4))
         for x, y, z in BASE]+filas(W, S, U)
    puntos = [tuple(c+t*d for c, d in zip(p, e)) for p, e in zip(f, T)]
    assert all(sum(p) == N and min(p) > 0 for p in puntos)
    assert len(set(puntos)) == 40
    assert all(v.denominator == 1 for p in puntos for v in p)
    return [tuple(map(int, p)) for p in puntos]


def datos():
    pesos = [W]*8+[S, U, W]
    largas = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6)]
    lineas = largas+[p for p in combinations(range(11), 2)
                      if not any(set(p) <= set(l) for l in largas)]
    a = Counter(sum(pesos[i] for i in l) for l in lineas)
    b = Counter()
    for i, w in enumerate(pesos):
        b[w] += sum(i in l for l in lineas)-1
    assert not set(a) & set(b)
    return a, b


def etiquetas():
    # Calcular el numerador multigraduado por inclusión y exclusión incremental.
    q = [(161*x+i, 161*y+i, 161*z-2*i)
         for i, (x, y, z) in enumerate(BASE+filas(4, 1, 6))]
    assert all(len(set(col)) == 40 for col in zip(*q))
    inter = {}
    for p in q:
        cambios = Counter({p: 1})
        for a, c in inter.items():
            cambios[tuple(map(min, p, a))] -= c
        for a, c in cambios.items():
            inter[a] = inter.get(a, 0)+c
            if not inter[a]:
                del inter[a]
    g = Counter()
    for a, c in inter.items():
        for s in range(1, 8):
            b = tuple(x if s >> i & 1 else 0 for i, x in enumerate(a))
            g[b] -= c*(-1)**s.bit_count()
    m = sorted(b for b, c in g.items() if c == 1 and b not in q)
    d = {}
    for b, c in g.items():
        if c != -1:
            continue
        # Dos coordenadas identifican al sitio y la tercera identifica el eje.
        ids = [(p, i) for p in H for i in E if b[i] < q[p][i]
               and all(q[p][j] == b[j] for j in E if i != j)]
        assert len(ids) == 1
        d[ids[0]] = b
    assert len(m) == 81 and len(d) == 120
    d = [d[p, i] for p in H for i in E]
    pos = {(i, p[i]): j for j, p in enumerate(q) for i in E}
    return m, d, pos


def rango_modular(filas, primo):
    pivotes = {}
    for fila in filas:
        f = Counter(fila)
        while f:
            i = min(f)
            a = f[i] % primo
            if a == 0:
                del f[i]
            elif i in pivotes:
                for j, x in pivotes[i].items():
                    f[j] -= a*x
            else:
                k = pow(a, -1, primo)
                pivotes[i] = {j: x*k % primo for j, x in f.items()}
                break
    return len(pivotes)


def comprueba_sistema(iz, de):
    m, d, pos = etiquetas()
    t0 = Fraction(-1, 2)
    p = sitio(t0)

    def forma(b):
        f = Counter()
        for j in E:
            if not b[j]:
                continue
            r = pos[j, b[j]]
            if j < 2:
                f[r, j] -= 1
            else:
                f[r, 0] += 1
                f[r, 1] += 1
        return f

    def masa(b):
        return N-sum(p[pos[j, b[j]]][j] for j in E if b[j])

    def pendiente(b):
        return -sum(T[pos[j, b[j]]][j] for j in E if b[j])

    filas = []
    a, b = Counter(), Counter()
    for v in sorted(set(map(masa, m+d))):
        l = [p for p in m if masa(p) == v]
        r = [p for p in d if masa(p) == v]
        for x, y in zip(l, r):
            f = forma(x)
            f.subtract(forma(y))
            filas.append(f)
        for x in l[len(r):]:
            a[v] += 1
            filas.append(forma(x))
        for x in r[len(l):]:
            b[v] += 1
            filas.append(forma(x))
    assert a == iz and b == de
    assert all(sum(v*T[r][i] for (r, i), v in f.items()) == 0 for f in filas)
    rango = rango_modular(filas, 101)
    assert len(filas) == 165 and rango == 79
    cotas = []
    for c in d:
        inc = [x for x in m if all(i <= j for i, j in zip(x, c))]
        assert len(inc) == 2
        for x in inc:
            a, h = masa(x)-masa(c), pendiente(x)-pendiente(c)
            assert a >= 0
            if h:
                cotas.append((h, t0-Fraction(a, h)))
    L = max(t for h, t in cotas if h > 0)
    U0 = min(t for h, t in cotas if h < 0)
    assert (L, U0) == (-2, 0)
    print("Rango tras eliminar cada z, módulo 101", rango, "intervalo", L, U0)


def duraciones(t, p, fijas):
    mapa = defaultdict(set)
    for v in fijas:
        mapa[v].add(0)
    for i in E:
        j, k = (i+1) % 3, (i+2) % 3
        for r in H:
            assert all(p[s][i] != p[r][i] or T[s][i] == T[r][i] for s in H)
            opciones = [(0, 0)]
            for s in H:
                if r == s or p[s][j] < p[r][j] or p[s][k] < p[r][k]:
                    continue
                opciones.append((p[s][i], T[s][i]))
            for c, h in opciones:
                if any(x[i] > c and x[j] > p[r][j] and x[k] > p[r][k] for x in p):
                    continue
                mapa[p[r][i]-c].add(T[r][i]-h)
    assert all(len(z) == 1 for z in mapa.values())
    print("t", t, "masas por pendiente")
    for v in sorted(set.union(*mapa.values())):
        print(v, sorted(m for m in mapa if v in mapa[m]))


def serie(t, p, exigida):
    # Para cada proyección (x,y), todos los valores de z forman un intervalo inicial.
    cambios = [0]*(N+2)
    for x in range(max(w[0] for w in p)):
        v = [(q[1], q[2]) for q in p if x < q[0]]
        for y in range(max(a for a, _ in v)):
            z = max(b for a, b in v if y < a)
            cambios[x+y] += 1
            cambios[x+y+z] -= 1
    h = [0]*(N+4)
    for i in range(N+1):
        h[i] = h[i-1]+cambios[i]
    g = Counter({N: 1})
    for i in range(N+1):
        g[N-i] += -h[i]+3*h[i-1]-3*h[i-2]+h[i-3]
    assert (g == exigida) == (-2 <= t <= 0)
    print("t", t, "grados 137 a 140", h[137:141], "coeficiente en 140", g[N-140])


if __name__ == "__main__":
    a, b = datos()
    comprueba_sistema(a, b)
    objetivo = a.copy()
    objetivo.subtract(b)
    objetivo[0] += 40
    for i in (-5, -3, -1, 1):
        t = Fraction(i, 2)
        p = sitio(t)
        serie(t, p, objetivo)
        if -2 <= t <= 0:
            duraciones(t, p, set(a) | set(b))
