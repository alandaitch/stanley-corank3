# Proposición 4 y ejemplo de la §5 de MEZCLA.md.
# Uso: python3 obstaculo.py
# Recorre toda cuadrícula de 2 filas y 8 columnas con el conteo de (8, 2, 1, 1, 4, 0).
from itertools import combinations
from collections import Counter
from nucleo import (CERO, A, W, WA, W2, NOMBRE, base, resta, no_positiva, no_negativa,
                    revisar, espacio, cuadricula_desde_texto, texto, simplice, es_ideal,
                    es_puro, serie_de, controlar_3d, PARES)

n, m = 8, 2
LINEAS = [[0, 1, 2, 8], [3, 4, 8, 9], [2, 5, 9], [0, 6, 9], [1, 7, 9], [5, 6, 8]]


def tablas():
    """Tablas de (R1), (R2), altura y pureza para n = 8, m = 2."""
    R = [CERO, A, W, WA, W2]
    r1 = {(x, y): no_positiva(resta(resta(x, y), W)) for x in R for y in R}
    r2 = {(x, y): no_positiva(resta(resta(x, y), A)) for x in R for y in R}
    return R, r1, r2


def reglas(d, modo):
    """modo: 'estandar' (sin R3'), 'relajada' (con R3'), 'eje' (dos filas de abajo).
    Devuelve el nombre de la primera regla que falla, o None."""
    R, r1, r2 = TABLAS
    filas_abajo = (1,) if modo != 'eje' else (0, 1)
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            if not no_negativa(resta(base(n, m, j, i) if modo != 'eje' else (n - 1 - j, 0), x)):
                return 'altura'
            if j < n - 1 and not r1[(x, d[j + 1][i])]:
                return 'R1'
            if modo != 'eje' and i < m - 1 and not r2[(x, d[j][i + 1])]:
                return 'R2'
    for i in range(m):
        if d[n - 1][i] not in (CERO, A):
            return 'R4'
    for i in filas_abajo:
        for j in range(n):
            if d[j][i] not in (CERO, W, W2):
                return 'R5'
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            if x == CERO:
                continue
            b = base(n, m, j, i) if modo != 'eje' else (n - 1 - j, 0)
            if resta(b, x) == (0, 0):
                continue
            ok = j < n - 1 and d[j + 1][i] == resta(x, W)
            if modo != 'eje' and i < m - 1 and d[j][i + 1] == resta(x, A):
                ok = True
            if not ok and modo == 'relajada' and i == m - 1 and x == W and j <= n - 3:
                ok = True
            if not ok:
                return 'R3'
    return None


TABLAS = tablas()


def recorrer():
    celdas = [(j, i) for i in range(m) for j in range(n)]
    total = 0
    falla = {'estandar': Counter(), 'relajada': Counter(), 'eje': Counter()}
    validas = {'estandar': [], 'relajada': [], 'eje': []}
    for p2w in celdas:
        for pwa in celdas:
            if pwa == p2w:
                continue
            for pa in celdas:
                if pa in (p2w, pwa):
                    continue
                resto = [c for c in celdas if c not in (p2w, pwa, pa)]
                for ws in combinations(resto, 6):
                    total += 1
                    d = [[CERO] * m for _ in range(n)]
                    d[p2w[0]][p2w[1]] = W2
                    d[pwa[0]][pwa[1]] = WA
                    d[pa[0]][pa[1]] = A
                    for (j, i) in ws:
                        d[j][i] = W
                    for modo in ('estandar', 'relajada', 'eje'):
                        r = reglas(d, modo)
                        if r is None:
                            if len(validas[modo]) < 3:
                                validas[modo].append([col[:] for col in d])
                            falla[modo]['ninguna'] += 1
                        else:
                            falla[modo][r] += 1
    return total, falla, validas


def main():
    datos, err = espacio(n, m, LINEAS)
    print('espacio lineal:', err is None, '; vector', datos['vector'], '; mixtas', datos['tipos'])
    print('rectas de Q con tres puntos:', datos['lineas_Q'], '; Q pavimento:', datos['pavimento'],
          '; rango de Q tres:', datos['rango_Q'])
    total, falla, validas = recorrer()
    print('cuadrículas de 2 x 8 con el conteo:', total)
    for modo, txt in (('estandar', 'única estándar, 2w en cualquier columna'),
                      ('relajada', 'única con (R3\'), 2w en cualquier columna'),
                      ('eje', 'eje partido Gamma(1,1): cada fila es una fila de abajo')):
        print('%s: válidas %d; primera regla que falla: %s' % (
            txt, falla[modo]['ninguna'], dict((k, v) for k, v in sorted(falla[modo].items()) if k != 'ninguna')))
    print('una cuadrícula relajada hallada:')
    print(texto(validas['relajada'][0]))
    # Ejemplo de la §5
    d = cuadricula_desde_texto([['w', '0', '0', '0', 'w', '0', 'w+a', 'a'],
                                ['2w', 'w', 'w', '0', 'w', '0', 'w', '0']])
    err, S, K, P = revisar(d, r3p=True)
    print('ejemplo de la §5: errores', err, 'S', sorted(S), 'K', sorted(K))
    G = simplice(5)
    G.discard((0, 5, 0))
    print('G_Q^0 = símplice menos (0,5,0): ideal', es_ideal(G)[0], 'puro', es_puro(G, 5)[0],
          'serie', serie_de(G), 'contiene (1,4,0)', (1, 4, 0) in G)
    for (w, a) in PARES:
        r, tam = controlar_3d(n, m, LINEAS, w, a, d, G, set())
        print('  ideal 3D con (w, a) = %s: %s, %d puntos' % ((w, a), 'correcto' if r is None else r, tam))


if __name__ == '__main__':
    main()
