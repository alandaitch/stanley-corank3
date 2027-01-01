"""Verificador propio de cuadrículas. Revisión independiente de FRANJA.md.

Fuente: SEGMENTOS.md §1 y CUADRADOS_UNO_TRES.md §1.
Cada rebaja es una forma lineal alfa*w + beta*a, guardada como (alfa, beta).
Una regla alfa*w + beta*a <= 0 vale en el cono w >= a > 0
si y solo si alfa <= 0 y alfa + beta <= 0.

Reglas que controla:
- valores en {0, a, 2a, w, w+a};
- d <= b en cada celda, con b = (n-1-j)w + (m-1-i)a;
- monotonía horizontal d(j,i) - d(j+1,i) <= w;
- monotonía vertical d(j,i) - d(j,i+1) <= a;
- pureza: una celda con d != 0 y d != b pide d(j+1,i) = d - w
  o d(j,i+1) = d - a, como igualdad de formas;
- excepción de pureza: una w en (j, m-1) con j en U (unidad de G_Q^0);
- borde de la fila m-1: d <= w;
- borde de la columna n-1: d <= a, salvo 2a en las filas 3b con b < c',
  donde c' es la cantidad de ternas (de 2a) de esa columna;
- conteo del multiconjunto: w = H + C, w+a = C, a = V + C + V3, 2a = V3.
"""

Z = (0, 0)
A = (0, 1)
A2 = (0, 2)
W = (1, 0)
WA = (1, 1)
NOMBRE = {Z: '0', A: 'A', A2: '2A', W: 'W', WA: 'WA'}


def cono(f):
    """Vale f = alfa*w + beta*a <= 0 para todo w >= a > 0."""
    return f[0] <= 0 and f[0] + f[1] <= 0


def resta(x, y):
    return (x[0] - y[0], x[1] - y[1])


