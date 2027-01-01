"""Revisión de RIGIDIFICACION.md. Python 3.12 y SymPy 1.14."""

from collections import Counter
from functools import cache
from itertools import combinations

from sympy import Matrix, eye, zeros


EJES = range(3)


def sitios(n):
    return [(i, j, n-i-j) for i in range(1, n-1) for j in range(1, n-i)]


def orden(s):
    assert all(len(set(v)) == len(s) for v in zip(*s))
    return tuple(tuple(sorted(range(len(s)), key=lambda p: s[p][i])) for i in EJES)


@cache
def formas(o):
    # Las formas se guardan con el orden n,x_1,y_1,...,x_h,y_h.
    h = len(o[0])
    ind = range(h)
    z = (0,) * (2*h+1)

    def unidad(i):
        return tuple(int(j == i) for j in range(2*h+1))

    n = unidad(0)

    def resta(a, *otros):
        return tuple(x-sum(y) for x, *y in zip(a, *otros))

    X = {}
    for p in ind:
        X[p, 0], X[p, 1] = unidad(2*p+1), unidad(2*p+2)
        X[p, 2] = resta(n, X[p, 0], X[p, 1])
    for i in EJES:
        X[-1, i] = z
    rank = [{p: k for k, p in enumerate(r)} for r in o]

    def masa(b):
        return resta(n, *(X[p, i] for i, p in enumerate(b)))

    # Inclusión y exclusión de cajas en las coordenadas simbólicas.
    g = Counter()
    for k in range(1, h+1):
        for grupo in combinations(ind, k):
            caja = tuple(min(grupo, key=ri.get) for ri in rank)
            for mascara in range(1, 8):
                b = tuple(caja[i] if mascara >> i & 1 else -1 for i in EJES)
                g[b] += (-1) ** (k + mascara.bit_count())
    a = sorted(masa(b) for b, c in g.items() if c == 1 and masa(b) != z)
    d = sorted(masa(b) for b, c in g.items() if c == -1)
    assert len(a) == 2*h+1 and len(d) == 3*h
    return a, d, X


def cruces():
    # Dos órdenes que difieren solo por un cruce consecutivo.
    # Los representantes están rotulados por la primera coordenada.
    for h in range(2, 5):
        os = set()
        for s in combinations(sitios(11), h):
            if all(len(set(v)) == h for v in zip(*s)):
                os.add(orden(s))
        nulo = pared = 0
        for o in sorted(os):
            a, d, X = formas(o)
            for i in EJES:
                for l in range(h-1):
                    p, q = o[i][l:l+2]
                    nuevo = list(o)
                    nuevo[i] = o[i][:l]+(q, p)+o[i][l+2:]
                    ren = {r: t for t, r in enumerate(nuevo[0])}
                    canon = tuple(tuple(ren[r] for r in fila) for fila in nuevo)
                    if canon not in os:
                        continue
                    a1, d1, _ = formas(tuple(nuevo))
                    if a == a1 and d == d1:
                        nulo += 1
                    else:
                        diferencia = tuple(v-u for u, v in zip(X[p, i], X[q, i]))
                        assert any(tuple(x+y for x, y in zip(r, diferencia)) in a for r in d)
                        pared += 1
        print("Sitios", h, "órdenes", len(os), "cruces dirigidos sin cambio", nulo,
              "con diferencia de masas", pared)


LINEAS = [(0, 4, 5), (1, 3, 5), (2, 3, 4), (0, 3), (1, 4), (2, 5),
          (0, 1), (1, 2), (2, 0)]
BASE = [(754, 384, 335), (254, 573, 646), (332, 747, 394), (662, 252, 559),
        (407, 333, 733), (580, 638, 255), (502, 492, 479)]
NOTA = [(1511, 706, 735), (509, 1212, 1231), (729, 1497, 726), (1263, 505, 1184),
        (752, 731, 1469), (1226, 1215, 511), (1006, 986, 960)]
COINCIDENCIA = [(49, 22, 20), (14, 34, 43), (27, 42, 22), (29, 21, 41),
                (15, 27, 49), (41, 36, 14), (28, 28, 35)]
J = Matrix([[int(i in l) for i in range(6)] for l in LINEAS])
K = Matrix([eye(6).row(i) for i in range(6) for _ in range(3 if i < 3 else 2)]
           + [Matrix([[1]*6])])


def vector(s):
    return Matrix([sum(s[0])]+[x for p in s for x in p[:2]])


def sistema():
    # Identificar las etiquetas una sola vez en una especialización sin coincidencias.
    x = vector(BASE)
    a, d, _ = formas(orden(BASE))
    a, d = a.copy(), d.copy()
    n = (1,)+(0,)*14
    w = Matrix([256-2**i for i in range(6)])
    u = list(J*w)
    y = list(K*w)
    def clave(r, lista):
        valor = (Matrix([r])*x)[0]
        return (0, lista.index(valor)) if valor in lista else (1, valor)

    a.sort(key=lambda r: clave(r, u))
    d.sort(key=lambda r: clave(r, y))
    d.insert(15, n)
    A, B = Matrix(a), Matrix(d)
    assert A.T*A == B.T*B
    assert A[:9, :]*x == J*w and B[:16, :]*x == K*w
    assert A[9:, :]*x == B[16:, :]*x
    return A, B


