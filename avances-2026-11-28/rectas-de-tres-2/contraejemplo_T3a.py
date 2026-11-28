"""Contraejemplo a la Conjetura T3a con pesos casi iguales.

9 puntos: un plano de Fano en 2..8 y la recta {0, 1, 8}. Los puntos 0 y 1 no estan en otra recta grande.
h1 = 1 y h2 = 8. El tercer punto de la recta h1 h2 es 0. Pa empieza en 0.
Tres programas deciden que no hay pila con ese orden de borrado:
pila_num de vivos.py, buscar_r1 de nucleo.py y PorBloques de bloques.py.
"""
from vivos import orden_desde, pila_num  # agrega las rutas de PREV
from bloques import PorBloques, pisos_de_orden, tabla_rectas  # noqa: E402
from nucleo import buscar_r1, verificar_pila  # noqa: E402

R = [(0, 1, 8), (2, 3, 8), (2, 4, 7), (2, 5, 6), (3, 4, 6), (3, 5, 7), (4, 5, 8), (6, 7, 8)]
m = 9
a = [114, 129, 123, 118, 124, 116, 113, 121, 126]
D = max(a) - min(a)
print("pesos", a, "masa", sum(a), "w0", min(a), "D", D, "cumple (CI):", min(a) > (m - 2) * D)
r = sorted(range(m), key=lambda x: -a[x])
ot = tabla_rectas(m, R)
p1 = ot[r[0]][r[1]][0]
print("h1", r[0], "h2", r[1], "primer centro de Pa", p1)
o = orden_desde(m, R, a, p1)
print("orden de borrado:", o)
print("pila_num:", pila_num(a, pisos_de_orden(m, R, o)), flush=True)
print("PorBloques:", PorBloques(m, R, a, o, modo="libre", limite=10**8).resolver(), flush=True)
print("buscar_r1:", buscar_r1(m, R, a, primero=p1, limite=10**8)[0], flush=True)
buenos = []
for p in range(m):
    e, pila = buscar_r1(m, R, a, primero=p, limite=10**8)
    print("primer centro", p, e, flush=True)
    if e == "si":
        buenos.append((p, pila))
print("primeros centros con pila R1:", [p for p, _ in buenos])
# El ideal tiene unos 2 * 10^8 monomios con masa 1084. No se verifica contra h.
if buenos and sum(a) <= 200:
    p, pila = buenos[0]
    print("ideal de la pila con primer centro", p, "contra h:", verificar_pila(m, R, a, pila))
