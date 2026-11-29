# Familia de contraejemplos a la Conjetura 10.9: dos rectas de J+2 puntos, cinco puntos más,
# ocho rectas de cuatro puntos y 2J+3 rectas de tres. Construye cada espacio y mide la pérdida con el código del autor.
import sys
from contra_109 import construir, verificar_espacio, perdida_autor

print("J  puntos  x-1  pérdida  exceso  cadenas")
for J in (6, 7, 8, 9, 10, 12, 16, 20, 30, 40):
    m, L = construir(J, 5, 8, 2*J + 3)
    verificar_espacio(m, L)
    big = max(len(y) for y in L)
    L0 = [y for y in L if len(y) == big][0]
    Lp, x, ch, rs, Us, comps = perdida_autor(m, L, L0)
    print(J, m, x - 1, Lp, Lp - (x - 1), ch if J <= 10 else "")