def resolver(A, B, r=6):
    # Las filas no canceladas se mantienen al principio.
    R = A[:-r, :].col_join(A[-r:, :]-B[-r:, :])
    rhs = eye(15-r).col_join(zeros(r, 15-r))
    nucleo = R.nullspace()
    if nucleo:
        sol, parametros = R.gauss_jordan_solve(rhs)
        sol = sol.subs({t: 0 for t in parametros})
    else:
        sol = R.inv()*rhs
    V = B[:-r, :]*sol
    return nucleo, V, sol


def intercambios(A, B, V, k, total=6):
    # Se incluyen las permutaciones con una entrada o salida reservada.
    validos = []
    for tipo, m, r in (("entrada", A, 15-total), ("salida", B, 22-total)):
        for i in range(r, r+total):
            for j in range(i):
                if tipo == "salida" and j >= r-1:
                    continue
                diferencia = m.row(i)-m.row(j)
                if not (diferencia*k)[0]:
                    continue
                otro = m.copy()
                otro.row_swap(i, j)
                nuevo = (otro, B) if tipo == "entrada" else (A, otro)
                nucleo, W, sol = resolver(*nuevo, total)
                assert not nucleo and W == V
                validos.append((diferencia, sol))
    return validos


def comprueba_sitios(x, w, X):
    # Numerador exacto en exponentes racionales, sin hipótesis de orden.
    s = [tuple((Matrix([X[p, i]])*x)[0] for i in EJES) for p in range(7)]
    n = sum(w)
    assert len(set(s)) == 7
    assert all(min(p) > 0 and sum(p) == n for p in s)
    g = Counter()
    for k in range(1, 8):
        for grupo in combinations(s, k):
            u = tuple(map(min, zip(*grupo)))
            for mascara in range(1, 8):
                b = sum(u[i] for i in EJES if mascara >> i & 1)
                g[n-b] += (-1) ** (k + mascara.bit_count())
    esperado = Counter(J*w)
    esperado.subtract(list(K*w)[:-1])
    esperado[0] += 7
    assert g == esperado


def extremos(s, w, A, B, X, k, intercambios):
    a, d, _ = formas(orden(s))
    assert a == sorted(map(tuple, A.tolist()))
    assert d == sorted(map(tuple, B[:15, :].col_join(B[16:, :]).tolist()))
    x = vector(s)
    assert A[:9, :]*x == J*w and B[:16, :]*x == K*w
    assert A[9:, :]*x == B[16:, :]*x
    y, z = A*x, B*x
    u, v = A*k, B*k
    cortes = []
    for i in range(15):
        for j in range(22):
            if j != 15 and u[i] != v[j]:
                assert y[i] != z[j]
                cortes.append((z[j]-y[i])/(u[i]-v[j]))
    limites = max(t for t in cortes if t < 0), min(t for t in cortes if t > 0)
    if s == NOTA:
        c = x[2]+s[-1][0]
        assert c == 1712
        pendientes = []
        for i in EJES:
            for p, q in combinations(range(7), 2):
                f = Matrix([X[p, i]]) - Matrix([X[q, i]])
                if (f*k)[0]:
                    pendientes.append(-(f*x)[0]/(f*k)[0])
        extremos_orden = (max(t for t in pendientes if t < 0),
                          min(t for t in pendientes if t > 0))
        orden_c = sorted(2*(c+t*k[2]) for t in extremos_orden)
        signo_c = sorted(2*(c+t*k[2]) for t in limites)
        assert orden_c == [3421, 3433] and signo_c == [3407, 3427]
        extremo = x+(1511-c)*k/k[2]
        comprueba_sitios(extremo, w, X)
        assert any(sol*J*w == extremo and all(t.is_integer for t in sol*J)
                   for _, sol in intercambios)
        print("Ejemplo de la nota. Extremos de 2c por órdenes", orden_c,
              "por signos", signo_c)
    for t in limites:
        extremo = x+t*k
        comprueba_sitios(extremo, w, X)
        usados = 0
        for diferencia, sol in intercambios:
            if not (diferencia*extremo)[0]:
                assert sol*J*w == extremo
                usados += 1
        assert usados
    comun = set(J*w) & set(w)
    print("Masa total", sum(w), "masas comunes", sorted(comun),
          "desplazamientos hasta extremos", *limites)


def ejemplo():
    A, B = sistema()
    nucleo, V, _ = resolver(A, B)
    assert len(nucleo) == 1 and V*J == K
    k = nucleo[0]
    validos = intercambios(A, B, V, k)
    print("Intercambios con derivada no nula", len(validos))
    X = formas(orden(BASE))[2]
    extremos(BASE, Matrix([256-2**i for i in range(6)]), A, B, X, k, validos)
    extremos(NOTA, Matrix([511, 509, 505, 497, 481, 449]), A, B, X, k, validos)
    w = Matrix([14, 14, 21, 14, 7, 21])
    extremos(COINCIDENCIA, w, A, B, X, k, validos)
    # Cancelar previamente la recta 14 con una copia del punto 2.
    f = [i for i in range(9) if i != 4]
    g = [i for i in range(16) if i != 6]
    j, l = J[f, :], K[g, :]
    a = A[f+[4]+list(range(9, 15)), :]
    b = B[g+[6]+list(range(16, 22)), :]
    x = vector(COINCIDENCIA)
    assert a[-7:, :]*x == b[-7:, :]*x
    nucleo, W, _ = resolver(a, b, 7)
    assert len(nucleo) == 1 and W*j*w == l*w and W*j != l
    validos = intercambios(a, b, W, nucleo[0], 7)
    print("Con cancelación previa. Intercambios", len(validos),
          "identidad puntual", W*j*w == l*w, "identidad matricial", W*j == l)


if __name__ == "__main__":
    cruces()
    ejemplo()
