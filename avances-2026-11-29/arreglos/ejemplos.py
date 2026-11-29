"""Ejemplos sin posicion general (seccion 5 de RESULTADO.md)."""
from arreglo import analizar, celdas, suma_formal, matroide_de


def mostrar(nombre, ap, a):
    r = analizar(ap, a)
    phi = {tuple(sorted(k)): v for k, v in r["phi"].items()}
    print(nombre, "apices", ap, "pesos", a)
    print("   Phi_A =", sorted(phi.items()))
    print("   matroidal:", r["big"], "| regiones", r["ncaras"], "| puro", r["puro"], "| artiniano", r["artiniano"])
    print("   Hilbert de Gamma_A:", r["hilb"], "| por celdas:", r["hilb_celdas"], "| h(N):", r.get("h"))


# 1. Apice de q sobre un rayo de p, sin mas cruces en el rayo compartido: matroidal.
mostrar("E1", [(0, 0), (-2, 0), (1, 3), (3, -2)], [1, 1, 1, 1])
# 2. Dos rectas cruzan el rayo compartido despues del segundo apice: no matroidal.
mostrar("E2", [(0, 0), (-2, 0), (-3, 2), (-5, 3)], [1, 1, 1, 1])
mostrar("E2 con pesos", [(0, 0), (-2, 0), (-3, 2), (-5, 3)], [2, 1, 3, 2])
# 3. Haz de tres apices sobre una vertical y un punto generico: recta de 3 puntos por rayos superpuestos.
mostrar("E3", [(5, 0), (5, 1), (5, 2), (0, 5)], [1, 1, 1, 1])
# 4. Haz de cuatro apices y dos rectas genericas: recta de 4 puntos.
mostrar("E4", [(9, 0), (9, 1), (9, 2), (9, 3), (0, 12), (2, 14)], [1, 2, 1, 3, 2, 1])
# 5. Todos los apices sobre un rayo: Gamma vacio.
mostrar("E5", [(0, 0), (-1, 0), (-3, 0)], [1, 1, 1])
