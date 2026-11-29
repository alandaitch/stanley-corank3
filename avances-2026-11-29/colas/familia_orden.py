# Familia de la sección 7.1: dos rectas de J+2 puntos, 11 puntos más, 15 rectas de cinco y J-20 de tres.
# Para cada J arma el espacio y calcula el mínimo de la pérdida sobre todos los órdenes de ladrillos.
import itertools
from base import dprima
from orden import pisos_orden, perdida, orden_103, orden_inverso
from contra_109_orden import construir, verificar_espacio

print("J  puntos  x-1  regla_10.3  regla_inversa  mínimo_todo_orden  cadenas")
for J in (24, 28, 30, 31, 32, 34, 40):
    res = construir(J, 11, 15, 0, J - 20)
    assert res is not None
    m, L = res
    verificar_espacio(m, L)
    big = max(len(y) for y in L)
    L0 = [y for y in L if len(y) == big][0]
    K = len(L0)
    x = m - K
    sec = [len(y) for y in L if y != L0 and len(y) >= 3]
    ch = dprima(m, K, sec)
    todos = min(perdida(pisos_orden(m, K, ch, list(p))) for p in itertools.permutations(range(len(ch))))
    print(J, m, x - 1, perdida(pisos_orden(m, K, ch, orden_103(ch))), perdida(pisos_orden(m, K, ch, orden_inverso(ch))), todos,
          [c[:4] for c in ch])