def verificar(grid, n, m, U=(), cuenta=None):
    """grid[j][i]: columna j, fila i. U: columnas con unidad de G_Q^0.

    cuenta: (H, C, V, V3) para controlar el multiconjunto.
    Devuelve (fallas, unidades_usadas). La cuadrícula pasa si fallas es vacía.
    """
    fallas = []
    usadas = set()
    U = set(U)
    if len(grid) != n:
        return [('columnas', len(grid))], usadas
    for j in range(n):
        if len(grid[j]) != m:
            return [('filas', j, len(grid[j]))], usadas
    filas2a = [i for i in range(m) if grid[n - 1][i] == A2]
    cprima = len(filas2a)
    for j in range(n):
        for i in range(m):
            d = grid[j][i]
            if d not in NOMBRE:
                fallas.append(('valor', j, i))
                continue
            b = (n - 1 - j, m - 1 - i)
            if not cono(resta(d, b)):
                fallas.append(('base', j, i))
            if j < n - 1 and not cono(resta(resta(d, grid[j + 1][i]), W)):
                fallas.append(('horizontal', j, i))
            if i < m - 1 and not cono(resta(resta(d, grid[j][i + 1]), A)):
                fallas.append(('vertical', j, i))
            if i == m - 1 and not cono(resta(d, W)):
                fallas.append(('borde fila', j, i))
            if j == n - 1:
                if d == A2:
                    if not (i % 3 == 0 and i // 3 < cprima):
                        fallas.append(('borde columna', j, i))
                elif not cono(resta(d, A)):
                    fallas.append(('borde columna', j, i))
            if d != Z and d != b:
                ok = False
                if j < n - 1 and grid[j + 1][i] == resta(d, W):
                    ok = True
                if i < m - 1 and grid[j][i + 1] == resta(d, A):
                    ok = True
                if not ok and i == m - 1 and d == W and j <= n - 3 and j in U:
                    ok = True
                    usadas.add(j)
                if not ok:
                    fallas.append(('pureza', j, i))
    if cuenta is not None:
        H, C, V, V3 = cuenta
        cnt = {}
        for j in range(n):
            for i in range(m):
                cnt[grid[j][i]] = cnt.get(grid[j][i], 0) + 1
        pedido = {W: H + C, WA: C, A: V + C + V3, A2: V3}
        for val, c in pedido.items():
            if cnt.get(val, 0) != c:
                fallas.append(('conteo', NOMBRE[val], cnt.get(val, 0), c))
    return fallas, usadas


def mostrar(grid, n, m):
    filas = []
    for i in range(m):
        filas.append(' '.join(f"{NOMBRE[grid[j][i]]:>2}" for j in range(n)))
    return '\n'.join(filas)


def desde_texto(texto):
    """Lee un patrón por filas, como los de las notas. Devuelve grid[j][i]."""
    inv = {'0': Z, 'A': A, '2A': A2, 'W': W, 'WA': WA}
    filas = [r.split() for r in texto.strip().splitlines()]
    m = len(filas)
    n = len(filas[0])
    return [[inv[filas[i][j]] for i in range(m)] for j in range(n)], n, m


# Patrones de las notas, para probar el verificador.
ESTRELLA = """
2A A A 2A 2A
A 0 0 A A
0 2A A 0 0
2A A 0 2A 2A
A 0 WA A A
0 2A W 0 0
WA A WA WA A
W 0 W W 0
"""

PATRON_4_10 = """
A 0 2A 2A
0 2A A A
2A A 0 0
A 0 2A 2A
0 2A A A
2A A 0 0
A 0 WA A
0 2A W 0
WA A WA A
W 0 W 0
"""

BANDAS_5_11 = """
2A 2A 2A 2A 2A
A A A A A
0 0 0 0 0
WA A WA A A
W 0 W 0 0
WA A WA A A
W 0 W 0 0
WA A WA A A
W 0 W 0 0
WA WA WA WA A
W W W W 0
"""


def pruebas():
    """Controles positivos y negativos del verificador."""
    salida = []
    g, n, m = desde_texto(ESTRELLA)
    f1, u1 = verificar(g, n, m, U={2}, cuenta=(0, 4, 0, 8))
    f2, _ = verificar(g, n, m, U=(), cuenta=(0, 4, 0, 8))
    salida.append(('estrella con unidad 2', f1 == [] and u1 == {2}))
    salida.append(('estrella sin unidad falla', f2 != []))
    g, n, m = desde_texto(PATRON_4_10)
    f, _ = verificar(g, n, m, U=(), cuenta=(0, 3, 0, 9))
    salida.append(('patron (4,10,0,3,0,9) sin unidad', f == []))
    g, n, m = desde_texto(BANDAS_5_11)
    f1, u1 = verificar(g, n, m, U={0, 1, 2}, cuenta=(0, 10, 0, 5))
    f2, _ = verificar(g, n, m, U={2}, cuenta=(0, 10, 0, 5))
    salida.append(('bandas (5,11,0,10,0,5) con U={0,1,2}', f1 == [] and u1 == {0, 1, 2}))
    salida.append(('bandas (5,11,0,10,0,5) con U={2} falla', f2 != []))
    # Negativos: cambios de una celda en la estrella.
    g, n, m = desde_texto(ESTRELLA)
    g[1][2] = Z      # quita la 2a de (1,2): las reglas locales siguen valiendo
    f, _ = verificar(g, n, m, U={2}, cuenta=(0, 4, 0, 8))
    salida.append(('quitar una 2a rompe el conteo', any(x[0] == 'conteo' for x in f)))
    g, n, m = desde_texto(ESTRELLA)
    g[0][2], g[0][1] = A, Z   # columna 0: 2a, 0, a ... rompe pureza de la 2a
    f, _ = verificar(g, n, m, U={2})
    salida.append(('2a sin a abajo falla', any(x[0] == 'pureza' for x in f)))
    g, n, m = desde_texto(ESTRELLA)
    g[1][0] = Z      # (0,0) = 2a queda frente a 0
    f, _ = verificar(g, n, m, U={2})
    salida.append(('2a frente a 0 falla', any(x[0] == 'horizontal' for x in f)))
    g, n, m = desde_texto(ESTRELLA)
    g[4][1] = A2     # 2a en la fila 1 de la última columna
    f, _ = verificar(g, n, m, U={2})
    salida.append(('2a de la columna libre fuera de 3b falla', any(x[0] == 'borde columna' for x in f)))
    g, n, m = desde_texto(ESTRELLA)
    g[0][7] = WA     # w+a en la fila de abajo
    f, _ = verificar(g, n, m, U={2})
    salida.append(('w+a en la fila m-1 falla', any(x[0] == 'borde fila' for x in f)))
    return salida


if __name__ == '__main__':
    todo = True
    for nombre, ok in pruebas():
        print(('ok   ' if ok else 'FALLA'), nombre)
        todo = todo and ok
    print('todas las pruebas pasan' if todo else 'HAY FALLAS')
