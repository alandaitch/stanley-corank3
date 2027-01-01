"""Búsqueda z3 de un patrón simbólico de rebajas válido para todo w >= a.
Tipos: 0, A, 2A, W, WA. Se imponen las reglas locales para dos razones de pesos
(w/a = 3/2 y 7/2); un patrón válido en ambas vale para toda razón >= 1.
Bordes: última columna <= a (o 2a en filas permitidas); última fila <= w.
unidadQ: columna j cuya celda de la última fila con W puede apoyar en G_Q.
unidades_T: filas de la última columna donde una A puede apoyar en G_T."""
import z3

TIPOS = ['0', 'A', '2A', 'W', 'WA']


def val(t, w, a):
    return [0, a, 2 * a, w, w + a][t]


def buscar_unif(n, m, cuenta, filas2a=(), unidades_T=(), unidadQ=None, tope=120,
                pesos=((3, 2), (7, 2)), sinT=False, sinQ=False):
    """cuenta: dict tipo -> cantidad exacta (tipos 'A','2A','W','WA')."""
    s = z3.Solver()
    s.set("timeout", tope * 1000)
    t = [[z3.Int(f"t_{j}_{i}") for i in range(m)] for j in range(n)]
    for j in range(n):
        for i in range(m):
            s.add(t[j][i] >= 0, t[j][i] <= 4)
    for nombre, k in cuenta.items():
        idx = TIPOS.index(nombre)
        s.add(z3.Sum([z3.If(t[j][i] == idx, 1, 0) for j in range(n) for i in range(m)]) == k)
    for (w, a) in pesos:
        def V(x):
            return z3.If(x == 0, 0, z3.If(x == 1, a, z3.If(x == 2, 2 * a, z3.If(x == 3, w, w + a))))
        d = [[V(t[j][i]) for i in range(m)] for j in range(n)]
        for j in range(n):
            for i in range(m):
                b = (n - 1 - j) * w + (m - 1 - i) * a
                x = d[j][i]
                s.add(x <= b)
                if j < n - 1:
                    s.add(x - d[j + 1][i] <= w)
                if i < m - 1:
                    s.add(x - d[j][i + 1] <= a)
                suc = []
                if j < n - 1:
                    suc.append(x - d[j + 1][i] == w)
                if i < m - 1:
                    suc.append(x - d[j][i + 1] == a)
                if j == n - 1 and i in unidades_T:
                    suc.append(x == a)
                if unidadQ is not None and i == m - 1 and j == unidadQ:
                    suc.append(x == w)
                s.add(z3.Implies(z3.And(x > 0, x < b), z3.Or(suc) if suc else z3.BoolVal(False)))
        if not sinT:
            for i in range(m):
                lim = 2 * a if i in filas2a else a
                s.add(d[n - 1][i] <= lim)
        if not sinQ:
            for j in range(n):
                s.add(d[j][m - 1] <= w)
    r = s.check()
    if r == z3.sat:
        mo = s.model()
        return [[mo.eval(t[j][i]).as_long() for i in range(m)] for j in range(n)]
    return "tope" if r == z3.unknown else None


def mostrar(P, n, m):
    for i in range(m):
        print(" ".join(f"{TIPOS[P[j][i]]:>2s}" for j in range(n)))
