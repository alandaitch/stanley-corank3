"""Borra L con rayos en orden libre. Ningún humano revisó este texto."""
from functools import cache
from itertools import permutations
from bisect import bisect_left

RAYOS = ("01 23 4", "02 13 4", "03 12 4", "04 1 2 3", "0 14 2 3", "0 1 24 3", "0 1 2 34")
ORDENES = tuple(tuple(permutations(r.split())) for r in RAYOS)


def cadena(a):
    """Si existe, devuelve una pila con L última en cada etapa de L."""
    x = [a["r" + str(i)] for i in range(5)]
    y = [a["u" + str(i)] for i in range(7)]
    assert x[0] == max(x)
    candidatos = sorted(range(7), key=lambda j: (j < 3, y[j]))

    def cortes(fila):
        pref = []
        valor = 0
        for par in fila:
            valor += sum(x[int(i)] for i in par)
            pref.append(valor)
        return tuple(pref)

    cortes_por_fila = [[cortes(fila) for fila in grupo] for grupo in ORDENES]

    @cache
    def opciones(i, k, j):
        if i is None:
            return range(len(ORDENES[j]))
        antes = cortes_por_fila[i][k]
        posibles = []
        for m, despues in enumerate(cortes_por_fila[j]):
            if all(antes[bisect_left(antes, t)] - t <= y[j] for t in despues[:-1]):
                posibles.append(m)
        return posibles

    @cache
    def camino(i, k, pendientes):
        if not pendientes:
            return ()
        for j in candidatos:
            if j not in pendientes:
                continue
            for m in opciones(i, k, j):
                cola = camino(j, m, pendientes - {j})
                if cola is not None:
                    return ((j, m),) + cola
        return None

    ruta = camino(None, None, frozenset(candidatos))
    if ruta is None:
        return None
    orden = ["u" + str(j) for j, _ in ruta]
    filas = []
    for s, (j, m) in enumerate(ruta):
        rayos = ORDENES[j][m]
        fila = [["r" + i for i in par] for par in rayos]
        if s < len(ruta) - 1:
            fila.append(orden[s + 1:])
        filas.append(fila)
    final = ["r" + i for i in "0" + "".join(rayos).replace("0", "")]
    filas.extend([[[p] for p in final[s + 1:]] for s in range(3)])
    return {"familia": "G1", "muestra": a, "orden": orden + final[:3], "filas_en_muestra": filas}
