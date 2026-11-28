"""Contraejemplo a la variante A de Pa con pesos casi iguales.

8 puntos. El punto 0 no esta en ninguna recta de 3 puntos.
h1 = 0 y h2 = 4. La recta 0 4 tiene 2 puntos. La variante A empieza en h1.
Tres programas deciden que no hay pila con primer centro 0:
buscar_r1 de nucleo.py, PorBloques de bloques.py y vivos de vivos.py.
"""
from vivos import vivos, orden_desde
from nucleo import buscar_r1, verificar_pila
from bloques import PorBloques

R = [(1, 4, 7), (1, 5, 6), (2, 4, 6), (2, 5, 7), (3, 4, 5), (3, 6, 7)]
m = 8
a = [50, 46, 45, 44, 49, 48, 47, 43]
D = max(a) - min(a)
print("pesos", a, "w0", min(a), "D", D, "cumple (CI):", min(a) > (m - 2) * D)
o = orden_desde(m, R, a, 0)
print("orden de borrado con primer centro 0:", o)
print("buscar_r1:", buscar_r1(m, R, a, primero=0)[0])
print("PorBloques:", PorBloques(m, R, a, o, modo="libre").resolver())
print("vivos del piso 1:", len(vivos(m, R, a, o)[1][0]))
buenos = []
for p in range(m):
    e, pila = buscar_r1(m, R, a, primero=p)
    if e == "si":
        buenos.append(p)
        ultima = pila
print("primeros centros con pila R1:", buenos)
e, pila = buscar_r1(m, R, a, primero=4)
print("variante B (primer centro 4): ideal contra h:", verificar_pila(m, R, a, pila))
