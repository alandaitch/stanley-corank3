"""Verificador propio de cuadrículas, escrito desde SEGMENTOS.md §1 y CUADRADOS_UNO_TRES.md §1.

Una rebaja es una forma alfa*w + beta*a, guardada como (alfa, beta).
Una desigualdad alfa*w + beta*a <= 0 vale para todo w >= a > 0 si alfa <= 0 y alfa + beta <= 0.
La cuadrícula es P[j][i], columna j y fila i, con los códigos del autor:
0 -> 0, 1 -> a, 2 -> 2a, 3 -> w, 4 -> w + a.
Reglas: valores, d <= b, monotonía horizontal y vertical, pureza con igualdad de formas,
borde de la fila m - 1 (d <= w), borde de la columna n - 1 (d <= a, salvo 2a en las filas 3b
con b < c', c' = cantidad de 2a de esa columna), la unidad en (n - 3, m - 1) si se permite,
y el multiconjunto w^(H+C) a^(V+C+V3) (w+a)^C (2a)^V3.
"""

FORMA = {0: (0, 0), 1: (0, 1), 2: (0, 2), 3: (1, 0), 4: (1, 1)}
W, A = (1, 0), (0, 1)


def menos(x, y):
    return (x[0] - y[0], x[1] - y[1])


def cono(f):
    return f[0] <= 0 and f[0] + f[1] <= 0


def verificar(P, n, m, H, C, V, V3, unidad=False):
    """Devuelve la lista de fallas. unidad=True permite la unidad (n - 3, 0, 0) de G_Q^0."""
    fallas = []
    if len(P) != n or any(len(col) != m for col in P):
        return ['tamaño']
    if any(x not in FORMA for col in P for x in col):
        return ['valor']
    d = [[FORMA[x] for x in col] for col in P]
    cprima = sum(1 for x in d[n - 1] if x == (0, 2))
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            b = (n - 1 - j, m - 1 - i)
            if not cono(menos(x, b)):
                fallas.append(('base', j, i))
            if j < n - 1 and not cono(menos(menos(x, d[j + 1][i]), W)):
                fallas.append(('horizontal', j, i))
            if i < m - 1 and not cono(menos(menos(x, d[j][i + 1]), A)):
                fallas.append(('vertical', j, i))
            if i == m - 1 and not cono(menos(x, W)):
                fallas.append(('borde fila', j, i))
            if j == n - 1:
                if x == (0, 2):
                    if i % 3 or i // 3 >= cprima:
                        fallas.append(('borde columna', j, i))
                elif not cono(menos(x, A)):
                    fallas.append(('borde columna', j, i))
            if x != (0, 0) and x != b:
                ok = (j < n - 1 and d[j + 1][i] == menos(x, W)) or \
                     (i < m - 1 and d[j][i + 1] == menos(x, A))
                if not ok and unidad and j == n - 3 and i == m - 1 and x == W:
                    ok = True
                if not ok:
                    fallas.append(('pureza', j, i))
    cuenta = {}
    for col in P:
        for x in col:
            cuenta[x] = cuenta.get(x, 0) + 1
    pedido = {3: H + C, 4: C, 1: V + C + V3, 2: V3}
    for k, c in pedido.items():
        if cuenta.get(k, 0) != c:
            fallas.append(('multiconjunto', k, cuenta.get(k, 0), c))
    return fallas
