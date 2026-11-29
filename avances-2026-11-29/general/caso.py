"""Revisa una palabra dada con el buscador en C++ (varias semillas) y con el tipo de intervalos."""
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import correr, verificar

def tipo_intervalos(orden, pesos):
    """Caras (prefijo | medio | sufijo) del orden dado, con los pesos dados (puntos presentes)."""
    pts = [p for p in orden if pesos[p] > 0]
    T = []
    for i in range(1, len(pts) - 1):
        for k in range(i + 1, len(pts)):
            X = sum(pesos[p] for p in pts[:i])
            Z = sum(pesos[p] for p in pts[i:k])
            Y = sum(pesos[p] for p in pts[k:])
            T.append((X - 1, Y - 1, Z - 1))
    return T

def monotona(T, T2map):
    """T2map: lista de (t, i). Revisa la monotonia de la firma."""
    for t, i in T2map:
        for t2, i2 in T2map:
            if t2[i] >= t[i] and all(t2[j] <= t[j] for j in range(3) if j != i) and i2 != i:
                return False
    return True

if __name__ == "__main__":
    m, big = 6, []
    w = [1, 4, 3, 1, 5, 2, 5, 4, 0, 3, 0, 3, 0, 0, 4, 2, 1, 3, 1]
    for semilla in (1, 2, 3, 4):
        t0 = time.time()
        est, nod, T = correr(m, big, w, limite=3000000, semilla=semilla, tiempo=120)
        print("C++ semilla", semilla, est, nod, round(time.time() - t0, 1), flush=True)
        if est == "si":
            assert verificar(m, big, w, T)
            break
