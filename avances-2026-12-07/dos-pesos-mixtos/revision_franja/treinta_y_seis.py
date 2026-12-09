"""Los 36 vectores de TEOREMA_R_SAT_BANDAS §4 con la elección de FRANJA §2.

Compara el k de la elección con el k de la tabla. Construye y verifica cada cuadrícula.
"""
from franja_eleccion import eleccion, control_bandas, cuadricula
from verificador import verificar

# (vector, k de la tabla de TEOREMA_R_SAT_BANDAS §4)
TABLA = [((5, 11, 0, 10, 0, 5), 1), ((7, 11, 0, 14, 0, 7), 1), ((7, 11, 0, 16, 0, 3), 1),
         ((7, 11, 1, 15, 0, 5), 1), ((7, 13, 0, 17, 1, 7), 1), ((7, 13, 0, 18, 0, 6), 1),
         ((7, 13, 0, 19, 0, 4), 1), ((7, 13, 0, 19, 1, 3), 1), ((7, 15, 0, 20, 2, 7), 1),
         ((7, 15, 0, 21, 0, 7), 2), ((7, 15, 0, 21, 1, 6), 1), ((9, 11, 0, 18, 0, 9), 1),
         ((9, 11, 0, 21, 0, 3), 1), ((9, 11, 1, 19, 0, 7), 1), ((9, 11, 2, 20, 0, 5), 1),
         ((9, 13, 0, 22, 1, 9), 1), ((9, 13, 0, 23, 0, 8), 1), ((9, 13, 0, 24, 0, 6), 1),
         ((9, 13, 0, 25, 0, 4), 1), ((9, 13, 0, 25, 1, 3), 1), ((9, 13, 1, 23, 1, 7), 1),
         ((9, 13, 1, 24, 0, 6), 1), ((9, 13, 1, 25, 0, 4), 1), ((9, 13, 2, 24, 1, 5), 1),
         ((9, 13, 2, 25, 0, 4), 1), ((11, 11, 0, 22, 0, 11), 1), ((11, 11, 0, 26, 0, 3), 1),
         ((11, 11, 1, 23, 0, 9), 1), ((11, 11, 2, 24, 0, 7), 1), ((11, 11, 3, 25, 0, 5), 1),
         ((9, 11, 0, 22, 0, 1), 1), ((9, 13, 0, 26, 0, 1), 1), ((9, 13, 0, 26, 0, 2), 1),
         ((9, 13, 0, 26, 1, 1), 1), ((11, 11, 0, 27, 0, 1), 1), ((11, 11, 1, 27, 0, 1), 1)]


def cotas(n, m, H, C, V, V3):
    p, mu = (n - 1) // 2, (m - 1) // 2
    de = p * mu + 1 - C
    ok = (n * m - 4 * C - 2 * H - 2 * V - 3 * V3 >= 0 and V + V3 <= mu - 2 + 2 * de
          and H <= p - 2 + 2 * de and mu <= n and de <= p and H <= p - de)
    return de, ok


iguales = mayor = menor = 0
for vec, ktab in TABLA:
    n, m, H, C, V, V3 = vec
    de, ok = cotas(*vec)
    caso, k, bl = eleccion(*vec)
    f, cF, vF = control_bandas(*vec, k, bl)
    cols, U, orden = cuadricula(n, m, H, k, bl, cF, vF)
    fv, usadas = verificar(cols, n, m, U, cuenta=(H, C, V, V3))
    rel = '=' if k == ktab else ('>' if k > ktab else '<')
    iguales += k == ktab
    mayor += k > ktab
    menor += k < ktab
    print(vec, f"delta={de} cotas={ok} caso={caso} k={k} k_tabla={ktab} ({rel}) "
          f"bloques={orden} cF={cF} vF={vF} fallas={f + [str(x) for x in fv[:2]]}")
print(f"k igual a la tabla: {iguales}, mayor: {mayor}, menor: {menor}")
