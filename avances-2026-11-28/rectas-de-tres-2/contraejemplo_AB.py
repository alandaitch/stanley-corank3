"""Falla de las variantes A y B de Pa a la vez, con pesos casi iguales.

9 puntos: un plano de Fano en 2..8 y dos puntos libres 0 y 1.
h1 = 0 y h2 = 1. La recta 0 1 tiene 2 puntos.
Decide con PorBloques y buscar_r1 si hay pila con primer centro 0 o 1.
Los dos programas agotan su limite de nodos. La falla queda con un programa: pila_num (caso9.py).
"""
LIM = 10 ** 6
from vivos import orden_desde  # agrega las rutas de PREV
from bloques import PorBloques  # noqa: E402
from nucleo import buscar_r1  # noqa: E402

R = [(2, 3, 8), (2, 4, 7), (2, 5, 6), (3, 4, 6), (3, 5, 7), (4, 5, 8), (6, 7, 8)]
m = 9
a = [7153, 7000, 6876, 6672, 6790, 6404, 6515, 6259, 6260]
D = max(a) - min(a)
print("pesos", a, "w0", min(a), "D", D, "cumple (CI):", min(a) > (m - 2) * D, flush=True)
for p1 in (0, 1):
    o = orden_desde(m, R, a, p1)
    print("primer centro", p1, "orden", o, flush=True)
    try:
        print("  PorBloques:", PorBloques(m, R, a, o, modo="libre", limite=LIM).resolver(), flush=True)
    except TimeoutError:
        print("  PorBloques: limite", flush=True)
    print("  buscar_r1:", buscar_r1(m, R, a, primero=p1, limite=LIM)[0], flush=True)
print("otros primeros centros:", {p: buscar_r1(m, R, a, primero=p, limite=LIM)[0] for p in range(2, m)})
