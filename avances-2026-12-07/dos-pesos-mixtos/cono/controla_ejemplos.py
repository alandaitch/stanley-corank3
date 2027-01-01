"""Controla con mezcla.verifica_grilla las cuadrículas de los Lemas U7, U8 y la nota de (e) (CONO.md, §2).
Uso: python3 controla_ejemplos.py
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
import mezcla as mz

W_, D_, w_, a_, O = 3, 4, 2, 1, 0


def control(nombre, n, m, filas):
    S = {j for j in range(n) if filas[m - 1][j] == D_}
    K = {j for j in range(n) if filas[m - 1][j] == w_ and j <= n - 3}
    cuenta = mz.verifica_grilla(n, m, filas, S, K)
    print(nombre, 'válida; conteo', cuenta)


# Lema U7: período 4 sin columna de corte, n = 4k, m = 2 y m = 3 (fila nula arriba).
for k in (2, 3, 4):
    n = 4 * k
    arriba = [W_, D_, w_, O] * k
    abajo = [w_, D_, w_, D_] * k
    arriba[-1], abajo[-1] = O, O
    control(f'U7 n={n} m=2:', n, 2, [arriba, abajo])
    control(f'U7 n={n} m=3:', n, 3, [[O] * n, arriba, abajo])

# Proposición U8: bloque (D,D),(w,w),(0,D),(0,w) a la izquierda, seguido de columnas nulas.
n = 8
control('U8 bloque ancho 4, n=8:', n, 2, [[D_, w_, O, O, O, O, O, O], [D_, w_, D_, w_, O, O, O, O]])
# Final de ancho 5: (D,D),(w,w),(0,D),(0,w),(0,0) en las últimas columnas.
n = 7
control('U8 final ancho 5, n=7:', n, 2, [[O, O, D_, w_, O, O, O], [O, O, D_, w_, D_, w_, O]])
# Nota de (e): unidad T1 con filas "w 0 a" y "D w 0", más una columna nula.
n = 4
control('T1 carga 7, n=4:', n, 2, [[w_, O, a_, O], [D_, w_, O, O]])
# Dos unidades T1 seguidas, n = 6: carga 2 * 7 = 14 > 12 = nm. Viola (e) y es válida.
n = 6
control('dos T1, carga 14 > 12, n=6:', n, 2, [[w_, O, a_, w_, O, a_], [D_, w_, O, D_, w_, O]])
