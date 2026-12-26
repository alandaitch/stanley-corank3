"""Verificador propio de cuadrículas, escrito desde SEGMENTOS, §1 y §3, y CUADRADOS_UNO_TRES, §1.

La cuadrícula P tiene n columnas de m filas. Códigos: 0 = 0, 1 = a, 2 = 2a, 3 = w, 4 = w + a.
Cada rebaja es alfa w + beta a. Una desigualdad alfa w + beta a <= 0 vale para todo w >= a >= 1
si y solo si alfa <= 0 y alfa + beta <= 0.

Controla, para todo w >= a:
  1. el multiconjunto w^(H+C) a^(V+C+V3) (w+a)^C (2a)^V3;
  2. d <= b en cada celda, con b = (n-1-j) w + (m-1-i) a;
  3. monotonía horizontal d(j,i) - d(j+1,i) <= w;
  4. monotonía vertical d(j,i) - d(j,i+1) <= a;
  5. pureza: celda con d > 0 y altura no nula pide d(j+1,i) = d - w o d(j,i+1) = d - a,
     como igualdad de formas; única excepción: w en (n-3, m-1) con w a su derecha (la unidad);
  6. bordes: fila m-1 con rebajas <= w; columna n-1 con rebajas <= a, salvo 2a en las filas
     3b con b < c', donde c' cuenta las 2a de esa columna; además c' <= V3 y 3c' <= m.

Devuelve (ok, motivo, usa_unidad).
"""

FORMA = {0: (0, 0), 1: (0, 1), 2: (0, 2), 3: (1, 0), 4: (1, 1)}


def siempre_le0(al, be):
    return al <= 0 and al + be <= 0


def verificar(P, n, m, H, C, V, V3):
    if len(P) != n or any(len(col) != m for col in P):
        return False, 'forma', False
    cuenta = [0] * 5
    for col in P:
        for x in col:
            if x not in FORMA:
                return False, 'código', False
            cuenta[x] += 1
    if (cuenta[3], cuenta[4], cuenta[1], cuenta[2]) != (H + C, C, V + C + V3, V3):
        return False, 'multiconjunto %s' % (cuenta,), False
    usa_unidad = False
    for j in range(n):
        for i in range(m):
            al, be = FORMA[P[j][i]]
            A, B = n - 1 - j - al, m - 1 - i - be          # altura h = A w + B a
            if not siempre_le0(-A, -B):
                return False, 'd<=b en (%d,%d)' % (j, i), False
            if j + 1 < n:
                a2, b2 = FORMA[P[j + 1][i]]
                if not siempre_le0(al - a2 - 1, be - b2):
                    return False, 'monotonía horizontal en (%d,%d)' % (j, i), False
            if i + 1 < m:
                a2, b2 = FORMA[P[j][i + 1]]
                if not siempre_le0(al - a2, be - b2 - 1):
                    return False, 'monotonía vertical en (%d,%d)' % (j, i), False
            if (al, be) != (0, 0) and (A, B) != (0, 0):
                ok = False
                if j + 1 < n and FORMA[P[j + 1][i]] == (al - 1, be):
                    ok = True
                if i + 1 < m and FORMA[P[j][i + 1]] == (al, be - 1):
                    ok = True
                if not ok and (j, i) == (n - 3, m - 1) and P[j][i] == 3 and P[j + 1][i] == 3:
                    ok = True
                    usa_unidad = True
                if not ok:
                    return False, 'pureza en (%d,%d)' % (j, i), False
    for j in range(n):
        if P[j][m - 1] not in (0, 1, 3):
            return False, 'borde fila m-1 en columna %d' % j, False
    ult = P[n - 1]
    filas2a = [i for i in range(m) if ult[i] == 2]
    cp = len(filas2a)
    if any(x not in (0, 1, 2) for x in ult):
        return False, 'borde columna n-1', False
    if filas2a != [3 * b for b in range(cp)]:
        return False, 'filas de las 2a de la columna n-1: %s' % (filas2a,), False
    if cp > V3 or 3 * cp > m:
        return False, "c' = %d" % cp, False
    return True, 'ok', usa_unidad
